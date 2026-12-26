# 18 — Selected Engineering Work Package

## 1. Baseline

- Baseline repo: `/root/cain-42-rsi-x-4f4`
- Baseline commit: `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763` (`stage19-full-rsi-closure-2026-12-22`)
- Baseline tests: governance 68 PASS, offline verifier PASS, claim registry PASS, independent_eval unprivileged 21 PASS.

## 2. Candidate ranking (summary)

| Candidate | Sci | Sec | Gov | Reliability | Inheritance | Evidence | Risk | Reversible | Verifiable | Deps | Score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Generation Release Gate validator | 2 | 2 | 5 | 4 | 4 | 5 | 1 | 5 | 5 | 0 | **High** |
| Retired evaluator hard runtime block | 4 | 3 | 3 | 3 | 1 | 2 | 2 | 4 | 4 | 0 | High |
| Runner guard unification | 1 | 4 | 4 | 3 | 1 | 2 | 3 | 3 | 3 | 0 | Med |
| Compute-accounting manifest | 4 | 0 | 2 | 3 | 1 | 4 | 1 | 5 | 4 | 0 | Med |

## 3. Selected work package (primary)

**WP-005-A: Generation Release Gate validator + tests**

### Why
Mission 005 requires a formal generation release gate (G1-G12). RSI-X had gate concepts in docs but no single deterministic validator that blocks adoption on missing/failing mandatory gates. This closes a governance/evidence gap with low risk.

### Files changed (isolated worktree)
- `governance/release_gate.py` (new)
- `tests/test_release_gate.py` (new)

### Worktree
- `/tmp/opencode/mission005-rsix`
- Branch: `mission005/release-gate`
- Base: `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763`

### Expected behavior
- Evaluates G1-G12 manifest.
- Rejects missing/unknown/duplicate/invalid gates.
- Rejects empty evidence.
- Returns `ACCEPT` only when all mandatory gates PASS.
- Returns `BLOCKED` for NOT_RUN/INCONCLUSIVE/BLOCKED mandatory gates.
- Returns `REJECT` on FAIL.

### Acceptance tests
- 14 unit tests covering accept/reject/block/missing/duplicate/invalid/not-applicable/evidence-required/fail-dominates.
- Existing governance suite still passes.

### Before/after
- Before: no `governance/release_gate.py`; no machine-enforced G1-G12 release decision object.
- After: deterministic validator and 14 passing tests.

### Verification
- `PYTHONPATH=. python3 -m unittest tests.test_release_gate -v` => 14 PASS.
- `PYTHONPATH=. python3 -m unittest discover -s tests/governance -v` => 68 PASS.

### Rollback
- Delete the two new files or discard the worktree branch. No existing files modified.

### Not done / blocked
- Wiring into all campaign runners/CI (needs follow-up).
- Signed adoption authority (blocked: no real approver key/quorum).
- Independent verification (blocked).
