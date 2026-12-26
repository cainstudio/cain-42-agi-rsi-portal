# 01 — Baseline Reconciliation (Mission 007)

## Protected evidence (re-verified)
- Mission 005 SHA256SUMS: verified (`sha256sum -c SHA256SUMS` => final/all OK).
- Mission 006 SHA256SUMS: verified (all OK).
- Pre-existing `analysis/`, `redteam/`, `results/` dirs present in both mission dirs were preserved (not deleted/overwritten/reclassified).

## Prior Mission 006A / worktree state
- `/tmp/opencode/mission005-rsix` exists, branch `mission005/release-gate`, base `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763`.
- Uncommitted new files present before Mission 007: `governance/release_gate.py`, `tests/test_release_gate.py`.
- No remote push, no merge.

## RSI-X baseline (revalidated)
- `/root/cain-42-rsi-x-4f4`: `stage19-full-rsi-closure-2026-12-22` @ `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763` (dirty: only `?? experiments/campaign4f10/` untracked). Preserved.
- Audited main clone: `/root/scan12/clones/cain-42-rsi-x` main @ `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54` clean.

## Dirty/untracked work preserved
- `/root/cain-42-rsi-x-4f4/experiments/campaign4f10/` (untracked) — not touched.
- Pre-existing mission 005/006 `analysis/`, `redteam/`, `results/` — not touched.

## Baseline decision
Mission 007 implementation continued in existing isolated worktree `/tmp/opencode/mission005-rsix` (no new worktree needed; avoids duplication). No frozen evidence modified.
