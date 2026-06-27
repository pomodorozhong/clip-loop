"""Reusable TUI widget components."""

from clip_loop.tui.widgets.app_form import AppForm
from clip_loop.tui.widgets.audio_segment_row import AudioSegmentRow
from clip_loop.tui.widgets.audio_tab import AudioTab
from clip_loop.tui.widgets.collapsible_segment_row import CollapsibleSegmentRow
from clip_loop.tui.widgets.field_label import FieldLabel
from clip_loop.tui.widgets.field_row import FieldRow
from clip_loop.tui.widgets.file_pick_screen import FilePickScreen
from clip_loop.tui.widgets.form_group_box import FormGroupBox, FormGroupBody, FormGroupTitle
from clip_loop.tui.widgets.main_tab import MainTab
from clip_loop.tui.widgets.main_video_tab import MainVideoTab
from clip_loop.tui.widgets.ms_preset_field import MsPresetField
from clip_loop.tui.widgets.multiple_audio_input_panel import MultipleAudioInputPanel
from clip_loop.tui.widgets.multiple_video_input_panel import MultipleVideoInputPanel
from clip_loop.tui.widgets.path_input_row import PathInputRow
from clip_loop.tui.widgets.preset_input import PresetInput
from clip_loop.tui.widgets.preview_video_segment_row import PreviewVideoSegmentRow
from clip_loop.tui.widgets.resolution_fields import ResolutionFields
from clip_loop.tui.widgets.run_options_fields import RunOptionsFields
from clip_loop.tui.widgets.run_progress_panel import RunProgressPanel
from clip_loop.tui.widgets.segment_add_row import SegmentAddRow
from clip_loop.tui.widgets.single_audio_input_fields import SingleAudioInputFields
from clip_loop.tui.widgets.single_video_input_fields import SingleVideoInputFields
from clip_loop.tui.widgets.video_input_section import VideoInputSection
from clip_loop.tui.widgets.video_preview_tab import VideoPreviewTab
from clip_loop.tui.widgets.video_segment_row import VideoSegmentRow

__all__ = [
    "AppForm",
    "AudioSegmentRow",
    "AudioTab",
    "CollapsibleSegmentRow",
    "FieldLabel",
    "FieldRow",
    "FilePickScreen",
    "FormGroupBody",
    "FormGroupBox",
    "FormGroupTitle",
    "MainTab",
    "MainVideoTab",
    "MsPresetField",
    "MultipleAudioInputPanel",
    "MultipleVideoInputPanel",
    "PathInputRow",
    "PresetInput",
    "PreviewVideoSegmentRow",
    "ResolutionFields",
    "RunOptionsFields",
    "RunProgressPanel",
    "SegmentAddRow",
    "SingleAudioInputFields",
    "SingleVideoInputFields",
    "VideoInputSection",
    "VideoPreviewTab",
    "VideoSegmentRow",
]
