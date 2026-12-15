"""Immutable boundary contracts between rendering and persistence adapters."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RenderedPage:
    """Markdown document to be written relative to the MkDocs `docs/` root."""

    relative_path: str
    content: str


@dataclass(frozen=True, slots=True)
class NavItem:
    """Navigation leaf entry mapping a human-readable title to a relative path."""

    title: str
    path: str


@dataclass(frozen=True, slots=True)
class NavSection:
    """Grouped navigation section containing ordered child items."""

    title: str
    items: tuple[NavItem, ...]


@dataclass(frozen=True, slots=True)
class SiteBundle:
    """Complete rendered site payload ready for atomic persistence."""

    pages: tuple[RenderedPage, ...]
    nav: tuple[NavItem | NavSection, ...]
