# 05 — GRSI Capability and Maturity Model

## 1. Capability levels (required distinction)

| Level | Name | Operational definition | Required evidence | Controls required | Current CAIN-42 RSI-X status |
|---|---|---|---|---|---|
| L1 | First-order improvement | A task-solving component performs better on a defined task under preregistered evaluation. | Paired/controlled task scores, fixed seeds/suite, artifacted results, reproducible run. | Baseline, same budget, held-out/sealed eval, regression checks. | **PARTIAL / LOCALLY EVIDENCED (synthetic only).** G0->G1/G5/G10 sealed mean quality improved in reported synthetic suite; C2/C3 showed dev gains but confirmatory/controls limited. |
| L2 | Improvement of the improvement process | The method that discovers/generates/evaluates/selects candidates becomes measurably better at producing improvements under equal compute. | Meta-evaluation showing higher discovery yield/quality of found candidates vs frozen/alternative improver, equal budget, held-out tasks, CI excluding 0 by prereg rule. | Frozen optimizer, random search, compute-matched fixed policy, no-learning, changed-seed generalization. | **NOT SUPPORTED.** Campaign 2/3: confirmatory CIs include 0; Campaign 3 selected policy within random-policy range. |
| L3 | Generational improvement | An independently evaluated and approved improvement transfers into a successor generation and retains benefit on previously unseen tasks. | Signed/verified lineage, inheritance contract, adoption gate, unseen-task re-eval, rollback/regression checks. | Inheritance-disabled control, fresh environment, unseen task family, independent verification. | **NOT ESTABLISHED.** In-process inheritance exists (G0-G5 snapshots, config lineage) but no signed adoption authority, no independent evaluation, transfer is synthetic only. |
| L4 | Recursive improvement of the improvement process | The system improves its own improvement process and that improvement persists and yields further measurable benefits over repeated generations. | >=2 successive generations with accepted L2 gains, causal inheritance evidence, retention on unseen tasks, independent replication, governance/audit trail. | All L2/L3 controls plus repeated-generation ablation, evaluator-change robustness, adversarial tests. | **NOT ESTABLISHED.** No accepted L2 gain; no repeated successful second-order generations. |

## 2. Hard rules

- Never award a higher maturity level based on lower-level evidence.
- Passing tests != security certification.
- Recursive execution != recursive self-improvement.
- Local reproducibility != independent external replication.
- More compute != better improvement process.

## 3. Maturity states used

`NOT_STARTED`, `IN_PROGRESS`, `BLOCKED`, `PARTIAL`, `LOCALLY_VERIFIED`, `INDEPENDENTLY_VERIFIED`, `ACCEPTED`.

## 4. Current maturity summary (defensible)

| Dimension | Status | Why not higher |
|---|---|---|
| Baseline/observability | LOCALLY_VERIFIED | Artifacts/verifiers exist; not independently reproduced. |
| First-order synthetic improvement | PARTIAL | Gains reported; confirmatory rigor/real-task generalization limited. |
| Second-order improvement | NOT SUPPORTED | Negative/inconclusive Campaign 2/3 evidence. |
| Generational inheritance | PARTIAL | In-process lineage exists; no verified signed adoption/inheritance gate. |
| Governance enforcement | PARTIAL | 68 local governance tests pass; not universal across all execution paths; no external approver/witness. |
| Evidence integrity | PARTIAL | Local hash/sign/ledger controls tested; admin rollback/freshness/independent witness unresolved. |
| Independent replication | NOT_STARTED/NOT ESTABLISHED | 0 documented. |
| Full GRSI / sustained compounding | NOT ESTABLISHED | No L2/L3/L4 closure evidence. |

**Highest defensible overall claim:** CAIN-42 RSI-X is an **experimental, locally verified research harness with bounded first-order synthetic improvement evidence and partial local governance controls**. It is **not** a demonstrated sustained GRSI system.
