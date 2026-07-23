"""Tests for clip_loop.last_run."""

from __future__ import annotations

from datetime import UTC, datetime
import json
from pathlib import Path

import pytest

import clip_loop.last_run as last_run
from clip_loop.last_run import (
    append_run_history,
    load_last_run,
    load_run_history,
    save_last_run,
)
from clip_loop.options import ClipLoopOptions, VideoSegment


def test_append_run_history_round_trip(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    path = tmp_path / "run_history.json"
    monkeypatch.setattr(last_run, "RUN_HISTORY_PATH", path)
    monkeypatch.setattr(last_run, "LAST_RUN_PATH", tmp_path / "missing-last-run.json")
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=60.0,
    )
    ran_at = datetime(2026, 7, 9, 10, 30, tzinfo=UTC)
    append_run_history(options, run_type="regular", ran_at=ran_at)
    loaded = load_run_history()
    assert len(loaded) == 1
    assert loaded[0].run_type == "regular"
    assert loaded[0].ran_at == ran_at
    assert loaded[0].options == options


def test_load_run_history_missing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(last_run, "RUN_HISTORY_PATH", tmp_path / "missing.json")
    monkeypatch.setattr(last_run, "LAST_RUN_PATH", tmp_path / "also-missing.json")
    assert load_run_history() == []


def test_load_run_history_corrupt_json(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    path = tmp_path / "run_history.json"
    path.write_text("{not json", encoding="utf-8")
    monkeypatch.setattr(last_run, "RUN_HISTORY_PATH", path)
    assert load_run_history() == []


def test_save_last_run_kept_for_backwards_compat(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    monkeypatch.setattr(last_run, "RUN_HISTORY_PATH", tmp_path / "run_history.json")
    monkeypatch.setattr(last_run, "LAST_RUN_PATH", tmp_path / "missing-last-run.json")
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=60.0,
    )
    save_last_run(options)
    loaded = load_run_history()
    assert len(loaded) == 1
    assert loaded[0].run_type == "regular"
    assert loaded[0].options == options


def test_load_run_history_legacy_last_run_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    last_path = tmp_path / "last_run.json"
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=45.0,
    )
    last_path.write_text(json.dumps(options.to_dict()), encoding="utf-8")
    monkeypatch.setattr(last_run, "RUN_HISTORY_PATH", tmp_path / "missing_history.json")
    monkeypatch.setattr(last_run, "LAST_RUN_PATH", last_path)
    loaded = load_run_history()
    assert len(loaded) == 1
    assert loaded[0].run_type == "regular"
    assert loaded[0].options == options


def test_load_last_run_still_reads_legacy_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    video = tmp_path / "video.mp4"
    video.write_bytes(b"x")
    path = tmp_path / "last_run.json"
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=20.0,
    )
    path.write_text(json.dumps(options.to_dict()), encoding="utf-8")
    monkeypatch.setattr(last_run, "LAST_RUN_PATH", path)
    assert load_last_run() == options
