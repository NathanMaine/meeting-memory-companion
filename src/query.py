"""Query engine -- answer questions from a structured MeetingRecord.

The engine uses keyword matching against the record's fields to find
relevant decisions, action items, attendees, and topics. No LLM is required.
"""

from __future__ import annotations

from typing import List, Optional, Tuple

from src.models import ActionItem, Decision, MeetingRecord, QueryResponse


def _normalise(text: str) -> str:
    """Lowercase and strip punctuation for matching."""
    return text.lower().strip("?!., ")


def _tokens(text: str) -> List[str]:
    """Split normalised text into tokens, dropping common stop words."""
    stop = {
        "a", "an", "the", "is", "are", "was", "were", "what", "who", "when",
        "where", "which", "how", "did", "do", "does", "for", "of", "in", "on",
        "to", "and", "or", "we", "they", "it", "that", "this", "about", "with",
    }
    words = _normalise(text).split()
    return [w for w in words if w not in stop]


def _score_text(query_tokens: List[str], text: str) -> int:
    """Count how many query tokens appear in the given text."""
    lower = text.lower()
    return sum(1 for t in query_tokens if t in lower)


def _is_attendee_question(question: str) -> bool:
    lower = question.lower()
    return any(
        phrase in lower
        for phrase in ["who attended", "who was there", "attendees", "who were in"]
    )


def _is_decision_question(question: str) -> bool:
    lower = question.lower()
    return any(
        phrase in lower
        for phrase in ["decide", "decision", "decided", "agree", "agreed"]
    )


def _is_owner_question(question: str) -> bool:
    lower = question.lower()
    return any(
        phrase in lower
        for phrase in [
            "who is responsible",
            "who owns",
            "assigned to",
            "owner",
            "who is doing",
            "who will",
        ]
    )


def _is_due_date_question(question: str) -> bool:
    lower = question.lower()
    return any(
        phrase in lower
        for phrase in ["due date", "due by", "when is", "deadline", "when should"]
    )


def _is_topic_question(question: str) -> bool:
    """Detect general topic/agenda questions.

    "What was discussed?" is a topic question, but "What was discussed about
    the budget?" is a specific-subject question and should NOT be treated as a
    general topic listing.
    """
    lower = question.lower()
    # Direct keywords always qualify
    if any(word in lower for word in ["topics", "agenda", "sections"]):
        return True
    # "what was discussed" only qualifies when NOT followed by "about <something>"
    if "what was discussed" in lower and "about" not in lower:
        return True
    return False


def _best_action(
    query_tokens: List[str], actions: List[ActionItem]
) -> Tuple[Optional[ActionItem], int]:
    """Return the best-matching action and its score."""
    best: Optional[ActionItem] = None
    best_score = 0
    for action in actions:
        combined = f"{action.summary} {action.owner or ''}"
        score = _score_text(query_tokens, combined)
        if score > best_score:
            best_score = score
            best = action
    return best, best_score


def _best_decision(
    query_tokens: List[str], decisions: List[Decision]
) -> Tuple[Optional[Decision], int]:
    """Return the best-matching decision and its score."""
    best: Optional[Decision] = None
    best_score = 0
    for decision in decisions:
        score = _score_text(query_tokens, decision.summary)
        if score > best_score:
            best_score = score
            best = decision
    return best, best_score


def answer_query(record: MeetingRecord, question: str) -> QueryResponse:
    """Answer a question using data from a MeetingRecord.

    Returns a QueryResponse. If no relevant information is found the answer
    will state that clearly and the evidence field will be None.
    """
    tokens = _tokens(question)

    # --- Attendee questions ---
    if _is_attendee_question(question):
        if record.attendees:
            names = ", ".join(record.attendees)
            return QueryResponse(
                meeting_id=record.meeting_id,
                question=question,
                answer=f"The attendees were: {names}.",
                evidence={"type": "attendees", "attendees": record.attendees},
            )

    # --- Topic questions ---
    if _is_topic_question(question):
        if record.topics:
            topic_list = ", ".join(record.topics)
            return QueryResponse(
                meeting_id=record.meeting_id,
                question=question,
                answer=f"The topics discussed were: {topic_list}.",
                evidence={"type": "topics", "topics": record.topics},
            )

    # --- Owner questions ---
    if _is_owner_question(question):
        action, score = _best_action(tokens, record.actions)
        if action and score > 0 and action.owner:
            return QueryResponse(
                meeting_id=record.meeting_id,
                question=question,
                answer=(
                    f"{action.owner} is responsible for: {action.summary} "
                    f"(see action {action.id})."
                ),
                evidence={"type": "action", "id": action.id, "summary": action.summary},
            )

    # --- Due date questions ---
    if _is_due_date_question(question):
        action, score = _best_action(tokens, record.actions)
        if action and score > 0 and action.due_date:
            return QueryResponse(
                meeting_id=record.meeting_id,
                question=question,
                answer=(
                    f"The due date for '{action.summary}' is {action.due_date} "
                    f"(see action {action.id})."
                ),
                evidence={"type": "action", "id": action.id, "summary": action.summary},
            )

    # --- Decision questions ---
    if _is_decision_question(question):
        decision, score = _best_decision(tokens, record.decisions)
        if decision and score > 0:
            return QueryResponse(
                meeting_id=record.meeting_id,
                question=question,
                answer=(
                    f"Decision {decision.id}: {decision.summary}"
                ),
                evidence={
                    "type": "decision",
                    "id": decision.id,
                    "summary": decision.summary,
                },
            )

    # --- General fallback: search actions then decisions ---
    action, a_score = _best_action(tokens, record.actions)
    decision, d_score = _best_decision(tokens, record.decisions)

    if a_score >= d_score and a_score > 0 and action:
        parts = [f"{action.summary} (action {action.id})"]
        if action.owner:
            parts.append(f"Owner: {action.owner}")
        if action.due_date:
            parts.append(f"Due: {action.due_date}")
        return QueryResponse(
            meeting_id=record.meeting_id,
            question=question,
            answer=". ".join(parts) + ".",
            evidence={"type": "action", "id": action.id, "summary": action.summary},
        )

    if d_score > 0 and decision:
        return QueryResponse(
            meeting_id=record.meeting_id,
            question=question,
            answer=f"Decision {decision.id}: {decision.summary}",
            evidence={
                "type": "decision",
                "id": decision.id,
                "summary": decision.summary,
            },
        )

    # --- No answer ---
    return QueryResponse(
        meeting_id=record.meeting_id,
        question=question,
        answer="Sorry, no answer found for your question in this meeting record.",
    )
