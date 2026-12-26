# 02 — Actual GRSI Architecture (Mission 006)

See Mission 005: `01_AUTHORITATIVE_BASELINE.md`, `02_ACTUAL_RSI_X_LIFECYCLE.md`, `03_EXECUTION_PATH_INVENTORY.md`, `04_GRSI_ARCHITECTURE_AND_TRUST_BOUNDARIES.md`.

## Actual system (pinned to RSI-X 1057006f4bf1237e9fd7ea38a3d9f41a52fc9763)

- **Improvement engine:** `run_rsix.py` orchestrates G0-G5 synthetic mechanism discovery, invention, adaptive selection, and G2+ policy self-modification. Real, bounded, local.
- **Governance:** `governance/` provides receipt/trust/ledger/checkpoint/gateway/execution-state primitives; 68 local tests PASS. Not universally wired into every execution path.
- **Independent eval design:** `independent_eval/` exists (custodian/grants/sandbox/scorers/witness) but not the main loop evaluator.
- **Evidence:** SHA256 manifests, offline verifier, claim registry verifier, generation snapshots.
- **Missing for full GRSI:** signed per-action proposals/adoptions, external approver/witness/custodian, universal execution mediation, proven L2/L3/L4 gains, independent replication.

**Truth:** bounded experimental loop exists; full governed recursive self-improvement is NOT ESTABLISHED.
