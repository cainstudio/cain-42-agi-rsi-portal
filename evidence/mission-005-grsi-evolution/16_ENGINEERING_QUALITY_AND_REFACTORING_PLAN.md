# 16 — Engineering Quality and Refactoring Plan

## 1. Observed quality signals

Positive:
- Stdlib-only core harness.
- Verifier scripts and manifests.
- Substantial adversarial governance tests.
- Negative results preserved in docs/artifacts.
- Claim registry machine check.

Weaknesses:
- Mixed guard patterns (`require_auth_context` + campaign4f6 dynamic guard) in `run_rsix.py`.
- No universal authorization wrapper for improver library APIs.
- Retired evaluator still importable/callable.
- Main loop lacks standardized compute accounting and decision schema.
- Generation/release decision logic not centralized (now partially addressed by new `release_gate.py`).
- Many experiment scripts; execution-path inventory incomplete.
- Documentation/status claims are numerous and can drift without registry discipline.

## 2. Prioritized refactoring plan

| Priority | Change | Value | Risk | Effort |
|---|---|---:|---:|---:|
| P0 | Enforce release-gate validator in promotion scripts/CI | High | Low | S |
| P0 | Runtime block/wrapper preventing retired evaluator in confirmatory mode | High | Low/Med | S |
| P1 | Unified runner guard API (single fail-closed entry) | High | Med | M |
| P1 | Standard run manifest (compute accounting, hashes, env) | High | Low | M |
| P1 | Signed proposal/adoption record schema | High | Med | M |
| P2 | Library-level authorization decorator for protected operations | High | Med | M |
| P2 | Dependency/SBOM + reproducible env lock | Med | Low | M |
| P2 | Execution-path conformance tests (deny without gateway) | High | Med | M |
| P3 | Refactor experiment scripts into parameterized runner | Med | Med | L |

## 3. Do not do now

- Broad rewrite of improver/architecture.
- New unverified "AGI/RSI closure" claims.
- Deleting historical negative evidence.
