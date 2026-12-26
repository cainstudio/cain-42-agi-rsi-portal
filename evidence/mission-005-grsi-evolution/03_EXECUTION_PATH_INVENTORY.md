# 03 — Execution Path Inventory (RSI-X)

**Inspected repo:** `/root/cain-42-rsi-x-4f4` @ `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763`  
**Method:** static inspection of entry points, guards, and tests; selected local test execution. No bypass exploit campaign executed.

## 1. Entry points and execution routes

| Path | Type | What it can do | Authorization mechanism observed | Status |
|---|---|---|---|---|
| `run_rsix.py` | CLI/Python script | Runs full G0-G5 experiment, writes generation/results files | `require_auth_context` in `write_csv`/`run_generation`/`run_all`; campaign4f6 fail-closed guard lookup; exits if guard not found | PARTIAL (guarded by code pattern; not adversarially proven unbypassable) |
| `run_campaign2.py` | CLI/Python | Campaign 2 confirmatory run | Reported guarded; not re-run | PARTIAL |
| `run_campaign3.py` | CLI/Python | Campaign 3 run | Reported guarded; artifacts exist | PARTIAL |
| `run_campaign4_dev_pilot.py` | CLI/Python | Dev pilot | Reported guarded | PARTIAL |
| `experiments/campaign4*/...` runners | Python scripts | Various campaign/diagnostic runs | Some wired with fail-closed guard (per README/CURRENT_STATUS claims) | PARTIAL / mixed |
| Direct `python -c` / import of `improver.*` | Python import/function call | Can evaluate/generate mechanisms if imported and called directly | No global import-time deny; module functions are callable. `run_rsix` guards are in runner, not in every library function. | **GAP (library callable without gateway)** |
| `improver/evaluation_engine/evaluator.py` | Library | Evaluates mechanisms/policies, solves tasks | No auth check; retired for confirmatory use per README but code still present/callable | **GAP** |
| `governance/gateway.py` | Library/API | Authorizes receipt-bound operations | Enforces receipt/trust/ledger/anchor checks when used | IMPLEMENTED (when used) |
| `governance/governed_run.py` / `launcher.py` / `runner_guard.py` | Library | Governed execution helpers | Intended fail-closed | PARTIAL (needs path inventory tests) |
| `independent_eval/*.py` | Library/process components | Custodian/scorer/adjudicator/analyst/witness flow | Designed for separated processes/uids/grants; demo/test oriented | PARTIAL (local design) |
| `verification/offline_verifier.py` | CLI | Verifies evidence package | No auth required (read-only verifier) | OK for read-only |
| `tests/*` | unittest | Runs tests | Test harness; can execute code by design | Expected |
| `scripts/verify_claim_registry.py` etc. | CLI scripts | Verification/reporting | Read/verify oriented | OK |
| Background workers/scheduled jobs | N/A | None found in repo | N/A | NOT FOUND |
| Network services/internal APIs | N/A | No long-running service entrypoint found in RSI-X repo | N/A | NOT FOUND |

## 2. Trust boundaries

| Boundary | Intended control | Actual state |
|---|---|---|
| Proposal -> authorization | Signed receipt required before protected op | Governance module exists; not per-candidate in main RSI-X loop |
| Authorization -> execution | Gateway checks receipt, trust store, ledger, checkpoint anchor, scope, expiry, revocation, consumption | Implemented in `ExecutionGateway.authorize()`; depends on caller using it |
| Execution -> evidence | Append-only ledger + checkpoint anchor + execution state | Implemented locally; anchor/checkpoint are local-process constructs unless externally deployed |
| Evaluation custody | Separate custodian uid/process | Designed in `independent_eval`; not used by main `run_rsix.py` |
| Adoption decision | Human/independent authority | No real approver key/quorum; policy states self-approval forbidden but operational external approver not established |

## 3. Dangerous/unprotected or weakly protected paths

1. **Direct library calls bypass runner guards.** `improver/*` functions can be imported and called without gateway authorization. The guard is at runner/operation layer, not a ubiquitous kernel boundary.
2. **Old evaluator still callable.** `improver/evaluation_engine/evaluator.py` is marked retired for confirmatory use but remains executable.
3. **`run_rsix.py` mixes guard styles.** Uses both `require_auth_context` and campaign4f6 fail-closed guard lookup; the latter is dynamically imported by file search (`_P(__file__).resolve().parent` parents) and exits if not found. This is defensive but inconsistent and could be confusing/misused.
4. **No central OS-level enforcement.** No seccomp/container/mandatory policy in repo-enforced runtime.
5. **Generation adoption is in-process boolean logic.** Not a signed adoption authority action.
6. **Tests and scripts can execute code by design.** Expected, but they are execution paths.
7. **Untracked dirty area (`experiments/campaign4f10/`)** exists in inspected worktree — not evidence of compromise, but indicates mutable local workspace.

## 4. Adversarial test coverage observed

Governance tests (68 PASS) cover receipt replay/forgery/truncation/anchor/revocation/trust/consumption scenarios (local). Independent eval unprivileged tests (21 PASS) cover claim-registry/confirmatory-gate/custody/grant tamper cases. These are meaningful but do **not** prove all execution paths are governed.

## 5. Inventory conclusion

**Governed when using `ExecutionGateway` correctly:** receipt-bound operations.  
**Not universally governed:** direct Python library use, legacy evaluator, in-process adoption logic, and any path not routed through gateway/guard.  
**NO AUTHORIZATION → NO EXECUTION is PARTIAL, not universal.**
