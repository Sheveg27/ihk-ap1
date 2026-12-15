"""Formatter rendering a single bilingual study card into MkDocs Material Markdown."""

from textwrap import indent

from ap1_site.domain.models import Card


def format_card_page(card: Card) -> str:
    """Render `card` with front-matter tags and Deutsch/Русский content tabs."""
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
    return "\n".join(parts) + "\n"
