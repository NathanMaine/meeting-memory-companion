"""Storage layer -- JSON per meeting under a configurable data directory."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

from src.models import MeetingRecord

DEFAULT_DATA_DIR = "data/meetings"


def _meetings_dir(base: Optional[str] = None) -> Path:
    directory = Path(base) if base else Path(DEFAULT_DATA_DIR)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def save_meeting(record: MeetingRecord, base: Optional[str] = None) -> Path:
    """Persist a MeetingRecord as a JSON file.

    The file is written to ``<base>/<meeting_id>.json``.

    Returns:
        The path to the written file.
    """
    directory = _meetings_dir(base)
    file_path = directory / f"{record.meeting_id}.json"
    file_path.write_text(record.to_json(), encoding="utf-8")
    return file_path


def load_meeting(meeting_id: str, base: Optional[str] = None) -> MeetingRecord:
    """Load a MeetingRecord from its JSON file.

    Raises:
        FileNotFoundError: If no record exists for the given meeting_id.
    """
    directory = _meetings_dir(base)
    file_path = directory / f"{meeting_id}.json"
    if not file_path.exists():
        raise FileNotFoundError(
            f"No stored meeting record found for '{meeting_id}' in {directory}"
        )

    data = json.loads(file_path.read_text(encoding="utf-8"))
    return MeetingRecord.from_dict(data)
