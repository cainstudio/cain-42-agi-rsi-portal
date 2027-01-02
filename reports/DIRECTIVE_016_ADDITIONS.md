# MASTER DIRECTIVE 016 — Homepage Additions

Scope: additive-only gaps on top of the already-deployed Frontier Research Portal
(Directive CAIN42-WEB-2027-001). No deploy, no merge, no production change.

## What was added

1. **"What CAIN-42 Is Working On Now"** section (`#now`) — 10 active research
   priorities, each with objective, current maturity, honest label
   (ACTIVE RESEARCH / EXPERIMENTAL / LOCALLY VALIDATED / BLOCKED /
   AWAITING REPLICATION / PLANNED), latest evidence, remaining blocker, next
   measurable experiment, and acceptance criteria.
2. **"Current Research and Experimental Results"** section (`#results`) —
   Directive 007–014 status table, the Directive 007 five-generation toy-harness
   figures, the CAIN Vertical Slice B0–B4 makespan table, the GVO-001→004 lineage,
   the VIVI version history, and the Scan 24 boundary.
3. Navigation links for `#now` and `#results`.

## Evidence-status decision (authorized)

The following figures were supplied by the directive but have **no located public
raw artifact** (verified via GitHub code search and local workspace search):

- D007 toy-harness means (G=0.883616, B=0.762750, E=0.888295, H=0.485447),
  G trajectory, last-minus-first G = -0.022590.
- B0–B4 vertical-slice makespan (79.20 / 65.60 / 65.60 / 67.93 / 65.60).
- GVO-004 and VIVI v3/v4/v5 (no public artifact found).

These are published **labeled `DOCUMENTED` (from the directive record)**, with the
"raw public artifact not yet located" limitation stated inline, per the site's
evidence-maturity taxonomy and the directive's "report the limitation instead of
inventing a citation" rule. None is presented as locally reproduced, independently
replicated, or a breakthrough.

## Verification

- `pytest tests/` — 9/9 passed.
- `scripts/sync_check.py` — 10/10 PASS.
- `scripts/validate_links.py` — 71/71 live HTTP OK; 803/803 catalog URLs valid.
- `scripts/browser_qa.py` — 0 console errors, 0 page errors, single h1, no mobile
  horizontal overflow.

## Publication status

- Branch: `2027/directive-016-working-now` (based on `2027/cain42-frontier-homepage`).
- PR opened against `main`; NOT merged; NOT deployed.
- PR #24 (D014 README) remains OPEN / UNMERGED and is not misrepresented as merged.
