"""Export processed video segments for preview."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from clip_loop.errors import ClipLoopError
from clip_loop.ffmpeg import (
    cleanup_temp_paths,
    preprocess_video_segment,
    scale_video_to_target,
    unique_output_path,
)
from clip_loop.options import VideoPreviewSettings
from clip_loop.validation import validate_video_preview_settings


def default_preview_output_dir(first_segment_path: Path) -> Path:
    """Default directory for preview clip output."""
    return first_segment_path.parent / "clip-loop-previews"


def run_video_preview(settings: VideoPreviewSettings) -> list[Path]:
    """Preprocess each video segment and write preview files."""
    validate_video_preview_settings(settings)

    first_path = settings.video_segments[0].path
    output_dir = settings.output_dir or default_preview_output_dir(first_path)
    output_dir.mkdir(parents=True, exist_ok=True)

    video_suffix = first_path.suffix or ".mp4"
    outputs: list[Path] = []
    temps: list[Path] = []

    try:
        for index, segment in enumerate(settings.video_segments):
            path, segment_temps = preprocess_video_segment(segment)
            temps.extend(segment_temps)
            if settings.target_resolution is not None:
                path, scale_temps = scale_video_to_target(
                    path,
                    target_resolution=settings.target_resolution,
                    fill_mode=settings.fill_mode,
                    suffix=video_suffix,
                )
                temps.extend(scale_temps)

            if len(settings.video_segments) == 1:
                out_name = f"{segment.path.stem}_preview{video_suffix}"
            else:
                out_name = f"{segment.path.stem}_preview_{index + 1}{video_suffix}"
            out_path = unique_output_path(output_dir / out_name)
            shutil.copy2(path, out_path)
            outputs.append(out_path)
    except subprocess.CalledProcessError as exc:
        raise ClipLoopError("ffmpeg failed while generating preview clips.") from exc
    finally:
        cleanup_temp_paths(temps)

    return outputs
