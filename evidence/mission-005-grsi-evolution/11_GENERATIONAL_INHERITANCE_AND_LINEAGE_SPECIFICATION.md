# 11 — Generational Inheritance and Lineage Specification

## 1. Current inheritance mechanism (actual)

In `run_rsix.py`:
- G0 is frozen baseline.
- For G1-G5, `run_generation()` evaluates candidates and policy mutations.
- If holdout improves, adopted mechanism replaces incumbent; if meta-hold improves (G>=2), adopted policy replaces parent policy.
- Next generation starts from adopted mechanism/policy in-process.
- Lineage/config/evaluation/candidates written to `generations/Gn/`.

This is **in-process state transfer plus file snapshots**, not a signed, independently verified inheritance contract.

## 2. Required inheritance contract (proposed/required)

Each adopted transfer must carry:

| Field | Required |
|---|---|
| `parent_generation_id` | Yes |
| `child_generation_id` | Yes |
| `source_repo` | Yes |
| `source_commit` | Yes |
| `source_tree` | Yes |
| `improvement_id` | Yes |
| `proposal_id` | Yes |
| `authorization_receipt_id` | Yes (or explicit BLOCKED) |
| `evaluation_result_hash` | Yes |
| `verification_result_hash` | Yes |
| `evidence_manifest_hash` | Yes |
| `dependency_manifest_hash` | Yes |
| `compatibility_requirements` | Yes |
| `migration_steps` | Yes/explicit N/A |
| `rollback_conditions` | Yes |
| `rejection_reasons` | required when not accepted |
| `adoption_decision` | ACCEPT/REJECT/INCONCLUSIVE/INVALID_EXPERIMENT/BLOCKED_AUTHORIZATION/REQUIRES_REVIEW |
| `approver_identity` | Yes for ACCEPT |
| `timestamp_utc` | Yes |

## 3. Inheritance threats

| Threat | Current mitigation | Status |
|---|---|---|
| Corrupted knowledge | File hashes/verifier possible | PARTIAL |
| Invalid assumptions carry forward | Holdout/meta-hold checks | PARTIAL |
| Poisoned candidates | AST/sandbox claim for invention; retired evaluator concern | PARTIAL |
| Evaluation leakage | Stage 25.36 identified; evaluator retired | OPEN for old path |
| Unverified code adopted | No signed gate in main loop | OPEN |
| Unauthorized policy change | No per-change signed approval in loop | OPEN |
| Broken dependencies | No dependency manifest gate | OPEN |
| Replayed/forged receipts | Governance tests pass locally | PARTIAL |
| Hidden regressions | Some comparisons; no mandatory regression gate | OPEN |
| Contaminated train/eval data | Synthetic deterministic suites; confirmatory custody not established | PARTIAL/OPEN |

## 4. Required rule

- A rejected improvement must not silently enter the next generation.
- A failed verification must not be converted into acceptance.
- Generation can execute without being adopted.
- Lineage must be append-only and verifiable.

## 5. Current verdict

**INHERITANCE: PARTIAL (local snapshot lineage only).** Not a verified governed transfer system.
