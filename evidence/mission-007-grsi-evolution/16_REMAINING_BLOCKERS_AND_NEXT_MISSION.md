# 16 — Remaining Blockers and Next Mission

## Blockers
- B1 External approver key/HSM/quorum missing.
- B2 Independent holdout custodian/evaluator missing.
- B3 External witness/off-host anchor missing.
- B4 Independent external scientific replication = 0.
- B5 Universal execution-path mediation incomplete (internal/copied evaluator paths; alternate runners not migrated).
- B6 Existing campaign runners still use retired evaluator (blocked only when governed/confirmatory mode set; not migrated to approved evaluator).
- B7 Full compute manifest schema/validator/CI wiring incomplete.
- B8 Signed inheritance/adoption records missing.
- B9 ClawX source unavailable.
- B10 GitHub remote publication blocked.

## Next mission
**Mission 008: Runner Migration + Full Manifest Enforcement** — migrate campaign runners to governed evaluation interface, add manifest CLI validator with negative fixtures, add bypass tests for internal/copied evaluator paths and subprocess/alternate entry points, and wire release-gate check into runner preflight.
