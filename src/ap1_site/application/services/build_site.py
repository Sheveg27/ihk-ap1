"""Use case orchestrating card loading, catalog validation, rendering, and persistence."""

from dataclasses import dataclass

from ap1_site.application.ports import CardSourcePort, SiteRendererPort, SiteRepositoryPort
from ap1_site.domain.models import CardCatalog


@dataclass(frozen=True, slots=True)
class BuildSiteResult:
    """Summary metrics produced by a completed site build."""

    cards_count: int
    pages_written: int
    orphans_removed: int


class BuildSiteUseCase:
    """Orchestrates end-to-end generation of MkDocs pages from the card source."""

    def __init__(
        self,
        source: CardSourcePort,
        renderer: SiteRendererPort,
        repository: SiteRepositoryPort,
    ) -> None:
        self._source = source
        self._renderer = renderer
        self._repository = repository

    def execute(self) -> BuildSiteResult:
        """Execute the read -> validate -> render -> persist pipeline."""
        cards = self._source.load_cards()
        catalog = CardCatalog(cards=cards)
        bundle = self._renderer.render(catalog)
        orphans_removed = self._repository.save(bundle)
        return BuildSiteResult(
            cards_count=len(catalog),
            pages_written=len(bundle.pages),
            orphans_removed=orphans_removed,
        )
