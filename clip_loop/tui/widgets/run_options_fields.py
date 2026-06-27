"""Run duration and output path fields."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Select

from clip_loop.tui.constants.presets import DURATION_PRESETS
from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.path_input_row import PathInputRow
from clip_loop.tui.widgets.preset_input import PresetInput


class RunOptionsFields(Vertical):
    """Target duration and optional output file path."""

    def compose(self) -> ComposeResult:
        yield FieldLabel("Target duration")
        yield Select(DURATION_PRESETS, id="duration-preset", value="1h")
        yield PresetInput(
            placeholder="e.g. 45m or 3600",
            id="duration-custom",
        )
        yield FieldLabel("Output file (optional)")
        yield PathInputRow(
            input_id="output-path",
            browse_id="browse-output",
            placeholder="default: <stem>_looped<suffix>",
        )
