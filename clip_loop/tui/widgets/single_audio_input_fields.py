"""Single external audio input fields."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Checkbox

from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.ms_preset_field import MsPresetField
from clip_loop.tui.widgets.path_input_row import PathInputRow


class SingleAudioInputFields(Vertical):
    """Optional external audio path with trim and ping-pong."""

    def compose(self) -> ComposeResult:
        yield FieldLabel("External audio (optional)")
        yield PathInputRow(
            input_id="audio-path",
            browse_id="browse-audio",
            placeholder="path/to/audio.mp3",
        )
        yield MsPresetField(
            label="Trim start",
            preset_id="audio-trim-preset",
            custom_id="audio-trim-custom",
            disabled=True,
        )
        yield Checkbox(
            "Ping-pong audio (--audio-alternate-reverse)",
            id="audio-alternate-reverse",
            disabled=True,
        )
