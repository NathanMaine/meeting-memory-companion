"""Tests for the meeting text loader."""

import os
import tempfile

import pytest

from src.loader import load_meeting_text


def test_load_meeting_text_success():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write("Meeting notes here.")
        f.flush()
        path = f.name

    try:
        text = load_meeting_text(path)
        assert text == "Meeting notes here."
    finally:
        os.unlink(path)


def test_load_meeting_text_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_meeting_text("/nonexistent/path/meeting.txt")


def test_load_meeting_text_empty_file():
    with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
        f.write("")
        f.flush()
        path = f.name

    try:
        with pytest.raises(ValueError, match="empty"):
            load_meeting_text(path)
    finally:
        os.unlink(path)
