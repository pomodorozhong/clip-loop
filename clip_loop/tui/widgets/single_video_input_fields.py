"""Single-video input fields (path, trim, speed, crop, ping-pong)."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Checkbox, Select

from clip_loop.tui.constants.presets import (
    CROP_CORNER_PRESETS,
    KEEP_RATIO_PRESETS,
    SPEED_PRESETS,
)
from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.ms_preset_field import MsPresetField
from clip_loop.tui.widgets.path_input_row import PathInputRow
from clip_loop.tui.widgets.preset_input import PresetInput


class SingleVideoInputFields(Vertical):
    """Per-clip video options used in Single input mode."""

    def __init__(
        self,
        *,
        input_path_id: str,
        browse_input_id: str,
        trim_preset_id: str,
        trim_custom_id: str,
        speed_preset_id: str,
        speed_custom_id: str,
        keep_ratio_preset_id: str,
        keep_ratio_custom_id: str,
        crop_corner_id: str,
        alternate_reverse_id: str,
    ) -> None:
        super().__init__()
        self._input_path_id = input_path_id
        self._browse_input_id = browse_input_id
        self._trim_preset_id = trim_preset_id
        self._trim_custom_id = trim_custom_id
        self._speed_preset_id = speed_preset_id
        self._speed_custom_id = speed_custom_id
        self._keep_ratio_preset_id = keep_ratio_preset_id
        self._keep_ratio_custom_id = keep_ratio_custom_id
        self._crop_corner_id = crop_corner_id
        self._alternate_reverse_id = alternate_reverse_id

    def compose(self) -> ComposeResult:
        yield PathInputRow(
            input_id=self._input_path_id,
            browse_id=self._browse_input_id,
            placeholder="path/to/clip.mp4",
        )
        yield MsPresetField(
            label="Trim start",
            preset_id=self._trim_preset_id,
            custom_id=self._trim_custom_id,
        )
        yield FieldLabel("Playback speed")
        yield Select(SPEED_PRESETS, id=self._speed_preset_id, value="100")
        yield PresetInput(
            placeholder="e.g. 80 or 120",
            id=self._speed_custom_id,
        )
        yield FieldLabel("Crop before loop")
        yield Select(
            KEEP_RATIO_PRESETS,
            id=self._keep_ratio_preset_id,
            value="off",
        )
        yield PresetInput(
            placeholder="e.g. 75% or 0.75",
            id=self._keep_ratio_custom_id,
            disabled=True,
        )
        yield FieldLabel("Crop corner")
        yield Select(
            CROP_CORNER_PRESETS,
            id=self._crop_corner_id,
            value="top_left",
            disabled=True,
        )
        yield Checkbox(
            "Ping-pong video (--alternate-reverse)",
            id=self._alternate_reverse_id,
        )
