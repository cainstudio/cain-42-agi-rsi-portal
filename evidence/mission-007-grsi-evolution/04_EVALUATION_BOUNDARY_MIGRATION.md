# 04 — Evaluation Boundary Migration

## Before
- Retired evaluator callable in any mode by direct import/call.
- Release gate module existed (Mission 005 worktree) but not connected to evaluator boundary.
- No governed/confirmatory mode guard.

## After (isolated worktree)
- `governance/evaluation_boundary.py` added.
- `improver/evaluation_engine/evaluator.py` patched with `_boundary_guard()` on public evaluation entry points.
- `governance/release_gate.py` connected via `require_governed_release()`.
- Direct-call bypass tests added (`tests/test_evaluation_boundary.py`).

## Behavior matrix
| Mode | Retired evaluator | Unknown mode | Manifest+gate required by boundary API |
|---|---|---|---|
| exploratory/default | allowed | N/A | no |
| governed | BLOCKED | N/A | yes (for `require_governed_release`) |
| confirmatory | BLOCKED | N/A | yes |
| unknown | BLOCKED (fail closed) | blocked | n/a |

## Remaining gaps
- Existing campaign runners still import retired evaluator directly; they will be blocked if run with governed/confirmatory mode (intended), but they are not yet migrated to an approved independent evaluator.
- `independent_eval` deployment copies evaluator.py for sandbox tasks; governed confirmatory use must use approved evaluator identity and mode controls.
- Full execution-path inventory still incomplete.
