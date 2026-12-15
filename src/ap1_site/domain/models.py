"""Pure immutable domain entities and catalog invariants."""

import re
from dataclasses import dataclass
from typing import Final

from ap1_site.domain.errors import CardValidationError, DuplicateCardError

DEFAULT_REQUIRED_TAG: Final[str] = "ap1"
_SLUG_RE: Final[re.Pattern[str]] = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _validate_identifier(label: str, value: str) -> None:
    if not _SLUG_RE.fullmatch(value):
        raise CardValidationError(
            f"Invalid {label} {value!r}: expected lowercase ASCII letters, digits, and hyphens."
        )


@dataclass(frozen=True, slots=True)
class CardKey:
    """Canonical `<topic>/<slug>` identifier for a study card."""

    topic: str
    slug: str

    def __post_init__(self) -> None:
        _validate_identifier("topic", self.topic)
        _validate_identifier("slug", self.slug)

    @property
    def value(self) -> str:
        """Return the canonical `<topic>/<slug>` string representation."""
        return f"{self.topic}/{self.slug}"

    def __str__(self) -> str:
        return self.value


def _validate_single_line_question(key: CardKey, question: str) -> None:
    has_line_break = "\n" in question or "\r" in question
    if not question or has_line_break or question != question.strip():
        raise CardValidationError(
            f"Card {key}: question must be a non-empty trimmed single line."
        )


@dataclass(frozen=True, slots=True)
class Card:
    """Immutable bilingual IHK AP1 study card with validated invariants."""

    key: CardKey
    tags: tuple[str, ...]
    question: str
    de: str
    ru: str

    def __post_init__(self) -> None:
        if not self.tags:
            raise CardValidationError(f"Card {self.key}: tags must not be empty.")
        for tag in self.tags:
            _validate_identifier("tag", tag)
        if len(set(self.tags)) != len(self.tags):
            raise CardValidationError(f"Card {self.key}: duplicate tags are not allowed.")
        if DEFAULT_REQUIRED_TAG not in self.tags:
            raise CardValidationError(
                f"Card {self.key}: missing required tag {DEFAULT_REQUIRED_TAG!r}."
            )
        _validate_single_line_question(self.key, self.question)
        if not self.de.strip():
            raise CardValidationError(f"Card {self.key}: DE answer section must not be empty.")
        if not self.ru.strip():
            raise CardValidationError(f"Card {self.key}: RU answer section must not be empty.")

    @property
    def topic(self) -> str:
        """Return the card topic slug."""
        return self.key.topic

    @property
    def slug(self) -> str:
        """Return the card page slug."""
        return self.key.slug


@dataclass(frozen=True, slots=True)
class CardCatalog:
    """Validated collection of unique AP1 study cards."""

    cards: tuple[Card, ...]
    required_tag: str = DEFAULT_REQUIRED_TAG

    def __post_init__(self) -> None:
        _validate_identifier("required_tag", self.required_tag)
        seen: set[CardKey] = set()
        for card in self.cards:
            if card.key in seen:
                raise DuplicateCardError(f"Duplicate card key: {card.key}")
            seen.add(card.key)
            if self.required_tag not in card.tags:
                raise CardValidationError(
                    f"Card {card.key}: missing catalog required tag {self.required_tag!r}."
                )

    def __len__(self) -> int:
        return len(self.cards)

    @property
    def topics(self) -> tuple[str, ...]:
        """Return sorted unique topic identifiers present in the catalog."""
        return tuple(sorted({card.topic for card in self.cards}))

    @property
    def tags(self) -> tuple[str, ...]:
        """Return sorted unique tag identifiers present across all cards."""
        return tuple(sorted({tag for card in self.cards for tag in card.tags}))

    def cards_for_topic(self, topic: str) -> tuple[Card, ...]:
        """Return cards belonging to `topic` in catalog order."""
        return tuple(card for card in self.cards if card.topic == topic)
