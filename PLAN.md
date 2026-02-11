# Plan

- [x] Baseline documentation: README, DISCLAIMER, SPEC, constitution.
- [x] Define data models and validation for meeting records, queries, and evidence entries.
- [x] Implement meeting text loader and structured record extractor (rule-based).
- [x] Implement storage format (JSON per meeting) and evidence log append.
- [x] Implement query engine over stored records with keyword-based matching.
- [x] Provide CLI command(s):
  - `process --meeting-id <id> --text <path> [--out <path>] [--log <path>]`
  - `query --meeting-id <id> --question <text> [--log <path>]`
- [x] Add tests and fixtures for extraction, storage, querying, and evidence logging.
- [x] Add usage examples in README once CLI exists.

## Near-Term Sequence

1. Define models/types and validation for `MeetingRecord`, `Decision`, `ActionItem`, `QueryRequest/Response`, `EvidenceEntry`.
2. Build meeting text loader and extraction routine (rule-based) producing structured record.
3. Implement storage writer/reader (JSON per meeting; JSONL for evidence log).
4. Implement query engine that answers from structured record, with clear "no answer found" behavior.
5. Wire CLI commands for process/query, writing outputs and evidence logs.
6. Add fixtures (sample meeting text, expected structured JSON, sample queries) and tests.
7. Update README with usage examples and run instructions.
