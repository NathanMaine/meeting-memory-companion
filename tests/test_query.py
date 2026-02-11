"""Tests for the query engine."""

import json
from pathlib import Path

from src.extractor import extract_meeting_record
from src.query import answer_query

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "fixtures"


def _build_record():
    text = (FIXTURES_DIR / "sample_meeting.txt").read_text(encoding="utf-8")
    return extract_meeting_record("2025-01-08-arch-sync", text)


def _load_sample_queries():
    return json.loads(
        (FIXTURES_DIR / "sample_queries.json").read_text(encoding="utf-8")
    )


def test_attendee_question():
    record = _build_record()
    response = answer_query(record, "Who attended the meeting?")
    assert "Alice" in response.answer
    assert "Bob" in response.answer
    assert "Carlos" in response.answer
    assert response.evidence is not None


def test_decision_question():
    record = _build_record()
    response = answer_query(record, "What did we decide about the message queue?")
    assert "managed message queue" in response.answer
    assert response.evidence is not None
    assert response.evidence["type"] == "decision"


def test_owner_question():
    record = _build_record()
    response = answer_query(record, "Who is responsible for the queue configuration spike?")
    assert "Alice" in response.answer
    assert response.evidence is not None


def test_due_date_question():
    record = _build_record()
    response = answer_query(record, "What is the due date for the monitoring dashboard update?")
    assert "2025-01-22" in response.answer
    assert response.evidence is not None


def test_no_answer_found():
    record = _build_record()
    response = answer_query(record, "What was discussed about the budget?")
    assert "no answer found" in response.answer.lower()
    assert response.evidence is None


def test_rollout_owner():
    record = _build_record()
    response = answer_query(record, "Who owns the rollout plan?")
    assert "Bob" in response.answer


def test_sample_queries_fixture():
    """Validate all sample queries from the fixture file produce expected outcomes."""
    record = _build_record()
    queries = _load_sample_queries()

    for q in queries:
        response = answer_query(record, q["question"])
        expected_outcome = q["expected_outcome"]

        if expected_outcome == "answered":
            assert response.evidence is not None, (
                f"Expected 'answered' but got no evidence for: {q['question']}"
            )
            assert q["expected_answer_contains"].lower() in response.answer.lower(), (
                f"Expected '{q['expected_answer_contains']}' in answer for: {q['question']}. "
                f"Got: {response.answer}"
            )
        else:
            assert response.evidence is None, (
                f"Expected 'no_answer_found' but got evidence for: {q['question']}"
            )
