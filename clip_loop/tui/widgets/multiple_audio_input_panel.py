"""Multiple-audio input list with an add-segment button."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button

from clip_loop.tui.widgets.segment_add_row import SegmentAddRow


class MultipleAudioInputPanel(Vertical):
    """Dynamic audio segment list and add button."""

    def compose(self) -> ComposeResult:
        yield Vertical(id="audio-segments-list")
        with SegmentAddRow():
            yield Button("Add audio", id="add-audio-segment")
