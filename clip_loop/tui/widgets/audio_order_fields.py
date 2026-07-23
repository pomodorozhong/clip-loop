"""Audio clip order mode and random seed fields."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Input, Select

from clip_loop.tui.constants import VIDEO_ORDER_PRESETS
from clip_loop.tui.widgets.field_label import FieldLabel


class AudioOrderFields(Vertical):
    """Global ordering controls for audio clip sequencing."""

    DEFAULT_CSS = """
    AudioOrderFields {
        height: auto;
    }
    """

    def compose(self) -> ComposeResult:
        yield FieldLabel("Audio clip order")
        yield Select(VIDEO_ORDER_PRESETS, id="audio-order-mode", value="none")
        yield FieldLabel("Audio random seed")
        yield Input(
            placeholder="Optional integer seed",
            id="audio-random-seed",
            disabled=True,
        )
