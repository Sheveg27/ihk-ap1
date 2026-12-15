"""Command-line interface parsing arguments and reporting build outcomes."""

import argparse
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

from ap1_site.application.services.build_site import BuildSiteUseCase
from ap1_site.domain.errors import DomainError


@dataclass(frozen=True, slots=True)
class CliConfig:
    """Resolved filesystem paths supplied via CLI flags."""

    inbox_path: Path
    docs_dir: Path
    mkdocs_path: Path


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python -m ap1_site",
        description="Build public MkDocs Material card pages from inbox.md.",
    )
    parser.add_argument(
        "--inbox",
        type=Path,
        default=Path("inbox.md"),
        help="Path to the public card source file (default: inbox.md).",
    )
    parser.add_argument(
        "--docs-dir",
        type=Path,
        default=Path("docs"),
        help="Target MkDocs documentation directory (default: docs).",
    )
    parser.add_argument(
        "--mkdocs-config",
        type=Path,
        default=Path("mkdocs.yml"),
        help="Path to mkdocs.yml configuration file (default: mkdocs.yml).",
    )
    return parser


def run_cli(
    use_case_factory: Callable[[CliConfig], BuildSiteUseCase],
    argv: Sequence[str] | None = None,
) -> int:
    """Parse CLI arguments, execute the site build use case, and return an exit code."""
    args = _build_parser().parse_args(argv)
    config = CliConfig(
        inbox_path=args.inbox,
        docs_dir=args.docs_dir,
        mkdocs_path=args.mkdocs_config,
    )
    try:
        result = use_case_factory(config).execute()
    except (DomainError, OSError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(
        f"Written {result.cards_count} cards to {config.docs_dir}/ "
        f"(removed {result.orphans_removed} orphan pages)"
    )
    return 0
