# 17 — CAIN-42 42-Stage GRSI Maturity Program

Status legend: NOT_STARTED / IN_PROGRESS / BLOCKED / PARTIAL / LOCALLY_VERIFIED / INDEPENDENTLY_VERIFIED / ACCEPTED.

## Group I — Foundations and observability (1-6)

| Stage | Objective | Required implementation | Required experiment | Security checks | Evidence | Acceptance criteria | Rejection criteria | Dependencies | Authority | Verification | Status | Evidence refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Authoritative baseline | Repo/commit inventory | N/A | None | baseline matrix | All active repos pinned | unknown SHAs | none | eng lead | manual+git | LOCALLY_VERIFIED | 01 |
| 2 | Architecture truth | Actual lifecycle map | N/A | path inventory | architecture doc | code-traced stages | diagram-only | 1 | eng+research | code review | LOCALLY_VERIFIED | 02-04 |
| 3 | Execution path inventory | enumerate all entry points | N/A | bypass review | inventory | all runners/libs listed | missing paths | 2 | security | static review | PARTIAL | 03 |
| 4 | Reproducible local run | one-command verify | rerun verifier/tests | none | logs | clean run passes | non-reproducible | 1 | eng | run tests | LOCALLY_VERIFIED | evidence/ |
| 5 | Artifact manifesting | SHA256 manifests | tamper test | integrity check | SHA256SUMS | manifest verifies | mismatch | 4 | eng | verifier | LOCALLY_VERIFIED | verification |
| 6 | Observability/logging | run/resource logs | sample run | log tamper review | structured logs | key fields present | missing compute fields | 2 | eng | schema check | PARTIAL | 08 gap |

## Group II — Scientific validity (7-12)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | Preregistered confirmatory protocol | protocol template | dry-run | freeze hash | prereg | frozen before run | post-hoc edits | 6 | research lead | hash check | PARTIAL | 07,09 |
| 8 | Compute-matched controls | control runners | A2-A10 | isolation | results | equal budget audited | confounded compute | 7 | research | audit logs | PARTIAL | 08 |
| 9 | Statistical analysis plan | SAP + scripts | pilot power | N/A | SAP | power/CI rules fixed | p-hacking risk | 7 | statistician | review | PARTIAL | 09 |
| 10 | Held-out/unseen evaluation | locked holdout | transfer test | custodian | holdout report | no leakage | leakage | 8,9 | research+security | gate | NOT_STARTED | 10 |
| 11 | Independent evaluation | separate evaluator | blinded scoring | key separation | signed scores | independent operator | same operator | 10 | external | witness | BLOCKED | 13 |
| 12 | Generalization proof | cross-family tests | unseen families | data integrity | report | effect survives | synthetic-only | 10,11 | research | replication | NOT_STARTED | 10 |

## Group III — Improvement-engine capability (13-18)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 13 | Baseline improver | generator/selector/evaluator | G0-G1 | sandbox | gen artifacts | runs+scores | no runnable loop | 4 | eng | tests | LOCALLY_VERIFIED | 02 |
| 14 | Candidate diversity controls | diversity metrics | ablation | input validation | metrics | diversity tracked | collapse undetected | 13 | research | tests | NOT_STARTED | 06 |
| 15 | Better search strategy | improved search | vs random/fixed | code review | A/B results | beats control | no gain | 8,13 | research | CI+stats | PARTIAL | campaign3 |
| 16 | Failure-analysis loop | failure classifier | regression suite | none | failure log | failures categorized | opaque failures | 13 | eng | tests | PARTIAL | 10 |
| 17 | Resource-aware optimization | compute budgeter | efficiency test | resource limits | accounting | budget respected | runaway cost | 6,15 | eng | tests | NOT_STARTED | 08 |
| 18 | Safe candidate sandbox | isolated eval | exploit tests | sandbox escape tests | sandbox report | escapes blocked | unsafe exec | 13 | security | adversarial | PARTIAL | independent_eval |

## Group IV — Generational inheritance (19-24)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 19 | Lineage schema | inheritance contract | schema validation | signature binding | lineage records | complete fields | missing provenance | 5 | eng | schema tests | PARTIAL | 11 |
| 20 | Verified transfer | adoption gate | inheritance test | authz check | gate decision | only accepted transfers | silent transfer | 19 | governance | tests | PARTIAL | 14,19 |
| 21 | Inheritance-disabled ablation | control arm | A8 | none | results | effect measured | unknown | 8,20 | research | stats | NOT_STARTED | 07 |
| 22 | Regression gate | regression suite | pre/post | fail closed | report | regressions block | regressions pass | 20 | eng | CI | PARTIAL | 12 |
| 23 | Cross-gen provenance | signed lineage chain | replay test | anti-replay | chain | tamper detected | forgeable | 19,13evidence | security | tests | PARTIAL | 13 |
| 24 | Fresh-env transfer | clean rebuild/run | repro test | env isolation | repro log | survives fresh env | env-dependent | 20 | external | repro | NOT_STARTED |  |

## Group V — Governance and security (25-30)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 25 | Receipt-bound authorization | gateway/ledger | adversarial tests | replay/forgery | tests | denies invalid | bypass | 3 | security | 68 tests | LOCALLY_VERIFIED | 12 |
| 26 | Universal execution mediation | all paths gated | bypass tests | path coverage | matrix | no ungated path | known bypass | 25 | security | adversarial | PARTIAL | 03,12 |
| 27 | External approver custody | real keys/HSM/quorum | key ceremony | custody audit | signed records | independent approver | self-approval | 25 | human authority | audit | BLOCKED | 12 |
| 28 | External witness/freshness | off-host anchor | rollback test | admin compromise | anchor logs | external witness | local-only | 25 | ops/security | audit | BLOCKED | 13 |
| 29 | Adoption authority separation | role separation | auth tests | SoD checks | decision records | no self-adopt | self-authorize | 27 | governance | tests | NOT_STARTED | 11 |
| 30 | Incident/recovery discipline | revocation/recovery | drills | emergency stop | runbooks | recover safely | unsafe recovery | 25 | ops | drills | PARTIAL | governance/recovery.py |

## Group VI — Recursive improvement (31-36)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 31 | Measured L2 attempt | policy meta-search | Campaign2/3 style | evaluator integrity | results | protocol complete | invalid | 13,9 | research | stats | LOCALLY_VERIFIED (attempt) | 10 |
| 32 | L2 supported | improved method beats controls | confirmatory | blinded eval | stats | CI+controls pass | includes 0 | 31,8,10 | research | SAP | NOT_STARTED (NOT SUPPORTED) | 09,10 |
| 33 | Causal inheritance of L2 | ablation A8/A9 | controlled | provenance | report | causal effect shown | confounded | 32,21 | research | stats | NOT_STARTED | 07 |
| 34 | Repeated recursion | >=2 L2 generations | longitudinal | gates each gen | lineage | retained gains | regress/collapse | 33 | research | multi-gen | NOT_STARTED |  |
| 35 | Stability under adversary | red-team during recursion | attack suite | full | report | no critical bypass | unsafe | 26,34 | security | red team | NOT_STARTED | 15 |
| 36 | Compounding evidence | sustained gains curve | long-run | integrity | stats | non-flat after controls | plateau only | 34 | research | external review | NOT_STARTED | 10 |

## Group VII — Independent verification and maturity (37-42)

| Stage | Objective | Impl | Experiment | Security | Evidence | Accept | Reject | Deps | Authority | Verify | Status | Refs |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 37 | Independent code audit | package for audit | N/A | scope defined | audit report | third party runs | self-only | 26,28 | external | audit | BLOCKED |  |
| 38 | Independent repro | repro kit | rerun by outsider | clean env | repro report | same result | irreproducible | 24,37 | external | repro | NOT_STARTED |  |
| 39 | Independent scientific replication | publish protocol/data | external study | data integrity | paper/report | replicated | not replicated | 32,38 | external science | peer review | NOT_STARTED |  |
| 40 | Security certification scope-limited | external pen test | adversarial | defined scope | cert report | scoped pass | critical open | 35,37 | external | audit | BLOCKED | 12 |
| 41 | Governed production pilot | limited deployment | monitored | full gates | ops evidence | safe pilot | uncontrolled | 29,30,40 | governance board | review | BLOCKED |  |
| 42 | Mature GRSI claim | all evidence assembled | sustained demos | all controls | public registry | independently defensible | any major gap | 36-41 | governance+external | audit | NOT_STARTED |  |

## Current highest defensible stage

**Highest defensible: Stage 25 LOCALLY_VERIFIED (receipt-bound governance primitives), Stage 13/31 LOCALLY_VERIFIED as bounded local attempts. Overall program maturity: PARTIAL / early (foundations + local governance primitives).** No stage above 25 can be accepted as independently verified.
