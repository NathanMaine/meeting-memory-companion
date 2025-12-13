# Plan

- [x] Baseline documentation: README, DISCLAIMER, SPEC, constitution.
- [ ] Define data models and validation for meeting records, queries, and evidence entries.
- [ ] Implement meeting text loader and structured record extractor (LLM-assisted or rule-based).
- [ ] Implement storage format (JSON per meeting or JSONL) and evidence log append.
- [ ] Implement query engine over stored records with fallback to LLM if needed.
- [ ] Provide CLI command(s):
  - `process --meeting-id <id> --text <path> [--out <path>] [--log <path>]`
  - `query --meeting-id <id> --question <text> [--log <path>]`
- [ ] Add tests and fixtures for extraction, storage, querying, and evidence logging.
- [ ] Add usage examples in README once CLI exists.

## Near-Term Sequence
1. Define models/types and validation for `MeetingRecord`, `Decision`, `ActionItem`, `QueryRequest/Response`, `EvidenceEntry`.
2. Build meeting text loader and extraction routine (LLM prompt or rule-based fallback) producing structured record.
3. Implement storage writer/reader (JSON per meeting; JSONL for evidence log).
4. Implement query engine that answers from structured record, with clear “no answer found” behavior.
5. Wire CLI commands for process/query, writing outputs and evidence logs.
6. Add fixtures (sample meeting text, expected structured JSON, sample queries) and tests.
7. Update README with usage examples and run instructions.
