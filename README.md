# Meeting Memory Companion (Prototype)

This repository contains a small, personal proof-of-concept for a **Meeting Memory Companion**.

The goal is to experiment with a helper that can:

- Take simple **meeting notes or transcripts** (text-based)
- Extract **key facts**: attendees, decisions, follow-ups, and important mentions
- Make this information **queryable** in a small, structured way
- Append a minimal **evidence record** that a meeting was processed

This is a personal R&D prototype, not a production-grade notes or transcription system.

<!-- current-status:start -->
## Current status

Last update applied: 2026-12-27.

**Changed in this update**

- Updated `.gitignore`.

**Checked**

- On macOS: 35 tests pass.
- `python -m src.cli --help` runs without errors.
<!-- current-status:end -->

## Goals

- Turn raw meeting text into a **compact, structured record**:
  - Who attended
  - What decisions were made
  - What actions were assigned (and to whom)
  - Key topics or references
- Allow a simple **query interface**, e.g.:
  - "Who is responsible for X?"
  - "What was the due date for Y?"
- Keep the implementation small and easy to understand.

## Non-goals

- Live transcription or calendar integration
- Full-blown task management or project management
- Handling large-scale storage or complex search/indexing

## Status

- [x] Initial specification (`SPEC.md`)
- [x] Minimal flow: raw meeting text -> structured summary
- [x] Basic query support over the structured record
- [x] Evidence log for processed meetings and queries
- [x] Basic CLI
- [x] Run instructions in README

## How this repo is structured

- `SPEC.md` -- detailed specification for this prototype
- `DISCLAIMER.md` -- IP and usage disclaimer
- `memory/constitution.md` -- constraints/instructions for IDE agents
- `src/models.py` -- dataclasses for MeetingRecord, Decision, ActionItem, QueryRequest, QueryResponse, EvidenceEntry
- `src/loader.py` -- meeting text file loader
- `src/extractor.py` -- rule-based extraction (attendees, decisions, actions, topics)
- `src/storage.py` -- JSON-per-meeting persistence
- `src/evidence.py` -- append-only JSONL evidence log
- `src/query.py` -- keyword-based query engine over structured records
- `src/cli.py` -- Click CLI with `process` and `query` commands
- `fixtures/` -- sample meeting text, expected record JSON, sample queries
- `data/meetings/` -- stored meeting JSON files (created at runtime)
- `tests/` -- pytest test suite

---

## Setup

```bash
pip install -r requirements.txt
```

## Usage

### Process a meeting

Extract a structured record from a meeting text file and store it:

```bash
python -m src.cli process \
  --meeting-id 2025-01-08-arch-sync \
  --text fixtures/sample_meeting.txt
```

Options:

- `--out <dir>` -- base directory for stored JSON files (default: `data/meetings`)
- `--log <path>` -- evidence log file path (default: `data/evidence.jsonl`)

This produces a JSON file at `data/meetings/2025-01-08-arch-sync.json` containing:

- Attendees
- Decisions (with IDs and summaries)
- Action items (with owners and due dates)
- Topics

### Query a meeting

Ask a question about a previously processed meeting:

```bash
python -m src.cli query \
  --meeting-id 2025-01-08-arch-sync \
  --question "Who is responsible for the queue configuration spike?"
```

Options:

- `--data-dir <dir>` -- base directory for stored JSON files (default: `data/meetings`)
- `--log <path>` -- evidence log file path (default: `data/evidence.jsonl`)

Example response:

```json
{
  "meeting_id": "2025-01-08-arch-sync",
  "question": "Who is responsible for the queue configuration spike?",
  "answer": "Alice is responsible for: Prepare a spike on queue configuration and retries (see action a1).",
  "evidence": {
    "type": "action",
    "id": "a1",
    "summary": "Prepare a spike on queue configuration and retries"
  }
}
```

### Supported question types

- **Attendees**: "Who attended the meeting?"
- **Decisions**: "What did we decide about the message queue?"
- **Owners**: "Who is responsible for the rollout plan?"
- **Due dates**: "What is the due date for the monitoring dashboard?"
- **Topics**: "What topics were discussed?"
- **General**: free-text questions matched against actions and decisions

If no relevant information is found, the response will clearly state "no answer found."

## Running tests

```bash
python -m pytest tests/ -v
```

## Evidence log

Every `process` and `query` command appends an entry to the evidence log (JSONL format). Example entries:

```json
{"timestamp":"2025-01-08T17:30:00Z","meeting_id":"2025-01-08-arch-sync","action":"processed","summary":"structured_record_created"}
{"timestamp":"2025-01-08T17:31:00Z","meeting_id":"2025-01-08-arch-sync","action":"query","question":"Who owns X?","outcome":"answered"}
```

---

See `SPEC.md` for detailed requirements.
