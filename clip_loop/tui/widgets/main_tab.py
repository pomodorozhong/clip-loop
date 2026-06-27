"""Main configuration tab (run options + media tabs)."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import TabbedContent, TabPane

from clip_loop.tui.widgets.audio_tab import AudioTab
from clip_loop.tui.widgets.main_video_tab import MainVideoTab
from clip_loop.tui.widgets.run_options_fields import RunOptionsFields


class MainTab(Vertical):
    """Duration, output path, and video/audio configuration."""

    def compose(self) -> ComposeResult:
        yield RunOptionsFields()
        with TabbedContent(id="media-options-tabs"):
            with TabPane("Video", id="media-video-tab"):
                yield MainVideoTab()
            with TabPane("Audio", id="media-audio-tab"):
                yield AudioTab()
