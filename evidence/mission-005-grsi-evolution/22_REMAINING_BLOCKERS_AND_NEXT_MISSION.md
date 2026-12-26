# 22 — Remaining Blockers and Next Mission

## 1. Blockers

| ID | Blocker | Impact | Needed |
|---|---|---|---|
| B1 | No real external approver key/HSM/quorum | Cannot prove independent authorization authority | Human governance decision + key custody setup |
| B2 | No independent holdout custodian / evaluator | Confirmatory scientific claims invalid | External custodian/operator |
| B3 | No external witness / off-host anchor | Freshness/admin rollback risk remains | Independent witness service/operator |
| B4 | No independent external scientific replication | L2/L4 claims unproven externally | External research team replication |
| B5 | Main loop not fully receipt-gated per action | Universal NO AUTHORIZATION→NO EXECUTION not proven | Execution-path mediation refactor + bypass tests |
| B6 | Retired evaluator still callable; main loop uses old evaluator path | Confirmatory contamination risk | Hard runtime block + migration to independent eval |
| B7 | Compute accounting incomplete | Equal-compute claims weak | Standard run manifest + resource instrumentation |
| B8 | No signed inheritance/adoption records | Generation transfer not governed | Schema + signing + gate wiring |
| B9 | ClawX full source unavailable locally | Cannot audit integration | repo/source access |
| B10 | Mission 006 publication requires remote push/PR permissions and human-reviewed publication safety | Cannot claim published | authenticated remote push, CI, human review |

## 2. Next highest-value mission (single)

**Mission 006A (recommended): "Governed Evaluation Boundary Migration"**

Goal: make the retired in-process evaluator unusable for confirmatory/governed runs and wire the release-gate + run-manifest + independent-eval boundary into one executable governed campaign path.

Why highest value: it simultaneously reduces scientific contamination risk (evaluator leakage), governance bypass risk (ungated execution), and evidence weakness (missing compute/accounting/gate artifacts). It is prerequisite to any credible L2 confirmatory claim.

Acceptance criteria:
- retired evaluator blocked by runtime guard in governed/confirmatory mode;
- campaign runner emits compute/accounting manifest;
- release gate evaluated automatically;
- bypass tests for direct evaluator use;
- all changes in isolated branch with tests.
