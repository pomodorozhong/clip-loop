"""Read and parse video preview settings from TUI widgets."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from textual.widgets import Checkbox, Input, Select, TabbedContent

from clip_loop.options import VideoPreviewSettings, VideoSegment
from clip_loop.parsing import parse_crop_corner
from clip_loop.tui.fields import (
    is_crop_enabled,
    is_resolution_enabled,
    ms_from_select,
    parse_fill_mode,
    parse_keep_ratio,
    parse_resolution_field,
    parse_speed,
)
from clip_loop.tui.constants.presets import RESOLUTION_PRESETS
from clip_loop.tui.segments import (
    PreviewVideoSegmentRows,
    set_keep_ratio_field,
    set_ms_field,
    set_speed_field,
)


class PreviewFormWidgets(Protocol):
    """Minimal widget query surface used by :class:`VideoPreviewForm`."""

    def query_one(self, selector: str, expect_type: type): ...


class VideoPreviewForm:
    """Reads :class:`~clip_loop.options.VideoPreviewSettings` from the preview tab."""

    ID_PREFIX = "preview-"

    def __init__(self, app: PreviewFormWidgets) -> None:
        self._app = app
        self.video_rows = PreviewVideoSegmentRows(app)  # type: ignore[arg-type]

    def video_mode_is_multiple(self) -> bool:
        tabs = self._app.query_one("#preview-video-input-tabs", TabbedContent)
        return tabs.active == "preview-video-multiple-tab"

    def collect(self) -> VideoPreviewSettings:
        if self.video_mode_is_multiple():
            video_segments = tuple(self.video_rows.read_segments())
        else:
            keep_ratio_select = self._app.query_one(
                "#preview-keep-ratio-preset", Select
            )
            keep_ratio: float | None = None
            crop_corner: str | None = None
            if is_crop_enabled(keep_ratio_select):
                keep_ratio = parse_keep_ratio(
                    keep_ratio_select,
                    self._app.query_one("#preview-keep-ratio-custom", Input),
                )
                crop_corner = parse_crop_corner(
                    self._app.query_one("#preview-crop-corner", Select).value
                )
            video_segments = (
                VideoSegment(
                    path=Path(
                        self._app.query_one("#preview-input-path", Input).value.strip()
                    ),
                    trim_start_ms=ms_from_select(
                        self._app.query_one("#preview-trim-preset", Select),
                        self._app.query_one("#preview-trim-custom", Input),
                    ),
                    speed_percent=parse_speed(
                        self._app.query_one("#preview-speed-preset", Select),
                        self._app.query_one("#preview-speed-custom", Input),
                    ),
                    keep_ratio=keep_ratio,
                    crop_corner=crop_corner,
                    alternate_reverse=self._app.query_one(
                        "#preview-alternate-reverse", Checkbox
                    ).value,
                ),
            )

        output_text = self._app.query_one("#preview-output-dir", Input).value.strip()
        output_dir = Path(output_text) if output_text else None

        return VideoPreviewSettings(
            video_segments=video_segments,
            target_resolution=parse_resolution_field(
                self._app.query_one("#preview-resolution-preset", Select),
                self._app.query_one("#preview-resolution-custom", Input),
            ),
            fill_mode=parse_fill_mode(
                self._app.query_one("#preview-fill-mode", Select)
            ),
            output_dir=output_dir,
        )

    def browse_start_dir(self, input_id: str) -> Path:
        text = self._app.query_one(input_id, Input).value.strip() or "."
        start = Path(text)
        return start.parent if start.suffix else start

    def sync_custom_visibility(self, preset_id: str, custom_id: str) -> None:
        select = self._app.query_one(f"#{preset_id}", Select)
        custom = self._app.query_one(f"#{custom_id}", Input)
        show = select.value == "custom"
        custom.display = show
        if not show:
            custom.value = ""

    def sync_crop_options(self) -> None:
        enabled = is_crop_enabled(
            self._app.query_one("#preview-keep-ratio-preset", Select)
        )
        custom = self._app.query_one("#preview-keep-ratio-custom")
        corner = self._app.query_one("#preview-crop-corner")
        custom.disabled = not enabled
        corner.disabled = not enabled
        if enabled:
            self.sync_custom_visibility("preview-keep-ratio-preset", "preview-keep-ratio-custom")
        else:
            custom.display = False

    def sync_resolution_options(self) -> None:
        enabled = is_resolution_enabled(
            self._app.query_one("#preview-resolution-preset", Select)
        )
        custom = self._app.query_one("#preview-resolution-custom")
        fill_mode = self._app.query_one("#preview-fill-mode")
        custom.disabled = not enabled
        fill_mode.disabled = not enabled
        if enabled:
            self.sync_custom_visibility("preview-resolution-preset", "preview-resolution-custom")
        else:
            custom.display = False

    async def apply(self, settings: VideoPreviewSettings) -> None:
        """Populate the preview tab from saved settings."""
        video_multiple = len(settings.video_segments) > 1

        video_tabs = self._app.query_one("#preview-video-input-tabs", TabbedContent)
        video_tabs.active = (
            "preview-video-multiple-tab" if video_multiple else "preview-video-single-tab"
        )

        if video_multiple:
            await self.video_rows.apply_segments(list(settings.video_segments))
        else:
            segment = settings.video_segments[0]
            self._app.query_one("#preview-input-path", Input).value = str(segment.path)
            self._set_ms_field("preview-trim-preset", "preview-trim-custom", segment.trim_start_ms)
            self._set_speed(segment.speed_percent)
            self._set_keep_ratio(segment.keep_ratio, segment.crop_corner)
            self._app.query_one("#preview-alternate-reverse", Checkbox).value = (
                segment.alternate_reverse
            )

        self._app.query_one("#preview-output-dir", Input).value = (
            str(settings.output_dir) if settings.output_dir else ""
        )
        self._set_resolution(settings.target_resolution, settings.fill_mode)

    def _set_resolution(
        self,
        resolution: tuple[int, int] | None,
        fill_mode: str,
    ) -> None:
        select = self._app.query_one("#preview-resolution-preset", Select)
        custom = self._app.query_one("#preview-resolution-custom", Input)
        fill_select = self._app.query_one("#preview-fill-mode", Select)
        if resolution is None:
            select.value = "source"
            custom.value = ""
            fill_select.value = "fit"
            return
        resolution_text = f"{resolution[0]}x{resolution[1]}"
        for _, value in RESOLUTION_PRESETS:
            if value == "custom":
                continue
            if value == resolution_text:
                select.value = value
                custom.value = ""
                fill_select.value = fill_mode
                return
        select.value = "custom"
        custom.value = resolution_text
        fill_select.value = fill_mode

    def _set_ms_field(self, preset_id: str, custom_id: str, ms: int) -> None:
        set_ms_field(self._app, f"#{preset_id}", f"#{custom_id}", ms)

    def _set_speed(self, speed_percent: float) -> None:
        set_speed_field(
            self._app,
            "#preview-speed-preset",
            "#preview-speed-custom",
            speed_percent,
        )

    def _set_keep_ratio(
        self, keep_ratio: float | None, crop_corner: str | None
    ) -> None:
        set_keep_ratio_field(
            self._app,
            "#preview-keep-ratio-preset",
            "#preview-keep-ratio-custom",
            "#preview-crop-corner",
            keep_ratio,
            crop_corner,
        )
