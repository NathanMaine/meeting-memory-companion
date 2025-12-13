# Meeting Memory Companion (Prototype)

This repository contains a small, personal proof-of-concept for a **Meeting Memory Companion**.

The goal is to experiment with a helper that can:

- Take simple **meeting notes or transcripts** (text-based)
- Extract **key facts**: attendees, decisions, follow-ups, and important mentions
- Make this information **queryable** in a small, structured way
- Append a minimal **evidence record** that a meeting was processed

This is a personal R&D prototype, not a production-grade notes or transcription system.

## Goals

- Turn raw meeting text into a **compact, structured record**:
  - Who attended
  - What decisions were made
  - What actions were assigned (and to whom)
  - Key topics or references
- Allow a simple **query interface**, e.g.:
  - “Who is responsible for X?”
  - “What was the due date for Y?”
- Keep the implementation small and easy to understand.

## Non-goals

- Live transcription or calendar integration
- Full-blown task management or project management
- Handling large-scale storage or complex search/indexing

## Status

- [ ] Initial specification (`SPEC.md`)
- [ ] Minimal flow: raw meeting text → structured summary
- [ ] Basic query support over the structured record
- [ ] Evidence log for processed meetings and queries
- [ ] Basic CLI or HTTP endpoint
- [ ] Run instructions in README

## How this repo is structured

- `SPEC.md` — detailed specification for this prototype  
- `DISCLAIMER.md` — IP and usage disclaimer  
- `memory/constitution.md` — constraints/instructions for IDE agents  
- `specify/` and `.github/prompts/` — Spec Kit scaffolding (after init)  
- `src/` — implementation (to be added as the project progresses)

---

## Intended First Slice

The first working version should be able to:

1. Accept a **meeting text file** (notes or transcript excerpt).
2. Produce a **structured summary** including:
   - Attendees
   - Decisions
   - Action items (owner + description + due date if present)
   - Key topics/sections
3. Store the structured summary in a small **meeting memory store** (e.g., JSONL or simple file per meeting).
4. Provide a **query command or endpoint** that:
   - Loads the stored summary
   - Answers simple questions like:
     - “Who owns [task/topic]?”
     - “What were the decisions about [topic]?”
5. Append entries to an **evidence log** for:
   - Each meeting processed
   - Each query answered

See `SPEC.md` for detailed requirements.

---
