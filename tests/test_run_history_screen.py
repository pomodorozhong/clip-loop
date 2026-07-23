"""Tests for run history screen formatting."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

from clip_loop.last_run import RunHistoryEntry
from clip_loop.options import ClipLoopOptions, VideoSegment
from clip_loop.tui.widgets.run_history_screen import RunHistoryScreen


def _options(tmp_path: Path, *, with_preview: bool = False) -> ClipLoopOptions:
    video = tmp_path / "input.mp4"
    video.write_bytes(b"x")
    output = tmp_path / "output.mp4"
    preview = tmp_path / "preview.mp4"
    return ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=12.0,
        output_path=output,
        preview_output_path=preview if with_preview else None,
    )


def test_list_label_regular_run(tmp_path: Path) -> None:
    entry = RunHistoryEntry(
        run_type="regular",
        ran_at=datetime(2026, 7, 9, 11, 20, tzinfo=UTC),
        options=_options(tmp_path),
    )
    label = RunHistoryScreen._list_label(entry)
    assert label.endswith(" | Regular run")
    assert "2026-07-09" in label


def test_detail_text_preview_run_uses_preview_output(tmp_path: Path) -> None:
    options = _options(tmp_path, with_preview=True)
    entry = RunHistoryEntry(
        run_type="preview",
        ran_at=datetime(2026, 7, 9, 11, 20, tzinfo=UTC),
        options=options,
    )
    detail = RunHistoryScreen._detail_text(entry)
    assert "type: Preview video clips" in detail
    assert "duration: 12s" in detail
    assert str(options.preview_output_path) in detail
