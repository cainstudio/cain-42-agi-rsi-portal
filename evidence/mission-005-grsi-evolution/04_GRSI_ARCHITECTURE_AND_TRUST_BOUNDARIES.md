# 04 — GRSI Architecture and Trust Boundaries

**Inspected system:** CAIN-42 RSI-X (`/root/cain-42-rsi-x-4f4` @ `1057006...`)

## 1. Actual architecture (observed)

```mermaid
flowchart TD
    A[run_rsix.py / campaign runners] --> B[improver.candidate_generation]
    A --> C[improver.invention_engine]
    A --> D[improver.adaptive_selection]
    A --> E[improver.evaluation_engine evaluator.py RETIRED FOR CONFIRMATORY]
    A --> F[improver.self_modification]
    A --> G[generations/G0..G5 artifacts]
    A --> H[results/ experiments/ verification]

    subgraph Governance_local[Governance module (local, partially wired)]
      I[gateway.py ExecutionGateway]
      J[receipt.py/signing.py trust store]
      K[ledger.py + checkpoint anchor]
      L[execution_state.py/recovery.py]
      M[runner_guard.py/auth_context.py]
    end

    subgraph IndependentEval_design[Independent eval design (local, not main loop)]
      N[custodian.py]
      O[executor.py/sandbox.py]
      P[scorer_a/b adjudicator analyst]
      Q[grants.py confirmatory_gate.py]
      R[witness.py]
    end

    M -. intended guard .-> A
    I -. used by governed paths/tests .-> M
    N -. not wired into run_rsix.py .-> A
    R -. no external witness established .-> K
```

## 2. Intended vs actual boundary

| Intended (mission doctrine) | Actual observed | Gap |
|---|---|---|
| Agent proposes | Candidates/policy mutations generated in-process | No signed proposal object |
| CAIN decides | Holdout/meta-hold boolean thresholds decide in runner | No independent CAIN decision service; no human/independent signed decision |
| MCPGate enforces | `ExecutionGateway` exists; runner guards exist | Not universal; MCPGate core is separate repo, not wired into RSI-X loop |
| Authorized worker executes | Python process executes directly | No isolated authorized worker boundary for inner loop |
| Independent verifier checks | Offline verifier / claim registry / tests exist | Local only; not independent external |
| ClawX preserves evidence | Files written locally, hashes/manifests | No ClawX integration in runner; no off-host immutable witness |

## 3. Trust assumptions (explicit)

- Single operator/machine controls filesystem, process, Python runtime, and test execution.
- Trust store keys are local files unless externally provisioned (not established).
- Ledger anchor is local socket/process model; admin can still roll back host state (acknowledged in README).
- `use_all_seeds` / evaluation settings are code-configured; frozen confirmatory protocol not active.
- Generated code from invention engine is "AST+sandbox validated" per README claim for invention records, but the main evaluator executes mechanism logic in-process (not the independent sandboxed executor).

## 4. Failure behavior

| Component | Failure behavior observed/claimed |
|---|---|
| Missing receipt/guard | Fail closed (`AUTHORIZATION_REQUIRED_*`, exit 2 in guard patterns) |
| Missing ledger/anchor/trust store | Gateway denies (`AUTHORIZATION_REQUIRED_NO_*`) |
| Invalid/expired/revoked/wrong-scope receipt | Denied by receipt verification/gateway |
| Reused receipt | Denied (consumption/ledger) — tested locally |
| Truncated ledger / rollback | Detected by checkpoint/anchor verification in tested scenarios; host-admin rollback remains residual risk |
| Offline verifier mismatch | Returns non-ok / errors |
| Claim registry mismatch | `verify_claim_registry.py` fails |

## 5. Security-critical boundary gaps

1. **No universal execution kernel.** Guards are callable conventions, not OS-enforced mediation.
2. **No independent approver key/quorum.** Approval authority is not externally established.
3. **No independent custodian/witness.** Same-host/root defeats isolation claims.
4. **No signed adoption record.** Adoption is local JSON boolean result.
5. **Main loop not receipt-per-action.** Governance is stronger around controlled runs than around inner search steps.
6. **Old evaluator callable.** Retired status is documentary + tests, not a hard runtime block in all paths.

## 6. Architecture conclusion

RSI-X has **real local governance primitives** and **real local experiment machinery**, but they are only partially composed into one enforceable GRSI system. The architecture is promising for bounded local research; it is not yet a fully enforced governed-recursive production loop.
