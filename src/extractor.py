"""Rule-based extraction of structured meeting records from raw text.

Patterns recognised:
- Title: first non-blank line
- Date: lines matching "Date: <value>"
- Attendees: lines matching "Attendees: name1, name2, ..." or "@name" mentions
- Decisions: lines starting with "Decision:"
- Actions: lines starting with "Action:" with optional "@owner" and "due by <date>"
- Topics: markdown headings (## Heading)
"""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

from src.models import ActionItem, Decision, MeetingRecord

# ---------------------------------------------------------------------------
# Regex patterns
# ---------------------------------------------------------------------------

_DATE_RE = re.compile(r"^Date:\s*(.+)$", re.IGNORECASE | re.MULTILINE)
_ATTENDEES_RE = re.compile(r"^Attendees:\s*(.+)$", re.IGNORECASE | re.MULTILINE)
_DECISION_RE = re.compile(r"^Decision:\s*(.+)$", re.IGNORECASE | re.MULTILINE)
_ACTION_RE = re.compile(
    r"^Action:\s*(?:@(\w+)\s*(?:--|-)\s*)?(.+)$", re.IGNORECASE | re.MULTILINE
)
_DUE_DATE_RE = re.compile(
    r",?\s*due\s+(?:by|date)\s+(\S+(?:\s+\S+)?)\s*\.?$", re.IGNORECASE
)
_TOPIC_RE = re.compile(r"^##\s+(.+)$", re.MULTILINE)
_AT_MENTION_RE = re.compile(r"@(\w+)")


def _extract_title(text: str) -> Optional[str]:
    """Return the first non-blank line as the title."""
    for line in text.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    return None


def _extract_date(text: str) -> Optional[str]:
    """Extract a date string from 'Date: ...' lines."""
    match = _DATE_RE.search(text)
    if match:
        return match.group(1).strip()
    return None


def _extract_attendees(text: str) -> List[str]:
    """Extract attendees from an 'Attendees:' line.

    Falls back to collecting unique @mentions if no explicit line is found.
    """
    match = _ATTENDEES_RE.search(text)
    if match:
        raw = match.group(1)
        return [name.strip() for name in raw.split(",") if name.strip()]

    # Fallback: gather unique @mentions in order of first appearance
    seen: set[str] = set()
    result: list[str] = []
    for m in _AT_MENTION_RE.finditer(text):
        name = m.group(1)
        if name not in seen:
            seen.add(name)
            result.append(name)
    return result


def _extract_decisions(text: str) -> List[Decision]:
    """Extract decisions from 'Decision:' lines."""
    decisions: list[Decision] = []
    for idx, match in enumerate(_DECISION_RE.finditer(text), start=1):
        summary = match.group(1).strip()
        decisions.append(Decision(id=f"d{idx}", summary=summary))
    return decisions


def _parse_action_line(raw_owner: Optional[str], raw_body: str) -> Tuple[str, Optional[str], Optional[str]]:
    """Parse an action body into (summary, owner, due_date)."""
    owner = raw_owner
    body = raw_body.strip()

    # If no owner was captured from the regex, try to find @mention at start of body
    if not owner:
        at_match = re.match(r"@(\w+)\s*(?:--|-)\s*", body)
        if at_match:
            owner = at_match.group(1)
            body = body[at_match.end():]

    # Extract due date from the end of the body
    due_date: Optional[str] = None
    due_match = _DUE_DATE_RE.search(body)
    if due_match:
        due_date = due_match.group(1).strip().rstrip(".")
        body = body[: due_match.start()].strip().rstrip(",").strip()

    # Clean trailing period
    if body.endswith("."):
        body = body[:-1].strip()

    return body, owner, due_date


def _extract_actions(text: str) -> List[ActionItem]:
    """Extract action items from 'Action:' lines."""
    actions: list[ActionItem] = []
    for idx, match in enumerate(_ACTION_RE.finditer(text), start=1):
        raw_owner = match.group(1)
        raw_body = match.group(2)
        summary, owner, due_date = _parse_action_line(raw_owner, raw_body)
        actions.append(
            ActionItem(id=f"a{idx}", summary=summary, owner=owner, due_date=due_date)
        )
    return actions


def _extract_topics(text: str) -> List[str]:
    """Extract topic headings from markdown ## lines."""
    return [m.group(1).strip() for m in _TOPIC_RE.finditer(text)]


def extract_meeting_record(meeting_id: str, text: str) -> MeetingRecord:
    """Extract a structured MeetingRecord from raw meeting text.

    Args:
        meeting_id: Identifier for this meeting.
        text: Raw meeting text (notes or transcript).

    Returns:
        A populated MeetingRecord.
    """
    return MeetingRecord(
        meeting_id=meeting_id,
        title=_extract_title(text),
        date=_extract_date(text),
        attendees=_extract_attendees(text),
        decisions=_extract_decisions(text),
        actions=_extract_actions(text),
        topics=_extract_topics(text),
    )
