# Specification: Meeting Memory Companion (Prototype)

## 1. Problem

Meetings often generate important information:

- Who attended and what they committed to
- Decisions made and constraints agreed upon
- Follow-ups and due dates

But this information is frequently:

- Buried in long notes or transcripts
- Hard to query later (“Who owns X?”, “What did we decide about Y?”)
- Inconsistently captured across meetings

This prototype explores a small **Meeting Memory Companion** that:

- Takes raw meeting text and extracts a structured **meeting record**
- Stores that record in a simple, queryable format
- Answers small, focused questions over the stored record
- Logs minimal **evidence** of processed meetings and queries

The goal is to support **basic retrieval of meeting facts**, not full meeting lifecycle management.

---

## 2. Users and Use Cases

### Users

- **Developers / tech leads / individual contributors** who want:
  - A less painful way to remember “who said what” and “who owns what”.
- **Experimenters** exploring meeting memory patterns for future automation.

### Primary use cases (first slice)

1. **Process a meeting into structured memory**
   - Input: a text file containing meeting notes or transcript.
   - Output: a structured record with:
     - Attendees
     - Decisions
     - Action items (with owners and due dates if present)
     - Key topics or sections

2. **Query a past meeting**
   - Input: a question referencing that meeting, such as:
     - “Who is responsible for the logging improvements?”
     - “What did we decide about QA environments?”
   - Output: answer derived from the structured record (optionally with a reference to where it came from).

3. **Evidence logging**
   - Each processed meeting and each query results in:
     - A log entry with timestamp
     - Meeting identifier
     - Query text (for queries)
     - Simple outcome label (e.g., “processed”, “answered”, “no_answer_found”).

---

## 3. Inputs and Outputs

### 3.1 Meeting Text (Input)

For the first slice, the input will be **plain text**:

- Could be:
  - Lightly structured notes with headings
  - A short transcript excerpt
- We assume English language, but nothing is hard-coded to language-specific features beyond typical prompts.

### 3.2 Structured Meeting Record (Output)

The tool should extract and store a structured record with fields like:

- `meeting_id` (short identifier; may be supplied or generated)
- `title` (optional)
- `date` (optional, as string)
- `attendees`: list of strings (names or roles)
- `decisions`: list of objects, e.g.:
  - `id`
  - `summary`
  - optional `topic`
- `actions`: list of objects, e.g.:
  - `id`
  - `summary`
  - `owner` (name or role string)
  - `due_date` (string if detected, otherwise null)
- `topics`: optional list of major topics discussed.

Example (JSON-ish):

```json
{
  "meeting_id": "2025-01-08-arch-sync",
  "title": "Architecture sync – notifications service",
  "date": "2025-01-08",
  "attendees": ["Alice", "Bob", "Carlos"],
  "decisions": [
    {
      "id": "d1",
      "summary": "We will use a managed message queue for outbound notifications."
    }
  ],
  "actions": [
    {
      "id": "a1",
      "summary": "Prepare a spike on queue configuration and retries.",
      "owner": "Alice",
      "due_date": "next Wednesday"
    }
  ],
  "topics": ["Queue choice", "Retries and backoff", "Operational metrics"]
}
```

This can be stored as a JSON file per meeting (e.g., under `data/meetings/`), or as JSONL lines in a single file.

### 3.3 Query Interface (Input)

For the first slice, we can support a simple CLI or HTTP endpoint for queries, e.g.:

CLI example:

```bash
meeting-memory query --meeting 2025-01-08-arch-sync \
  --question "Who is responsible for retries configuration?"
```

Or HTTP POST with:

- `meeting_id`
- `question`

### 3.4 Query Response (Output)

The response should be:

- A short answer string
- Optionally, supporting details, e.g.:
  - Which action/decision it came from (id/summary)

Example:

```json
{
  "meeting_id": "2025-01-08-arch-sync",
  "question": "Who is responsible for retries configuration?",
  "answer": "Alice is responsible for retries configuration (see action a1).",
  "evidence": {
    "type": "action",
    "id": "a1",
    "summary": "Prepare a spike on queue configuration and retries."
  }
}
```

If the system can’t confidently answer, it should say so explicitly.

### 3.5 Evidence Log (Output)

Evidence entries can be stored in JSONL or CSV, containing:

For meeting processing:

- `timestamp`
- `meeting_id`
- `action`: `processed`
- `summary`: short note (e.g., `structured_record_created`)

For queries:

- `timestamp`
- `meeting_id`
- `action`: `query`
- `question`
- `outcome`: `answered` or `no_answer_found`

Example JSONL line:

```json
{"timestamp":"2025-01-08T17:30:00Z","meeting_id":"2025-01-08-arch-sync","action":"processed","summary":"structured_record_created"}
```

---

## 4. Scope

In scope for the first slice:

- A CLI or simple HTTP endpoint that:
  - Accepts a meeting text file and meeting id
  - Produces and stores a structured meeting record
- A query command/endpoint that:
  - Loads the structured meeting record for a given id
  - Uses explicit logic and/or LLM help to answer questions
- A simple evidence log for:
  - Meeting processing
  - Queries

Out of scope for the first slice:

- Calendar integration (automatic meeting identification)
- Multi-meeting, cross-meeting query support
- Identity management or multi-user personalization

---

## 5. Constraints

- Implemented as a small service or CLI in a common language (e.g., Node/TypeScript or Python).
- Must run locally with minimal setup.
- No employer-specific meeting names, customer names, or confidential content in examples.
- Example meetings and names should remain generic.

---

## 6. LLM Use (First Slice)

The first slice can use:

- An LLM to:
  - Extract attendees, decisions, actions from raw text
  - Normalize outputs into the structured format
- Optionally, to:
  - Help answer questions over the structured record (either:
    - Prompting with the record, or
    - Using simple local logic over the record first and only fall back to LLM if needed)

Prompts should:

- Provide the raw text or structured record clearly.
- Ask for explicit JSON or clearly separated sections.
- Emphasize:
  - No fabrication beyond reasonable inference
  - Clear statements when something is unknown.

---

## 7. Minimal Acceptable First Slice

This prototype is considered “working” when:

- A user can run a command or call an endpoint to:
  - Provide a meeting id and text file
  - Receive and persist a structured meeting record (attendees, decisions, actions)
- A user can run a query command or endpoint to:
  - Ask a simple question about that meeting
  - Receive an answer or a clear “no answer found” message
- Evidence is logged for:
  - Each processed meeting
  - Each query (including outcome)
- There are basic run instructions in `README.md`.

Future enhancements might include:

- Cross-meeting search and answering.
- More robust date parsing and normalization.
- Simple UI for browsing meeting records and queries.
