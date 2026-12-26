# 06 — Experiment Manifest Schema (minimal, Mission 007)

## Status
PARTIAL. Minimal validator implemented in `governance/evaluation_boundary.py` (`validate_experiment_manifest`). Full schema/CLI validator not completed.

## Minimal required fields
- manifest_version
- experiment_id
- run_id
- generation_id
- candidate_id
- source_repo
- source_commit
- evaluator_id
- protocol_version
- seed
- mode (exploratory|governed|confirmatory)

## Required for full Phase 2 (not completed)
Tree SHA, dirty state, dataset hashes, candidate/eval counts, compute accounting, wall-clock/CPU/RSS, exit status, receipts, evidence manifest refs, schema-versioned validator CLI, negative fixtures.
