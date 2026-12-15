"""Site renderer assembling card pages, trainer hub, tag index, and MkDocs navigation."""

from typing import Final

from ap1_site.application.contracts import NavItem, NavSection, RenderedPage, SiteBundle
from ap1_site.domain.models import CardCatalog
from ap1_site.presentation.formatters.card_page import format_card_page
from ap1_site.presentation.formatters.trainer_hub import format_trainer_hub_page

TAGS_PAGE_CONTENT: Final[str] = "# Tags\n\n<!-- material/tags -->\n"


def _humanize_slug(slug: str) -> str:
    return slug.replace("-", " ").title()


class MarkdownSiteRenderer:
    """Builds an immutable `SiteBundle` from a validated `CardCatalog`."""

    def render(self, catalog: CardCatalog) -> SiteBundle:
        """Transform `catalog` into Markdown pages and ordered navigation entries."""
        pages: list[RenderedPage] = [
            RenderedPage(
                relative_path=f"{card.key}.md",
                content=format_card_page(card),
            )
            for card in catalog.cards
        ]
        pages.append(
            RenderedPage(
                relative_path="trainer.md",
                content=format_trainer_hub_page(catalog),
            )
        )
        pages.append(RenderedPage(relative_path="tags.md", content=TAGS_PAGE_CONTENT))

        nav: list[NavItem | NavSection] = [
            NavItem(title="Start", path="index.md"),
            NavItem(title="Trainer", path="trainer.md"),
        ]
        for topic in catalog.topics:
            items = tuple(
                NavItem(
                    title=_humanize_slug(card.slug),
                    path=f"{card.key}.md",
                )
                for card in catalog.cards_for_topic(topic)
            )
            nav.append(NavSection(title=_humanize_slug(topic), items=items))
        nav.append(NavItem(title="Tags", path="tags.md"))

        return SiteBundle(pages=tuple(pages), nav=tuple(nav))
