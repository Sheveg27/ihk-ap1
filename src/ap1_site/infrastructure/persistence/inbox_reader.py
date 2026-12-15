"""Fail-Closed Anti-Corruption Layer parser for `inbox.md`."""

import re
from pathlib import Path
from typing import Final

from ap1_site.domain.errors import SourceParseError
from ap1_site.domain.models import Card, CardKey

_DELIMITER_RE: Final[re.Pattern[str]] = re.compile(r"^<!-- card -->[ \t]*$", re.MULTILINE)
_HEADING_RE: Final[re.Pattern[str]] = re.compile(r"^(#{1,6})(?:[ \t]+(.*))?$")
_PRIVATE_LEAK_RE: Final[re.Pattern[str]] = re.compile(
    r"(^<!--\s*note:)|(^\?\?\?\s+note\b)|(^score\s*:)",
    re.IGNORECASE | re.MULTILINE,
)
_ALLOWED_META_KEYS: Final[frozenset[str]] = frozenset({"topic", "slug", "tags"})
_ALLOWED_SECTIONS: Final[tuple[str, str]] = ("DE", "RU")


def _parse_metadata_line(
    raw_line: str,
    meta: dict[str, str],
    card_index: int,
) -> None:
    key, sep, value = raw_line.strip().partition(":")
    if not sep:
        raise SourceParseError(f"Card #{card_index}: malformed metadata line {raw_line!r}.")
    clean_key = key.strip()
    clean_value = value.strip()
    if clean_key not in _ALLOWED_META_KEYS:
        raise SourceParseError(
            f"Card #{card_index}: forbidden or unknown metadata key {clean_key!r}."
        )
    if clean_key in meta:
        raise SourceParseError(f"Card #{card_index}: duplicate metadata key {clean_key!r}.")
    if not clean_value:
        raise SourceParseError(
            f"Card #{card_index}: metadata key {clean_key!r} has an empty value."
        )
    meta[clean_key] = clean_value


def _parse_metadata(lines: list[str], card_index: int) -> tuple[dict[str, str], int]:
    meta: dict[str, str] = {}
    body_start: int | None = None

    for idx, raw_line in enumerate(lines):
        if not raw_line.strip():
            body_start = idx + 1
            break
        _parse_metadata_line(raw_line, meta, card_index)

    if body_start is None:
        raise SourceParseError(
            f"Card #{card_index}: missing blank line after metadata header."
        )
    missing = sorted(_ALLOWED_META_KEYS.difference(meta))
    if missing:
        raise SourceParseError(
            f"Card #{card_index}: missing required metadata keys {missing}."
        )
    return meta, body_start


def _parse_tags(raw_tags: str, card_index: int) -> tuple[str, ...]:
    if not (raw_tags.startswith("[") and raw_tags.endswith("]")):
        raise SourceParseError(
            f"Card #{card_index}: tags must use '[tag1, tag2]' bracket syntax."
        )
    inner = raw_tags[1:-1].strip()
    if not inner:
        raise SourceParseError(f"Card #{card_index}: tags list must not be empty.")
    items = [part.strip() for part in inner.split(",")]
    if not all(items):
        raise SourceParseError(f"Card #{card_index}: tags list contains an empty entry.")
    return tuple(items)


def _fence_delimiter(stripped_line: str) -> str:
    if stripped_line.startswith("```"):
        return "```"
    if stripped_line.startswith("~~~"):
        return "~~~"
    return ""


def _validate_section_heading(raw_line: str, card_index: int) -> str | None:
    match = _HEADING_RE.match(raw_line)
    if match is None:
        return None
    hashes = match.group(1)
    title = (match.group(2) or "").strip()
    if hashes != "###" or title not in _ALLOWED_SECTIONS:
        raise SourceParseError(
            f"Card #{card_index}: forbidden or unexpected heading {raw_line.strip()!r}."
        )
    return title


class _SectionAccumulator:
    def __init__(self, card_index: int) -> None:
        self._card_index = card_index
        self._buffers: dict[str, list[str]] = {}
        self._current: str | None = None
        self._active_fence = ""

    def feed(self, raw_line: str) -> None:
        fence = _fence_delimiter(raw_line.strip())
        if self._active_fence:
            self._append_fenced_line(raw_line, fence)
            return

        heading = _validate_section_heading(raw_line, self._card_index)
        if heading is not None:
            self._start_section(heading)
            return

        self._append_body_line(raw_line, fence)

    def build(self) -> dict[str, str]:
        if self._active_fence:
            raise SourceParseError(
                f"Card #{self._card_index}: unclosed code fence {self._active_fence!r}."
            )
        if tuple(self._buffers) != _ALLOWED_SECTIONS:
            raise SourceParseError(
                f"Card #{self._card_index}: expected sections in exact order '### DE' then "
                "'### RU'."
            )
        sections: dict[str, str] = {}
        for title, buf in self._buffers.items():
            body = "\n".join(buf).strip()
            if not body:
                raise SourceParseError(
                    f"Card #{self._card_index}: section '### {title}' is empty."
                )
            sections[title] = body
        return sections

    def _append_fenced_line(self, raw_line: str, fence: str) -> None:
        if self._current is not None:
            self._buffers[self._current].append(raw_line)
        if fence == self._active_fence:
            self._active_fence = ""

    def _start_section(self, heading: str) -> None:
        if heading in self._buffers:
            raise SourceParseError(
                f"Card #{self._card_index}: duplicate section '### {heading}'."
            )
        self._buffers[heading] = []
        self._current = heading

    def _append_body_line(self, raw_line: str, fence: str) -> None:
        if self._current is None:
            if raw_line.strip():
                raise SourceParseError(
                    f"Card #{self._card_index}: unexpected text before '### DE' section."
                )
            return
        if fence:
            self._active_fence = fence
        self._buffers[self._current].append(raw_line)


def _extract_card_lines(raw_block: str, card_index: int) -> list[str]:
    if _PRIVATE_LEAK_RE.search(raw_block):
        raise SourceParseError(
            f"Card #{card_index}: private score or note marker is forbidden in inbox."
        )
    if not raw_block.strip():
        raise SourceParseError(f"Card #{card_index}: empty card block after delimiter.")
    if not raw_block.startswith("\n"):
        raise SourceParseError(
            f"Card #{card_index}: delimiter line must not have trailing text."
        )
    after_delimiter = raw_block[1:]
    if after_delimiter.startswith("\n"):
        raise SourceParseError(
            f"Card #{card_index}: blank line immediately after '<!-- card -->' is forbidden."
        )
    return after_delimiter.strip().splitlines()


def _parse_card_block(raw_block: str, card_index: int) -> Card:
    lines = _extract_card_lines(raw_block, card_index)
    meta, body_start = _parse_metadata(lines, card_index)
    body_lines = lines[body_start:]
    if not body_lines or not body_lines[0].strip():
        raise SourceParseError(
            f"Card #{card_index}: expected exactly one blank line after metadata header."
        )
    question_line = body_lines[0]
    if not question_line.startswith("## "):
        raise SourceParseError(
            f"Card #{card_index}: expected '## ' question heading, got {question_line!r}."
        )
    accumulator = _SectionAccumulator(card_index=card_index)
    for line in body_lines[1:]:
        accumulator.feed(line)
    sections = accumulator.build()
    tags = _parse_tags(meta["tags"], card_index)

    return Card(
        key=CardKey(topic=meta["topic"], slug=meta["slug"]),
        tags=tags,
        question=question_line[3:].strip(),
        de=sections["DE"],
        ru=sections["RU"],
    )


class InboxCardSource:
    """Reads and parses `inbox.md` with Fail-Closed leak and schema checks."""

    def __init__(self, inbox_path: Path) -> None:
        self._inbox_path = inbox_path

    def load_cards(self) -> tuple[Card, ...]:
        """Read `inbox.md` and return validated `Card` entities in file order."""
        if not self._inbox_path.is_file():
            raise SourceParseError(f"Inbox file not found: {self._inbox_path}")
        raw_text = (
            self._inbox_path.read_text(encoding="utf-8")
            .replace("\r\n", "\n")
            .replace("\r", "\n")
        )
        parts = _DELIMITER_RE.split(raw_text)
        if parts[0].strip():
            raise SourceParseError(
                "Unexpected content before the first '<!-- card -->' delimiter."
            )
        raw_blocks = parts[1:]
        if not raw_blocks:
            raise SourceParseError(f"No '<!-- card -->' blocks found in {self._inbox_path}.")
        return tuple(
            _parse_card_block(block, idx)
            for idx, block in enumerate(raw_blocks, start=1)
        )
