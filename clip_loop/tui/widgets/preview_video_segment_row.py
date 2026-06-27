"""Video segment row for the preview tab."""

from __future__ import annotations

from clip_loop.tui.widgets.video_segment_row import VideoSegmentRow


class PreviewVideoSegmentRow(VideoSegmentRow):
    """One video segment row in the preview tab Multiple mode."""

    ROW_PREFIX = "preview-video-seg"
    TITLE_PREFIX = "Video"
