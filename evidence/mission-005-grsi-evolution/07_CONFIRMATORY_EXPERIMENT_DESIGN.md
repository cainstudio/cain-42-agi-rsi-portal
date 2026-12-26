# 07 — Confirmatory Experiment Design (GRSI)

## 1. Objective

Determine whether CAIN-42 RSI-X's recursive improvement process produces benefits **beyond ordinary additional computation** and whether any benefit survives controls, unseen tasks, and independent re-evaluation.

## 2. Primary preregistered question

For a fixed task family distribution and equal compute budget, does the RSI-X improvement process produce a successor improver whose discovered mechanisms outperform the baseline and compute-matched controls on held-out unseen tasks, with preregistered statistical confidence?

## 3. Arms (minimum)

| Arm | Description | Purpose |
|---|---|---|
| A0 Original baseline | Frozen G0 mechanism+policy | Baseline |
| A1 Improved RSI-X | Full governed RSI-X loop under test | Treatment |
| A2 Compute-matched random search | Random candidate generation, same total eval/candidate budget | Controls for "just search more" |
| A3 Compute-matched fixed-policy search | Same search budget, no self-modification | Controls for policy mutation value |
| A4 Frozen optimizer | G0 policy frozen across generations | Controls for second-order effect |
| A5 No-learning control | No adaptation from prior outcomes | Controls for selector learning |
| A6 Additional-compute control | Baseline given extra budget equal to A1 overhead | Controls for compute accounting |
| A7 Alternative candidate-generation strategy | Different generator (e.g. mutation-only vs invention-heavy) | Controls for generator choice |
| A8 Inheritance-disabled control | Each generation starts from G0 state | Tests inheritance contribution |
| A9 Recursion-disabled after G1 | One improvement step only | Tests repeated recursion value |
| A10 Human-designed improvement baseline | Human-selected policy/candidate within same budget (feasible subset) | Practical anchor |

## 4. Primary endpoint (frozen before confirmatory run)

- `sealed_mean_quality_delta_vs_A0` on unseen held-out suite, per preregistered aggregation.
- Minimum practically meaningful effect (SESOI): **+0.02 absolute mean quality** over A0 on sealed unseen suite (proposal; must be frozen before confirmatory run). 
- Success criterion: A1 lower 95% bootstrap CI bound > 0 and > A2/A3/A4/A6 by preregistered margin; no critical regression.

## 5. Secondary endpoints

- Policy discovery yield delta (L2).
- Transfer score on unseen task family.
- Regression count/rate.
- Candidate efficiency (quality gain per evaluation).
- Diversity metric (unique accepted mechanism signatures).
- Adoption rejection rate.
- Security/gate failures.

## 6. Freeze requirements (before confirmatory execution)

1. Freeze protocol hash, code commit, task generators, seeds, budgets.
2. Freeze primary/secondary endpoints and SESOI.
3. Freeze sample size/power calculation.
4. Freeze exclusion/missing-data rules.
5. Freeze multiple-comparison correction.
6. Separate dev/tuning from confirmatory held-out evaluation.
7. Blind evaluation where feasible.
8. Independent custodian holds confirmatory labels/tasks.
9. Record every deviation.
10. No primary endpoint changes after seeing results.

## 7. Execution status

**NOT RUN.** No confirmatory experiment was launched in this mission. Existing Campaign 2/3 are developmental/pilot evidence; Campaign 3 is explicitly inconclusive/not supported for second-order claim.
