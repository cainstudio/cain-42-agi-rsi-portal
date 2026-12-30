# FIRME AI Corporation for investors

**Building the governance infrastructure for recursive self-improvement.**

CAIN-42 is an experimental research platform for governed recursive self-improvement, by FIRME AI Corporation. AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED. Independent external replications: 0.

## The problem
AI agents act more and more on their own. Whoever uses them needs to know who allowed an action, what it changed, and whether the record is true. That is harder still when a system improves itself.

## What we build
A system in which no improvement is adopted without a signed approval, and in which failures stay on record.

| Part | State | What it is |
|---|---|---|
| [RSI-X](https://github.com/cainstudio/cain-42-public-evidence) | EXPERIMENTAL | The closed research loop. Results are public, the engine is private. |
| Governance core | IN DEVELOPMENT | Signed approvals and a ledger. Works inside RSI-X on development branches, not in the main version. |
| F-GRGS | IN DEVELOPMENT | Draft rules and a checking program for governed loops, with certificates that can be withdrawn. No outside review; our own run reaches no level yet. |
| F-GRGB | PROPOSED | A benchmark that others can run too. |
| [Governance attack suite](https://github.com/cainstudio/cain42-governance-attack-suite) | IMPLEMENTED | Tests that try to get around a small default-deny runner. Not the product MCPGate; no outside review. |
| Research intelligence | IN DEVELOPMENT | Looks for new papers and repositories. Reports only, starts nothing. |
| [FALSEWORK](https://github.com/cainstudio/cain42-falsework) | IMPLEMENTED | Finds tests that always pass and prove nothing. |
| [PROOFLOOP](https://github.com/cainstudio/cain42-proofloop) | IMPLEMENTED | Shows that a fix works: test fails before, passes after. |
| [Flight Recorder](https://github.com/cainstudio/cain42-flight-recorder) | IMPLEMENTED | Records and compares runs of AI agents. |
| [Governed Memory](https://github.com/cainstudio/cain42-governed-memory) | IMPLEMENTED | Memory for agents with a checkable history. |
| [Quorum Audit](https://github.com/cainstudio/cain42-quorum-audit) | IMPLEMENTED | Approval decisions by several parties. |
| [MCPGate](https://mcpgate.online/) | EXPERIMENTAL | Execution control for AI agents. Public beta by its own words, prices are listed. Code private; not connected to RSI-X. |
| [ClawX](https://clawx.click/) | EXPERIMENTAL | Public register of evidence files. Beta by its own words. Not connected to RSI-X. |
| [AETHER-33](https://github.com/cainstudio/cain-42-aether33-memory) | EXPERIMENTAL | Memory service for agents. Code private; not connected to RSI-X. |

- **IMPLEMENTED**: public code whose tests pass, run by us on 27 December 2026
- **EXPERIMENTAL**: runs in our own tests, not a product
- **IN DEVELOPMENT**: unfinished
- **PROPOSED**: an idea, nothing usable yet

## Milestones
| Milestone | State | Remark |
|---|---|---|
| Closed loop with signed approvals | PARTLY | two runs recorded; outsiders cannot repeat them yet |
| Approval required in the main version | PLANNED | not in the main version; built on a branch, review not passed |
| Improver that gets better at improving | PLANNED | test frozen, waits for the owner's signature |
| Level checker (F-GRGS) | PARTLY | draft with tests, no outside review |
| Comparable benchmark (F-GRGB) | PLANNED | not started |
| First outside system governed | PLANNED | not started |
| First repetition by outsiders | PLANNED | 0 so far |

- **BUILT**: code and tests exist
- **PARTLY**: some of it exists, the gap is named
- **PLANNED**: nothing usable exists in the main version or in public yet

## Business today
| | |
|---|---|
| Offers | MCPGate and ClawX are in public beta; a price list from $19.75 is on the website |
| Customers | none documented in our records |
| Revenue | none documented in our records |
| Partnerships | none documented in our records |

Possible markets, not yet tested with customers: approval and limits for AI agents, evidence for audits, checks of self-improving systems.

## Why this could last
Records over a long time, blind tests of our own checkers and rules that others can run are hard to copy quickly. **Today that is a plan, not an advantage we have shown.** It needs outside users and outside reviewers.

## Risks
- Nobody outside has repeated a run.
- Approver, witness and engine run on one machine under one owner. In the recorded runs a program signed every approval automatically.
- The main version can start a run without approval; the check exists on branches only.
- All results come from tasks we made ourselves; there is no result on an outside benchmark.
- The same AI model writes and checks most of the work.
- Similar public systems exist, some of them earlier. We claim neither first nor only.

## Audit
**An outside AI auditor ran CAIN-42's public evidence again, and the published numbers hold.** In [Scan 22](https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-22-30-december-2026) on December 30, 2026, Grokbot, an external AI auditor commissioned by us, gave a PASS to 4 of 7 areas: the open-core tools, the evidence checks with the KSR records and studies, the integrity of the files, and the live pages. Overall verdict: **QUALIFIED**, not a PASS, because some of our pages misquoted the audit before it, some still named an older one, our defect register called this corrected, and we pushed changes while the audit was running. In Scan 17 the auditor's own run with fresh seeds had confirmed the five-generation result: handing on what was learned helps, in one made-up world. Recursive self-improvement is not shown, and the engine, approval gate and firewall are private, so they were not tested. Library security and the overall release are not certified. Earlier certificates apply only to the releases audited at the time. RSI: experimental. AGI: not established. **Signed verifications: 3** (Amanda, paid review; Darla Brown, [signed engine run](https://zenodo.org/records/25246277), run output not public; Grokbot, commissioned AI audit). These checks were paid, commissioned or self-declared as unaffiliated, so none of them counts as an independent scientific replication (Class E): that is open; the auditor counts 0. On record is one external reproduction (Class D): KSR-81R, signed by Darla Brown on December 15, 2026, 14 of 14 primary results, independence self-declared.

## Check it yourself
```bash
git clone https://github.com/cainstudio/cain-42-public-evidence
cd cain-42-public-evidence
python3 -I check.py
```
What is behind each number: [evidence page](EVIDENCE.md).

---
AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED. Independent external replications: 0.

Made from `registry.json`, state of 2026-12-27.
