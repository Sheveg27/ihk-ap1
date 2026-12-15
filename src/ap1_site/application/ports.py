"""Outbound and rendering port interfaces for the site builder use case."""

from typing import Protocol

from ap1_site.application.contracts import SiteBundle
from ap1_site.domain.models import Card, CardCatalog


class CardSourcePort(Protocol):
    """Inbound storage port that loads raw cards into validated domain objects."""

    def load_cards(self) -> tuple[Card, ...]:
        """Load all study cards from the configured source.

        Returns:
            Tuple of parsed domain `Card` objects in source order.

        Raises:
            SourceParseError: If the source is missing or violates Fail-Closed syntax.
            CardValidationError: If a parsed card violates domain invariants.
        """
        ...


class SiteRendererPort(Protocol):
    """Pure rendering port transforming a validated catalog into a site bundle."""

    def render(self, catalog: CardCatalog) -> SiteBundle:
        """Render all site pages and navigation entries for `catalog`.

        Args:
            catalog: Validated catalog of unique study cards.

        Returns:
            Immutable `SiteBundle` with rendered Markdown pages and navigation tree.
        """
        ...


class SiteRepositoryPort(Protocol):
    """Outbound persistence port writing rendered site artifacts to disk."""

    def save(self, bundle: SiteBundle) -> int:
        """Persist generated pages, clean stale card files, and update navigation.

        Args:
            bundle: Immutable site bundle to write.

        Returns:
            Number of stale orphan card Markdown files removed during synchronization.
        """
        ...
