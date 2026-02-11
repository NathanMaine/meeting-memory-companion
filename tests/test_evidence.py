"""Tests for evidence logging."""

import json
import tempfile
from pathlib import Path

from src.evidence import log_processing, log_query


def test_log_processing_creates_entry():
    with tempfile.TemporaryDirectory() as tmpdir:
        log_file = str(Path(tmpdir) / "evidence.jsonl")
        entry = log_processing("m1", log_path=log_file)

        assert entry.meeting_id == "m1"
        assert entry.action == "processed"
        assert entry.summary == "structured_record_created"

        lines = Path(log_file).read_text().strip().splitlines()
        assert len(lines) == 1
        data = json.loads(lines[0])
        assert data["action"] == "processed"


def test_log_query_creates_entry():
    with tempfile.TemporaryDirectory() as tmpdir:
        log_file = str(Path(tmpdir) / "evidence.jsonl")
        entry = log_query("m1", "Who owns X?", "answered", log_path=log_file)

        assert entry.meeting_id == "m1"
        assert entry.action == "query"
        assert entry.question == "Who owns X?"
        assert entry.outcome == "answered"

        lines = Path(log_file).read_text().strip().splitlines()
        assert len(lines) == 1
        data = json.loads(lines[0])
        assert data["outcome"] == "answered"


def test_log_appends_multiple_entries():
    with tempfile.TemporaryDirectory() as tmpdir:
        log_file = str(Path(tmpdir) / "evidence.jsonl")
        log_processing("m1", log_path=log_file)
        log_query("m1", "Q1?", "answered", log_path=log_file)
        log_query("m1", "Q2?", "no_answer_found", log_path=log_file)

        lines = Path(log_file).read_text().strip().splitlines()
        assert len(lines) == 3
