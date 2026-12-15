"""Single Composition Root wiring adapters, use cases, and CLI entrypoint."""

from collections.abc import Sequence

from ap1_site.application.services.build_site import BuildSiteUseCase
from ap1_site.infrastructure.persistence.inbox_reader import InboxCardSource
from ap1_site.infrastructure.persistence.site_writer import FileSystemSiteRepository
from ap1_site.presentation.cli import CliConfig, run_cli
from ap1_site.presentation.formatters.site_renderer import MarkdownSiteRenderer


def build_use_case(config: CliConfig) -> BuildSiteUseCase:
    """Assemble `BuildSiteUseCase` with concrete filesystem and Markdown adapters."""
    source = InboxCardSource(inbox_path=config.inbox_path)
    renderer = MarkdownSiteRenderer()
    repository = FileSystemSiteRepository(
        docs_dir=config.docs_dir,
        mkdocs_path=config.mkdocs_path,
    )
    return BuildSiteUseCase(
        source=source,
        renderer=renderer,
        repository=repository,
    )


def main(argv: Sequence[str] | None = None) -> int:
    """Run the AP1 site builder CLI."""
    return run_cli(use_case_factory=build_use_case, argv=argv)
