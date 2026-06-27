"""Widget selectors and field mapping for the video preview tab."""

from __future__ import annotations

from clip_loop.tui.constants.field_mapping import map_field_to_widget

PREVIEW_FIELD_TO_WIDGET: dict[str, str] = {
    "video_segments": "#preview-video-segments-list",
    "target_resolution": "#preview-resolution-preset",
    "fill_mode": "#preview-fill-mode",
    "video_segments[0].path": "#preview-input-path",
    "video_segments[0].trim_start_ms": "#preview-trim-preset",
    "video_segments[0].speed_percent": "#preview-speed-preset",
    "video_segments[0].keep_ratio": "#preview-keep-ratio-preset",
    "video_segments[0].crop_corner": "#preview-crop-corner",
}

PREVIEW_VIDEO_SECTION_IDS = frozenset(
    {
        "#preview-resolution-preset",
        "#preview-resolution-custom",
        "#preview-fill-mode",
        "#preview-input-path",
        "#preview-trim-preset",
        "#preview-trim-custom",
        "#preview-speed-preset",
        "#preview-speed-custom",
        "#preview-keep-ratio-preset",
        "#preview-keep-ratio-custom",
        "#preview-crop-corner",
        "#preview-alternate-reverse",
        "#preview-video-segments-list",
        "#preview-output-dir",
    }
)

PREVIEW_HIGHLIGHTABLE_IDS = tuple(PREVIEW_VIDEO_SECTION_IDS)


def preview_widget_for_field(
    field: str | None,
    *,
    video_multiple: bool,
    segment_index: int | None = None,
) -> str:
    """Map a validation field code to a preview-tab widget selector."""
    return map_field_to_widget(
        field,
        field_map=PREVIEW_FIELD_TO_WIDGET,
        video_segment_prefix="preview-video-seg",
        audio_segment_prefix="audio-seg",
        default_widget="#preview-input-path",
        video_multiple=video_multiple,
    )
