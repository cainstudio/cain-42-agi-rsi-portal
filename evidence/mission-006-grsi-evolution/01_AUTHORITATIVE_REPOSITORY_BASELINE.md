# 01 — Authoritative Repository Baseline (Mission 006)

**Date:** 2026-12-26  
**Baseline method:** local workspace inspection (same environment as Mission 005). No remote mutation.

## Pinned sources

| Repo | Local path | Remote | Branch | HEAD | Tree | Dirty | Notes |
|---|---|---|---|---|---|---|---|
| cain-42-rsi-x (primary) | /root/cain-42-rsi-x-4f4 | https://github.com/cainstudio/cain-42-rsi-x.git | stage19-full-rsi-closure-2026-12-22 | 1057006f4bf1237e9fd7ea38a3d9f41a52fc9763 | 783ec0af24ecae00323c43f17afc414322bdede9 | ?? experiments/campaign4f10/ | Most advanced local RSI-X copy inspected |
| cain-42-rsi-x (audited main) | /root/scan12/clones/cain-42-rsi-x | https://github.com/cainstudio/cain-42-rsi-x | main | e49e58dd679c0f1297c8a4c00f3d167e4bae0f54 | 2bb9a6bb97d68f86ef4716d27efd049113dd2cf5 | clean | Scan-10 audited commit context |
| CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW | not present as full git clone in /root (evidence copies only) | https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW | unknown | NOT_VERIFIED_LOCALLY | N/A | N/A | BLOCKED for live edit/push: no local checkout |
| cain-42-agi-rsi-portal | /root/pages2033/cain-42-agi-rsi-portal | (local dir; remote not re-verified) | NOT_VERIFIED | NOT_VERIFIED | N/A | NOT_VERIFIED | local copy exists under pages2033 |
| HEARTFORGE | /root/pages2033/x_cain-42-heartforge | https://github.com/cainstudio/cain-42-heartforge | main | 38efb11803a91fd4fbc9af3cd1bf185075910bcf | N/A | clean | inspected |
| LSD | /root/pages2033/x_cain42-lsd-large-scale-discovery | https://github.com/cainstudio/cain42-lsd-large-scale-discovery | main | 3d2929cc9fdb466721cc7d576a5d0bb2ae873885 | N/A | clean | inspected |
| MCPGate public | /root/pages2033/x_cain-42-mcpgate | https://github.com/cainstudio/cain-42-mcpgate | main | 67cc0c2fdddda3ab9f4c845a8c3870b5f9e12134 | N/A | clean | inspected |
| MCPGate core | /root/cain42-mcpgate-core | https://github.com/cainstudio/cain42-mcpgate-core.git | evolution/mcp-gateway | f56500bfd5ea004de3a075a215996119c2d23dc2 | N/A | clean | separate branch |
| AETHER-33 | /root/aether-33-core | https://github.com/cainstudio/aether-33-core.git | master | 7bc5814fef777ba00f2f6dc945790295a0129073 | N/A | clean | inspected |
| PROOFLOOP | /root/cain42_audit_prep/census/cain42-proofloop | https://github.com/cainstudio/cain42-proofloop.git | main | 14796fffd0db056628c7ff27a52faa5da9ef96f8 | N/A | clean | audit-prep clone |
| FALSEWORK | /root/cain42_audit_prep/census/cain42-falsework | https://github.com/cainstudio/cain42-falsework.git | main | b0283e0cbb5bf5583e6cef2cf8f4b5c7a324d278 | N/A | clean | audit-prep clone |
| ClawX | /root/e82-repro/bundle/clawx | N/A | N/A | N/A | N/A | N/A | only clawx_verify.json present; BLOCKED |

## Baseline findings

- RSI-X real loop is bounded synthetic harness + local governance primitives; not proven sustained GRSI.
- Mission 005 package created at `/root/cain42_evidence/mission_005_grsi_evolution/` (SHA256SUMS verified).
- Mission 005 bounded engineering improvement implemented in isolated worktree `/tmp/opencode/mission005-rsix` (`mission005/release-gate`, base 1057006): `governance/release_gate.py` + tests (14 PASS).
- No live GitHub publication performed.
