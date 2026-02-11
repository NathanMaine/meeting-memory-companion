# Tasks

- [x] Define data models and validation for meeting records, decisions, actions, queries, evidence entries.
- [x] Create sample fixtures: meeting text, expected structured record JSON, sample queries and answers, evidence log entries.
- [x] Implement meeting text loader and extraction (rule-based) producing structured record.
- [x] Implement storage (JSON per meeting) and evidence log append (JSONL).
- [x] Implement query engine to answer from structured record with clear "no answer found" behavior.
- [x] Provide CLI commands:
  - `process --meeting-id <id> --text <path> [--out <path>] [--log <path>]`
  - `query --meeting-id <id> --question <text> [--log <path>]`
- [x] Add tests for extraction, storage, querying, fairness of answers, and evidence logging using fixtures.
- [x] Update README with usage examples once CLI exists.
