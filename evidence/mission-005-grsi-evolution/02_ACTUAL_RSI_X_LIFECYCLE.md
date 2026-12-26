# 02 — Actual RSI-X Lifecycle (Reconstructed from Source)

**Source inspected:** `/root/cain-42-rsi-x-4f4` @ `1057006f4bf1237e9fd7ea38a3d9f41a52fc9763` (branch `stage19-full-rsi-closure-2026-12-22`)

## 1. Actual end-to-end lifecycle (as implemented)

This is the lifecycle implemented by `run_rsix.py` (656 lines) for the G0-G5 synthetic harness. It is **not** the full conceptual 20-stage GRSI lifecycle.

| Stage | Conceptual target | Actual implementation | Evidence | Status |
|---|---|---|---|---|
| 1. Observe performance | Monitor system performance | `evaluate_mechanism()` scores mechanisms on deterministic synthetic task suites (`dev/hold/sealed`) per seed. | `run_rsix.py`, `improver/evaluation_engine/evaluator.py` | PARTIAL (synthetic only) |
| 2. Identify limitations | Diagnose weaknesses | Implicit: delta vs incumbent/parent on sealed/hold metrics; plateau diagnosed in campaign reports. No automated weakness classifier. | `reports/PLATEAU_DIAGNOSIS.md`, campaign reports | PARTIAL |
| 3. Discover opportunities | Search for improvement opportunities | Candidate generation + invention engine produce candidates under policy budget. | `improver/candidate_generation/generator.py`, `improver/invention_engine/invent.py` | IMPLEMENTED (bounded/synthetic) |
| 4. Form hypotheses | Explicit hypothesis objects | No explicit hypothesis object; mutation/invention is heuristic search. Policy mutations are knob perturbations. | `improver/self_modification/self_modify.py` | NOT IMPLEMENTED as explicit hypotheses |
| 5. Generate candidates | Candidate improvements | `generate_candidates()` and `invent_mechanisms()` produce param/program candidates. | `run_rsix.py` lines ~140-190, generator/invent modules | IMPLEMENTED |
| 6. Versioned proposal | Proposal artifact | Candidate JSON/code saved per generation (`candidates.json`, invented `.py/.json`). No formal proposal schema with signatures. | generation dirs `G*/candidates.json`, `G*/invented/` | PARTIAL |
| 7. Evaluate proposal | Score candidates | Dev evaluation for selection; holdout for adoption; sealed for record. `evaluate_policy()` meta-evaluates policy yield. | `run_rsix.py`, evaluator | IMPLEMENTED (local) |
| 8. Request authorization | Authorization request | Governance module exists (`governance/gateway.py`, receipts, ledger, signing) but `run_rsix.py`'s actual G0-G5 loop does **not** request signed receipts per candidate/generation adoption. It has auth-context/guard checks at entry/operation points. | `governance/*`, `run_rsix.py` guard calls | DISCONNECTED from main loop |
| 9. Verify authorization | Verify before execution | Gateway can verify receipt+ledger+anchor+trust store; real runner guard requires receipt path/env. But main experiment loop's internal actions are not individually receipt-gated. | `governance/gateway.py` | PARTIAL / DISCONNECTED |
| 10. Execute within boundary | Authorized execution | Local process executes Python directly. No OS sandbox in `run_rsix.py`; independent_eval has sandbox/executor design. | `run_rsix.py`, `independent_eval/sandbox.py` | PARTIAL |
| 11. Capture execution provenance | Provenance record | Generation config/lineage/evaluation/candidates/policy search/manifests written. Hash manifests in verification. | `G*/lineage.json`, `G*/config.json`, `verification/` | PARTIAL |
| 12. Evaluate resulting candidate | Post-execution evaluation | Holdout + sealed evaluation recorded. | `run_rsix.py` | IMPLEMENTED (synthetic) |
| 13. Independent verification | Independent verifier | Offline verifier and tamper tests exist; claim-registry verifier exists. Independent external verifier: NOT ESTABLISHED. | `verification/offline_verifier.py`, `tests/independent_eval/` | LOCALLY VERIFIED only |
| 14. Compare against controls | Controls | Random search control, frozen-policy ablation, no-inheritance-ish comparisons in code; campaign2/3 add controls. | `run_rsix.py` control sections, `experiments/campaign2/3` | PARTIAL |
| 15. Accept or reject | Decision | Mechanism adopted if holdout > incumbent holdout; policy adopted if meta-hold yield > parent. No "INCONCLUSIVE/INVALID_EXPERIMENT/BLOCKED_AUTHORIZATION" state in main loop. | `run_rsix.py` | PARTIAL (binary-ish) |
| 16. Record decision | Decision record | Manifest/evaluation/lineage JSON records adoption booleans and scores. | generation artifacts | PARTIAL |
| 17. Preserve evidence | Evidence preservation | Files written locally; SHA256SUMS; offline verifier. No external anchor/witness in runner. | `verification/SHA256SUMS.txt` | PARTIAL |
| 18. Transfer to next generation | Inheritance | Next generation starts from adopted mechanism/policy (`mech = r["mechanism"]; policy = r["policy"]`). | `run_rsix.py` | IMPLEMENTED (in-process only) |
| 19. Evaluate improvement of improvement process | Meta-improvement | G>=2 runs policy mutation search (`propose_policy_mutation`) and meta-yield evaluation (`evaluate_policy`). Campaign2/3 measured second-order effect. | `run_rsix.py`, `improver/self_modification/self_modify.py` | IMPLEMENTED but NOT SUPPORTED as confirmed improvement |
| 20. Repeat under governance | Governed recursion | Loop repeats G1-G5 in one process; not governed per-step by signed receipts. No production governed recursive deployment. | `run_rsix.py` | NOT ESTABLISHED |

## 2. What actually runs

The real executable core is a **single-process Python experiment harness**:
- Generates deterministic synthetic tasks (3 families, via evaluator).
- Evaluates param/program mechanisms by mean task quality.
- Selects candidates with adaptive selector.
- Invents grammar-synthesized mechanism programs.
- Optionally self-modifies improver policy from G2 onward by meta-yield.
- Writes generation snapshots and statistics.
- Runs random-search and frozen-policy controls.

## 3. What does not actually run as one integrated governed loop

- No end-to-end "agent proposes -> CAIN decides -> MCPGate enforces -> worker executes -> independent verifier checks -> ClawX preserves" loop in `run_rsix.py`.
- Governance primitives exist and are tested, but are not the per-action enforcement boundary for the internal G0-G5 search/adoption steps.
- ClawX evidence preservation is not wired into this runner.
- Independent evaluator (separate uid/process/host trust model) is designed in `independent_eval/` but not the evaluator used by `run_rsix.py` (which uses `improver/evaluation_engine/evaluator.py`).
- External custodian/witness/approver are not present.

## 4. Lifecycle truth statement

**A bounded recursive improvement loop exists in executable code** for synthetic mechanism discovery and modest policy self-modification. **A fully governed, independently verified, generationally transferred, second-order-proven GRSI loop does not exist.**
