"""Tests for the CLI commands."""

import json
import tempfile
from pathlib import Path

from click.testing import CliRunner

from src.cli import cli

FIXTURES_DIR = Path(__file__).resolve().parent.parent / "fixtures"


def test_process_command():
    runner = CliRunner()
    with tempfile.TemporaryDirectory() as tmpdir:
        out_dir = str(Path(tmpdir) / "meetings")
        log_file = str(Path(tmpdir) / "evidence.jsonl")
        text_path = str(FIXTURES_DIR / "sample_meeting.txt")

        result = runner.invoke(
            cli,
            [
                "process",
                "--meeting-id", "test-cli",
                "--text", text_path,
                "--out", out_dir,
                "--log", log_file,
            ],
        )
        assert result.exit_code == 0, result.output
        assert "Meeting record saved" in result.output

        # Verify the JSON file was created
        meeting_file = Path(out_dir) / "test-cli.json"
        assert meeting_file.exists()
        data = json.loads(meeting_file.read_text())
        assert data["meeting_id"] == "test-cli"
        assert len(data["decisions"]) == 3
        assert len(data["actions"]) == 3

        # Verify evidence log
        log_lines = Path(log_file).read_text().strip().splitlines()
        assert len(log_lines) == 1
        log_entry = json.loads(log_lines[0])
        assert log_entry["action"] == "processed"


def test_query_command():
    runner = CliRunner()
    with tempfile.TemporaryDirectory() as tmpdir:
        out_dir = str(Path(tmpdir) / "meetings")
        log_file = str(Path(tmpdir) / "evidence.jsonl")
        text_path = str(FIXTURES_DIR / "sample_meeting.txt")

        # First, process a meeting
        runner.invoke(
            cli,
            [
                "process",
                "--meeting-id", "test-query",
                "--text", text_path,
                "--out", out_dir,
                "--log", log_file,
            ],
        )

        # Now query it
        result = runner.invoke(
            cli,
            [
                "query",
                "--meeting-id", "test-query",
                "--question", "Who attended the meeting?",
                "--data-dir", out_dir,
                "--log", log_file,
            ],
        )
        assert result.exit_code == 0, result.output
        response = json.loads(result.output)
        assert "Alice" in response["answer"]


def test_query_command_not_found():
    runner = CliRunner()
    with tempfile.TemporaryDirectory() as tmpdir:
        result = runner.invoke(
            cli,
            [
                "query",
                "--meeting-id", "nonexistent",
                "--question", "Who attended?",
                "--data-dir", tmpdir,
            ],
        )
        assert result.exit_code != 0


def test_process_command_missing_file():
    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "process",
            "--meeting-id", "test",
            "--text", "/nonexistent/file.txt",
        ],
    )
    assert result.exit_code != 0
