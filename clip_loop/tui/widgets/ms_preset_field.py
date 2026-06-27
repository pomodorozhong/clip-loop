"""Milliseconds preset select with optional custom input."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Select

from clip_loop.tui.constants.presets import MS_PRESETS
from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.preset_input import PresetInput


class MsPresetField(Vertical):
    """Label, preset select, and custom millisecond input."""

    def __init__(
        self,
        *,
        label: str,
        preset_id: str,
        custom_id: str,
        value: str = "0",
        disabled: bool = False,
    ) -> None:
        super().__init__()
        self._label = label
        self._preset_id = preset_id
        self._custom_id = custom_id
        self._value = value
        self._disabled = disabled

    def compose(self) -> ComposeResult:
        yield FieldLabel(self._label)
        yield Select(
            MS_PRESETS,
            id=self._preset_id,
            value=self._value,
            disabled=self._disabled,
        )
        yield PresetInput(
            placeholder="milliseconds",
            id=self._custom_id,
            disabled=self._disabled,
        )
