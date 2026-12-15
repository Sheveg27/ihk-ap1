"""Filesystem adapter persisting rendered pages (LF), pruning orphans, and updating nav."""

import re
from pathlib import Path
from typing import Final

from ap1_site.application.contracts import NavItem, NavSection, RenderedPage, SiteBundle

_NAV_BLOCK_RE: Final[re.Pattern[str]] = re.compile(r"^nav:\n(?:[ \t]+.*\n?)*", re.MULTILINE)
_PROTECTED_SUBDIRS: Final[frozenset[str]] = frozenset({"assets"})


def _serialize_nav(nav: tuple[NavItem | NavSection, ...]) -> str:
    lines = ["nav:"]
    for entry in nav:
        if isinstance(entry, NavItem):
            lines.append(f"  - {entry.title}: {entry.path}")
        else:
            lines.append(f"  - {entry.title}:")
            for item in entry.items:
                lines.append(f"      - {item.title}: {item.path}")
    return "\n".join(lines) + "\n"


def _is_card_topic_dir(path: Path) -> bool:
    return path.is_dir() and not path.name.startswith(".") and path.name not in _PROTECTED_SUBDIRS


def _prune_empty_dirs(directory: Path) -> None:
    for child in sorted(directory.iterdir()):
        if child.is_dir():
            _prune_empty_dirs(child)
    if not any(directory.iterdir()):
        directory.rmdir()


class FileSystemSiteRepository:
    """Writes MkDocs pages with LF endings, removes orphan cards, and updates `mkdocs.yml`."""

    def __init__(self, docs_dir: Path, mkdocs_path: Path) -> None:
        self._docs_dir = docs_dir
        self._mkdocs_path = mkdocs_path

    def save(self, bundle: SiteBundle) -> int:
        """Persist all pages in `bundle`, prune stale card files, and update `nav:`."""
        if not self._mkdocs_path.is_file():
            raise FileNotFoundError(f"MkDocs configuration not found: {self._mkdocs_path}")
        self._docs_dir.mkdir(parents=True, exist_ok=True)
        docs_root = self._docs_dir.resolve()

        for page in bundle.pages:
            self._write_page(docs_root, page)

        expected_paths = {page.relative_path for page in bundle.pages}
        orphans_removed = self._remove_orphan_cards(expected_paths)
        self._update_mkdocs_nav(bundle.nav)
        return orphans_removed

    def _write_page(self, docs_root: Path, page: RenderedPage) -> None:
        target = (self._docs_dir / page.relative_path).resolve()
        if not target.is_relative_to(docs_root):
            raise ValueError(f"Refusing to write outside docs directory: {page.relative_path}")
        target.parent.mkdir(parents=True, exist_ok=True)
        normalized = page.content.replace("\r\n", "\n").replace("\r", "\n")
        target.write_text(normalized, encoding="utf-8", newline="\n")

    def _remove_orphan_cards(self, expected_paths: set[str]) -> int:
        removed = 0
        for child in sorted(self._docs_dir.iterdir()):
            if not _is_card_topic_dir(child):
                continue
            for md_file in sorted(child.rglob("*.md")):
                rel_path = md_file.relative_to(self._docs_dir).as_posix()
                if rel_path not in expected_paths:
                    md_file.unlink()
                    removed += 1
            _prune_empty_dirs(child)
        return removed

    def _update_mkdocs_nav(self, nav: tuple[NavItem | NavSection, ...]) -> None:
        raw_config = (
            self._mkdocs_path.read_text(encoding="utf-8")
            .replace("\r\n", "\n")
            .replace("\r", "\n")
        )
        nav_block = _serialize_nav(nav)
        if _NAV_BLOCK_RE.search(raw_config):
            updated = _NAV_BLOCK_RE.sub(nav_block, raw_config, count=1)
        else:
            updated = raw_config.rstrip() + "\n\n" + nav_block
        self._mkdocs_path.write_text(updated, encoding="utf-8", newline="\n")
