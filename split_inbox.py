from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import re
from textwrap import indent

INBOX_PATH = Path("inbox.md")
NOTES_PATH = Path("notes.local.md")
DOCS_DIR = Path("docs")
MKDOCS_PATH = Path("mkdocs.yml")
CARD_DELIMITER = "<!-- card -->"
NOTE_HEADER_RE = re.compile(r"^<!--\s*note:\s*([a-z0-9-]+/[a-z0-9-]+)\s*-->$", re.MULTILINE)
SECTION_RE = re.compile(r"^### (DE|RU|NOTE)\s*$", re.MULTILINE)


@dataclass(frozen=True)
class Card:
    topic: str
    slug: str
    tags: tuple[str, ...]
    question: str
    de: str
    ru: str

    @property
    def key(self) -> str:
        return f"{self.topic}/{self.slug}"


@dataclass(frozen=True)
class PrivateNote:
    score: str
    body: str


def parse_card(raw_block: str) -> Card:
    lines = raw_block.strip().splitlines()
    meta: dict[str, str] = {}
    body_start = 0

    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            body_start = idx + 1
            break
        key, sep, value = stripped.partition(":")
        if not sep:
            raise ValueError(f"Invalid header line: {line!r}")
        meta[key.strip()] = value.strip()

    body = "\n".join(lines[body_start:]).strip()
    question_line, _, rest = body.partition("\n")
    if not question_line.startswith("## "):
        raise ValueError(f"Expected '## ' question heading, got: {question_line!r}")

    matches = list(SECTION_RE.finditer(rest))
    sections: dict[str, str] = {}
    for i, match in enumerate(matches):
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(rest)
        sections[match.group(1)] = rest[start:end].strip()

    raw_tags = meta.get("tags", "[]").strip("[]")
    tags = tuple(tag.strip() for tag in raw_tags.split(",") if tag.strip())

    return Card(
        topic=meta["topic"],
        slug=meta["slug"],
        tags=tags,
        question=question_line[3:].strip(),
        de=sections["DE"],
        ru=sections["RU"],
    )


def parse_notes(notes_path: Path) -> dict[str, PrivateNote]:
    if not notes_path.exists():
        return {}
    raw = notes_path.read_text(encoding="utf-8")
    matches = list(NOTE_HEADER_RE.finditer(raw))
    notes: dict[str, PrivateNote] = {}

    for i, match in enumerate(matches):
        key = match.group(1)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(raw)
        chunk = raw[start:end].strip()
        lines = chunk.splitlines()
        score = "—"
        body_lines = lines
        if lines and lines[0].startswith("score:"):
            score = lines[0].partition(":")[2].strip() or "—"
            body_lines = lines[1:]
        body = "\n".join(body_lines).strip()
        if body:
            notes[key] = PrivateNote(score=score, body=body)

    return notes


def render_card(card: Card, note: PrivateNote | None = None) -> str:
    tag_lines = "\n".join(f"  - {tag}" for tag in card.tags)
    de_block = indent(card.de, "    ")
    ru_block = indent(card.ru, "    ")

    parts = [
        "---",
        "tags:",
        tag_lines,
        "---",
        "",
        f"## {card.question}",
        "",
        '=== "Deutsch"',
        de_block,
        "",
        '=== "Русский"',
        ru_block,
    ]
    if note is not None:
        note_block = indent(note.body, "    ")
        parts.extend(
            [
                "",
                f'??? note "Свой ответ и оценка ({note.score})"',
                note_block,
            ]
        )
    return "\n".join(parts) + "\n"


def build_nav_yaml(cards: list[Card]) -> str:
    grouped: dict[str, list[Card]] = defaultdict(list)
    for card in cards:
        grouped[card.topic].append(card)

    lines = ["nav:", "  - Start: index.md"]
    for topic in sorted(grouped):
        lines.append(f"  - {topic.replace('-', ' ').title()}:")
        for card in grouped[topic]:
            title = card.slug.replace("-", " ").title()
            lines.append(f"      - {title}: {topic}/{card.slug}.md")
    lines.append("  - Tags: tags.md")
    return "\n".join(lines) + "\n"


def update_mkdocs_nav(mkdocs_path: Path, nav_block: str) -> None:
    if not mkdocs_path.exists():
        return
    content = mkdocs_path.read_text(encoding="utf-8")
    pattern = re.compile(r"^nav:\n(?:[ \t]+.*\n?)*", re.MULTILINE)
    if pattern.search(content):
        updated = pattern.sub(nav_block, content, count=1)
    else:
        updated = content.rstrip() + "\n\n" + nav_block
    mkdocs_path.write_text(updated, encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Split inbox.md into MkDocs cards.")
    parser.add_argument(
        "--with-notes",
        action="store_true",
        help="Include private notes from notes.local.md in generated pages.",
    )
    parser.add_argument(
        "--notes-file",
        type=Path,
        default=NOTES_PATH,
        help="Path to private notes file (default: notes.local.md).",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    raw = INBOX_PATH.read_text(encoding="utf-8")
    blocks = [chunk for chunk in raw.split(CARD_DELIMITER) if chunk.strip()]
    cards = [parse_card(block) for block in blocks]
    notes = parse_notes(args.notes_file) if args.with_notes else {}

    for card in cards:
        target = DOCS_DIR / card.topic / f"{card.slug}.md"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(render_card(card, notes.get(card.key)), encoding="utf-8")

    tags_page = DOCS_DIR / "tags.md"
    if not tags_page.exists():
        tags_page.write_text("# Tags\n\n<!-- material/tags -->\n", encoding="utf-8")

    update_mkdocs_nav(MKDOCS_PATH, build_nav_yaml(cards))
    mode = f"with {len(notes)} private notes" if args.with_notes else "public only"
    print(f"Written {len(cards)} cards to {DOCS_DIR}/ ({mode})")


if __name__ == "__main__":
    main()