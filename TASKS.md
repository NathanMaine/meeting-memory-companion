# Tasks

- [ ] Define data models and validation for meeting records, decisions, actions, queries, evidence entries.
- [ ] Create sample fixtures: meeting text, expected structured record JSON, sample queries and answers, evidence log entries.
- [ ] Implement meeting text loader and extraction (LLM prompt or rule-based) producing structured record.
- [ ] Implement storage (JSON per meeting) and evidence log append (JSONL/CSV).
- [ ] Implement query engine to answer from structured record with clear “no answer found” behavior.
- [ ] Provide CLI commands:
  - `process --meeting-id <id> --text <path> [--out <path>] [--log <path>]`
  - `query --meeting-id <id> --question <text> [--log <path>]`
- [ ] Add tests for extraction, storage, querying, fairness of answers, and evidence logging using fixtures.
- [ ] Update README with usage examples once CLI exists.
