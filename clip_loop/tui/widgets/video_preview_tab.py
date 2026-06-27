"""Video preview tab content."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Vertical

from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.multiple_video_input_panel import MultipleVideoInputPanel
from clip_loop.tui.widgets.path_input_row import PathInputRow
from clip_loop.tui.widgets.resolution_fields import ResolutionFields
from clip_loop.tui.widgets.single_video_input_fields import SingleVideoInputFields
from clip_loop.tui.widgets.video_input_section import VideoInputSection


class VideoPreviewTab(Vertical):
    """Preview output directory and video processing options."""

    def compose(self) -> ComposeResult:
        yield FieldLabel("Preview output directory (optional)")
        yield PathInputRow(
            input_id="preview-output-dir",
            browse_id="preview-browse-output-dir",
            placeholder="default: <source-dir>/clip-loop-previews",
        )
        yield ResolutionFields(
            preset_id="preview-resolution-preset",
            custom_id="preview-resolution-custom",
            fill_mode_id="preview-fill-mode",
        )
        yield VideoInputSection(
            input_tabs_id="preview-video-input-tabs",
            single_tab_id="preview-video-single-tab",
            multiple_tab_id="preview-video-multiple-tab",
            single_fields=SingleVideoInputFields(
                input_path_id="preview-input-path",
                browse_input_id="preview-browse-input",
                trim_preset_id="preview-trim-preset",
                trim_custom_id="preview-trim-custom",
                speed_preset_id="preview-speed-preset",
                speed_custom_id="preview-speed-custom",
                keep_ratio_preset_id="preview-keep-ratio-preset",
                keep_ratio_custom_id="preview-keep-ratio-custom",
                crop_corner_id="preview-crop-corner",
                alternate_reverse_id="preview-alternate-reverse",
            ),
            multiple_panel=MultipleVideoInputPanel(
                segments_list_id="preview-video-segments-list",
                add_segment_id="preview-add-video-segment",
            ),
        )
