# 06 — Improvement Engine Diagnosis

**Inspected:** `run_rsix.py`, `improver/*`, `experiments/campaign2/3`, status/readme reports @ `1057006...`

## 1. Components

| Component | Role | Actual state |
|---|---|---|
| `improver/candidate_generation/generator.py` | Generates param/mechanism candidates from incumbent | Implemented (small, heuristic). |
| `improver/invention_engine/invent.py` | Grammar-synthesized program mechanisms with AST/sandbox validation claim | Implemented (synthetic grammar). |
| `improver/adaptive_selection/selector.py` | UCB-style operator allocation by observed delta | Implemented. |
| `improver/evaluation_engine/evaluator.py` | Task suites, scoring, policy meta-evaluation | Implemented but **retired for confirmatory use** (label leakage/zero-observation credit risk per Stage 25.36). |
| `improver/self_modification/self_modify.py` | Mutates improver policy knobs/operator weights | Implemented (modest 1-2 knob mutations). |
| `improver/policy_search/` | Policy search support | Present; limited role in main loop. |
| `run_rsix.py` | Orchestrates G0-G5, controls, stats | Implemented. |

## 2. Observed strengths

- Deterministic seeded synthetic suites and bootstrap CIs in runner.
- Explicit generation snapshots (`config/policy/mechanism/candidates/lineage/evaluation`).
- Some controls: random search same-budget, frozen-policy ablation.
- Campaign 3 diagnosed measurement noise (1-seed policy eval) and added `use_all_seeds` fix.
- Negative results preserved (Campaign 2/3 inconclusive/not supported).

## 3. Key limitations / bottlenecks

| Limitation | Evidence | Impact |
|---|---|---|
| Synthetic task family only | README/ARCHITECTURE/status | High — no real-world generalization evidence. |
| Small search space / hand-authored grammar | ARCHITECTURE, invention engine | High — "invention" bounded by human grammar. |
| Second-order signal weak/noisy | Campaign 2/3: CIs include 0; selected within random range | Critical — L2 not supported. |
| Policy mutation is shallow | `self_modify.py` mutates 1-2 knobs only | High — limited meta-optimization power. |
| Evaluator leakage/confound risk | evaluator retired notice; A19-style leakage claim in README | Critical for confirmatory claims. |
| No explicit hypothesis objects | code inspection | Medium — hard to audit why candidates were proposed. |
| No persistent learning across runs beyond saved JSON snapshots | code inspection | High — no durable model of improvement process. |
| In-process inheritance only | run_rsix.py assigns adopted mech/policy in memory | High — no verified transfer contract enforcement. |
| No compute/wall-clock/resource accounting in main artifacts | run_rsix.py writes scores, not resource ledger | Medium/High for scientific claims. |
| No diminishing-returns/regression detector as gate | only observed post hoc in reports | Medium. |
| No reward-hack/evaluator-exploitation detector in loop | evaluator retired but main loop still uses it | Critical for trust. |
| Diversity/collapse not measured | no diversity metrics | Medium. |

## 4. Where recursion may fail

- **Diminishing returns / plateau:** reported G1 jump then plateau/regressions.
- **Evaluation noise:** earlier policy evaluation used too few seeds.
- **Reward hacking risk:** retired evaluator allowed label reading / zero-observation credit in known scenarios.
- **Search collapse:** small fixed operator set and budget.
- **Unproductive recursion:** policy mutation can produce no reliable gain over random mutation.
- **Error accumulation:** no verified inheritance gate prevents bad state transfer in principle.

## 5. Highest-value safe improvements (ranked)

1. **Generation Release Gate validator (implemented in this mission).** Prevents unverified generations from being described/adopted as accepted. Low risk, high governance value.
2. **Hard runtime block on retired evaluator for confirmatory paths.** Small code+test change; requires touching evaluator API/guards carefully.
3. **Resource/compute accounting manifest in runner outputs.** Low risk, improves scientific validity.
4. **Explicit candidate/proposal schema with hashes.** Low-medium risk.
5. **Diversity/regression gate metrics.** Medium risk.
6. **Independent evaluator wiring into campaign runner.** Larger, blocked by custody/trust setup.
7. **Richer policy search (Bayesian/learned meta-optimizer).** Research-heavy, risk of overclaim.

## 6. Diagnosis conclusion

The improvement engine is **real but bounded**: it can search synthetic mechanism space and modestly mutate policy knobs. It has **not** demonstrated reliable second-order self-improvement. The next engineering priority is to make decisions/evidence stricter, not to add more ungoverned recursion.
