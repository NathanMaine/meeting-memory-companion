"""Tests for meeting storage."""

import tempfile

import pytest

from src.models import ActionItem, Decision, MeetingRecord
from src.storage import load_meeting, save_meeting


def _sample_record() -> MeetingRecord:
    return MeetingRecord(
        meeting_id="test-storage",
        title="Storage Test",
        date="2025-01-01",
        attendees=["Alice"],
        decisions=[Decision(id="d1", summary="Decided X")],
        actions=[ActionItem(id="a1", summary="Do Y", owner="Alice")],
        topics=["Testing"],
    )


def test_save_and_load_round_trip():
    with tempfile.TemporaryDirectory() as tmpdir:
        record = _sample_record()
        path = save_meeting(record, base=tmpdir)
        assert path.exists()

        loaded = load_meeting("test-storage", base=tmpdir)
        assert loaded.meeting_id == record.meeting_id
        assert loaded.title == record.title
        assert loaded.attendees == record.attendees
        assert len(loaded.decisions) == 1
        assert len(loaded.actions) == 1


def test_load_meeting_not_found():
    with tempfile.TemporaryDirectory() as tmpdir:
        with pytest.raises(FileNotFoundError):
            load_meeting("nonexistent", base=tmpdir)
