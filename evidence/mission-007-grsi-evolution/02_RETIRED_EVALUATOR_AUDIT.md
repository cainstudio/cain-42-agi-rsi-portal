# 02 — Retired Evaluator Audit

## Target
`improver/evaluation_engine/evaluator.py` (RSI-X 1057006). README states: "Old evaluator retired. UNSAFE_FOR_CONFIRMATORY_USE: credits candidates that observed nothing, and candidates can read its labels."

## Public/used functions (code-inspected)
- `make_task`, `make_task_suite`, `make_transfer_task_suite`, `Oracle.pull`, `solve_task`, `evaluate_mechanism`, `evaluate_policy` (and internal `_run_param_mechanism` / `_run_program_mechanism`).

## Known callers/imports (grep, repo 4f4)
- `run_rsix.py` (evaluate_mechanism/evaluate_policy/make_task_suite/solve_task/make_task)
- `run_campaign2.py`, `run_campaign3.py`, `run_campaign4_dev_pilot.py`
- `experiments/campaign4b/run_campaign4b_dev.py`, `run_campaign4b_dev_pilot_instrumented.py`
- `experiments/campaign4c/run_campaign4c_dev.py`
- `experiments/baseline_snapshot/code/run_rsix.py`
- `tests/independent_eval/scenarios.py` (evaluate_mechanism/make_task_suite)
- `independent_eval/custodian.py` (imports `make_task` from staged copy name)
- `independent_eval/deployment.py` (copies evaluator.py to sandbox code path)

## Risk classification
- Governed/confirmatory use: MUST BE BLOCKED (contamination/leakage risk).
- Exploratory/legacy local experiments: may remain available with explicit mode.
- Direct library calls: previously unblocked.

## Gap before fix
No runtime mode guard; any direct import/call could use retired evaluator regardless of governed/confirmatory intent.
