# 10 — Experimental Failure and Negative Results Register

## Preserved negative/inconclusive findings (must not be erased)

| ID | Finding | Evidence | Implication |
|---|---|---|---|
| N1 | Stage 19 closure audit verdict NOT CLOSED | `stage19/STAGE19_FINAL_CLOSURE_REPORT.md` (4f4) | Full GRSI/RSI loop not demonstrated. |
| N2 | Second-order RSI NOT SUPPORTED (Campaign 2) | `experiments/campaign2/second_order_campaign2.json`; README | Policy-yield delta CI includes 0. |
| N3 | Second-order RSI NOT SUPPORTED (Campaign 3) | `experiments/campaign3/second_order_campaign3.json`; README | Improved measurement still inconclusive; selected policy within random range. |
| N4 | Measurement defect in earlier protocol | Campaign 3 report: `sel_seeds=seeds[:1]` noise-dominated | Earlier positive-looking policy signals were unreliable. |
| N5 | Sustained compounding NOT ESTABLISHED | Stage 19/CURRENT_STATUS | G1 jump then plateau/regressions; no repeated multi-generation compounding proof. |
| N6 | Transfer SYNTHETIC ONLY | transfer experiments / README | No real-world/cross-domain transfer proof. |
| N7 | Independent external replication = 0 | CURRENT_STATUS/README | No external scientific reproduction. |
| N8 | Governance receipt replay/forgery/truncation vulnerabilities reproduced | Stage 25.36 reports, tests | Real security issues existed; fixed locally but not independently reviewed. |
| N9 | Old evaluator unsafe for confirmatory use | Stage 25.36 evaluator retirement notice | Prior evaluation claims can be contaminated by evaluator weakness. |
| N10 | Pilot methodology corrected (wrong comparison) | `experiments/stage25_36/PILOT_METHODOLOGY_CORRECTION.md` | Pilot was not evidence about successor improvers. |
| N11 | Offline verifier/tamper baseline stale at Stage 19 audit point | Stage 19 closure report | Evidence-integrity process had real failure mode (later restored on 4f4). |
| N12 | No external approver key/custodian/witness | status/readme | Governance trust boundary incomplete. |

## Interpretation rule

Negative results are evidence. They block overclaiming and must be carried into public claims and release gates.
