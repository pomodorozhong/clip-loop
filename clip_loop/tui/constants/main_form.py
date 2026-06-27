"""Widget selectors and field mapping for the main configuration form."""

from __future__ import annotations

from clip_loop.tui.constants.field_mapping import map_field_to_widget

FIELD_TO_WIDGET: dict[str, str] = {
    "video_segments": "#video-segments-list",
    "duration": "#duration-preset",
    "duration_custom": "#duration-custom",
    "target_resolution": "#resolution-preset",
    "fill_mode": "#fill-mode",
    "audio_crossfade_ms": "#crossfade-preset",
    "audio_gap_ms": "#gap-preset",
    "audio_seam_fade_ms": "#seam-fade-preset",
    "video_segments[0].path": "#input-path",
    "video_segments[0].trim_start_ms": "#trim-preset",
    "video_segments[0].speed_percent": "#speed-preset",
    "video_segments[0].keep_ratio": "#keep-ratio-preset",
    "video_segments[0].crop_corner": "#crop-corner",
    "audio_segments[0].path": "#audio-path",
    "audio_segments[0].trim_start_ms": "#audio-trim-preset",
}

HIGHLIGHTABLE_IDS = (
    "#input-path",
    "#duration-preset",
    "#duration-custom",
    "#output-path",
    "#resolution-preset",
    "#resolution-custom",
    "#fill-mode",
    "#audio-path",
    "#trim-preset",
    "#trim-custom",
    "#speed-preset",
    "#speed-custom",
    "#keep-ratio-preset",
    "#keep-ratio-custom",
    "#crop-corner",
    "#alternate-reverse",
    "#audio-trim-preset",
    "#audio-trim-custom",
    "#audio-alternate-reverse",
    "#crossfade-preset",
    "#crossfade-custom",
    "#gap-preset",
    "#gap-custom",
    "#seam-fade-preset",
    "#seam-fade-custom",
    "#video-segments-list",
    "#audio-segments-list",
)

AUDIO_SECTION_IDS = frozenset(
    {
        "#audio-path",
        "#audio-alternate-reverse",
        "#audio-trim-preset",
        "#audio-trim-custom",
        "#crossfade-preset",
        "#crossfade-custom",
        "#gap-preset",
        "#gap-custom",
        "#seam-fade-preset",
        "#seam-fade-custom",
        "#audio-segments-list",
    }
)

VIDEO_SECTION_IDS = frozenset(
    {
        "#resolution-preset",
        "#resolution-custom",
        "#fill-mode",
        "#input-path",
        "#trim-preset",
        "#trim-custom",
        "#speed-preset",
        "#speed-custom",
        "#keep-ratio-preset",
        "#keep-ratio-custom",
        "#crop-corner",
        "#alternate-reverse",
        "#video-segments-list",
    }
)


def widget_for_field(
    field: str | None,
    *,
    video_multiple: bool,
    audio_multiple: bool,
    segment_index: int | None = None,
    duration_is_custom: bool = False,
) -> str:
    """Map a validation field code to a main-form widget selector."""
    return map_field_to_widget(
        field,
        field_map=FIELD_TO_WIDGET,
        video_segment_prefix="video-seg",
        audio_segment_prefix="audio-seg",
        default_widget="#input-path",
        video_multiple=video_multiple,
        audio_multiple=audio_multiple,
        segment_index=segment_index,
        duration_is_custom=duration_is_custom,
    )
