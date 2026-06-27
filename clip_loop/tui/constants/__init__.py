"""TUI constants package — re-exports for convenient imports."""

from clip_loop.tui.constants.field_mapping import (
    AUDIO_SEGMENT_WIDGET_SUFFIX,
    FIELD_PATTERN,
    VIDEO_SEGMENT_WIDGET_SUFFIX,
)
from clip_loop.tui.constants.main_form import (
    AUDIO_SECTION_IDS,
    FIELD_TO_WIDGET,
    HIGHLIGHTABLE_IDS,
    VIDEO_SECTION_IDS,
    widget_for_field,
)
from clip_loop.tui.constants.preview_form import (
    PREVIEW_FIELD_TO_WIDGET,
    PREVIEW_HIGHLIGHTABLE_IDS,
    PREVIEW_VIDEO_SECTION_IDS,
    preview_widget_for_field,
)
from clip_loop.tui.constants.presets import (
    CROP_CORNER_PRESETS,
    DURATION_PRESETS,
    FILL_MODE_PRESETS,
    KEEP_RATIO_PRESETS,
    MS_PRESETS,
    RESOLUTION_PRESETS,
    SPEED_PRESETS,
)
from clip_loop.tui.constants.styling import INVALID_CLASS

__all__ = [
    "AUDIO_SECTION_IDS",
    "AUDIO_SEGMENT_WIDGET_SUFFIX",
    "CROP_CORNER_PRESETS",
    "DURATION_PRESETS",
    "FIELD_PATTERN",
    "FIELD_TO_WIDGET",
    "FILL_MODE_PRESETS",
    "HIGHLIGHTABLE_IDS",
    "INVALID_CLASS",
    "KEEP_RATIO_PRESETS",
    "MS_PRESETS",
    "PREVIEW_FIELD_TO_WIDGET",
    "PREVIEW_HIGHLIGHTABLE_IDS",
    "PREVIEW_VIDEO_SECTION_IDS",
    "RESOLUTION_PRESETS",
    "SPEED_PRESETS",
    "VIDEO_SECTION_IDS",
    "VIDEO_SEGMENT_WIDGET_SUFFIX",
    "preview_widget_for_field",
    "widget_for_field",
]
