# 09 — Statistical Analysis Plan

## 1. Design

- Paired comparison by seed/task suite where possible.
- Primary analysis: bootstrap 95% CI for paired delta (A1-A0, A1-A2, A1-A3, A1-A4, A1-A6).
- One-sided p-value only as secondary; CI is primary.
- Report effect size and uncertainty, not only p<0.05.

## 2. Power / sample (preregistration required)

- Minimum detectable effect (SESOI): +0.02 sealed mean quality.
- Pilot variance estimate: to be computed from archived per-seed scores before confirmatory freeze.
- Target power: >=0.80 at alpha=0.05 one-sided for primary endpoint.
- Sample size (seeds/episodes) must be set from pilot variance; do not stop early for significance.

## 3. Multiplicity

- Primary endpoint: A1 vs A0.
- Key controls: A2/A3/A4/A6 (family). Apply Holm correction for control-family secondary claims.
- All other endpoints labeled exploratory unless preregistered.

## 4. Missing data / exclusions

- Missing run: rerun only if pre-specified infrastructure failure; log cause.
- Exclusions allowed only for predeclared invalidation (wrong commit, corrupted suite, auth failure, missing receipt, evaluator integrity failure).
- Never exclude because result is unfavorable.

## 5. Decision rules

| Outcome | Rule |
|---|---|
| SUPPORTED | Primary CI above 0 and above SESOI; control-family passes correction; no critical regression; protocol adhered. |
| NOT SUPPORTED | CI includes 0 or below SESOI; or control beats/is indistinguishable after correction. |
| INCONCLUSIVE | Underpowered, mixed control results, or protocol deviation affecting endpoint. |
| INVALID_EXPERIMENT | Integrity/gate/protocol violation (wrong evaluator, leakage, missing auth, unlogged deviation). |

## 6. Current evidence against this plan

- Campaign 2: delta +0.00525, 95% CI [-0.02055, 0.03087], p=0.332 -> INCONCLUSIVE/NOT SUPPORTED.
- Campaign 3 improved protocol: delta +0.02126, 95% CI [-0.00907, 0.05019], p=0.0853; selected within random-policy range -> NOT SUPPORTED.
- Therefore L2 claim remains NOT SUPPORTED.
