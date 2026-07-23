"""Persist and restore clip-loop TUI run history."""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import UTC, datetime
from typing import Literal, cast
from pathlib import Path

from clip_loop.options import ClipLoopOptions

LAST_RUN_PATH = Path.home() / ".config" / "clip-loop" / "last_run.json"
RUN_HISTORY_PATH = Path.home() / ".config" / "clip-loop" / "run_history.json"
RunType = Literal["regular", "preview"]


@dataclass(frozen=True)
class RunHistoryEntry:
    """One persisted run from the TUI."""

    run_type: RunType
    ran_at: datetime
    options: ClipLoopOptions

    def to_dict(self) -> dict:
        return {
            "run_type": self.run_type,
            "ran_at": self.ran_at.astimezone(UTC).isoformat(),
            "options": self.options.to_dict(),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "RunHistoryEntry":
        run_type = str(data.get("run_type", "regular"))
        if run_type not in {"regular", "preview"}:
            raise ValueError("invalid run type")
        ran_at = _parse_ran_at(data["ran_at"])
        options_data = data["options"]
        if not isinstance(options_data, dict):
            raise ValueError("invalid run options")
        options = ClipLoopOptions.from_dict(options_data)
        return cls(
            run_type=cast(RunType, run_type),
            ran_at=ran_at,
            options=options,
        )


def append_run_history(
    options: ClipLoopOptions, *, run_type: RunType, ran_at: datetime | None = None
) -> None:
    """Append one run entry to persistent history."""
    entries = load_run_history()
    entries.insert(
        0,
        RunHistoryEntry(
            run_type=run_type,
            ran_at=ran_at or datetime.now(UTC),
            options=options,
        ),
    )
    _write_run_history(entries)


def load_run_history() -> list[RunHistoryEntry]:
    """Load all known run history entries, newest first."""
    entries: list[RunHistoryEntry] = []
    if RUN_HISTORY_PATH.is_file():
        try:
            raw_data = json.loads(RUN_HISTORY_PATH.read_text())
            if not isinstance(raw_data, list):
                return []
            for item in raw_data:
                if isinstance(item, dict):
                    entries.append(RunHistoryEntry.from_dict(item))
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            return []
        return entries

    # Backward compatibility with legacy single last_run.json format.
    legacy = load_last_run()
    if legacy is not None:
        entries.append(
            RunHistoryEntry(
                run_type="regular",
                ran_at=_legacy_mtime_or_now(LAST_RUN_PATH),
                options=legacy,
            )
        )
    return entries


def save_last_run(options: ClipLoopOptions) -> None:
    """Backward-compatible wrapper that stores a regular run in history."""
    append_run_history(options, run_type="regular")


def load_last_run() -> ClipLoopOptions | None:
    """Load options from legacy single-entry last run storage."""
    if not LAST_RUN_PATH.is_file():
        return None
    try:
        data = json.loads(LAST_RUN_PATH.read_text())
        return ClipLoopOptions.from_dict(data)
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        return None


def _write_run_history(entries: list[RunHistoryEntry]) -> None:
    RUN_HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = [entry.to_dict() for entry in entries]
    RUN_HISTORY_PATH.write_text(json.dumps(payload, indent=2) + "\n")


def _parse_ran_at(raw: str) -> datetime:
    parsed = datetime.fromisoformat(raw)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def _legacy_mtime_or_now(path: Path) -> datetime:
    try:
        return datetime.fromtimestamp(path.stat().st_mtime, tz=UTC)
    except OSError:
        return datetime.now(UTC)
