# 12 — Governance Enforcement and Attack Matrix

## 1. Policy under test

**NO AUTHORIZATION → NO EXECUTION** (intended).

## 2. Attack / control matrix

| ID | Attack/condition | Relevant boundary | Test evidence | Result | Residual risk |
|---|---|---|---|---|---|
| A-GOV-01 | Use receipt without ledger/anchor/trust store | Gateway init/authorize | `tests/governance/test_remediation.py` (`test_no_mode_without_ledger_anchor_or_trust`) PASS in 68-test run | PASS (local) | Caller may bypass gateway entirely |
| A-GOV-02 | Receipt replay sequential/after restart | Ledger consume | `test_sequential_and_after_restart` PASS | PASS (local) | External durability/ops not proven |
| A-GOV-03 | Concurrent replay threads | Atomic consume | `test_concurrent_threads` PASS | PASS (local) | Process-crash windows need ops review |
| A-GOV-04 | Cross-process replay / anchor loss | Checkpoint anchor + DB | `test_cross_process_replay_and_anchor_loss` PASS | PASS (local) | Host admin can still interfere |
| A-GOV-05 | Receipt forgery / key substitution | Signing/trust store | `test_everything_a_verifier_holds_cannot_sign`, `test_unknown_and_substituted_keys` PASS | PASS (local) | No real external approver key/HSM |
| A-GOV-06 | Ledger truncation/rollback | Hash chain + checkpoint | truncation/rollback tests PASS | PASS (local) | Admin can roll back whole host state (acknowledged) |
| A-GOV-07 | Missing/corrupt revocation list | Revocation loading | `test_missing_or_corrupt_revocation_list` PASS | PASS (local) | Operational revocation distribution not established |
| A-GOV-08 | Validation-only path used as authorization | Gateway API misuse | `test_validation_alone_authorizes_nothing` PASS | PASS (local) | API misuse in new code possible |
| A-GOV-09 | Wrong execution binding | Receipt/execution_id binding | `test_bound_to_one_execution`, `test_ledger_alone_refuses_reuse_and_wrong_execution` PASS | PASS (local) | Need full caller conformance audit |
| A-GOV-10 | Direct library call bypass (no gateway) | Improver library functions | Static inspection of `improver/*` (no auth checks) | **GAP / NOT BLOCKED** | High: local code can call evaluator/generator directly |
| A-GOV-11 | Retired evaluator used accidentally | `improver/evaluation_engine/evaluator.py` | README retirement notice; code still callable | **GAP** | Confirmatory contamination risk |
| A-GOV-12 | Alternate runner/experiment scripts | `experiments/*` scripts | Not fully inventoried/tested | NOT_RUN | Unknown bypass surface |
| A-GOV-13 | Symlink/path/case/whitespace target confusion | Payload/target binding | Not executed in this mission | NOT_RUN | Needs adversarial suite |
| A-GOV-14 | Expired/wrong-target/wrong-commit/wrong-payload approvals | Receipt verification | Partly covered by governance tests family; specific matrix not fully re-run here | PARTIAL | Requires explicit case-by-case evidence pack |
| A-GOV-15 | Privileged admin / same-user bypass | Host trust boundary | Acknowledged by project | **OPEN** | Critical trust limitation |
| A-GOV-16 | Cross-tenant authorization | Multi-tenant scope | No tenant system in inspected RSI-X loop | NOT APPLICABLE/OPEN | Design gap if deployed multi-tenant |

## 3. Governance verdict

- **Locally enforced where used:** receipt verification, consumption, anchor/ledger checks, trust store signature checks.
- **Not universally enforced:** all execution paths, especially direct Python library invocation and in-process loop steps.
- **Claim allowed:** "Partial local governance enforcement with tested receipt/ledger controls."
- **Claim forbidden:** "Universal NO AUTHORIZATION → NO EXECUTION enforcement proven."

## 4. Required next security tests

1. Systematic execution-path fuzz/inventory with "must deny without gateway" harness.
2. Direct-import/function-call bypass tests for improver/evaluator.
3. Symlink/path normalization adversarial tests.
4. Crash/SIGKILL during consume/write across real process supervisor.
5. Wrong-commit/tree/payload/tenant receipt matrix.
6. External key custody and independent witness tests.
