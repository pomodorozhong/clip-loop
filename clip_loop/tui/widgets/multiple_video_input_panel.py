"""Multiple-video input list with an add-segment button."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button

from clip_loop.tui.widgets.segment_add_row import SegmentAddRow


class MultipleVideoInputPanel(Vertical):
    """Dynamic segment list and add button for Multiple input mode."""

    def __init__(
        self,
        *,
        segments_list_id: str,
        add_segment_id: str,
    ) -> None:
        super().__init__()
        self._segments_list_id = segments_list_id
        self._add_segment_id = add_segment_id

    def compose(self) -> ComposeResult:
        yield Vertical(id=self._segments_list_id)
        with SegmentAddRow():
            yield Button("Add video", id=self._add_segment_id)
