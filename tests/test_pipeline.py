"""Tests for clip_loop.pipeline."""

from __future__ import annotations

import shutil
from pathlib import Path

import pytest

from clip_loop.media import ffprobe_video_size
from clip_loop.options import AudioSegment, ClipLoopOptions, VideoSegment
from clip_loop.pipeline import (
    _ordered_audio_sources,
    _randomized_clip_indices,
    export_preview_video_clips,
    run_clip_loop,
)


def _video_duration_sec(path: Path) -> float:
    import subprocess

    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-show_entries",
        "format=duration",
        "-of",
        "default=noprint_wrappers=1:nokey=1",
        str(path),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)
    return float(result.stdout.strip())


def test_run_clip_loop_single_video(tmp_media_dir: Path, tmp_path: Path) -> None:
    video = tmp_media_dir / "sample.mp4"
    output = tmp_path / "out.mp4"
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=3.0,
        output_path=output,
    )
    result = run_clip_loop(options)
    assert result == output
    assert output.is_file()
    duration = _video_duration_sec(output)
    assert 2.5 <= duration <= 3.5


def test_run_clip_loop_with_external_audio(
    tmp_media_dir: Path, tmp_path: Path
) -> None:
    video = tmp_media_dir / "sample.mp4"
    audio = tmp_media_dir / "sample.m4a"
    output = tmp_path / "with_audio.mp4"
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=video),),
        duration=3.0,
        output_path=output,
        audio_segments=(AudioSegment(path=audio),),
    )
    result = run_clip_loop(options)
    assert result == output
    assert output.is_file()


def test_run_clip_loop_multi_segment_join(
    tmp_media_dir: Path, tmp_path: Path
) -> None:
    video = tmp_media_dir / "sample.mp4"
    clip_a = tmp_path / "a.mp4"
    clip_b = tmp_path / "b.mp4"
    shutil.copy(video, clip_a)
    shutil.copy(video, clip_b)
    output = tmp_path / "joined.mp4"
    options = ClipLoopOptions(
        video_segments=(
            VideoSegment(path=clip_a),
            VideoSegment(path=clip_b),
        ),
        duration=4.0,
        output_path=output,
    )
    result = run_clip_loop(options)
    assert result == output
    assert output.is_file()
    duration = _video_duration_sec(output)
    assert 3.5 <= duration <= 4.5


def test_export_preview_video_clips(tmp_media_dir: Path, tmp_path: Path) -> None:
    video = tmp_media_dir / "sample.mp4"
    clip_a = tmp_path / "a.mp4"
    clip_b = tmp_path / "b.mp4"
    shutil.copy(video, clip_a)
    shutil.copy(video, clip_b)
    output = tmp_path / "joined.mp4"
    options = ClipLoopOptions(
        video_segments=(
            VideoSegment(path=clip_a, speed_percent=80.0),
            VideoSegment(path=clip_b, trim_start_ms=200),
        ),
        duration=4.0,
        output_path=output,
    )

    preview_dir, preview_files = export_preview_video_clips(options)
    assert preview_dir.parent == tmp_path
    assert preview_dir.name.startswith("preview_")
    assert len(preview_files) == 2
    assert all(path.is_file() for path in preview_files)


def test_export_preview_video_clips_random_mode_outputs_ten(
    tmp_media_dir: Path, tmp_path: Path
) -> None:
    video = tmp_media_dir / "sample.mp4"
    clip_a = tmp_path / "a.mp4"
    clip_b = tmp_path / "b.mp4"
    shutil.copy(video, clip_a)
    shutil.copy(video, clip_b)
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=clip_a), VideoSegment(path=clip_b)),
        duration=4.0,
        output_path=tmp_path / "joined.mp4",
        video_order_mode="random",
        random_seed=7,
    )
    preview_dir, preview_files = export_preview_video_clips(options)
    assert preview_dir.parent == tmp_path
    assert preview_dir.name.startswith("preview_")
    assert len(preview_files) == 3
    assert all(path.is_file() for path in preview_files)
    names = {path.name for path in preview_files}
    assert "01_a.mp4" in names
    assert "02_b.mp4" in names
    assert any(name.startswith("random_preview_10clips") for name in names)


def test_randomized_clip_indices_no_consecutive() -> None:
    indexes = _randomized_clip_indices(
        segment_count=3,
        mode="random_no_consecutive",
        sample_size=20,
        seed=99,
    )
    assert len(indexes) == 20
    for left, right in zip(indexes, indexes[1:]):
        assert left != right


def test_ordered_audio_sources_random_mode(tmp_path: Path) -> None:
    a = tmp_path / "a.m4a"
    b = tmp_path / "b.m4a"
    a.write_bytes(b"x")
    b.write_bytes(b"y")
    options = ClipLoopOptions(
        video_segments=(VideoSegment(path=tmp_path / "v.mp4"),),
        duration=10.0,
        audio_order_mode="random",
        audio_random_seed=7,
    )
    ordered, indexes = _ordered_audio_sources([a, b], options)
    assert len(ordered) == 10
    assert len(indexes) == 10
    assert all(path in (a, b) for path in ordered)
    assert all(index in (0, 1) for index in indexes)
