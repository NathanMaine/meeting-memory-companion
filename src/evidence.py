"""Evidence logging -- append-only JSONL log of processing and query events."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from src.models import EvidenceEntry

DEFAULT_LOG_PATH = "data/evidence.jsonl"


def _log_path(path: Optional[str] = None) -> Path:
    log = Path(path) if path else Path(DEFAULT_LOG_PATH)
    log.parent.mkdir(parents=True, exist_ok=True)
    return log


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def log_processing(meeting_id: str, log_path: Optional[str] = None) -> EvidenceEntry:
    """Append an evidence entry for a processed meeting.

    Returns:
        The EvidenceEntry that was written.
    """
    entry = EvidenceEntry(
        timestamp=_now_iso(),
        meeting_id=meeting_id,
        action="processed",
        summary="structured_record_created",
    )
    path = _log_path(log_path)
    with path.open("a", encoding="utf-8") as f:
        f.write(entry.to_json() + "\n")
    return entry


def log_query(
    meeting_id: str,
    question: str,
    outcome: str,
    log_path: Optional[str] = None,
) -> EvidenceEntry:
    """Append an evidence entry for a query.

    Args:
        meeting_id: The meeting that was queried.
        question: The question text.
        outcome: 'answered' or 'no_answer_found'.
        log_path: Optional override for the evidence log file path.

    Returns:
        The EvidenceEntry that was written.
    """
    entry = EvidenceEntry(
        timestamp=_now_iso(),
        meeting_id=meeting_id,
        action="query",
        question=question,
        outcome=outcome,
    )
    path = _log_path(log_path)
    with path.open("a", encoding="utf-8") as f:
        f.write(entry.to_json() + "\n")
    return entry
