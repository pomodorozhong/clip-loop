"""Main Textual application for clip-loop."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.widgets import Button, Footer, Header, Input, Static

from clip_loop.last_run import load_last_run, save_last_run
from clip_loop.options import ClipLoopOptions, VideoPreviewSettings
from clip_loop.pipeline import run_clip_loop
from clip_loop.preview_pipeline import run_video_preview
from clip_loop.tui.constants.main_form import HIGHLIGHTABLE_IDS
from clip_loop.tui.constants.preview_form import (
    PREVIEW_HIGHLIGHTABLE_IDS,
    PREVIEW_VIDEO_SECTION_IDS,
)
from clip_loop.tui.constants.styling import INVALID_CLASS
from clip_loop.tui.form import ClipLoopForm
from clip_loop.tui.handlers import FormHandlersMixin, register_handler_mixin
from clip_loop.tui.layout import compose_form
from clip_loop.tui.preview_controller import PreviewController
from clip_loop.tui.preview_form import VideoPreviewForm
from clip_loop.tui.preview_validator import VideoPreviewFormValidator
from clip_loop.tui.run_controller import RunController
from clip_loop.tui.run_progress import RunProgressController
from clip_loop.tui.validator import ClipLoopFormValidator
from clip_loop.tui.widgets import RunProgressPanel
from clip_loop.tui.segments import sync_row_custom_visibility, sync_video_row_crop
from clip_loop.video_preview_settings import (
    load_video_preview_settings,
    save_video_preview_settings,
)

ClipLoopRunner = Callable[[ClipLoopOptions], Path]
PreviewRunner = Callable[[VideoPreviewSettings], list[Path]]


class ClipLoopApp(FormHandlersMixin, App[None]):
    """Form-driven setup for clip-loop arguments."""

    TITLE = "clip-loop"

    DEFAULT_CSS = """
    Screen {
        layout: vertical;
    }
    VerticalScroll {
        height: 1fr;
        padding: 0 1;
    }
    Input.-invalid {
        border: tall $error;
    }
    Select.-invalid {
        border: tall $error;
    }
    TabbedContent {
        margin-bottom: 1;
        height: auto;
    }
    TabbedContent > ContentSwitcher {
        height: auto;
    }
    TabPane {
        height: auto;
        padding: 0 0 1 0;
    }
    #video-segments-list, #audio-segments-list, #preview-video-segments-list {
        height: auto;
    }
    #status {
        height: auto;
        padding: 0 1;
        color: $warning;
    }
    #action-row {
        height: auto;
        padding: 0 1 1 1;
        align: center middle;
    }
    #action-row Button {
        margin-right: 1;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("ctrl+r", "run", "Run"),
    ]

    def __init__(
        self,
        *,
        initial_input: Path | None = None,
        initial_output: Path | None = None,
        initial_audio: Path | None = None,
        initial_options: ClipLoopOptions | None = None,
        runner: ClipLoopRunner | None = None,
        preview_runner: PreviewRunner | None = None,
    ) -> None:
        super().__init__()
        self._initial_input = initial_input
        self._initial_output = initial_output
        self._initial_audio = initial_audio
        self._initial_options = initial_options
        self._runner = runner or run_clip_loop
        self._preview_runner = preview_runner or run_video_preview
        self._form = ClipLoopForm(self)
        self._preview_form = VideoPreviewForm(self)
        self._validator = ClipLoopFormValidator(self._form)
        self._preview_validator = VideoPreviewFormValidator(self._preview_form)
        self._progress = RunProgressController(self)
        self._run_controller = RunController(
            self,
            form=self._form,
            validator=self._validator,
            progress=self._progress,
            runner=self._runner,
            on_remember_last_run=self._remember_last_run,
            on_set_status=self._set_status,
            on_clear_highlights=self._clear_validation_highlights,
            on_set_highlights=self._set_validation_highlights,
            on_expand_sections=self._expand_sections_for,
        )
        self._preview_controller = PreviewController(
            self,
            form=self._preview_form,
            validator=self._preview_validator,
            progress=self._progress,
            runner=self._preview_runner,
            on_remember_settings=self._remember_preview_settings,
            on_set_status=self._set_status,
            on_clear_highlights=self._clear_preview_highlights,
            on_set_highlights=self._set_preview_highlights,
            on_expand_sections=self._expand_preview_sections,
        )
        self._last_run_options: ClipLoopOptions | None = None
        self._preview_settings: VideoPreviewSettings | None = None

    @property
    def _video_rows(self):
        return self._form.video_rows

    @property
    def _audio_rows(self):
        return self._form.audio_rows

    @property
    def _preview_video_rows(self):
        return self._preview_form.video_rows

    def compose(self) -> ComposeResult:
        yield Header()
        with VerticalScroll():
            yield from compose_form()
        yield RunProgressPanel(id="run-progress")
        yield Static("", id="status")
        with Horizontal(id="action-row"):
            yield Button("Run", variant="primary", id="run")
            yield Button("Generate previews", variant="primary", id="preview-run")
            yield Button("Apply last run", id="apply-last", disabled=True)
            yield Button("Quit", id="quit")
        yield Footer()

    async def on_mount(self) -> None:
        await self._video_rows.ensure_initial_rows()
        await self._audio_rows.ensure_initial_rows()
        await self._preview_video_rows.ensure_initial_rows()
        if self._initial_options is not None:
            await self._form.apply(self._initial_options)
        else:
            if self._initial_input is not None:
                self.query_one("#input-path", Input).value = str(self._initial_input)
            if self._initial_output is not None:
                self.query_one("#output-path", Input).value = str(self._initial_output)
            if self._initial_audio is not None:
                self.query_one("#audio-path", Input).value = str(self._initial_audio)
        self._last_run_options = load_last_run()
        self._set_last_run_available(self._last_run_options is not None)
        self._preview_settings = load_video_preview_settings()
        if self._preview_settings is not None:
            await self._preview_form.apply(self._preview_settings)
        self._sync_form_visibility()
        self._sync_preview_visibility()
        self._progress.on_mount()

    def _set_last_run_available(self, available: bool) -> None:
        self.query_one("#apply-last", Button).disabled = not available

    def _remember_last_run(self, options: ClipLoopOptions) -> None:
        self._last_run_options = options
        save_last_run(options)
        self._set_last_run_available(True)

    def _remember_preview_settings(self, settings: VideoPreviewSettings) -> None:
        self._preview_settings = settings
        save_video_preview_settings(settings)

    def _sync_form_visibility(self) -> None:
        self._form.sync_crop_options()
        self._form.sync_resolution_options()
        self._form.sync_audio_options()
        self._form.sync_custom_visibility("duration-preset", "duration-custom")
        self._form.sync_custom_visibility("trim-preset", "trim-custom")
        self._form.sync_custom_visibility("speed-preset", "speed-custom")
        self._form.sync_custom_visibility("keep-ratio-preset", "keep-ratio-custom")
        self._form.sync_custom_visibility("resolution-preset", "resolution-custom")
        self._form.sync_custom_visibility("audio-trim-preset", "audio-trim-custom")
        for preset_id, custom_id in (
            ("crossfade-preset", "crossfade-custom"),
            ("gap-preset", "gap-custom"),
            ("seam-fade-preset", "seam-fade-custom"),
        ):
            self._form.sync_custom_visibility(preset_id, custom_id)
        for row in self._video_rows._rows():
            prefix = f"video-seg-{row.index}"
            sync_row_custom_visibility(row, f"#{prefix}-trim-preset", f"#{prefix}-trim-custom")
            sync_row_custom_visibility(row, f"#{prefix}-speed-preset", f"#{prefix}-speed-custom")
            sync_row_custom_visibility(
                row, f"#{prefix}-keep-ratio-preset", f"#{prefix}-keep-ratio-custom"
            )
            sync_video_row_crop(row)

    def _sync_preview_visibility(self) -> None:
        self._preview_form.sync_crop_options()
        self._preview_form.sync_resolution_options()
        self._preview_form.sync_custom_visibility("preview-trim-preset", "preview-trim-custom")
        self._preview_form.sync_custom_visibility("preview-speed-preset", "preview-speed-custom")
        self._preview_form.sync_custom_visibility(
            "preview-keep-ratio-preset", "preview-keep-ratio-custom"
        )
        self._preview_form.sync_custom_visibility(
            "preview-resolution-preset", "preview-resolution-custom"
        )
        for row in self._preview_video_rows._rows():
            prefix = f"preview-video-seg-{row.index}"
            sync_row_custom_visibility(row, f"#{prefix}-trim-preset", f"#{prefix}-trim-custom")
            sync_row_custom_visibility(row, f"#{prefix}-speed-preset", f"#{prefix}-speed-custom")
            sync_row_custom_visibility(
                row, f"#{prefix}-keep-ratio-preset", f"#{prefix}-keep-ratio-custom"
            )
            sync_video_row_crop(row)

    def _set_status(self, message: str) -> None:
        self.query_one("#status", Static).update(message)

    def _clear_validation_highlights(self) -> None:
        for widget_id in HIGHLIGHTABLE_IDS:
            widget = self.query(widget_id).first()
            if widget is not None:
                widget.remove_class(INVALID_CLASS)
        for row in self._video_rows._rows():
            for child in row.walk_children(with_self=True):
                child.remove_class(INVALID_CLASS)
        for row in self._audio_rows._rows():
            for child in row.walk_children(with_self=True):
                child.remove_class(INVALID_CLASS)

    def _set_validation_highlights(self, widget_ids: list[str]) -> None:
        self._clear_validation_highlights()
        for widget_id in widget_ids:
            self.query_one(widget_id).add_class(INVALID_CLASS)

    def _clear_preview_highlights(self) -> None:
        for widget_id in PREVIEW_HIGHLIGHTABLE_IDS:
            widget = self.query(widget_id).first()
            if widget is not None:
                widget.remove_class(INVALID_CLASS)
        for row in self._preview_video_rows._rows():
            for child in row.walk_children(with_self=True):
                child.remove_class(INVALID_CLASS)

    def _set_preview_highlights(self, widget_ids: list[str]) -> None:
        self._clear_preview_highlights()
        for widget_id in widget_ids:
            self.query_one(widget_id).add_class(INVALID_CLASS)

    def _expand_preview_sections(self, widget_ids: list[str]) -> None:
        if PREVIEW_VIDEO_SECTION_IDS.intersection(widget_ids):
            self.query_one("#app-tabs").active = "video-preview-tab"
            if not self._preview_form.video_mode_is_multiple():
                self.query_one("#preview-video-input-tabs").active = "preview-video-single-tab"


register_handler_mixin(ClipLoopApp, FormHandlersMixin)
