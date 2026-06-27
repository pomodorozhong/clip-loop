"""Main-form video tab content."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical
from textual.widgets import Button

from clip_loop.tui.widgets.multiple_video_input_panel import MultipleVideoInputPanel
from clip_loop.tui.widgets.resolution_fields import ResolutionFields
from clip_loop.tui.widgets.single_video_input_fields import SingleVideoInputFields
from clip_loop.tui.widgets.video_input_section import VideoInputSection


class MainVideoTab(Vertical):
    """Video options and input for the main configuration tab."""

    def compose(self) -> ComposeResult:
        yield ResolutionFields(
            preset_id="resolution-preset",
            custom_id="resolution-custom",
            fill_mode_id="fill-mode",
        )
        yield VideoInputSection(
            input_tabs_id="video-input-tabs",
            single_tab_id="video-single-tab",
            multiple_tab_id="video-multiple-tab",
            single_fields=SingleVideoInputFields(
                input_path_id="input-path",
                browse_input_id="browse-input",
                trim_preset_id="trim-preset",
                trim_custom_id="trim-custom",
                speed_preset_id="speed-preset",
                speed_custom_id="speed-custom",
                keep_ratio_preset_id="keep-ratio-preset",
                keep_ratio_custom_id="keep-ratio-custom",
                crop_corner_id="crop-corner",
                alternate_reverse_id="alternate-reverse",
            ),
            multiple_panel=MultipleVideoInputPanel(
                segments_list_id="video-segments-list",
                add_segment_id="add-video-segment",
            ),
        )
        yield Button("Apply preview settings", id="apply-preview-settings")
