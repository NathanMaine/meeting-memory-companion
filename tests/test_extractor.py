"""Tests for rule-based extraction using the sample fixture."""

import json
from pathlib import Path

from src.extractor import extract_meeting_record

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "fixtures"


def _load_fixture_text() -> str:
    return (FIXTURES_DIR / "sample_meeting.txt").read_text(encoding="utf-8")


def _load_expected_record() -> dict:
    return json.loads(
        (FIXTURES_DIR / "expected_record.json").read_text(encoding="utf-8")
    )


def test_extract_title():
    text = _load_fixture_text()
    record = extract_meeting_record("test", text)
    assert record.title == "Architecture Sync -- Notifications Service"


def test_extract_date():
    text = _load_fixture_text()
    record = extract_meeting_record("test", text)
    assert record.date == "2025-01-08"


def test_extract_attendees():
    text = _load_fixture_text()
    expected = _load_expected_record()
    record = extract_meeting_record("test", text)
    assert record.attendees == expected["attendees"]


def test_extract_decisions():
    text = _load_fixture_text()
    expected = _load_expected_record()
    record = extract_meeting_record("test", text)
    assert len(record.decisions) == len(expected["decisions"])
    for actual, exp in zip(record.decisions, expected["decisions"]):
        assert actual.id == exp["id"]
        assert actual.summary == exp["summary"]


def test_extract_actions():
    text = _load_fixture_text()
    expected = _load_expected_record()
    record = extract_meeting_record("test", text)
    assert len(record.actions) == len(expected["actions"])
    for actual, exp in zip(record.actions, expected["actions"]):
        assert actual.id == exp["id"]
        assert actual.summary == exp["summary"]
        assert actual.owner == exp["owner"]
        assert actual.due_date == exp["due_date"]


def test_extract_topics():
    text = _load_fixture_text()
    expected = _load_expected_record()
    record = extract_meeting_record("test", text)
    assert record.topics == expected["topics"]


def test_extract_attendees_fallback_at_mentions():
    """When no 'Attendees:' line is present, fall back to @mentions."""
    text = "Meeting Notes\n\n@Alice said hello. @Bob agreed. @Alice continued."
    record = extract_meeting_record("test", text)
    assert record.attendees == ["Alice", "Bob"]


def test_extract_empty_when_no_patterns():
    text = "Just some random notes without any structured content."
    record = extract_meeting_record("test", text)
    assert record.decisions == []
    assert record.actions == []
    assert record.topics == []
