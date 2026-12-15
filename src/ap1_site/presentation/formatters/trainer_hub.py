"""Formatter rendering the interactive Trainer hub page with an embedded JSON catalog."""

import json
from dataclasses import dataclass
from typing import Final, Self

from ap1_site.domain.models import Card, CardCatalog

TRAINER_SCHEMA_VERSION: Final[int] = 1
_SAFE_JSON_REPLACEMENTS: Final[tuple[tuple[str, str], ...]] = (
    ("<", "\\u003c"),
    (">", "\\u003e"),
    ("&", "\\u0026"),
    ("$", "\\u0024"),
    ("\u2028", "\\u2028"),
    ("\u2029", "\\u2029"),
)


@dataclass(frozen=True, slots=True)
class TrainerCardDto:
    """Immutable projection of a study card for the client-side trainer catalog."""

    key: str
    topic: str
    slug: str
    question: str
    tags: tuple[str, ...]

    @classmethod
    def from_card(cls, card: Card) -> Self:
        """Project a validated domain `Card` into a serializable `TrainerCardDto`."""
        return cls(
            key=card.key.value,
            topic=card.topic,
            slug=card.slug,
            question=card.question,
            tags=card.tags,
        )


def build_trainer_cards(catalog: CardCatalog) -> tuple[TrainerCardDto, ...]:
    """Build ordered `TrainerCardDto` items for all cards in `catalog`."""
    return tuple(TrainerCardDto.from_card(card) for card in catalog.cards)


def _serialize_catalog_json(catalog: CardCatalog) -> str:
    dtos = build_trainer_cards(catalog)
    payload: dict[str, object] = {
        "version": TRAINER_SCHEMA_VERSION,
        "topics": list(catalog.topics),
        "tags": list(catalog.tags),
        "cards": [
            {
                "key": dto.key,
                "topic": dto.topic,
                "slug": dto.slug,
                "question": dto.question,
                "tags": list(dto.tags),
            }
            for dto in dtos
        ],
    }
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    for raw_char, escaped_seq in _SAFE_JSON_REPLACEMENTS:
        encoded = encoded.replace(raw_char, escaped_seq)
    return encoded


def format_trainer_hub_page(catalog: CardCatalog) -> str:
    """Render `docs/trainer.md` containing the interactive root and JSON catalog."""
    json_script = _serialize_catalog_json(catalog)
    parts = [
        "---",
        "hide:",
        "  - toc",
        "---",
        "",
        "# Trainer",
        "",
        '<div id="ap1-trainer-root" data-trainer-hub="true">',
        "<p>Загрузка тренажёра…</p>",
        "</div>",
        "",
        "<noscript>",
        "<p>Для работы интерактивного тренажёра необходим JavaScript.</p>",
        "</noscript>",
        "",
        f'<script id="ap1-trainer-data" type="application/json">{json_script}</script>',
    ]
    return "\n".join(parts) + "\n"
