"""Modal screen that shows run history entries."""

from __future__ import annotations

from pathlib import Path

from textual import on
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, Label, OptionList, Static

from clip_loop.last_run import RunHistoryEntry
from clip_loop.options import ClipLoopOptions


class RunHistoryScreen(ModalScreen[ClipLoopOptions | None]):
    """Display previous runs in a read-only master-detail layout."""

    BINDINGS = [
        ("j", "next_item", "Next"),
        ("k", "prev_item", "Previous"),
        ("enter", "apply_selected", "Apply selected"),
        ("escape", "dismiss", "Close"),
    ]

    DEFAULT_CSS = """
    RunHistoryScreen > Vertical {
        width: 150;
        max-height: 90%;
        height: auto;
        padding: 1 2;
        background: $panel;
        border: round $accent;
    }
    .run-history-title {
        text-style: bold;
        margin-bottom: 1;
    }
    .run-history-main {
        height: 1fr;
        layout: horizontal;
        min-height: 16;
    }
    #run-history-list {
        width: 42%;
        border: round $surface;
    }
    #run-history-detail {
        width: 58%;
        margin-left: 1;
        border: round $surface;
        padding: 1;
    }
    .run-history-detail-title {
        text-style: bold;
        margin-bottom: 1;
    }
    .run-history-actions {
        height: auto;
        margin-top: 1;
        align: right middle;
    }
    """

    def __init__(self, entries: list[RunHistoryEntry]) -> None:
        super().__init__()
        self._entries = entries

    def compose(self):
        with Vertical():
            yield Label("Run history", classes="run-history-title")
            with Horizontal(classes="run-history-main"):
                if self._entries:
                    yield OptionList(
                        *[self._list_label(entry) for entry in self._entries],
                        id="run-history-list",
                    )
                    yield Static("", id="run-history-detail")
                else:
                    yield Static("No previous runs.", id="run-history-detail")
            yield Horizontal(
                Button(
                    "Apply selected",
                    variant="primary",
                    id="history-apply",
                    disabled=not self._entries,
                ),
                Button("Close", variant="primary", id="history-close"),
                classes="run-history-actions",
            )

    def on_mount(self) -> None:
        if self._entries:
            history_list = self.query_one("#run-history-list", OptionList)
            history_list.focus()
            history_list.highlighted = 0
            self._update_detail(0)

    @on(Button.Pressed, "#history-close")
    def close_pressed(self) -> None:
        self.dismiss(None)

    @on(Button.Pressed, "#history-apply")
    def apply_pressed(self) -> None:
        self.action_apply_selected()

    @staticmethod
    def _list_label(entry: RunHistoryEntry) -> str:
        run_label = (
            "Preview video clips" if entry.run_type == "preview" else "Regular run"
        )
        timestamp = entry.ran_at.astimezone().strftime("%Y-%m-%d %H:%M:%S")
        return f"{timestamp} | {run_label}"

    @staticmethod
    def _detail_text(entry: RunHistoryEntry) -> str:
        options = entry.options
        run_label = (
            "Preview video clips" if entry.run_type == "preview" else "Regular run"
        )
        timestamp = entry.ran_at.astimezone().strftime("%Y-%m-%d %H:%M:%S")
        video_count = len(options.video_segments)
        audio_count = len(options.audio_segments)
        input_display = _short_path(options.video_segments[0].path) if video_count else "-"
        output_path = options.preview_output_path or options.output_path
        output_display = _short_path(output_path) if output_path is not None else "(auto)"
        resolution = (
            f"{options.target_resolution[0]}x{options.target_resolution[1]}"
            if options.target_resolution
            else "source"
        )
        return (
            "[b]Run details[/b]\n"
            f"type: {run_label}\n"
            f"time: {timestamp}\n"
            f"duration: {options.duration:g}s\n"
            f"videos: {video_count}\n"
            f"audios: {audio_count}\n"
            f"resolution: {resolution}\n"
            f"video order: {options.video_order_mode}\n"
            f"audio order: {options.audio_order_mode}\n"
            f"input: {input_display}\n"
            f"output: {output_display}"
        )

    @on(OptionList.OptionHighlighted, "#run-history-list")
    def history_option_highlighted(self, event: OptionList.OptionHighlighted) -> None:
        self._update_detail(event.option_index)

    @on(OptionList.OptionSelected, "#run-history-list")
    def history_option_selected(self, event: OptionList.OptionSelected) -> None:
        self._update_detail(event.option_index)
        self.dismiss(self._entries[event.option_index].options)

    def _update_detail(self, index: int) -> None:
        if not self._entries:
            return
        detail = self.query_one("#run-history-detail", Static)
        detail.update(self._detail_text(self._entries[index]))

    def action_next_item(self) -> None:
        self._move_highlight(1)

    def action_prev_item(self) -> None:
        self._move_highlight(-1)

    def action_apply_selected(self) -> None:
        if not self._entries:
            self.dismiss(None)
            return
        history_list = self.query_one("#run-history-list", OptionList)
        highlighted = history_list.highlighted
        if highlighted is None:
            highlighted = 0
        self.dismiss(self._entries[highlighted].options)

    def _move_highlight(self, delta: int) -> None:
        if not self._entries:
            return
        history_list = self.query_one("#run-history-list", OptionList)
        highlighted = history_list.highlighted
        if highlighted is None:
            highlighted = 0
        next_index = max(0, min(len(self._entries) - 1, highlighted + delta))
        history_list.highlighted = next_index
        self._update_detail(next_index)


def _short_path(path: Path) -> str:
    path_str = str(path)
    home = str(Path.home())
    if path_str.startswith(home):
        return "~" + path_str[len(home) :]
    return path_str
