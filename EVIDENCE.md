# Evidence for CAIN-42

Recalculate the published numbers, without an account:

```bash
git clone https://github.com/cainstudio/cain-42-public-evidence
cd cain-42-public-evidence
python3 -I check.py
```

This shows that the numbers follow from the published tables. It does not show how the tables came about: the engine is not public, so nobody outside can repeat a whole run yet.

## Results, also the bad ones
| Test | Result |
|---|---|
| Learned search against the original, equal computing | **Better:** +0.0186 on known kinds of tasks (+0.0139 to +0.0233), +0.0146 on new kinds (+0.0104 to +0.0187). |
| Learned search against the original with twice the computing | **Worse:** -0.0084 on known kinds, -0.0051 on new kinds. More computing still helps more than learning. |
| Recursive against a fixed improver, 16 lineages | **Not shown:** +0.0018 (-0.0008 to +0.0044). |
| First engine on a third kind of tasks | **Probably worse:** -0.0141 (-0.0257 to -0.0025). Corrected for the number of comparisons, the range reaches +0.0002. |
| Five generations, one search | **Mixed:** 0.497 at the start, 0.660 in generation 4, 0.616 in generation 5. |

Scores run from 0 to 1. All tasks are synthetic and made by CAIN. The campaigns were exploratory, and the ranges are not corrected for the number of comparisons. Source for all rows: [public evidence](https://github.com/cainstudio/cain-42-public-evidence).

## The loop, step by step
| Step | State | Remark |
|---|---|---|
| Find a question | PARTLY | people and AI sessions choose it |
| Propose a change | BUILT | the engine writes it |
| Approve it | PARTLY | signed; on the same machine as the engine, and not in the main version |
| Run it within limits | BUILT | fixed budget |
| Examine it on new tasks | PARTLY | 5 improvements had an exam, 10 stored search memories had none |
| Check it independently | PLANNED | only inside the project so far |
| Adopt or refuse | PARTLY | 5 examined candidates were not adopted; the ledger holds no decision for them |
| Record the generation | BUILT | chained ledger with a witness |
| Start the next round from it | BUILT | longest line of programs that passed an exam: 3 |

- **BUILT**: code and tests exist
- **PARTLY**: some of it exists, the gap is named
- **PLANNED**: nothing usable exists in the main version or in public yet

## Known problems
- Nobody outside has repeated a run.
- Approver, witness and engine run on one machine under one owner. In the recorded runs a program signed every approval automatically.
- The main version can start a run without approval; the check exists on branches only.
- All results come from tasks we made ourselves; there is no result on an outside benchmark.
- The same AI model writes and checks most of the work.
- Similar public systems exist, some of them earlier. We claim neither first nor only.

## Prove us wrong
Recalculate a table, look for a mistake in `check.py`, or name a system that did this earlier. Please open an issue in the [evidence repository](https://github.com/cainstudio/cain-42-public-evidence).

---
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED. Independent external replications: 0.

Made from `registry.json`, state of 2026-12-27.
