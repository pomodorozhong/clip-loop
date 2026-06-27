"""Persist and restore video preview tab settings."""

from __future__ import annotations

import json
from pathlib import Path

from clip_loop.options import VideoPreviewSettings

VIDEO_PREVIEW_SETTINGS_PATH = (
    Path.home() / ".config" / "clip-loop" / "video_preview_settings.json"
)


def save_video_preview_settings(settings: VideoPreviewSettings) -> None:
    """Write *settings* to the user's config directory."""
    VIDEO_PREVIEW_SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    VIDEO_PREVIEW_SETTINGS_PATH.write_text(
        json.dumps(settings.to_dict(), indent=2) + "\n"
    )


def load_video_preview_settings() -> VideoPreviewSettings | None:
    """Load saved video preview settings, if any."""
    if not VIDEO_PREVIEW_SETTINGS_PATH.is_file():
        return None
    try:
        data = json.loads(VIDEO_PREVIEW_SETTINGS_PATH.read_text())
        return VideoPreviewSettings.from_dict(data)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return None
