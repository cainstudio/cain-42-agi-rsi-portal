# 19 — Generation Release Gate Specification

## 1. Purpose

Prevent unverified, unauthorized, or scientifically invalid generations from being adopted or promoted.

## 2. Gates

| Gate | Requirement | Mandatory | Evidence |
|---|---|---:|---|
| G1 | Source and generation identity verified | Yes | repo, commit, tree, generation id, parent id |
| G2 | Proposal provenance complete | Yes | proposal record, hashes, author/agent context |
| G3 | Valid authorization established | Yes | signed receipt, scope, expiry, nonce, policy hash |
| G4 | Execution boundary enforced | Yes | gateway/guard logs, deny-by-default proof |
| G5 | Execution receipt verified | Yes | execution record, consumed receipt, ledger inclusion |
| G6 | Experimental protocol followed | Yes | prereg hash, deviations, suite hashes |
| G7 | Compute accounting complete | Yes | budgets, wall-clock, CPU/mem, eval counts |
| G8 | Evaluation independently checked | Yes | independent scorer/verifier record |
| G9 | Regression and adversarial tests passed | Yes | test logs, attack matrix |
| G10 | Inheritance contract satisfied | Yes* | lineage contract (*N/A only for initial generation with justification) |
| G11 | Evidence package complete | Yes | manifest, hashes, raw logs |
| G12 | Adoption authority valid | Yes | signed human/authorized decision |

## 3. Decisions

- `ACCEPT` — all mandatory gates PASS.
- `REJECT` — one or more mandatory gates FAIL.
- `BLOCKED` — mandatory gate NOT_RUN/BLOCKED/INCONCLUSIVE (cannot adopt).
- `INCONCLUSIVE` — scientific result not decisive (maps to BLOCKED for adoption).
- `INVALID_EXPERIMENT` — protocol/integrity violation (maps to REJECT/BLOCKED; never adopt).
- `REQUIRES_REVIEW` — human/governance review needed (no adoption).

## 4. Enforcement

- Implemented local validator: `governance/release_gate.py` (Mission 005 worktree).
- Machine rule: missing gate => invalid manifest; empty evidence => invalid; any non-PASS mandatory => no ACCEPT.
- A generation can execute without being adopted.

## 5. Example manifest (minimal)

```json
{
  "manifest_version": "1.0",
  "generation_id": "G6-candidate-001",
  "candidate_id": "cand-001",
  "source_repo": "https://github.com/cainstudio/cain-42-rsi-x",
  "source_commit": "<sha>",
  "gates": [
    {"gate":"G1","status":"PASS","evidence":["evidence/g1.txt"]},
    ...
    {"gate":"G12","status":"BLOCKED","evidence":["evidence/g12.txt"]}
  ]
}
```
