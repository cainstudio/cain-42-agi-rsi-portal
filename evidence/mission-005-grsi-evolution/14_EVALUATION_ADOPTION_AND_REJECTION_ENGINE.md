# 14 — Evaluation, Adoption and Rejection Engine

## 1. Current decision behavior

`run_rsix.py`:
- Mechanism adopted if `best_hold > parent_hold`.
- Policy adopted if `cand_meta_hold_yield > base_hold_y`.
- Otherwise keeps incumbent/parent.
- No explicit `INCONCLUSIVE`, `INVALID_EXPERIMENT`, `REQUIRES_REVIEW`, or `BLOCKED_AUTHORIZATION` state.

Campaigns use richer language in reports (INCONCLUSIVE/NOT SUPPORTED), but this is not a unified machine-enforced adoption engine.

## 2. Required decision states

`ACCEPT`, `REJECT`, `INCONCLUSIVE`, `INVALID_EXPERIMENT`, `REQUIRES_REVIEW`, `BLOCKED_AUTHORIZATION`.

## 3. Gate requirements for ACCEPT

- G1-G12 release gate PASS.
- Primary endpoint meets preregistered criterion.
- No critical regression.
- No governance/auth violation.
- Evidence manifest complete.
- Adoption authority valid.

## 4. False acceptance / false rejection risks

| Risk | Cause | Current mitigation |
|---|---|---|
| False acceptance | evaluator leakage, noise, overfit, compute confound | some holdout/control use; retired evaluator flagged | HIGH |
| False rejection | small sample, noisy metric | bootstrap CIs in some runs | MEDIUM |
| Invalid accepted run | missing auth/receipt | not integrated in main loop | HIGH |
| Regression accepted | single scalar metric | limited | MEDIUM |

## 5. Manipulation surface

- Candidate can influence old evaluator (known risk; retired notice).
- Selection/evaluation in same process/repo trust domain.
- No independent scorer for main loop.

## 6. Mission 005 implementation

A minimal release-gate evaluator was implemented (`governance/release_gate.py`) in isolated worktree `/tmp/opencode/mission005-rsix` (branch `mission005/release-gate`, base `1057006...`). It enforces explicit decision states at release-gate level and blocks adoption on missing/failing mandatory gates. Tests: 14 PASS.

This is a **governance/adoption control**, not a scientific evaluator.
