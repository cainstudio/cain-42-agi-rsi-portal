# 20 — Public Evidence and Claim Registry

## 1. Claim categories

`DOCUMENTED`, `IMPLEMENTED`, `LOCALLY_TESTED`, `LOCALLY_REPRODUCED`, `INDEPENDENTLY_VERIFIED`, `INDEPENDENTLY_SCIENTIFICALLY_REPLICATED`, `NOT_ESTABLISHED`.

## 2. Registry

| Claim ID | Exact claim | Category | Source repo | Source commit | Evidence | Verification | Limitations | Status |
|---|---|---|---|---|---|---|---|---|
| C-001 | CAIN-42 RSI-X is an AGI research and development platform by FIRME AI CORPORATION. | DOCUMENTED | cain-42-rsi-x | 1057006f4bf1237e9fd7ea38a3d9f41a52fc9763 | README/status docs | manual inspection | identity statement, not capability proof | ACCURATE |
| C-002 | RSI-X contains a runnable stdlib-only G0-G5 synthetic improvement harness. | IMPLEMENTED | cain-42-rsi-x | 1057006... | `run_rsix.py`, `improver/*`, `generations/` | code inspection | synthetic only | ACCURATE |
| C-003 | Offline verifier passes on inspected 4f4 copy. | LOCALLY_TESTED | cain-42-rsi-x | 1057006... | `verification/offline_verifier.py` output | `python3 verification/offline_verifier.py --root .` => PASS (65 checks) | local only | PASS |
| C-004 | Governance adversarial/remediation tests pass on inspected 4f4 copy. | LOCALLY_TESTED | cain-42-rsi-x | 1057006... | `tests/governance/` output | `PYTHONPATH=. python3 -m unittest discover -s tests/governance -v` => 68 PASS | local only; no universal path proof | PASS |
| C-005 | Claim registry verifier passes on inspected 4f4 copy. | LOCALLY_TESTED | cain-42-rsi-x | 1057006... | `scripts/verify_claim_registry.py` output | `python3 scripts/verify_claim_registry.py` => PASS (19 claims) | local only | PASS |
| C-006 | Second-order RSI is supported. | NOT_ESTABLISHED | cain-42-rsi-x | 1057006... | Campaign2/3 results, README | inspect campaign JSONs | CIs include 0; selected within random range | FALSE / MUST NOT CLAIM |
| C-007 | Sustained compounding RSI is established. | NOT_ESTABLISHED | cain-42-rsi-x | 1057006... | Stage 19, status | inspect reports | plateau/regressions | FALSE / MUST NOT CLAIM |
| C-008 | Independent external scientific replications exist. | NOT_ESTABLISHED | cain-42-rsi-x | 1057006... | CURRENT_STATUS/README | inspect | count is 0 | FALSE / MUST NOT CLAIM |
| C-009 | AGI is established. | NOT_ESTABLISHED | cain-42-rsi-x | 1057006... | project status | inspect | no evidence | FALSE / MUST NOT CLAIM |
| C-010 | Governance receipt replay/forgery/truncation controls pass local adversarial tests. | LOCALLY_TESTED | cain-42-rsi-x | 1057006... | governance tests | 68 PASS | not independently reviewed; admin rollback residual | PASS (scoped) |
| C-011 | Mission 005 implemented a deterministic G1-G12 generation release gate validator. | LOCALLY_TESTED | cain-42-rsi-x worktree | base 1057006... / branch mission005/release-gate | `governance/release_gate.py`, test output | `PYTHONPATH=. python3 -m unittest tests.test_release_gate -v` => 14 PASS | not merged; local worktree only | PASS (local) |

## 3. Mandatory preserved statuses

- `AGI = NOT_ESTABLISHED`
- `RSI = EXPERIMENTAL`
- `FULL_RSI = NOT_ESTABLISHED`
- `SECOND_ORDER_RSI = NOT_ESTABLISHED`
- `SUSTAINED_COMPOUNDING_RSI = NOT_ESTABLISHED`
- `LEVEL_E = NOT_ESTABLISHED`
- `INDEPENDENT_EXTERNAL_SCIENTIFIC_REPLICATIONS = 0`

## 4. Public wording rule

Allowed: "experimental, bounded, locally tested, partial, not independently replicated."  
Forbidden without new evidence: "fully certified", "fully verified", "AGI achieved", "RSI proven", "sustained compounding proven", "universally secure".
