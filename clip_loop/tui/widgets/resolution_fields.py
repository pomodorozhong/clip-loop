"""Target resolution and fill mode fields."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Select

from clip_loop.tui.constants.presets import FILL_MODE_PRESETS, RESOLUTION_PRESETS
from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.preset_input import PresetInput


class ResolutionFields(Vertical):
    """Target resolution select with optional custom size and fill mode."""

    def __init__(
        self,
        *,
        preset_id: str,
        custom_id: str,
        fill_mode_id: str,
    ) -> None:
        super().__init__()
        self._preset_id = preset_id
        self._custom_id = custom_id
        self._fill_mode_id = fill_mode_id

    def compose(self) -> ComposeResult:
        yield FieldLabel("Target resolution")
        yield Select(RESOLUTION_PRESETS, id=self._preset_id, value="source")
        yield PresetInput(
            placeholder="e.g. 1920x1080",
            id=self._custom_id,
            disabled=True,
        )
        yield FieldLabel("Fill mode")
        yield Select(
            FILL_MODE_PRESETS,
            id=self._fill_mode_id,
            value="fit",
            disabled=True,
        )
