# 05 — Direct-Call Bypass Test Report

## Environment
Worktree `/tmp/opencode/mission005-rsix` (branch `mission005/release-gate`, base 1057006).

## Tests executed
Command: `PYTHONPATH=. python3 -m unittest tests.test_evaluation_boundary -v`

| Test | Result |
|---|---|
| exploratory default allows retired evaluator | PASS |
| governed mode blocks direct imported call (`evaluate_mechanism`) | PASS |
| confirmatory mode blocks `solve_task` | PASS |
| unknown mode fails closed | PASS |
| governed manifest rejects retired evaluator | PASS |
| governed manifest requires release-gate accept | PASS |
| gate ACCEPT allows governed manifest | PASS |

**Result: 7 PASS, 0 FAIL.**

## Regression tests
- `PYTHONPATH=. python3 -m unittest tests.test_release_gate -v` → 14 PASS
- `PYTHONPATH=. python3 -m unittest discover -s tests/governance -v` → 68 PASS

## Bypasses still possible / not tested
- Calling lower-level internal functions that do not invoke guarded entry points (e.g. internal helpers) — NOT fully tested.
- Direct use of copied/staged evaluator file outside repo import path with modified code — NOT blocked by this patch.
- Alternate scripts importing evaluator before mode is set can still run in exploratory mode (by design).
- Subprocess execution in exploratory mode (by design).
- No OS-level sandbox/mandatory policy.

## Verdict
**PARTIAL PASS.** Direct calls to guarded public evaluator entry points are blocked in governed/confirmatory/unknown modes. Universal bypass-proof enforcement is NOT established.
