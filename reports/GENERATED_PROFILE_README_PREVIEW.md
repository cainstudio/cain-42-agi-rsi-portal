<!-- Generated from cain-42-agi-rsi-portal/data/research-ecosystem.json (Directive CAIN42-WEB-2027-001). -->
# CAIN-42 — FIRME AI CORPORATION

**CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION.**

> We build and evaluate systems that search for improvements, investigate how their own improvement processes can improve, and preserve verifiable evidence of what works and what fails.

**Live Frontier Portal:** [https://cainstudio.online](https://cainstudio.online/) · **Evidence Dashboard:** [https://cainstudio.online/#dashboard](https://cainstudio.online/#dashboard) · **Interactive Labs:** [https://cainstudio.online/#demos](https://cainstudio.online/#demos) · **Complete Public Directory (803 Repos):** [https://cainstudio.online/#directory](https://cainstudio.online/#directory) · **Canonical Public Evidence:** [cain-42-public-evidence](https://github.com/cainstudio/cain-42-public-evidence)

---

## Canonical Scientific Status (Verified 2027-01-02)

| Dimension | Canonical Status | Disclosed Evidence Boundary |
| --- | --- | --- |
| **AGI** | **NOT ESTABLISHED** | No experimental evidence establishes artificial general intelligence. |
| **RSI** | **EXPERIMENTAL** | Bounded first-order search improvement is observed on internal synthetic benchmarks; general autonomous RSI is not established. |
| **Sustained Second-Order RSI** | **NOT ESTABLISHED** | One-step bounded second-order gain in E172 has not generalized; VIVI v2 (Jan 2, 2027) and the 60-lineage 6-generation planned test (Dec 31, 2026) were negative. |
| **Second-Order Compounding** | **NOT ESTABLISHED** | No experiment has demonstrated a multi-generation chain where each generation improves the improver on unseen task families. |
| **Class E Independent Scientific Replication** | **0 COMPLETED** | 0 unaffiliated independent scientific replications completed. Separately on record: 1 Class D signed frozen-engine rerun (Darla Brown, KSR-81R, 14/14 primary results, self-declared independence; post-correction KSR-81R shows no second-order gain at equal compute) and 1 paid offline check (Amanda). |
| **Security Certification** | **NOT CLAIMED** | Scan 24 (Jan 1, 2027) was an owner-commissioned audit of a narrowed public-evidence scope only; Directive 004/005 reached Level 3 under a shared administrator. |

`NO AUTHORIZATION → NO EXECUTION` — Every improvement must earn authorization. Every execution must leave evidence. Every generation must be verifiable.

---

## Strongest Verified Evidence & Latest Negative Findings

Positive and negative results are kept side by side. Separate benchmark families are never merged into a single score.

| Research Area | Date | Measured Outcome | Maturity | Key Limitation / Caveat | Record |
| --- | --- | --- | --- | --- | --- |
| **First-Order Solver & Stored-Knowledge Learning Gain** | `2026-12-31` | Stored knowledge beat zero-knowledge in 60/60 lineages (+0.0435 on [0,1]); code synthesis solved 21.6/34 with own library vs 15.2/34 without; earlier human-design comparison reached 97.9% vs 82.9%. | `LOCALLY_REPRODUCED` | First-order learning only on internal synthetic worlds. Unrelated carried libraries caused harm (-30/100 tasks in carried-library-2026-12-30). Not reproduced by unaffiliated researchers. | [Evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/improver-of-improvers-planned-2026-12-31) · [Portal](https://cainstudio.online/#sb-1-algo-improvement) |
| **E172 One-Step Self-Improved Process (Narrow Scope)** | `2026-11-24 (re-audited 2026-12-29)` | +0.067 on [0,1] scale (better in 39/40 campaigns); repeat +0.077 (20/20 campaigns). | `DOCUMENTED` | Nearly all gain came from 1 of 3 task wordings; 0 gain on unseen wording. One step only — NOT sustained second-order RSI. Superseded as a general claim by later negative multi-generation tests (60-lineage test & VIVI v2). Engine source private. | [Evidence](https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e172-self-improved-process-2026-11-24) · [Portal](https://cainstudio.online/#sb-2-bounded-second-order) |
| **VIVI v2 Unseen-Family Regression & 60-Lineage Null Improver Gain** | `2027-01-02` | NEGATIVE. VIVI v2 advanced parent improver I0 → I1, stalled at I2, and regressed against strong baselines on both unseen families. In the 60-lineage planned test, evolved improver vs fixed reuse was +0.0002 (no advantage). | `DOCUMENTED` | VIVI v2 is a local research artifact without a standalone public repository. Disclosed in full to prevent historical E172 results from overriding newer negative findings. | [Evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/improver-of-improvers-planned-2026-12-31) · [Portal](https://cainstudio.online/#sb-3-negative-second-order) |
| **GVO-002 Matched-Budget Exploratory Optimization & Job-Shop Study** | `2027-01-02` | Archive-guided search reduced mean normalized regret to 0.103 vs 0.327 for Frozen baseline (improvement +0.224). Job-shop study showed supported gains for Simulated Annealing and Tabu Search over frozen SPT under tested conditions. | `LOCALLY_REPRODUCED` | Synthetic benchmarks against a simple frozen baseline; exploratory, not a general optimizer winner or customer ROI. CAIN arm NOT RUN. Does NOT establish second-order RSI. Public preview grants NO open-source license. | [Evidence](https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication) · [Portal](https://cainstudio.online/#sb-4-gvo-optimization) |
| **FALSEWORK v2 Research Evaluation & Open-Core Detector Separation** | `2027-01-02` | FALSEWORK v2: 14/14 static-detectable attacks blocked, 14/16 overall adversarial cases detected, 0/12 benign false positives, 2 disclosed runtime blind spots. Separate live eval: 9/13 fake caught, 0/13 honest flagged. | `DOCUMENTED` | Does NOT guarantee zero reward hacking. Two runtime blind spots remain unresolved by static AST analysis. FALSEWORK v2 research metrics must not be conflated with the open-core v0.1 CLI. | [Evidence](https://github.com/cainstudio/cain42-falsework) · [Portal](https://cainstudio.online/#sb-5-falsework) |
| **Scan 24 Public-Evidence Audit & Directive 004/005 Level 3 Witness** | `2027-01-01` | Scan 24: PASS 7/7 with zero active defects and zero drift on narrowed public-evidence scope (5 non-blocking INFO notes S24-01..S24-05). Directive 004/005: Level 3 witness-observed completion; offline verification refused Level 4. | `CI_VERIFIED` | Owner-commissioned audit — NOT security certification, NOT release certification, NOT scientific replication. Private engines, RSI-X, prompt firewall, MCPGate, ClawX, and CAIN-EVOL were outside Scan 24 lock. D004/D005 shared one administrator; Level 4 and compromised-executor risks remain unresolved. | [Evidence](https://github.com/cainstudio/cain-42-public-evidence#external-audit-scan-24-1-january-2027) · [Portal](https://cainstudio.online/#sb-6-governance-audit) |
| **Class E Independent Scientific Replication: 0 Completed (1 Class D Engine Rerun)** | `2026-12-15 (status confirmed 2027-01-02)` | Class E independent scientific replication remains OPEN (0 completed). Darla Brown's Class D rerun confirmed KSR-81R outputs — and KSR-81R itself (after Dec 15 correction) shows NO second-order gain at equal compute. | `INDEPENDENTLY_REPRODUCED` | Darla Brown's independence is self-declared and raw run output is not public. Amanda's review was paid. Neither establishes Class E scientific replication of RSI. | [Evidence](https://github.com/cainstudio/cain-42-external-review-ledger) · [Portal](https://cainstudio.online/#sb-7-independent-reproduction) |

---

## Core Research Programs (CAIN-EVO · VIVI · GVO · RSI-X)

### CAIN-EVO — `NON-EXECUTING PROTOTYPE (D8-PRE-R1)`
- **Overview:** Typed declarative composition, authenticated synthetic quality-diversity selection, versioned improver comparisons, transactional experiment lifecycle, and evidence-linked failure/transfer analysis. Candidate code execution is explicitly disabled and blocked pending D6 and D7-R1.
- **Latest verified experiment:** D8-PRE-R1 offline verification (2027-01-01): 33/33 acceptance rows, 22 inherited + R1 unit tests, deterministic 100-candidate synthetic replay, 4 synthetic scale profiles.
- **Negative findings / blockers:** Zero candidate code executed; synthetic archive receipts are NOT empirical solver or improver evidence.; D6 trusted host isolation, D7-R1 file-level rights/provenance audit, D4/D5 execution controls, and D8 scientific evaluation all remain BLOCKED.
- **Website section:** [https://cainstudio.online/#program-cain-evo](https://cainstudio.online/#program-cain-evo)
- **Verified repositories:** [cain-42-evol-architecture-evidence](https://github.com/cainstudio/cain-42-evol-architecture-evidence)

### VIVI — `NEGATIVE SCIENTIFIC RESULT (VIVI v2)`
- **Overview:** Experimental improver-evolution program testing structured ImproverArchitecture, persistent FailureMemory, and ParetoMAPArchive across matched-budget scheduling families (including WT-PMS), adversarial vectors, and Ed25519-signed evidence.
- **Latest verified experiment:** VIVI v2 research report (2027-01-02): 7 experimental arms, 2 unseen scheduling families (including WT-PMS) at matched budget, 14 adversarial vectors, Ed25519-signed evidence. Separately, GVO-002 includes a trusted built-in gvo.vivi exploratory harness (720 runs, CAIN arm NOT RUN).
- **Negative findings / blockers:** Scientific outcome was NEGATIVE for the evolved improver on both unseen families.; Improver evolution stalled at I2 and regressed against strong baselines on unseen holdout families.; Consistent with Dec 31 60-lineage planned test where evolved improvers did not beat fixed reuse (+0.0002).
- **Website section:** [https://cainstudio.online/#program-vivi](https://cainstudio.online/#program-vivi)
- **Verified repositories:** `Local research artifact (no standalone public repo)` · [firme-gvo (gvo.vivi exploratory harness)](https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication)

### GVO (Governed Verifiable Optimization) — `OFFLINE EXPERIMENTAL PREVIEW (NON-OSS)`
- **Overview:** Toolkit for comparing optimizers against frozen baselines under matched budgets with transactional single-use authorization, independent constraint verification, and Ed25519-signed replayable evidence packs. Commercial sprint playbook is strictly separated from scientific RSI claims.
- **Latest verified experiment:** GVO-002 exploratory study (2027-01-02, commit 805d6133): 720 runs, 23,040 matched objective calls across 20 scheduling + 20 knapsack instances × 3 seeds × 6 arms. Separate deterministic job-shop study tested Simulated Annealing & Tabu Search vs frozen SPT baseline.
- **Negative findings / blockers:** CAIN-derived optimization arm was NOT AUTHORIZED / NOT RUN.; Hill climbing achieved 0.000 improvement on knapsack; random search regressed on 30% of instances.; Zero committed customers, zero measured real-world customer ROI, and remote GitHub Actions CI is not yet CI_VERIFIED.
- **Website section:** [https://cainstudio.online/#program-gvo](https://cainstudio.online/#program-gvo)
- **Verified repositories:** [firme-gvo](https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication)

### RSI-X — `EXPERIMENTAL (PRIVATE ENGINE · PUBLIC EVIDENCE)`
- **Overview:** CAIN-42's closed-loop research engine for testing generational solver improvement, improver modification, and inheritance under recorded rules. Note: no public 'cain-42-rsi-x' repository exists; the engine source is private and cain-42-public-evidence is the canonical public evidence repository.
- **Latest verified experiment:** D016–D021 synthesis series & D230–D233 verified architecture studies (2027-01-01) + 60-lineage 6-generation planned improver test (2026-12-31).
- **Negative findings / blockers:** D016–D021: all advancement gates failed on fresh held-out evaluations (e.g., D016 0/48 across 5 audit arms; D019 hybrid 2/16 vs controls 4/16; D020 p=0.0547 with arithmetic regression; D021 p=0.25).; Generation history (Dec 28): probability of further improvement decayed from 48% to 5% across generations.; KSR-81R correction (Dec 15): no second-order gain at equal compute.
- **Website section:** [https://cainstudio.online/#program-rsi-x](https://cainstudio.online/#program-rsi-x)
- **Verified repositories:** [cain-42-public-evidence](https://github.com/cainstudio/cain-42-public-evidence) · [cain42-rsi](https://github.com/cainstudio/cain42-rsi) · [cain42-rsi-claims](https://github.com/cainstudio/cain42-rsi-claims)

---

## Complete Research Program Directory (17 Programs)

| Program | Category | Current Status | Website Section | Primary Documentation |
| --- | --- | --- | --- | --- |
| **CAIN-EVO** | Evolution Architecture | `NON-EXECUTING PROTOTYPE (D8-PRE-R1)` | [Project Page](https://cainstudio.online/#program-cain-evo) | [Docs / Evidence](https://github.com/cainstudio/cain-42-evol-architecture-evidence/blob/d8pre-r1/autonomous-evolution-hardening/r1/FINAL_REPORT.md) |
| **VIVI** | Improver Evolution Research | `NEGATIVE SCIENTIFIC RESULT (VIVI v2)` | [Project Page](https://cainstudio.online/#program-vivi) | [Docs / Evidence](https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/reports/GVO-002_RESULTS.md) |
| **GVO (Governed Verifiable Optimization)** | Optimization Platform | `OFFLINE EXPERIMENTAL PREVIEW (NON-OSS)` | [Project Page](https://cainstudio.online/#program-gvo) | [Docs / Evidence](https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/reports/GVO-002_FINAL.md) |
| **RSI-X** | Core RSI Engine | `EXPERIMENTAL (PRIVATE ENGINE · PUBLIC EVIDENCE)` | [Project Page](https://cainstudio.online/#program-rsi-x) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/IDENTITY.md) |
| **CAIN-42 Generational Research** | Generational Dynamics | `PARTIAL (FIRST-ORDER LIBRARY REUSE ONLY)` | [Project Page](https://cainstudio.online/#program-generational-research) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/generation-history-2026-12-28/README.md) |
| **Algorithm Invention** | Program Synthesis | `PARTIAL (BOUNDED SYNTHETIC SYNTHESIS)` | [Project Page](https://cainstudio.online/#program-algorithm-invention) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/evidence/2027-01-01-research-and-engineering.md) |
| **Meta-Evolution** | Higher-Order RSI | `NOT ESTABLISHED IN GENERAL` | [Project Page](https://cainstudio.online/#program-meta-evolution) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/THIRD_ORDER.md) |
| **Compounding and Inheritance** | Cumulative Progress | `BOUNDED FIRST-ORDER ONLY · 2ND-ORDER NOT ESTABLISHED` | [Project Page](https://cainstudio.online/#program-compounding-and-inheritance) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/COMPOUNDING.md) |
| **Cross-Family Transfer** | Generalization | `MIXED / NEGATIVE ON UNLIKE FAMILIES` | [Project Page](https://cainstudio.online/#program-cross-family-transfer) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/tree/main/transfer-and-causes-2026-12-31) |
| **Superorganism Research** | Collective Intelligence | `RESEARCH GOAL ONLY · CAPABILITY NOT ESTABLISHED` | [Project Page](https://cainstudio.online/#program-superorganism-research) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/SUPERORGANISM_STATUS.md) |
| **FALSEWORK** | Test Integrity & Anti-Reward-Hacking | `OPEN CORE v0.1 + V2 RESEARCH REPORT` | [Project Page](https://cainstudio.online/#program-falsework) | [Docs / Evidence](https://github.com/cainstudio/cain42-falsework#readme) |
| **MCPGate** | Execution Governance | `EXPERIMENTAL · LEVEL 3 WITNESS FIXTURE` | [Project Page](https://cainstudio.online/#program-mcpgate) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence/blob/main/evidence/2027-01-01-research-and-engineering.md) |
| **ClawX** | Evidence Registry & Provenance | `TESTED PROTOTYPE (LOCAL REGISTRY)` | [Project Page](https://cainstudio.online/#program-clawx) | [Docs / Evidence](https://github.com/cainstudio/clawx#readme) |
| **PROOFLOOP** | Fix Verification | `OPEN CORE CLI` | [Project Page](https://cainstudio.online/#program-proofloop) | [Docs / Evidence](https://github.com/cainstudio/cain42-proofloop#readme) |
| **Governed Memory & AETHER-33** | Agent Memory | `OPEN CORE + EXPERIMENTAL SERVICE` | [Project Page](https://cainstudio.online/#program-governed-memory) | [Docs / Evidence](https://github.com/cainstudio/cain42-governed-memory#readme) |
| **Evidence Verification & Audit Infrastructure** | Verification & Provenance | `CANONICAL · SCAN 24 PASS 7/7 (PUBLIC SCOPE)` | [Project Page](https://cainstudio.online/#program-evidence-verification) | [Docs / Evidence](https://github.com/cainstudio/cain-42-public-evidence#external-audit-scan-24-1-january-2027) |
| **Level E & Class E Scientific Replication** | Independent Replication | `OPEN · 0 CLASS E REPLICATIONS COMPLETED` | [Project Page](https://cainstudio.online/#program-level-e-replication) | [Docs / Evidence](https://github.com/cainstudio/cain42-class-e-replication-release) |

### Complete Public GitHub Directory (803 Public Repositories)

Every accessible public repository under [`github.com/cainstudio`](https://github.com/cainstudio) has a dedicated searchable entry in the [CAIN-42 Frontier Repository Directory](https://cainstudio.online/#directory) (private repositories are strictly excluded; public visibility does not grant open-source license rights):

| Category | Public Repositories |
| --- | ---: |
| Core CAIN-42 | 127 |
| RSI and evolution | 134 |
| CAIN-EVO | 1 |
| VIVI and improver research | 1 |
| GVO and optimization | 2 |
| Benchmarks and studies | 181 |
| Generational research | 27 |
| Governance and security | 50 |
| MCPGate | 1 |
| ClawX | 1 |
| PROOFLOOP | 2 |
| FALSEWORK | 3 |
| Evidence and verification | 35 |
| Governed memory | 23 |
| Developer tools | 26 |
| Open-core products | 157 |
| Research datasets | 10 |
| Scientific replication | 15 |
| Historical and archived research | 7 |

---

## Governance & Trust Architecture

Target architecture: `Agent proposes → CAIN decides → MCPGate enforces → worker executes → independent verifier checks → ClawX preserves`.

| Stage | Component | Current Verified State | Disclosed Limit |
| --- | --- | --- | --- |
| 01 · Agent Proposes | `CAIN-42 / RSI-X / Optimizer` | `IMPLEMENTED (LOCAL)` | Candidate code execution in CAIN-EVO remains blocked; GVO accepts trusted built-ins only. |
| 02 · CAIN Decides | `CAIN Governance Core / Quorum Audit` | `IN DEVELOPMENT (LOCAL BRANCHES)` | In recorded RSI-X loops, software signed approvals automatically; Quorum Audit names are self-asserted. |
| 03 · MCPGate Enforces | `MCPGate / Default-Deny Runner` | `LEVEL 3 FIXTURE (UNCONNECTED TO RSI-X)` | Directive 004/005 used one shared administrator; compromised-executor & out-of-band risks unresolved. |
| 04 · Worker Executes | `Isolated Sandbox / Governed Runner` | `BLOCKED FOR UNTRUSTED CODE (D6)` | D6 trusted-host isolation and D2-A7/D3-A13 namespace/holdout separation remain BLOCKED. |
| 05 · Independent Verifier Checks | `PROOFLOOP / FALSEWORK / Offline Verifier` | `LOCAL VERIFIERS (NOT INDEPENDENT)` | FALSEWORK has 2 disclosed runtime blind spots; no independent external checkpoint custody yet. |
| 06 · ClawX Preserves | `ClawX Content-Addressed Registry` | `TESTED LOCAL PROTOTYPE (UNCONNECTED)` | Local SQLite prototype only; hash-chain integrity does not prove claim truthfulness. |

> **Audit Notice:** Scan 24 (January 1, 2027) was an owner-commissioned audit reporting PASS 7/7 on a narrowed 15-repository public-evidence scope (386/386 open-core tests, 37/37 isolation tests, 79 evidence packs verified). It is **not** security certification, release certification, evaluation of private engines, or Class E independent scientific replication.

---

## Open Research Questions

1. **Can the system improve its own improver?** — `NOT ESTABLISHED IN GENERAL`. E172 showed a narrow one-step gain (+0.067 on 1 of 3 wordings), but both the 60-lineage planned test (+0.0002) and VIVI v2 (stalled at I2) failed to show reliable improver improvement.
2. **Can an evolved improver generalize to unseen problem families?** — `NEGATIVE TO DATE`. E172 scored 0 on its unseen wording; VIVI v2 regressed against strong baselines on both unseen scheduling families (including WT-PMS).
3. **Can algorithm invention escape a fixed human-designed strategy catalog?** — `UNRESOLVED`. D231 P3, D233, and D016–D021 operate inside finite human-authored typed grammars; open-ended strategy discovery has not been demonstrated.
4. **Can knowledge compound without hidden compute advantages?** — `NOT ESTABLISHED`. In compounding-45-worlds, the +3.2/100 multi-round advantage dropped to 0.0 [-2.5, +2.5] when the rival received 35% more compute; in the 60-lineage test, 4× compute at gen 1 matched all later generations.
5. **Can generations inherit useful improvements without accumulating regressions?** — `PARTIAL / DECAYING`. Generation history across 3,584 generations shows improvement probability decaying from 48% to 5%; D230 G5 was rejected for regression.
6. **Can the system transfer improvements to genuinely different domains?** — `NEGATIVE ON UNLIKE DOMAINS`. Carrying a library to an unrelated world caused -30/100 harm; D230 selective filtering still saw 29.2% negative transfer across 12 domains.
7. **Can the governance layer enforce authorization across independent hosts?** — `BLOCKED AT LEVEL 3`. Directive 004/005 shared one administrator; Level 4 independent administrative trust, external checkpoint custody, D6 host isolation, and out-of-band execution controls remain open.
8. **Can unaffiliated researchers reproduce a complete RSI result?** — `0 CLASS E COMPLETED`. Darla Brown's Class D frozen-engine rerun confirmed KSR-81R (which shows no second-order gain at equal compute). Zero unaffiliated Class E scientific replications exist.

---

## Scientific Replication & Offline Verification

- **Class E independent scientific replication:** **0 completed** (open call).
- **Class D signed external frozen-engine rerun:** **1 on record** — Darla Brown independently ran frozen KSR-81R (`14/14` primary results, [Zenodo `10.5281/zenodo.25246277`](https://zenodo.org/records/25246277), self-declared independence, raw output not public; post-correction KSR-81R shows no second-order gain at equal compute).
- **Paid offline check:** Amanda (`1amanda-ctrl`, 165 checks across 100 public repos, [external review ledger](https://github.com/cainstudio/cain-42-external-review-ledger)).

```bash
# Verify canonical public evidence offline (Python 3 stdlib only)
git clone https://github.com/cainstudio/cain-42-public-evidence.git
cd cain-42-public-evidence
python3 -I check.py

# Verify CAIN-EVOL D8-PRE-R1 non-executing prototype
git clone https://github.com/cainstudio/cain-42-evol-architecture-evidence.git
cd cain-42-evol-architecture-evidence
PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_r1.py

# Verify ClawX local evidence registry prototype
git clone https://github.com/cainstudio/clawx.git
cd clawx
python3 -B -m unittest discover -s tests -v
```

Explore interactive laboratories, live repository feeds, and the complete 803-repository catalog at **[https://cainstudio.online](https://cainstudio.online/)**.

---

## Security & Verified Contacts

Do not post credentials or unpatched vulnerabilities in public issues. Verified FIRME AI CORPORATION contacts: `security@cainstudio.online` · `legal@cainstudio.online` · `privacy@cainstudio.online` · `firmeai2026@gmail.com`.

*Synchronized with [`cain-42-agi-rsi-portal`](https://github.com/cainstudio/cain-42-agi-rsi-portal) via shared schema-validated metadata registry (`data/research-ecosystem.json`, verified 2027-01-02).*
