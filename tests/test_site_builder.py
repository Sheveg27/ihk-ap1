"""Core unit, architecture boundary, and end-to-end CLI tests for `ap1_site`."""

import ast
import json
import re
from pathlib import Path

import pytest

from ap1_site.application.contracts import NavItem, NavSection, RenderedPage, SiteBundle
from ap1_site.application.services.build_site import BuildSiteResult, BuildSiteUseCase
from ap1_site.bootstrap import main
from ap1_site.domain.errors import CardValidationError, DuplicateCardError, SourceParseError
from ap1_site.domain.models import Card, CardCatalog, CardKey
from ap1_site.infrastructure.persistence.inbox_reader import InboxCardSource
from ap1_site.infrastructure.persistence.site_writer import FileSystemSiteRepository
from ap1_site.presentation.formatters.card_page import format_card_page
from ap1_site.presentation.formatters.trainer_hub import (
    TRAINER_SCHEMA_VERSION,
    TrainerCardDto,
    format_trainer_hub_page,
)

_PACKAGE_ROOT = Path(__file__).resolve().parents[1] / "src" / "ap1_site"
_FORBIDDEN_LAYER_IMPORTS: dict[str, frozenset[str]] = {
    "domain": frozenset(
        {"application", "infrastructure", "presentation", "bootstrap", "__main__"}
    ),
    "application": frozenset({"infrastructure", "presentation", "bootstrap", "__main__"}),
    "infrastructure": frozenset({"presentation", "bootstrap", "__main__"}),
    "presentation": frozenset({"infrastructure", "bootstrap", "__main__"}),
}


def _imported_subpackages(py_file: Path) -> set[str]:
    tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
    targets: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("ap1_site."):
                    targets.add(alias.name.split(".")[1])
        elif (
            isinstance(node, ast.ImportFrom)
            and node.module
            and node.module.startswith("ap1_site.")
        ):
            targets.add(node.module.split(".")[1])
    return targets


def _make_card(
    key: str = "netzwerk/vlan-access-trunk",
    tags: tuple[str, ...] = ("ap1", "netzwerk"),
    question: str = "Was ist ein VLAN?",
    de: str = "Logisches Layer-2-Netz.",
    ru: str = "Логическая сеть Layer 2.",
) -> Card:
    topic, slug = key.split("/", maxsplit=1)
    return Card(
        key=CardKey(topic=topic, slug=slug),
        tags=tags,
        question=question,
        de=de,
        ru=ru,
    )


class _FakeCardSource:
    def __init__(self, cards: tuple[Card, ...]) -> None:
        self._cards = cards

    def load_cards(self) -> tuple[Card, ...]:
        return self._cards


class _FakeSiteRenderer:
    def render(self, catalog: CardCatalog) -> SiteBundle:
        pages = tuple(
            RenderedPage(relative_path=f"{card.key}.md", content=card.question)
            for card in catalog.cards
        )
        return SiteBundle(pages=pages, nav=(NavItem(title="Start", path="index.md"),))


class _FakeSiteRepository:
    def __init__(self, orphans_removed: int = 0) -> None:
        self._orphans_removed = orphans_removed
        self.saved_bundles: list[SiteBundle] = []

    def save(self, bundle: SiteBundle) -> int:
        self.saved_bundles.append(bundle)
        return self._orphans_removed


def test_layer_import_boundaries() -> None:
    for layer, forbidden in _FORBIDDEN_LAYER_IMPORTS.items():
        layer_dir = _PACKAGE_ROOT / layer
        assert layer_dir.is_dir(), f"Missing layer directory: {layer_dir}"
        for py_file in layer_dir.rglob("*.py"):
            violating = _imported_subpackages(py_file) & forbidden
            assert not violating, f"{py_file} imports forbidden layers: {sorted(violating)}"


@pytest.mark.parametrize(
    ("topic", "slug"),
    [
        ("Netzwerk", "vlan"),
        ("netzwerk", "über-vlan"),
        ("netzwerk", "../escape"),
        ("", "vlan"),
        ("netzwerk", ""),
    ],
)
def test_card_key_rejects_invalid_identifiers(topic: str, slug: str) -> None:
    with pytest.raises(CardValidationError):
        CardKey(topic=topic, slug=slug)


@pytest.mark.parametrize(
    ("tags", "question", "de", "ru"),
    [
        ((), "Frage?", "Antwort", "Ответ"),
        (("netzwerk",), "Frage?", "Antwort", "Ответ"),
        (("ap1", "ap1"), "Frage?", "Antwort", "Ответ"),
        (("ap1", "Bad_Tag"), "Frage?", "Antwort", "Ответ"),
        (("ap1",), "", "Antwort", "Ответ"),
        (("ap1",), " Fragetext ", "Antwort", "Ответ"),
        (("ap1",), "Zeile 1\nZeile 2", "Antwort", "Ответ"),
        (("ap1",), "Frage?", "   ", "Ответ"),
        (("ap1",), "Frage?", "Antwort", ""),
    ],
)
def test_card_invariants_reject_invalid_fields(
    tags: tuple[str, ...],
    question: str,
    de: str,
    ru: str,
) -> None:
    with pytest.raises(CardValidationError):
        _make_card(tags=tags, question=question, de=de, ru=ru)


def test_catalog_rejects_duplicate_card_keys() -> None:
    first = _make_card(tags=("ap1", "netzwerk"), question="Frage 1?")
    second = _make_card(tags=("ap1", "vlan"), question="Frage 2?")

    with pytest.raises(DuplicateCardError):
        CardCatalog(cards=(first, second))


def test_catalog_exposes_sorted_topics_tags_and_topic_cards() -> None:
    first = _make_card(key="netzwerk/vlan", tags=("ap1", "vlan"))
    second = _make_card(key="algorithmen/big-o", tags=("ap1", "big-o"))
    catalog = CardCatalog(cards=(first, second))

    assert len(catalog) == 2
    assert catalog.topics == ("algorithmen", "netzwerk")
    assert catalog.tags == ("ap1", "big-o", "vlan")
    assert catalog.cards_for_topic("netzwerk") == (first,)


def test_build_site_use_case_orchestrates_ports() -> None:
    card = _make_card()
    repository = _FakeSiteRepository(orphans_removed=2)
    use_case = BuildSiteUseCase(
        source=_FakeCardSource(cards=(card,)),
        renderer=_FakeSiteRenderer(),
        repository=repository,
    )

    result = use_case.execute()

    assert result == BuildSiteResult(cards_count=1, pages_written=1, orphans_removed=2)
    assert len(repository.saved_bundles) == 1
    assert repository.saved_bundles[0].pages[0].relative_path == "netzwerk/vlan-access-trunk.md"


def test_inbox_reader_parses_cards_including_fenced_code_comments(tmp_path: Path) -> None:
    inbox_file = tmp_path / "inbox.md"
    inbox_file.write_text(
        "<!-- card -->\r\n"
        "topic: netzwerk\r\n"
        "slug: cli-check\r\n"
        "tags: [ap1, netzwerk, cli]\r\n\r\n"
        "## Wie prüfen Sie DNS?\r\n\r\n"
        "### DE\r\n"
        "```bash\r\n"
        "# Kommentar im Codeblock\r\n"
        "nslookup example.com\r\n"
        "```\r\n\r\n"
        "### RU\r\n"
        "```bash\r\n"
        "# Комментарий в коде\r\n"
        "nslookup example.com\r\n"
        "```\r\n",
        encoding="utf-8",
        newline="",
    )

    cards = InboxCardSource(inbox_path=inbox_file).load_cards()

    assert len(cards) == 1
    assert cards[0].key == CardKey(topic="netzwerk", slug="cli-check")
    assert cards[0].tags == ("ap1", "netzwerk", "cli")
    assert "# Kommentar im Codeblock" in cards[0].de
    assert "# Комментарий в коде" in cards[0].ru


@pytest.mark.parametrize(
    "raw_inbox",
    [
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n"
            "score: 2.5/6\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n\n"
            "### NOTE\nИтог: 2,5 / 6\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n"
            "author: tester\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n\n"
            '??? note "Свой ответ"\n    Текст\n'
        ),
        (
            "<!-- card -->\n"
            "<!-- note: netzwerk/ports -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "Vorwort ohne Delimiter\n"
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "<!-- card -->\n\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nSSH 22\n\n"
            "### RU\nSSH 22\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### RU\nSSH 22\n\n"
            "### DE\nSSH 22\n"
        ),
        (
            "<!-- card -->\n"
            "topic: netzwerk\n"
            "slug: ports\n"
            "tags: [ap1, netzwerk]\n\n"
            "## Welche Ports?\n\n"
            "### DE\nNur Deutsch\n"
        ),
    ],
)
def test_inbox_reader_fails_closed_on_leaks_and_schema_errors(
    tmp_path: Path,
    raw_inbox: str,
) -> None:
    inbox_file = tmp_path / "inbox.md"
    inbox_file.write_text(raw_inbox, encoding="utf-8", newline="\n")

    with pytest.raises(SourceParseError):
        InboxCardSource(inbox_path=inbox_file).load_cards()


def test_site_repository_writes_lf_prunes_orphans_and_updates_nav(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    (docs_dir / "netzwerk").mkdir(parents=True)
    (docs_dir / "veraltet").mkdir(parents=True)
    (docs_dir / "assets" / "js").mkdir(parents=True)

    (docs_dir / "index.md").write_text("# Start\n", encoding="utf-8", newline="\n")
    (docs_dir / "assets" / "js" / "trainer.js").write_text(
        "// keep\n", encoding="utf-8", newline="\n"
    )
    (docs_dir / "netzwerk" / "stale.md").write_text("stale", encoding="utf-8", newline="\n")
    (docs_dir / "veraltet" / "old.md").write_text("old", encoding="utf-8", newline="\n")

    mkdocs_file = tmp_path / "mkdocs.yml"
    mkdocs_file.write_bytes(
        b"site_name: Test\r\n\r\nnav:\r\n  - Start: index.md\r\n  - Review: review.md\r\n"
    )

    bundle = SiteBundle(
        pages=(
            RenderedPage(relative_path="netzwerk/vlan.md", content="## VLAN\r\n"),
            RenderedPage(relative_path="tags.md", content="# Tags\n"),
        ),
        nav=(
            NavItem(title="Start", path="index.md"),
            NavSection(
                title="Netzwerk",
                items=(NavItem(title="Vlan", path="netzwerk/vlan.md"),),
            ),
            NavItem(title="Tags", path="tags.md"),
        ),
    )

    removed = FileSystemSiteRepository(docs_dir=docs_dir, mkdocs_path=mkdocs_file).save(bundle)

    assert removed == 2
    assert not (docs_dir / "netzwerk" / "stale.md").exists()
    assert not (docs_dir / "veraltet").exists()
    assert (docs_dir / "index.md").is_file()
    assert (docs_dir / "assets" / "js" / "trainer.js").is_file()
    assert b"\r" not in (docs_dir / "netzwerk" / "vlan.md").read_bytes()
    assert b"\r" not in mkdocs_file.read_bytes()

    mkdocs_text = mkdocs_file.read_text(encoding="utf-8")
    assert "Review: review.md" not in mkdocs_text
    assert "  - Netzwerk:\n      - Vlan: netzwerk/vlan.md\n" in mkdocs_text


def test_site_repository_rejects_path_traversal(tmp_path: Path) -> None:
    docs_dir = tmp_path / "docs"
    mkdocs_file = tmp_path / "mkdocs.yml"
    mkdocs_file.write_text("site_name: Test\n", encoding="utf-8", newline="\n")
    bundle = SiteBundle(
        pages=(RenderedPage(relative_path="../escape.md", content="bad"),),
        nav=(NavItem(title="Start", path="index.md"),),
    )

    with pytest.raises(ValueError, match="outside docs directory"):
        FileSystemSiteRepository(docs_dir=docs_dir, mkdocs_path=mkdocs_file).save(bundle)


def test_format_card_page_renders_front_matter_and_bilingual_tabs() -> None:
    card = _make_card(
        key="algorithmen/big-o",
        tags=("ap1", "algorithmen"),
        question="Was beschreibt Big-O?",
        de="Zeile 1\n\nZeile 2",
        ru="Строка 1\n\nСтрока 2",
    )

    rendered = format_card_page(card)

    expected = (
        "---\n"
        "tags:\n"
        "  - ap1\n"
        "  - algorithmen\n"
        "---\n\n"
        "## Was beschreibt Big-O?\n\n"
        '=== "Deutsch"\n'
        "    Zeile 1\n\n"
        "    Zeile 2\n\n"
        '=== "Русский"\n'
        "    Строка 1\n\n"
        "    Строка 2\n"
    )
    assert rendered == expected


def test_format_trainer_hub_page_embeds_escaped_json_catalog() -> None:
    first = _make_card(
        key="netzwerk/xss-filter",
        tags=("ap1", "netzwerk"),
        question="Was bedeutet </script> & $O(n^2)$?",
    )
    second = _make_card(
        key="algorithmen/big-o",
        tags=("ap1", "algorithmen"),
        question="Was beschreibt Big-O?",
    )
    catalog = CardCatalog(cards=(first, second))

    dto = TrainerCardDto.from_card(first)
    rendered = format_trainer_hub_page(catalog)
    script_match = re.search(
        r'<script id="ap1-trainer-data" type="application/json">(.*?)</script>',
        rendered,
        re.DOTALL,
    )

    assert dto == TrainerCardDto(
        key="netzwerk/xss-filter",
        topic="netzwerk",
        slug="xss-filter",
        question="Was bedeutet </script> & $O(n^2)$?",
        tags=("ap1", "netzwerk"),
    )
    assert 'id="ap1-trainer-root"' in rendered
    assert script_match is not None

    raw_json = script_match.group(1)
    assert "<" not in raw_json
    assert ">" not in raw_json
    assert "&" not in raw_json
    assert "$" not in raw_json
    assert "\n" not in raw_json

    payload = json.loads(raw_json)
    assert payload["version"] == TRAINER_SCHEMA_VERSION
    assert payload["topics"] == ["algorithmen", "netzwerk"]
    assert payload["tags"] == ["algorithmen", "ap1", "netzwerk"]
    assert payload["cards"][0]["key"] == "netzwerk/xss-filter"
    assert payload["cards"][0]["question"] == "Was bedeutet </script> & $O(n^2)$?"


def test_cli_end_to_end_builds_cards_prunes_orphans_and_updates_nav(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    inbox_file = tmp_path / "inbox.md"
    inbox_file.write_text(
        "<!-- card -->\n"
        "topic: netzwerk\n"
        "slug: vlan-access-trunk\n"
        "tags: [ap1, netzwerk]\n\n"
        "## Was ist ein VLAN?\n\n"
        "### DE\nLogisches Layer-2-Netz.\n\n"
        "### RU\nЛогическая сеть Layer 2.\n\n"
        "<!-- card -->\n"
        "topic: algorithmen\n"
        "slug: big-o\n"
        "tags: [ap1, algorithmen]\n\n"
        "## Was beschreibt Big-O?\n\n"
        "### DE\nObere Laufzeitschranke.\n\n"
        "### RU\nВерхняя оценка сложности.\n",
        encoding="utf-8",
        newline="\n",
    )
    docs_dir = tmp_path / "docs"
    (docs_dir / "netzwerk").mkdir(parents=True)
    (docs_dir / "netzwerk" / "orphan.md").write_text("stale", encoding="utf-8", newline="\n")
    (docs_dir / "index.md").write_text("# Start\n", encoding="utf-8", newline="\n")

    mkdocs_file = tmp_path / "mkdocs.yml"
    mkdocs_file.write_text("site_name: Test\n", encoding="utf-8", newline="\n")

    exit_code = main(
        [
            "--inbox",
            str(inbox_file),
            "--docs-dir",
            str(docs_dir),
            "--mkdocs-config",
            str(mkdocs_file),
        ]
    )

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Written 2 cards" in captured.out
    assert "removed 1 orphan pages" in captured.out
    assert not (docs_dir / "netzwerk" / "orphan.md").exists()
    tags_text = (docs_dir / "tags.md").read_text(encoding="utf-8")
    assert tags_text == "# Tags\n\n<!-- material/tags -->\n"
    trainer_text = (docs_dir / "trainer.md").read_text(encoding="utf-8")
    assert 'id="ap1-trainer-data"' in trainer_text

    mkdocs_text = mkdocs_file.read_text(encoding="utf-8")
    assert "  - Start: index.md\n  - Trainer: trainer.md\n" in mkdocs_text
    assert "  - Algorithmen:\n      - Big O: algorithmen/big-o.md\n" in mkdocs_text
    assert "  - Netzwerk:\n      - Vlan Access Trunk: netzwerk/vlan-access-trunk.md\n" in (
        mkdocs_text
    )
    assert mkdocs_text.endswith("  - Tags: tags.md\n")


def test_cli_returns_error_code_on_forbidden_inbox_metadata(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    inbox_file = tmp_path / "inbox.md"
    inbox_file.write_text(
        "<!-- card -->\n"
        "topic: netzwerk\n"
        "slug: ports\n"
        "tags: [ap1]\n"
        "score: 1/6\n\n"
        "## Frage?\n\n"
        "### DE\nAntwort\n\n"
        "### RU\nОтвет\n",
        encoding="utf-8",
        newline="\n",
    )
    mkdocs_file = tmp_path / "mkdocs.yml"
    mkdocs_file.write_text("site_name: Test\n", encoding="utf-8", newline="\n")

    exit_code = main(
        [
            "--inbox",
            str(inbox_file),
            "--docs-dir",
            str(tmp_path / "docs"),
            "--mkdocs-config",
            str(mkdocs_file),
        ]
    )

    captured = capsys.readouterr()
    assert exit_code == 1
    assert "score" in captured.err.lower()
