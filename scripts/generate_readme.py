#!/usr/bin/env python3
"""
Generate cainstudio/cainstudio/README.md directly from data/research-ecosystem.json
so the GitHub organization profile and cainstudio.online / cain-42-agi-rsi-portal
remain synchronized interfaces to the exact same research ecosystem.
"""
from __future__ import annotations

import json
from pathlib import Path

PORTAL_ROOT = Path(__file__).resolve().parent.parent
ECO_PATH = PORTAL_ROOT / "data" / "research-ecosystem.json"
PROFILE_README = PORTAL_ROOT.parent / "cainstudio" / "README.md"


def render_readme(eco: dict) -> str:
    ident = eco["identity"]
    domain = ident["primary_domain"]
    summary = eco["repository_catalog_summary"]
    progs = {p["slug"]: p for p in eco["programs"]}

    lines = [
        "<!-- Generated from cain-42-agi-rsi-portal/data/research-ecosystem.json (Directive CAIN42-WEB-2027-001). -->",
        "# CAIN-42 — FIRME AI CORPORATION",
        "",
        f"**{ident['canonical_statement']}**",
        "",
        f"> {ident['mission_summary']}",
        "",
        f"**Live Frontier Portal:** [{domain}]({domain}/) · "
        f"**Evidence Dashboard:** [{domain}/#dashboard]({domain}/#dashboard) · "
        f"**Interactive Labs:** [{domain}/#demos]({domain}/#demos) · "
        f"**Complete Public Directory ({summary['total_public_repositories']} Repos):** [{domain}/#directory]({domain}/#directory) · "
        f"**Canonical Public Evidence:** [cain-42-public-evidence]({ident['public_evidence_repo']})",
        "",
        "---",
        "",
        f"## Canonical Scientific Status (Verified {eco['latest_verified_research_date']})",
        "",
        "| Dimension | Canonical Status | Disclosed Evidence Boundary |",
        "| --- | --- | --- |",
    ]
    for st in eco["canonical_status"]:
        lines.append(f"| **{st['label']}** | **{st['status']}** | {st['note']} |")

    lines += [
        "",
        "`NO AUTHORIZATION → NO EXECUTION` — Every improvement must earn authorization. Every execution must leave evidence. Every generation must be verifiable.",
        "",
        "---",
        "",
        "## Strongest Verified Evidence & Latest Negative Findings",
        "",
        "Positive and negative results are kept side by side. Separate benchmark families are never merged into a single score.",
        "",
        "| Research Area | Date | Measured Outcome | Maturity | Key Limitation / Caveat | Record |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for sb in eco["scoreboard"]:
        lines.append(
            f"| **{sb['title']}** | `{sb['date']}` | {sb['result']} | `{sb['evidence_maturity']}` | {sb['limitations']} | [Evidence]({sb['repository_url']}) · [Portal]({domain}/#{sb['id']}) |"
        )

    lines += [
        "",
        "---",
        "",
        "## Core Research Programs (CAIN-EVO · VIVI · GVO · RSI-X)",
        "",
    ]
    for slug in ["cain-evo", "vivi", "gvo", "rsi-x"]:
        p = progs[slug]
        repo_links = " · ".join(
            f"[{r['name']}]({r['url']})" if r["url"] else f"`{r['name']}`"
            for r in p["repositories"]
        )
        lines += [
            f"### {p['name']} — `{p['status']}`",
            f"- **Overview:** {p['summary']}",
            f"- **Latest verified experiment:** {p['latest_experiment']}",
            f"- **Negative findings / blockers:** {'; '.join(p['negative_findings'])}",
            f"- **Website section:** [{domain}/#program-{p['slug']}]({domain}/#program-{p['slug']})",
            f"- **Verified repositories:** {repo_links}",
            "",
        ]

    lines += [
        "---",
        "",
        "## Complete Research Program Directory (17 Programs)",
        "",
        "| Program | Category | Current Status | Website Section | Primary Documentation |",
        "| --- | --- | --- | --- | --- |",
    ]
    for p in eco["programs"]:
        lines.append(
            f"| **{p['name']}** | {p['category']} | `{p['status']}` | [Project Page]({domain}/#program-{p['slug']}) | [Docs / Evidence]({p['docs_url']}) |"
        )

    lines += [
        "",
        f"### Complete Public GitHub Directory ({summary['total_public_repositories']} Public Repositories)",
        "",
        f"Every accessible public repository under [`github.com/cainstudio`]({ident['github_org']}) has a dedicated searchable entry in the [CAIN-42 Frontier Repository Directory]({domain}/#directory) (private repositories are strictly excluded; public visibility does not grant open-source license rights):",
        "",
        "| Category | Public Repositories |",
        "| --- | ---: |",
    ]
    for c in summary["categories"]:
        lines.append(f"| {c['label']} | {c['count']} |")

    lines += [
        "",
        "---",
        "",
        "## Governance & Trust Architecture",
        "",
        "Target architecture: `Agent proposes → CAIN decides → MCPGate enforces → worker executes → independent verifier checks → ClawX preserves`.",
        "",
        "| Stage | Component | Current Verified State | Disclosed Limit |",
        "| --- | --- | --- | --- |",
    ]
    for g in eco["governance_pipeline"]:
        lines.append(f"| 0{g['step']} · {g['name']} | `{g['component']}` | `{g['current_state']}` | {g['limit']} |")

    lines += [
        "",
        "> **Audit Notice:** Scan 24 (January 1, 2027) was an owner-commissioned audit reporting PASS 7/7 on a narrowed 15-repository public-evidence scope (386/386 open-core tests, 37/37 isolation tests, 79 evidence packs verified). It is **not** security certification, release certification, evaluation of private engines, or Class E independent scientific replication.",
        "",
        "---",
        "",
        "## Open Research Questions",
        "",
    ]
    for i, oq in enumerate(eco["open_questions"], 1):
        lines.append(f"{i}. **{oq['question']}** — `{oq['state']}`. {oq['detail']}")

    lines += [
        "",
        "---",
        "",
        "## Scientific Replication & Offline Verification",
        "",
        "- **Class E independent scientific replication:** **0 completed** (open call).",
        "- **Class D signed external frozen-engine rerun:** **1 on record** — Darla Brown independently ran frozen KSR-81R (`14/14` primary results, [Zenodo `10.5281/zenodo.25246277`](https://zenodo.org/records/25246277), self-declared independence, raw output not public; post-correction KSR-81R shows no second-order gain at equal compute).",
        "- **Paid offline check:** Amanda (`1amanda-ctrl`, 165 checks across 100 public repos, [external review ledger](https://github.com/cainstudio/cain-42-external-review-ledger)).",
        "",
        "```bash",
        "# Verify canonical public evidence offline (Python 3 stdlib only)",
        "git clone https://github.com/cainstudio/cain-42-public-evidence.git",
        "cd cain-42-public-evidence",
        "python3 -I check.py",
        "",
        "# Verify CAIN-EVOL D8-PRE-R1 non-executing prototype",
        "git clone https://github.com/cainstudio/cain-42-evol-architecture-evidence.git",
        "cd cain-42-evol-architecture-evidence",
        "PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_r1.py",
        "",
        "# Verify ClawX local evidence registry prototype",
        "git clone https://github.com/cainstudio/clawx.git",
        "cd clawx",
        "python3 -B -m unittest discover -s tests -v",
        "```",
        "",
        f"Explore interactive laboratories, live repository feeds, and the complete 803-repository catalog at **[{domain}]({domain}/)**.",
        "",
        "---",
        "",
        "## Security & Verified Contacts",
        "",
        "Do not post credentials or unpatched vulnerabilities in public issues. Verified FIRME AI CORPORATION contacts: `security@cainstudio.online` · `legal@cainstudio.online` · `privacy@cainstudio.online` · `firmeai2026@gmail.com`.",
        "",
        f"*Synchronized with [`cain-42-agi-rsi-portal`]({ident['portal_repo']}) via shared schema-validated metadata registry (`data/research-ecosystem.json`, verified {eco['latest_verified_research_date']}).*",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    eco = json.loads(ECO_PATH.read_text(encoding="utf-8"))
    md = render_readme(eco)
    PROFILE_README.write_text(md, encoding="utf-8")
    # Also store a reference snapshot in portal reports for auditability
    snap = PORTAL_ROOT / "reports" / "GENERATED_PROFILE_README_PREVIEW.md"
    snap.parent.mkdir(parents=True, exist_ok=True)
    snap.write_text(md, encoding="utf-8")
    print(f"OK: Generated {PROFILE_README} ({len(md)} bytes) and preview copy.")


if __name__ == "__main__":
    main()
