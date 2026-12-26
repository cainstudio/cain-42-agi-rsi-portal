# 01 — Authoritative Baseline (Mission 005)

**Mission:** MISSION 005 — CAIN-42 RSI-X Supreme GRSI Evolution and Verification Program  
**Date:** 2026-12-26  
**Inspector workspace:** `/root` (Linux container)  
**Doctrine:** NO AUTHORIZATION → NO EXECUTION.

## 1. Scope and method

This baseline was established by live local inspection of repositories present in `/root` and by reading tracked source, status, experiment, and verification artifacts. No GitHub network fetch was required for the primary RSI-X evidence because local clones were present; remote URLs were recorded from local git config. No production systems were modified. No frozen evidence was altered.

Limit: this is a **local workspace baseline**, not a claim that GitHub is identical at this moment. Remote reachability/freshness was **NOT_RUN** except for recorded remote URLs.

## 2. Primary system (RSI-X)

| Field | Value |
|---|---|
| Canonical repo URL (recorded) | `https://github.com/cainstudio/cain-42-rsi-x.git` |
| Primary inspected working copy | `/root/cain-42-rsi-x-4f4` |
| Default/inspected branch (local) | `stage19-full-rsi-closure-2026-12-22` |
| HEAD commit | `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763` |
| Parent commit | `d9f1ce634f5bd758be67a03e1c4622963a0ef3fb` |
| Git tree SHA | `783ec0af24ecae00323c43f17afc414322bdede9` |
| Working tree status | DIRTY (untracked only): `?? experiments/campaign4f10/` |
| Remote | `origin https://github.com/cainstudio/cain-42-rsi-x.git` (fetch/push) |

### Audited main baseline (Scan 10 context)

| Field | Value |
|---|---|
| Local clone | `/root/scan12/clones/cain-42-rsi-x` |
| Branch | `main` |
| HEAD commit | `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54` |
| Git tree SHA | `2bb9a6bb97d68f86ef4716d27efd049113dd2cf5` |
| Working tree status | clean |
| Remote | `https://github.com/cainstudio/cain-42-rsi-x` |
| Note | Matches AGENTS/CERTIFICATION context: "cain-42-rsi-x main at e49e58dd" (Scan 10 scope). Not the same as the later stage19 branch. |

**Source-of-truth rule:** Findings in this mission are pinned to the inspected commit. The stage19 branch (`1057006`) contains later local work than audited main (`e49e58d`) and is the most advanced local RSI-X copy inspected; it is **not** described as Scan-10-audited.

## 3. Relevant component repositories (local inspected)

| Component | Local path | Remote (recorded) | Branch | HEAD | Dirty | Relevance to RSI-X/GRSI |
|---|---|---|---|---|---|---|
| HEARTFORGE | `/root/pages2033/x_cain-42-heartforge` | `https://github.com/cainstudio/cain-42-heartforge` | `main` | `38efb11803a91fd4fbc9af3cd1bf185075910bcf` | 0 | Hardware/crypto anchor component; contains `crypton/`, `CRYPTON/`, `crypton_experiments/`. Referenced by CAIN ecosystem; not directly imported by RSI-X loop code inspected. |
| LSD (Large-Scale Discovery) | `/root/pages2033/x_cain42-lsd-large-scale-discovery` | `https://github.com/cainstudio/cain42-lsd-large-scale-discovery` | `main` | `3d2929cc9fdb466721cc7d576a5d0bb2ae873885` | 0 | Discovery component in ecosystem; no direct import/integration found in RSI-X `run_rsix.py`/`improver/` inspected. |
| MCPGate (public) | `/root/pages2033/x_cain-42-mcpgate` | `https://github.com/cainstudio/cain-42-mcpgate` | `main` | `67cc0c2fdddda3ab9f4c845a8c3870b5f9e12134` | 0 | Governance/execution boundary concept; RSI-X contains its own local `governance/` module (not the same codebase). |
| MCPGate core | `/root/cain42-mcpgate-core` | `https://github.com/cainstudio/cain42-mcpgate-core.git` | `evolution/mcp-gateway` | `f56500bfd5ea004de3a075a215996119c2d23dc2` | 0 | Core implementation candidate; separate branch/repo from public mcpgate. |
| MCPGate flagship bundle | `/root/CAIN_DISTRIBUTION_CAMPAIGN/FLAGSHIP` | `https://github.com/cainstudio/cain42-mcpgate-core.git` | `main` | `70f611c3e89a43bb962c2820cee6ff63087abdf8` | 0 | Distribution bundle; same remote family as mcpgate-core. |
| AETHER-33 | `/root/aether-33-core` | `https://github.com/cainstudio/aether-33-core.git` | `master` | `7bc5814fef777ba00f2f6dc945790295a0129073` | 0 | Memory component; no direct RSI-X integration found in inspected code. |
| PROOFLOOP | `/root/cain42_audit_prep/census/cain42-proofloop` | `https://github.com/cainstudio/cain42-proofloop.git` | `main` | `14796fffd0db056628c7ff27a52faa5da9ef96f8` | 0 | Evidence/proof loop component; not directly wired into RSI-X inspected runner. |
| FALSEWORK | `/root/cain42_audit_prep/census/cain42-falsework` | `https://github.com/cainstudio/cain42-falsework.git` | `main` | `b0283e0cbb5bf5583e6cef2cf8f4b5c7a324d278` | 0 | Evaluation/falsework component; not directly wired into RSI-X inspected runner. |
| CRYPTON (genesis) | `/root/cain-42-crypton-genesis` | N/A (no `.git` present) | N/A | N/A | N/A | Local non-git copy; CRYPTON material also present inside HEARTFORGE. |
| ClawX | `/root/e82-repro/bundle/clawx` | N/A (no `.git` present) | N/A | N/A | N/A | Only `clawx_verify.json` present; full source not available in this location. BLOCKED for code inspection. |

## 4. RSI-X execution entry points (inspected)

| Entry point | Path (4f4) | Purpose | Auth boundary observed |
|---|---|---|---|
| Main experiment runner | `run_rsix.py` | Runs G0-G5 synthetic loop, stats, controls, ablations, writes artifacts | Imports `governance.auth_context.require_auth_context` and also contains campaign4f6 fail-closed guard; `write_csv` requires `RUN_EXPERIMENT` auth context. Direct execution without required auth context/guards is designed to fail closed (per code pattern) — NOT RUN as a live bypass test in this mission. |
| Campaign 2 | `run_campaign2.py` | Earlier campaign runner | Guarded (per README/status claims; not fully re-executed). |
| Campaign 3 | `run_campaign3.py` | Measurement-fidelity fix + second-order retest | Guarded; campaign3 artifacts exist. |
| Campaign 4 dev pilot | `run_campaign4_dev_pilot.py` | Dev pilot runner | Guarded. |
| Governance tests | `tests/governance/` | Adversarial governance lifecycle/remediation tests | Executed locally: 68 PASS. |
| Independent eval unprivileged tests | `tests/independent_eval/test_unprivileged.py` | Claim/confirmatory/custody gate checks | Executed locally: 21 PASS. |
| Offline verifier | `verification/offline_verifier.py` | Evidence/package integrity checks | Executed locally: PASS (`ok:true`, 65 checks, 0 errors). |
| Claim registry verifier | `scripts/verify_claim_registry.py` | Registry vs README/evidence consistency | Executed locally: PASS (`ok:true`, 19 claims). |

## 5. Existing verification commands run (this mission)

| Command | CWD | Result |
|---|---|---|
| `python3 verification/offline_verifier.py --root .` | `/root/cain-42-rsi-x-4f4` | PASS (`ok:true`, n_checks=65, n_errors=0) |
| `PYTHONPATH=. python3 -m unittest discover -s tests/governance -v` | `/root/cain-42-rsi-x-4f4` | PASS (Ran 68 tests, OK, 18.026s) |
| `PYTHONPATH=. python3 -B -m unittest tests.independent_eval.test_unprivileged -v` | `/root/cain-42-rsi-x-4f4` | PASS (Ran 21 tests, OK, 2.259s) |
| `python3 scripts/verify_claim_registry.py` | `/root/cain-42-rsi-x-4f4` | PASS (`ok:true`, claims_checked=19) |

Raw outputs saved under `evidence/`.

## 6. Known vulnerabilities / limitations (from inspected evidence)

Carried forward from inspected RSI-X README/status (evidence-backed, local project claims unless marked otherwise):

- Second-order RSI: NOT SUPPORTED (Campaign2/3 confirmatory CIs include 0; Campaign3 selected policy within random-policy range).
- Full RSI / sustained compounding / causal inheritance / transfer beyond synthetic: NOT ESTABLISHED.
- Independent external replication: NOT ESTABLISHED (0).
- Governance vulnerabilities historically reproduced in Stage 25.36 (receipt replay, receipt forgery, ledger truncation): fixed and attacked locally; independently reviewed: **No**.
- No real external approver key / HSM / quorum; self-signed local trust model remains a trust limitation.
- Independent holdout custody / evaluator independence / external witness independence: NOT ESTABLISHED.
- Confirmatory live use disabled in code (`mode_not_enabled`).
- ClawX full source unavailable locally (only verify json seen) — BLOCKED.
- CRYPTON/PROOFLOOP/FALSEWORK/AETHER-33 not wired into RSI-X runtime loop as direct imports (inspection of RSI-X code).

## 7. Baseline conclusion

The inspected RSI-X system is a real, runnable, stdlib-only research harness with local governance, lineage artifacts, verifiers, and adversarial-test evidence. It is **not** a demonstrated full GRSI system. The strongest local evidence is for bounded mechanism-discovery experiments and local governance hardening; the highest-severity open gaps are scientific (second-order/compounding/transfer/independent replication) and trust-boundary (independent custody/approver/witness, admin rollback/freshness). 
