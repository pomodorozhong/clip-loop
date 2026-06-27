"""Audio loop seam options and input section."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import TabbedContent, TabPane

from clip_loop.tui.widgets.form_group_box import FormGroupBody, FormGroupBox, FormGroupTitle
from clip_loop.tui.widgets.ms_preset_field import MsPresetField
from clip_loop.tui.widgets.multiple_audio_input_panel import MultipleAudioInputPanel
from clip_loop.tui.widgets.single_audio_input_fields import SingleAudioInputFields


class AudioTab(Vertical):
    """Crossfade, gap, seam fade, and audio input tabs."""

    def compose(self) -> ComposeResult:
        yield MsPresetField(
            label="Crossfade at loop seams",
            preset_id="crossfade-preset",
            custom_id="crossfade-custom",
            disabled=True,
        )
        yield MsPresetField(
            label="Silence gap between loops",
            preset_id="gap-preset",
            custom_id="gap-custom",
            disabled=True,
        )
        yield MsPresetField(
            label="Seam fade in/out",
            preset_id="seam-fade-preset",
            custom_id="seam-fade-custom",
            disabled=True,
        )
        with FormGroupBox():
            yield FormGroupTitle("Audio input")
            with FormGroupBody():
                with TabbedContent(id="audio-input-tabs"):
                    with TabPane("Single", id="audio-single-tab"):
                        yield SingleAudioInputFields()
                    with TabPane("Multiple", id="audio-multiple-tab"):
                        yield MultipleAudioInputPanel()
