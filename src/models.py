"""Data models for Meeting Memory Companion."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from typing import List, Optional


@dataclass
class Decision:
    """A decision made during a meeting."""

    id: str
    summary: str
    topic: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        return {k: v for k, v in d.items() if v is not None}


@dataclass
class ActionItem:
    """An action item assigned during a meeting."""

    id: str
    summary: str
    owner: Optional[str] = None
    due_date: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        return {k: v for k, v in d.items() if v is not None}


@dataclass
class MeetingRecord:
    """Structured record extracted from meeting text."""

    meeting_id: str
    title: Optional[str] = None
    date: Optional[str] = None
    attendees: List[str] = field(default_factory=list)
    decisions: List[Decision] = field(default_factory=list)
    actions: List[ActionItem] = field(default_factory=list)
    topics: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        result = {
            "meeting_id": self.meeting_id,
            "attendees": self.attendees,
            "decisions": [d.to_dict() for d in self.decisions],
            "actions": [a.to_dict() for a in self.actions],
            "topics": self.topics,
        }
        if self.title is not None:
            result["title"] = self.title
        if self.date is not None:
            result["date"] = self.date
        return result

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)

    @classmethod
    def from_dict(cls, data: dict) -> MeetingRecord:
        decisions = [Decision(**d) for d in data.get("decisions", [])]
        actions = [ActionItem(**a) for a in data.get("actions", [])]
        return cls(
            meeting_id=data["meeting_id"],
            title=data.get("title"),
            date=data.get("date"),
            attendees=data.get("attendees", []),
            decisions=decisions,
            actions=actions,
            topics=data.get("topics", []),
        )


@dataclass
class QueryRequest:
    """A query against a stored meeting record."""

    meeting_id: str
    question: str


@dataclass
class QueryResponse:
    """Response to a meeting query."""

    meeting_id: str
    question: str
    answer: str
    evidence: Optional[dict] = None

    def to_dict(self) -> dict:
        result = {
            "meeting_id": self.meeting_id,
            "question": self.question,
            "answer": self.answer,
        }
        if self.evidence is not None:
            result["evidence"] = self.evidence
        return result

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)


@dataclass
class EvidenceEntry:
    """An entry in the evidence log."""

    timestamp: str
    meeting_id: str
    action: str
    summary: Optional[str] = None
    question: Optional[str] = None
    outcome: Optional[str] = None

    def to_dict(self) -> dict:
        d = asdict(self)
        return {k: v for k, v in d.items() if v is not None}

    def to_json(self) -> str:
        return json.dumps(self.to_dict())
