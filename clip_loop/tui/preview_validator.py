"""Form validation for the video preview tab."""

from __future__ import annotations

from dataclasses import dataclass, field

from textual.widgets import Input, Select

from clip_loop.errors import ClipLoopError
from clip_loop.validation import validate_video_preview_settings

from clip_loop.tui.constants.preview_form import preview_widget_for_field
from clip_loop.tui.fields import (
    is_crop_enabled,
    ms_from_select,
    try_parse_keep_ratio,
    try_parse_resolution,
    try_parse_speed,
)
from clip_loop.tui.preview_form import VideoPreviewForm


@dataclass
class PreviewValidationResult:
    """Outcome of validating the preview tab before a run."""

    error_message: str | None = None
    highlight_widget_ids: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return self.error_message is None


class VideoPreviewFormValidator:
    """Validates preview tab state and maps errors to widget highlights."""

    def __init__(self, form: VideoPreviewForm) -> None:
        self._form = form

    def validate(self) -> PreviewValidationResult:
        highlights: list[str] = []
        errors: list[str] = []
        app = self._form._app
        video_multiple = self._form.video_mode_is_multiple()

        resolution_select = app.query_one("#preview-resolution-preset", Select)
        resolution_custom = app.query_one("#preview-resolution-custom", Input)
        _, resolution_widget = try_parse_resolution(
            resolution_select, resolution_custom, id_prefix="preview"
        )
        if resolution_widget:
            highlights.append(resolution_widget)
            errors.append("Invalid target resolution.")

        if video_multiple:
            if not self._form.video_rows.read_segments():
                highlights.append("#preview-video-segments-list")
                errors.append("At least one video path is required in Multiple mode.")
            else:
                self._validate_video_rows(highlights, errors)
        else:
            self._validate_single_video(highlights, errors)

        if not errors:
            try:
                settings = self._form.collect()
                validate_video_preview_settings(settings)
            except ClipLoopError as exc:
                highlights.append(
                    preview_widget_for_field(
                        exc.field,
                        video_multiple=video_multiple,
                        segment_index=exc.segment_index,
                    )
                )
                errors.append(str(exc))
            except ValueError as exc:
                errors.append(str(exc))

        if not errors:
            return PreviewValidationResult()

        return PreviewValidationResult(
            error_message="; ".join(errors),
            highlight_widget_ids=list(dict.fromkeys(highlights)),
        )

    def _validate_single_video(self, highlights: list[str], errors: list[str]) -> None:
        app = self._form._app
        input_text = app.query_one("#preview-input-path", Input).value.strip()
        if not input_text:
            highlights.append("#preview-input-path")
            errors.append("Input video path is required.")
            return

        trim_select = app.query_one("#preview-trim-preset", Select)
        trim_custom = app.query_one("#preview-trim-custom", Input)
        try:
            ms_from_select(trim_select, trim_custom)
        except ValueError:
            highlights.append(
                "#preview-trim-custom"
                if trim_select.value == "custom"
                else "#preview-trim-preset"
            )
            errors.append("Invalid trim start value.")

        speed_select = app.query_one("#preview-speed-preset", Select)
        speed_custom = app.query_one("#preview-speed-custom", Input)
        _, speed_widget = try_parse_speed(
            speed_select, speed_custom, id_prefix="preview"
        )
        if speed_widget:
            highlights.append(speed_widget)
            errors.append("Invalid playback speed.")

        keep_ratio_select = app.query_one("#preview-keep-ratio-preset", Select)
        keep_ratio_custom = app.query_one("#preview-keep-ratio-custom", Input)
        if is_crop_enabled(keep_ratio_select):
            _, keep_ratio_widget = try_parse_keep_ratio(
                keep_ratio_select, keep_ratio_custom, id_prefix="preview"
            )
            if keep_ratio_widget:
                highlights.append(keep_ratio_widget)
                errors.append("Invalid keep ratio.")
            corner_select = app.query_one("#preview-crop-corner", Select)
            if corner_select.value is Select.BLANK:
                highlights.append("#preview-crop-corner")
                errors.append("Crop corner is required.")

    def _validate_video_rows(self, highlights: list[str], errors: list[str]) -> None:
        for row in self._form.video_rows._rows():
            prefix = f"preview-video-seg-{row.index}"
            path_text = row.query_one(f"#{prefix}-path", Input).value.strip()
            if not path_text:
                continue
            speed_select = row.query_one(f"#{prefix}-speed-preset", Select)
            speed_custom = row.query_one(f"#{prefix}-speed-custom", Input)
            _, speed_widget = try_parse_speed(
                speed_select, speed_custom, id_prefix=prefix
            )
            if speed_widget:
                highlights.append(speed_widget)
                errors.append("Invalid playback speed.")
            keep_ratio_select = row.query_one(f"#{prefix}-keep-ratio-preset", Select)
            keep_ratio_custom = row.query_one(f"#{prefix}-keep-ratio-custom", Input)
            if is_crop_enabled(keep_ratio_select):
                _, keep_ratio_widget = try_parse_keep_ratio(
                    keep_ratio_select,
                    keep_ratio_custom,
                    id_prefix=prefix,
                )
                if keep_ratio_widget:
                    highlights.append(keep_ratio_widget)
                    errors.append("Invalid keep ratio.")
                corner_select = row.query_one(f"#{prefix}-crop-corner", Select)
                if corner_select.value is Select.BLANK:
                    highlights.append(f"#{prefix}-crop-corner")
                    errors.append("Crop corner is required.")
            trim_select = row.query_one(f"#{prefix}-trim-preset", Select)
            trim_custom = row.query_one(f"#{prefix}-trim-custom", Input)
            try:
                ms_from_select(trim_select, trim_custom)
            except ValueError:
                highlights.append(
                    f"#{prefix}-trim-custom"
                    if trim_select.value == "custom"
                    else f"#{prefix}-trim-preset"
                )
                errors.append("Invalid trim start value.")
