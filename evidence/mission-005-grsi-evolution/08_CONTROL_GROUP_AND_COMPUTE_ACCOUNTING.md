# 08 — Control Group and Compute Accounting

## 1. Control matrix

| Control | What matches | What differs | Confound addressed |
|---|---|---|---|
| A0 Baseline | Task suite family | No improvement loop | Absolute baseline |
| A2 Random search | Candidate count, eval budget, seeds, hardware | No adaptive policy/inheritance | "Search got lucky" |
| A3 Fixed policy | Budget, generator family, evals | No self-modification | Value of L2 mutation |
| A4 Frozen optimizer | Budget, generations | Policy frozen | Value of meta-learning |
| A5 No-learning | Budget | Selector has no feedback | Value of adaptation |
| A6 Extra compute baseline | Total wall-clock/evals | Baseline gets equivalent extra compute | "More compute" explanation |
| A8 Inheritance disabled | Budget, search | No parent transfer | Value of inheritance |
| A9 Recursion disabled after G1 | Budget matched over horizon | Single-step only | Value of repeated recursion |
| A10 Human-designed | Budget | Human chooses policy/candidate | Practical relevance |

## 2. Required accounting fields (per run)

- `run_id`, `arm`, `generation_id`, `parent_generation_id`
- `source_repo`, `source_commit`, `git_tree`, `dirty_state`
- `random_seed`, `discovery_seeds`, `task_suite_hashes`
- `candidate_count`, `invention_count`, `evaluation_count`, `oracle_calls`
- `wall_clock_seconds`, `cpu_user_seconds`, `cpu_system_seconds`, `peak_rss_bytes`
- `gpu_utilization` (if any; else N/A)
- `hardware_fingerprint`, `os`, `python_version`
- `config_hash`, `policy_hash`, `mechanism_hash`
- `pass/fail/error counts`, `retry_count`
- `preregistration_hash`, `deviation_log`

## 3. Current state in RSI-X

`run_rsix.py` records seeds, candidate counts, selected scores, and some config. It does **not** record full compute accounting (wall-clock/CPU/RSS/GPU/oracle totals) in a standardized manifest. Campaign artifacts include some metadata but not a complete compute ledger.

## 4. Gap

**BLOCKED/PARTIAL.** A confirmatory claim cannot be accepted until compute accounting is complete and equal-compute controls are audited.
