"""Domain exceptions representing invariant and source contract violations."""


class DomainError(Exception):
    """Base error for all expected domain and source contract failures."""


class CardValidationError(DomainError):
    """Raised when a card or catalog violates domain invariants."""


class DuplicateCardError(CardValidationError):
    """Raised when two cards in a catalog share the same canonical key."""


class SourceParseError(DomainError):
    """Raised when the raw card source violates the Fail-Closed format specification."""
