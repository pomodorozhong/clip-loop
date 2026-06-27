"""Compose the clip-loop TUI form layout."""

from __future__ import annotations

from textual.app import ComposeResult

from clip_loop.tui.widgets.app_form import AppForm


def compose_form() -> ComposeResult:
    """Yield the main configuration form widgets."""
    yield AppForm()
