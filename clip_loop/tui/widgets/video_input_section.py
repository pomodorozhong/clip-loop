"""Video input section with Single and Multiple tabs."""

from __future__ import annotations

from textual.app import ComposeResult
from textual.widgets import TabbedContent, TabPane

from clip_loop.tui.widgets.form_group_box import FormGroupBody, FormGroupBox, FormGroupTitle
from clip_loop.tui.widgets.multiple_video_input_panel import MultipleVideoInputPanel
from clip_loop.tui.widgets.single_video_input_fields import SingleVideoInputFields


class VideoInputSection(FormGroupBox):
    """Bordered group containing single/multiple video input tabs."""

    def __init__(
        self,
        *,
        input_tabs_id: str,
        single_tab_id: str,
        multiple_tab_id: str,
        single_fields: SingleVideoInputFields,
        multiple_panel: MultipleVideoInputPanel,
    ) -> None:
        super().__init__()
        self._input_tabs_id = input_tabs_id
        self._single_tab_id = single_tab_id
        self._multiple_tab_id = multiple_tab_id
        self._single_fields = single_fields
        self._multiple_panel = multiple_panel

    def compose(self) -> ComposeResult:
        yield FormGroupTitle("Video input")
        with FormGroupBody():
            with TabbedContent(id=self._input_tabs_id):
                with TabPane("Single", id=self._single_tab_id):
                    yield self._single_fields
                with TabPane("Multiple", id=self._multiple_tab_id):
                    yield self._multiple_panel
