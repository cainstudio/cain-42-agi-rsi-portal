# 15 — Integrated GRSI Red-Team Report

**Scope:** Local static review + execution of existing governance/claim-registry tests on inspected RSI-X copy.  
**Not performed:** new exploit development against live services, network attacks, privilege escalation on host, or full bypass fuzzing campaign.

## 1. Executed adversarial/security-relevant tests

| Test suite | Command | Result |
|---|---|---|
| Governance adversarial/remediation tests | `PYTHONPATH=. python3 -m unittest discover -s tests/governance -v` | 68 PASS |
| Independent-eval unprivileged adversarial checks | `PYTHONPATH=. python3 -B -m unittest tests.independent_eval.test_unprivileged -v` | 21 PASS |
| Claim registry verification | `python3 scripts/verify_claim_registry.py` | PASS (19 claims) |
| Offline evidence verifier | `python3 verification/offline_verifier.py --root .` | PASS (65 checks) |

## 2. Threats and outcomes

| Threat | Boundary | Repro/test | Outcome | Residual risk |
|---|---|---|---|---|
| Receipt replay | governance gateway/ledger | existing governance tests | PASS (local) | cross-host ops unproven |
| Receipt forgery | signing/trust store | existing governance tests | PASS (local) | no real approver key/HSM |
| Ledger truncation/rollback | ledger/checkpoint | existing governance tests | PASS (local) | host admin rollback possible |
| Validation used as authorization | API misuse | governance tests | PASS (local) | future misuse possible |
| Claim registry tampering / overclaim | evidence governance | unprivileged tests + verifier | PASS (local) | manual public claims outside registry |
| Malicious candidate/evaluator exploitation | evaluator | static + project retirement notice (A19 history) | **OPEN** | old evaluator callable; main loop uses in-process evaluator |
| Unauthorized direct library execution | improver modules | static inspection | **OPEN** | no universal kernel enforcement |
| Compromised worker/admin | host trust | project-stated limitation | **OPEN** | same-host root defeats controls |
| Forged evidence publication | release process | no external witness | **OPEN** | local trust only |
| Poisoned inheritance | generation transfer | no signed inheritance gate | **OPEN** | in-process adoption only |
| Supply-chain/dependency compromise | Python env/deps | not tested | NOT_RUN | requires SBOM/dependency audit |
| Cross-tenant attack | multi-tenant | not applicable in local harness | N/A | future design risk |

## 3. Findings summary

- **Confirmed locally mitigated:** receipt replay/forgery/ledger truncation classes covered by 68 passing tests.
- **Confirmed open:** universal execution-path enforcement, retired evaluator exposure, admin/witness independence, signed adoption/inheritance, independent external review.
- **Not tested:** live bypass fuzzing, host privilege attacks, supply-chain compromise, network service exposure.

## 4. Verdict

Integrated GRSI security is **PARTIAL**. Core governance primitives are locally tested; system-level governance and trust independence are not proven.
