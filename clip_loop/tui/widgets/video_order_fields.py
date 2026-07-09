"""Video clip order mode and random seed fields."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Input, Select

from clip_loop.tui.constants import VIDEO_ORDER_PRESETS
from clip_loop.tui.widgets.field_label import FieldLabel


class VideoOrderFields(Vertical):
    """Global ordering controls for video clip sequencing."""

    DEFAULT_CSS = """
    VideoOrderFields {
        height: auto;
    }
    """

    def compose(self) -> ComposeResult:
        yield FieldLabel("Video clip order")
        yield Select(VIDEO_ORDER_PRESETS, id="video-order-mode", value="none")
        yield FieldLabel("Random seed")
        yield Input(
            placeholder="Optional integer seed",
            id="random-seed",
            disabled=True,
        )
