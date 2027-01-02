# HOMEPAGE CLAIMS AUDIT

Directive CAIN42-WEB-2027-001 · 2027-01-02. Approval status for all rows: **PENDING OWNER REVIEW** (agent-prepared; nothing approved or deployed). Sources were read from public GitHub at the commits/dates noted; the private VIVI v2 and FALSEWORK v2 Jan 2 reports were **not located in any accessible workspace** and are cited from the directive text only (see Limitations).

| # | Exact public wording (short) | Supporting artifact | Repository | Commit / pin | Experiment date | Maturity | Verification procedure | Limitations | Approval |
|---|---|---|---|---|---|---|---|---|---|
| 1 | CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION. | IDENTITY.md | cain-42-public-evidence | main @ 7159e3b3 | 2026-12-31 | DOCUMENTED | Read file | Identity statement, not a result | PENDING |
| 2 | AGI NOT ESTABLISHED; RSI EXPERIMENTAL; sustained 2nd-order RSI NOT ESTABLISHED; Class E 0 completed | README.md status line | cain-42-public-evidence | 7159e3b3 | 2027-01-01 | DOCUMENTED | Read file | Canonical status per directive | PENDING |
| 3 | Stored knowledge beat none in 60/60 lineages, +0.0435 (0.0414–0.0457) | IDENTITY.md / improver-of-improvers-planned-2026-12-31 | cain-42-public-evidence | 7159e3b3 | 2026-12-31 | LOCALLY_REPRODUCED (claimed internal; not re-run by me) | python3 -I check.py in repo | Internal synthetic tasks; first-order only | PENDING |
| 4 | E172 one-step +0.067 (39/40), zero on unseen wording | README of cainstudio profile; SECOND_ORDER.md | cain-42-e150-174-evidence | HEAD bundle | 2026-11-24 | DOCUMENTED | python3 -I second-order-audit-2026-12-29/recalc_e172.py | One step only; superseded as general claim by later negatives | PENDING |
| 5 | 60-lineage improver vs fixed reuse +0.0002 (−0.0001..+0.0005): not shown | README.md 'New on 31 December' | cain-42-public-evidence | 7159e3b3 | 2026-12-31 | DOCUMENTED | Repo checker | Internal | PENDING |
| 6 | VIVI v2 stalled at I2; regressed on both unseen families | Directive text (Jan 2 report) | none public | n/a | 2027-01-02 | UNVERIFIED BY AGENT | Report not found locally | Cannot verify; no numeric values displayed. OWNER MUST SUPPLY REPORT | PENDING |
| 7 | GVO-002: 720 runs, 23,040 calls; archive regret 0.103 vs frozen 0.327; CAIN arm NOT RUN | reports/GVO-002_RESULTS.md | firme-gvo | 805d6133 (gvo/002-platform-publication) | 2027-01-02 | LOCALLY_REPRODUCED | Read report; repo procedure verification/README.md | Synthetic; exploratory; no OSS license | PENDING |
| 8 | SA/Tabu beat frozen SPT in job-shop study | Directive text | firme-gvo (not found in public files) | n/a | n/a | UNVERIFIED BY AGENT | Not located in public branch | Shown only as directive-reported; no numbers displayed | PENDING |
| 9 | FALSEWORK v2: 14/14, 14/16, 0/12 FP, 2 blind spots | Directive text (Jan 2 report) | none public | n/a | 2027-01-02 | UNVERIFIED BY AGENT | Report not located | Separate from open-core v0.1; owner must supply report | PENDING |
| 10 | FALSEWORK live eval 9/13 fake caught, 0/13 honest flagged | README | cain-42-falsework-live-eval | main | 2026-12-04 | DOCUMENTED | Repo scripts | 26 team-authored samples | PENDING |
| 11 | Scan 24 PASS 7/7, 386/386, 37/37, 79 packages, narrowed scope, owner-commissioned | README 'External audit, Scan 24' | cain-42-public-evidence | 7159e3b3 | 2027-01-01 | DOCUMENTED (auditor-reported) | Attestation archive not included; not repeated by me | Not certification or replication | PENDING |
| 12 | Directive 004/005 Level 3, shared administrator | evidence/2027-01-01-research-and-engineering.md | cain-42-public-evidence | ae943e11 / 9c38976d | 2027-01-01 | LOCALLY_REPRODUCED (per report) | Repo fixture verify commands | Level 4 not established | PENDING |
| 13 | D016–D021 all gates failed | research/d016-d021/README.md | cain-42-public-evidence | d7cd74b8 | 2027-01-01 | LOCALLY_REPRODUCED | sha256sum -c; python3 verify_public.py | Synthetic typed expressions | PENDING |
| 14 | D230/D231/D233 results incl. D233 p=0.0625, Holm 0.25 | evidence/2027-01-01-research-and-engineering.md | cain-42-public-evidence | 488458870c27 | 2027-01-01 | DOCUMENTED | Source not public; integrity only | Not significant | PENDING |
| 15 | CAIN-EVOL D8-PRE-R1 non-executing; D6/D7-R1 blocked | r1/FINAL_REPORT.md | cain-42-evol-architecture-evidence | 8682c912 | 2027-01-01 | LOCALLY_REPRODUCED | scripts/verify_r1.py | No OSS license | PENDING |
| 16 | Class D KSR-81R rerun (Darla Brown), self-declared independence | Zenodo 10.5281/zenodo.25246277 | external | n/a | 2026-12-15 | INDEPENDENTLY_REPRODUCED (Class D, self-declared) | Read record | Raw output not public; KSR-81R shows no 2nd-order gain at equal compute | PENDING |

## Limitations of this audit
- I did not re-run any study; maturity labels restate repository-reported maturity.
- Rows marked UNVERIFIED BY AGENT have no public artifact available to me; the site states them only qualitatively.
