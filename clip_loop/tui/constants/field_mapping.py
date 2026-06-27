"""Shared validation-field to widget selector mapping logic."""

from __future__ import annotations

import re

FIELD_PATTERN = re.compile(r"^(video_segments|audio_segments)\[(\d+)\]\.(\w+)$")

VIDEO_SEGMENT_WIDGET_SUFFIX = {
    "path": "-path",
    "trim_start_ms": "-trim-preset",
    "speed_percent": "-speed-preset",
    "keep_ratio": "-keep-ratio-preset",
    "crop_corner": "-crop-corner",
}

AUDIO_SEGMENT_WIDGET_SUFFIX = {
    "path": "-path",
    "trim_start_ms": "-trim-preset",
}


def map_field_to_widget(
    field: str | None,
    *,
    field_map: dict[str, str],
    video_segment_prefix: str,
    audio_segment_prefix: str,
    default_widget: str,
    video_multiple: bool,
    audio_multiple: bool = False,
    segment_index: int | None = None,
    duration_is_custom: bool = False,
) -> str:
    """Map a validation field code to a TUI widget selector."""
    if field is None:
        return default_widget
    if field == "duration" and duration_is_custom:
        return field_map.get("duration_custom", "#duration-custom")
    if not video_multiple and not audio_multiple and field in field_map:
        return field_map[field]
    if field == "video_segments":
        return field_map["video_segments"]
    match = FIELD_PATTERN.match(field)
    if match:
        group, index_str, attr = match.groups()
        index = segment_index if segment_index is not None else int(index_str)
        if group == "video_segments":
            if video_multiple:
                suffix = VIDEO_SEGMENT_WIDGET_SUFFIX.get(attr, "-path")
                return f"#{video_segment_prefix}-{index}{suffix}"
            single_field = f"video_segments[0].{attr}"
            if single_field in field_map:
                return field_map[single_field]
        if group == "audio_segments":
            if audio_multiple:
                suffix = AUDIO_SEGMENT_WIDGET_SUFFIX.get(attr, "-path")
                return f"#{audio_segment_prefix}-{index}{suffix}"
            single_field = f"audio_segments[0].{attr}"
            if single_field in field_map:
                return field_map[single_field]
    if field in field_map:
        return field_map[field]
    return default_widget
