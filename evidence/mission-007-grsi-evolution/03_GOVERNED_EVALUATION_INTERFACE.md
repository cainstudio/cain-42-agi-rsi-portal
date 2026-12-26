# 03 — Governed Evaluation Interface

## Implemented (worktree mission005/release-gate)
`governance/evaluation_boundary.py`

### Modes
- `exploratory` (default): legacy-compatible.
- `governed`: retired evaluator blocked; manifest+gate required.
- `confirmatory`: retired evaluator blocked; manifest+gate required.
- unknown mode: fail closed.

### API
- `resolve_mode(mode=None)` — reads `CAIN42_EVALUATION_MODE`, rejects unknown.
- `assert_evaluator_allowed(evaluator_id, mode=None)` — blocks `improver/evaluation_engine/evaluator.py` and module id in governed/confirmatory.
- `validate_experiment_manifest(manifest)` — minimal required fields + evaluator/mode check.
- `require_governed_release(manifest, gate_manifest)` — validates manifest, evaluates release gate, requires `ACCEPT`, binds generation/candidate/commit.

### Required manifest fields (minimal)
`manifest_version, experiment_id, run_id, generation_id, candidate_id, source_repo, source_commit, evaluator_id, protocol_version, seed`.

### Integration
- `improver/evaluation_engine/evaluator.py` now calls `_boundary_guard()` at `solve_task`, `evaluate_mechanism`, `evaluate_policy`.
- Default exploratory: no behavior change.
- Governed/confirmatory/unknown: fail closed.

### Not yet complete
- Not wired into every campaign runner as a full governed run contract.
- No signed receipt validation inside this interface (gateway handles receipts separately).
- No full compute-manifest schema validation (Phase 2 partial).
