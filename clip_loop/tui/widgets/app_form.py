"""Top-level application form with Main and Video Preview tabs."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.widget import Widget
from textual.widgets import TabbedContent, TabPane

from clip_loop.tui.widgets.main_tab import MainTab
from clip_loop.tui.widgets.video_preview_tab import VideoPreviewTab


class AppForm(Widget):
    """Root form widget containing all configuration tabs."""

    DEFAULT_CSS = """
    AppForm {
        height: auto;
    }
    """

    def compose(self) -> ComposeResult:
        with TabbedContent(id="app-tabs"):
            with TabPane("Main", id="main-tab"):
                yield MainTab()
            with TabPane("Video Preview", id="video-preview-tab"):
                yield VideoPreviewTab()
