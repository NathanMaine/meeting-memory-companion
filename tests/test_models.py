"""Tests for data models."""

import json

from src.models import (
    ActionItem,
    Decision,
    EvidenceEntry,
    MeetingRecord,
    QueryResponse,
)


def test_decision_to_dict_excludes_none():
    d = Decision(id="d1", summary="Use managed queue")
    result = d.to_dict()
    assert "topic" not in result
    assert result["id"] == "d1"
    assert result["summary"] == "Use managed queue"


def test_decision_to_dict_includes_topic():
    d = Decision(id="d1", summary="Use managed queue", topic="Queues")
    result = d.to_dict()
    assert result["topic"] == "Queues"


def test_action_item_to_dict():
    a = ActionItem(id="a1", summary="Spike on retries", owner="Alice", due_date="2025-01-15")
    result = a.to_dict()
    assert result["owner"] == "Alice"
    assert result["due_date"] == "2025-01-15"


def test_action_item_to_dict_excludes_none():
    a = ActionItem(id="a1", summary="Spike on retries")
    result = a.to_dict()
    assert "owner" not in result
    assert "due_date" not in result


def test_meeting_record_round_trip():
    record = MeetingRecord(
        meeting_id="test-meeting",
        title="Test Meeting",
        date="2025-01-01",
        attendees=["Alice", "Bob"],
        decisions=[Decision(id="d1", summary="Decided X")],
        actions=[ActionItem(id="a1", summary="Do Y", owner="Alice", due_date="2025-02-01")],
        topics=["Topic A"],
    )
    json_str = record.to_json()
    data = json.loads(json_str)
    restored = MeetingRecord.from_dict(data)

    assert restored.meeting_id == record.meeting_id
    assert restored.title == record.title
    assert restored.date == record.date
    assert restored.attendees == record.attendees
    assert len(restored.decisions) == 1
    assert restored.decisions[0].summary == "Decided X"
    assert len(restored.actions) == 1
    assert restored.actions[0].owner == "Alice"
    assert restored.topics == ["Topic A"]


def test_query_response_to_json():
    qr = QueryResponse(
        meeting_id="m1",
        question="Who owns X?",
        answer="Alice owns X.",
        evidence={"type": "action", "id": "a1"},
    )
    data = json.loads(qr.to_json())
    assert data["answer"] == "Alice owns X."
    assert data["evidence"]["type"] == "action"


def test_query_response_no_evidence():
    qr = QueryResponse(meeting_id="m1", question="Q?", answer="No answer found.")
    data = json.loads(qr.to_json())
    assert "evidence" not in data


def test_evidence_entry_to_json():
    entry = EvidenceEntry(
        timestamp="2025-01-08T17:30:00Z",
        meeting_id="m1",
        action="processed",
        summary="structured_record_created",
    )
    data = json.loads(entry.to_json())
    assert data["action"] == "processed"
    assert data["summary"] == "structured_record_created"
    assert "question" not in data
    assert "outcome" not in data
