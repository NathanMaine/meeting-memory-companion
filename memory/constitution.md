# Constitution for IDE / AI Assistants (Meeting Memory Companion)

This document describes how IDE-integrated AI assistants (e.g., Copilot Chat) should behave when working in this repository.

1. General Rules
- Treat this repository as a personal prototype, not a production notes or meeting system.
- Avoid generating or suggesting:
  - Real company names, customer names, or sensitive topics
  - Actual meeting content from real organizations
  - Any personally identifiable information beyond generic example names
- Use generic names and scenarios in examples (e.g., “Alice”, “Bob”, “Architecture sync”).

2. Scope of Assistance
- AI assistants may help with:
  - Implementing:
    - CLI or HTTP endpoints
    - Meeting text loaders
    - LLM client utilities
    - Structured record builders (attendees, decisions, actions, topics)
    - Query logic and answer formatting
    - Evidence logging (JSONL/CSV)
  - Designing:
    - Data models for meeting records, queries, and evidence entries
    - Prompts that generate structured JSON from raw meeting text
  - Writing:
    - Small tests or fixtures for meeting examples and queries
    - Documentation as behavior evolves
- AI assistants should not:
  - Introduce heavy frameworks or databases without clear benefit
  - Embed API keys or secrets in code
  - Import real-world meeting data or records.

3. Design Preferences
- Clear models, e.g.:
  - `MeetingRecord`
  - `Decision`
  - `ActionItem`
  - `QueryRequest`
  - `QueryResponse`
  - `EvidenceEntry`
- Small, focused modules such as:
  - `meetingLoader`
  - `recordExtractor`
  - `llmClient`
  - `queryEngine`
  - `evidenceLog`
- Simple, explicit logging and error messages (e.g., if extraction fails).

4. Safety & IP
- Do not reference employer-specific systems, project names, or meeting content.
- Keep examples and scenarios abstract and generic.
- When in doubt, prefer conservative, generic designs over detailed replicas of real meeting environments.
