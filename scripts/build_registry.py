#!/usr/bin/env python3
"""
Build and validate the shared CAIN-42 Frontier Research Ecosystem registry:
  - data/repositories.json  (complete inventory of all public cainstudio repositories)
  - data/research-ecosystem.json (shared source of truth for website + GitHub profile README)

Strictly excludes private repositories and never infers open-source license rights
from public repository visibility.
"""
from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path
import jsonschema

ROOT = Path(__file__).resolve().parent.parent
RAW_REPOS_PATH = Path("/tmp/cainstudio_public_repos.json")
DATA_DIR = ROOT / "data"
SCHEMAS_DIR = ROOT / "schemas"

CATEGORIES = [
    ("core-cain-42", "Core CAIN-42"),
    ("rsi-and-evolution", "RSI and evolution"),
    ("cain-evo", "CAIN-EVO"),
    ("vivi-and-improver", "VIVI and improver research"),
    ("gvo-and-optimization", "GVO and optimization"),
    ("benchmarks-and-studies", "Benchmarks and studies"),
    ("generational-research", "Generational research"),
    ("governance-and-security", "Governance and security"),
    ("mcpgate", "MCPGate"),
    ("clawx", "ClawX"),
    ("proofloop", "PROOFLOOP"),
    ("falsework", "FALSEWORK"),
    ("evidence-and-verification", "Evidence and verification"),
    ("governed-memory", "Governed memory"),
    ("developer-tools", "Developer tools"),
    ("open-core-products", "Open-core products"),
    ("research-datasets", "Research datasets"),
    ("scientific-replication", "Scientific replication"),
    ("historical-and-archived", "Historical and archived research"),
]

CATEGORY_LABELS = dict(CATEGORIES)

# Explicit pinned overrides for flagship / canonical repositories
EXPLICIT_MAP = {
    "cainstudio": ("core-cain-42", "rsi-x", "ACTIVE_PROFILE", "DOCUMENTED", "#hero", "GitHub profile README entry point; links to public evidence and portal."),
    ".github": ("core-cain-42", "rsi-x", "ACTIVE_PROFILE", "DOCUMENTED", "#company", "Organization profile metadata repository."),
    "cain-42-agi-rsi-portal": ("core-cain-42", "evidence-verification", "ACTIVE_PORTAL", "IMPLEMENTED", "#hero", "Interactive research portal and shared metadata source; displays prior evidence, does not independently rerun RSI-X."),
    "cain-42-public-evidence": ("evidence-and-verification", "evidence-verification", "CANONICAL_EVIDENCE", "LOCALLY_REPRODUCED", "#program-evidence-verification", "Canonical public evidence hub for RSI-X, D016-D021, D230-D233, Directive 004/005, and Scan 24 summary; no private engine source."),
    "cain-42-architecture-docs": ("core-cain-42", "rsi-x", "ACTIVE_DOCS", "DOCUMENTED", "#ecosystem", "Canonical architecture specifications and governance contracts; documentation is not proof of production conformance."),
    "cain-42-evol-architecture-evidence": ("cain-evo", "cain-evo", "NON_EXECUTING_PROTOTYPE", "LOCALLY_REPRODUCED", "#program-cain-evo", "D8-PRE-R1 non-executing prototype only; candidate execution blocked by D6/D7-R1; does not grant an open-source license."),
    "firme-gvo": ("gvo-and-optimization", "gvo", "EXPERIMENTAL_PREVIEW", "LOCALLY_REPRODUCED", "#program-gvo", "GVO-002 public preview (branch gvo/002-platform-publication); trusted built-in workloads only; CAIN arm NOT RUN; does not grant an open-source license."),
    "clawx": ("clawx", "clawx", "TESTED_PROTOTYPE", "LOCALLY_REPRODUCED", "#program-clawx", "Local SQLite SHA-256 content-addressed evidence registry prototype; not a hosted service or independent auditor."),
    "cain42-falsework": ("falsework", "falsework", "OPEN_CORE", "IMPLEMENTED", "#program-falsework", "Open-core v0.1 Python static fake-test detector; distinct from FALSEWORK v2 research report; static checks cannot prove test correctness."),
    "cain-42-falsework": ("falsework", "falsework", "HISTORICAL_EVIDENCE", "DOCUMENTED", "#program-falsework", "Historical signed evidence package for FALSEWORK; distinct from open-core CLI and FALSEWORK v2 report."),
    "cain-42-falsework-live-eval": ("falsework", "falsework", "EVALUATION_RECORD", "DOCUMENTED", "#program-falsework", "26 team-authored labelled samples (9/13 fake caught, 0/13 honest flagged, 4 misses published)."),
    "cain42-proofloop": ("proofloop", "proofloop", "OPEN_CORE", "IMPLEMENTED", "#program-proofloop", "Open-core CLI for failing-test -> passing-rerun evidence bundles; unsigned local bundles; not proof of general correctness."),
    "cain-42-proofloop": ("proofloop", "proofloop", "HISTORICAL_EVIDENCE", "DOCUMENTED", "#program-proofloop", "Historical signed evidence collection for PROOFLOOP."),
    "cain42-governed-memory": ("governed-memory", "governed-memory", "OPEN_CORE", "IMPLEMENTED", "#program-governed-memory", "Open-core provenance-aware agent memory with write policies and hash-chained audit log; local unsigned log."),
    "cain-42-aether33-memory": ("governed-memory", "governed-memory", "EXPERIMENTAL", "DOCUMENTED", "#program-governed-memory", "AETHER-33 governed memory public evidence (15/15 checks live, signed tenant export); private source, not connected to RSI-X."),
    "cain-42-rsi-governed-memory-docket": ("governed-memory", "governed-memory", "EVIDENCE_DOCKET", "DOCUMENTED", "#program-governed-memory", "Historical governed shared-memory docket (KSR-28P, FRD-1, RSI-KIT-3, SIA-20M)."),
    "cain42-governance-attack-suite": ("mcpgate", "mcpgate", "OPEN_CORE", "IMPLEMENTED", "#program-mcpgate", "37 isolation/bypass tests against a small default-deny research runner; NOT the proprietary MCPGate product."),
    "cain42-quorum-audit": ("governance-and-security", "evidence-verification", "OPEN_CORE", "IMPLEMENTED", "#governance", "Open-core deterministic quorum/approval policy engine (F11 fixed locally; caller identities still self-asserted)."),
    "cain42-flight-recorder": ("developer-tools", "evidence-verification", "OPEN_CORE", "IMPLEMENTED", "#program-evidence-verification", "Open-core agent/tool-call flight recorder, summarizer, and run differ."),
    "cain-42-level-e-program": ("scientific-replication", "level-e-replication", "RESEARCH_PROGRAM", "DOCUMENTED", "#program-level-e-replication", "Level E meta-improvement calibration and selector fidelity evidence; Level E remains NOT ESTABLISHED."),
    "cain42-class-e-replication-release": ("scientific-replication", "level-e-replication", "REPLICATION_KIT", "LOCALLY_REPRODUCED", "#program-level-e-replication", "Frozen study and fresh-seed kit for inherited-step-size-2026-12-30; 0 Class E independent replications completed."),
    "cain42-rsi-reproduction": ("scientific-replication", "level-e-replication", "REPLICATION_KIT", "DOCUMENTED", "#program-level-e-replication", "Reproduction instructions and pointers; local clean-clone replay != independent scientific replication."),
    "CAIN-42-Superorganism": ("historical-and-archived", "superorganism-research", "HISTORICAL_RECORD", "DOCUMENTED", "#program-superorganism-research", "Historical architecture overview and census of 452 studies retained for continuity; Superorganism capability NOT supported by E155."),
    "cain-42-superorganism-live": ("historical-and-archived", "superorganism-research", "HISTORICAL_PORTAL", "DOCUMENTED", "#program-superorganism-research", "Historical interactive portal snapshot; superseded by canonical Jan 2027 status."),
    "cain-42-changelogs": ("evidence-and-verification", "evidence-verification", "EVIDENCE_ARCHIVE", "DOCUMENTED", "#timeline", "Served changelog snapshots for diffing against sealed evidence bundles."),
    "cain-42-frontier-research-lines": ("rsi-and-evolution", "cross-family-transfer", "RESEARCH_INDEX", "DOCUMENTED", "#program-cross-family-transfer", "Frontier research lines index: transfer, CLADDER, ARC, Level-E, lineage exchange."),
    "cain-42-competitive-landscape": ("benchmarks-and-studies", "rsi-x", "RESEARCH_DOCS", "DOCUMENTED", "#open-questions", "Sourced competitive landscape comparison including areas where CAIN-42 is behind; no superiority claims."),
    "cain42-rsi-claims": ("evidence-and-verification", "evidence-verification", "CLAIM_REGISTER", "DOCUMENTED", "#scoreboard", "Structured claim ledger mapping RSI statements to evidence boundaries."),
    "cain42-rsi-datasets": ("research-datasets", "rsi-x", "DATASET", "DOCUMENTED", "#program-rsi-x", "Raw per-seed per-arm RSI lineage datasets from KSR-83 with schemas and stdlib loader."),
    "cain42-rsi-portal": ("core-cain-42", "evidence-verification", "SECONDARY_PORTAL", "IMPLEMENTED", "#scoreboard", "Secondary interactive sealed-record evidence portal."),
    "cain42-rsi": ("rsi-and-evolution", "rsi-x", "RESEARCH_INDEX", "DOCUMENTED", "#program-rsi-x", "Scientist index of sealed RSI records, bottlenecks, and verification commands."),
    "cain-42-evolution-evidence": ("rsi-and-evolution", "meta-evolution", "SEALED_EVIDENCE", "DOCUMENTED", "#program-meta-evolution", "Historical sealed evolution evidence E111..E124."),
    "cain-42-study-ksr2-keystone-supreme-rsi-evolution": ("benchmarks-and-studies", "algorithm-invention", "SEALED_EVIDENCE", "DOCUMENTED", "#ecosystem", "Sealed KEYSTONE KSR-2 study; research evidence only, not a product certification."),
    "cain-42-study-ksr3-proofloop-falsework-keystone-rsi": ("benchmarks-and-studies", "proofloop", "SEALED_EVIDENCE", "DOCUMENTED", "#program-proofloop", "Sealed KSR-3 study evaluating PROOFLOOP, FALSEWORK, and KEYSTONE."),
    "cain-42-external-review-ledger": ("scientific-replication", "level-e-replication", "AUDIT_LEDGER", "DOCUMENTED", "#scoreboard", "Ledger separating Amanda's paid offline review and Darla Brown's Class D rerun from open Class E replication."),
    "cain-42-scan15-public-evidence": ("evidence-and-verification", "evidence-verification", "AUDIT_RECORD", "DOCUMENTED", "#governance", "Public defect register and historical audit evidence (Scan 15-24 notes)."),
    "cain42-synth-playground": ("developer-tools", "algorithm-invention", "OPEN_CORE", "IMPLEMENTED", "#program-algorithm-invention", "Open-core deterministic tiny program synthesis task/solver sandbox."),
    "cain-studio-lab": ("developer-tools", "gvo", "PREVIEW_TOOL", "IMPLEMENTED", "#demos", "Single-file local Python preview tool for frozen-plan equal-budget comparisons."),
    "cain42-open-core-roadmap": ("open-core-products", "evidence-verification", "ROADMAP", "DOCUMENTED", "#company", "Public execution tracker for CAIN-42 open-core tools."),
    "cain-42-agentic-75": ("open-core-products", "evidence-verification", "PRODUCT_CATALOG", "DOCUMENTED", "#company", "Index of 75 governed Agentic-75 assessment offers with signed sample records."),
    "Dream-RSI": ("historical-and-archived", "meta-evolution", "EXTERNAL_FORK", "DOCUMENTED", "#program-meta-evolution", "External third-party research fork retained for comparative reference; not CAIN-42 work."),
    "penguin-harness": ("historical-and-archived", "rsi-x", "EXTERNAL_FORK", "DOCUMENTED", "#program-rsi-x", "External third-party harness fork retained for comparative reference; not CAIN-42 work."),
    "verified-": ("historical-and-archived", "evidence-verification", "EMPTY_PLACEHOLDER", "DOCUMENTED", "#directory", "Empty placeholder repository (0 KB, no description); retained in full inventory for transparent reconciliation."),
}


def classify_repo(r: dict) -> tuple[str, str, str, str, str, str]:
    """Return (category_id, program_slug, status, evidence_maturity, website_dest, limitations)."""
    name = r["name"]
    nl = name.lower()
    desc = (r.get("description") or "").lower()

    if name in EXPLICIT_MAP:
        return EXPLICIT_MAP[name]

    if r.get("archived"):
        return ("historical-and-archived", "rsi-x", "ARCHIVED", "DOCUMENTED", "#directory", "Archived public repository retained for historical provenance.")

    if r.get("fork"):
        return ("historical-and-archived", "rsi-x", "EXTERNAL_FORK", "DOCUMENTED", "#directory", "Fork of an external repository; not FIRME AI original output.")

    # Agentic-75 products & samples
    if nl.startswith("cain-42-a75-") or nl.startswith("cain-a75-"):
        return (
            "open-core-products",
            "evidence-verification",
            "SAMPLE_DELIVERABLE",
            "DOCUMENTED",
            "#company",
            "Agentic-75 historical sample delivery record; live engine withheld; not independent commercial certification.",
        )

    # Specific named subsystems
    if "evol" in nl and "architecture" in nl:
        return ("cain-evo", "cain-evo", "NON_EXECUTING_PROTOTYPE", "DOCUMENTED", "#program-cain-evo", "Non-executing prototype documentation/evidence.")
    if "falsework" in nl:
        return ("falsework", "falsework", "EVIDENCE_OR_TOOL", "DOCUMENTED", "#program-falsework", "Static/heuristic fake-test detection record; misses disclosed.")
    if "proofloop" in nl:
        return ("proofloop", "proofloop", "EVIDENCE_OR_TOOL", "DOCUMENTED", "#program-proofloop", "Before/after test evidence record; not general correctness proof.")
    if "clawx" in nl:
        return ("clawx", "clawx", "PROTOTYPE", "DOCUMENTED", "#program-clawx", "Content-addressed provenance prototype; not a hosted trust anchor.")
    if "mcpgate" in nl or "governance-attack" in nl:
        return ("mcpgate", "mcpgate", "GOVERNANCE_EVIDENCE", "DOCUMENTED", "#program-mcpgate", "Governance test/evidence record; proprietary enforcement source withheld.")
    if "memory" in nl or "aether" in nl or "amem" in nl:
        return ("governed-memory", "governed-memory", "RESEARCH_OR_TOOL", "DOCUMENTED", "#program-governed-memory", "Governed memory study or open-core component; local scope only.")
    if "vivi" in nl or "improver" in nl or "meta-evol" in nl or "second-order" in nl:
        return ("vivi-and-improver", "vivi", "EXPERIMENTAL_STUDY", "DOCUMENTED", "#program-vivi", "Internal improver/meta-evolution study; sustained second-order RSI NOT ESTABLISHED.")
    if "gvo" in nl or "optimiz" in nl or "schedul" in nl or "packing" in nl:
        return ("gvo-and-optimization", "gvo", "EXPERIMENTAL_STUDY", "DOCUMENTED", "#program-gvo", "Bounded synthetic optimization study; not real-world production ROI.")

    # Replication / external review / Level E
    if any(k in nl for k in ["replicat", "reproduc", "class-e", "level-e", "blinded", "external-review", "cleanroom"]):
        return ("scientific-replication", "level-e-replication", "REPLICATION_ARTIFACT", "DOCUMENTED", "#program-level-e-replication", "Replication kit or review record; Class E independent scientific replication remains 0 completed.")

    # Datasets
    if any(k in nl for k in ["dataset", "corpus", "ledger", "census", "raw-rows", "data-"]):
        return ("research-datasets", "rsi-x", "DATASET", "DOCUMENTED", "#program-rsi-x", "Public research dataset or ledger; published rows != independent replication.")

    # Generational & compounding studies
    if any(k in nl for k in ["generational", "lineage", "compound", "inherit", "chain", "e180", "e181", "e184", "e185", "e186", "e187", "e201", "e202", "e203", "e172"]):
        return ("generational-research", "generational-research", "SEALED_STUDY", "DOCUMENTED", "#program-generational-research", "Internal generational/compounding study on synthetic tasks; includes negative and bounded results.")

    # Governance, security, quorum, audit, formal, redteam, legal, tee, citegate
    if any(k in nl for k in ["govern", "audit", "quorum", "security", "safety", "firewall", "redteam", "tamper", "formal", "trust", "policy", "compliance", "eu-ai-act", "board", "citegate", "tee-", "legal", "witness", "pbft", "byzantine", "receipt", "session", "webhook"]):
        if nl.startswith("cain42-") and ("open core" in desc or "open-core" in desc):
            return ("open-core-products", "evidence-verification", "OPEN_CORE", "IMPLEMENTED", "#governance", "Open-core governance utility; locally tested, not external security certification.")
        return ("governance-and-security", "evidence-verification", "GOVERNANCE_EVIDENCE", "DOCUMENTED", "#governance", "Governance, verification, or threat-model artifact; security certification NOT CLAIMED.")

    # Open-core developer tools
    if nl.startswith("cain42-") and any(k in desc for k in ["open core", "open-core", "toolbox", "loader", "charts", "statistics", "playground", "cli", "sdk", "recorder", "activity"]):
        return ("developer-tools", "evidence-verification", "OPEN_CORE", "IMPLEMENTED", "#directory", "Open-core developer or research analysis utility; locally tested.")
    if any(k in nl for k in ["toolbox", "charts", "statistics", "sdk", "cli", "playground", "service-", "discovery-files", "engineering-activity"]):
        return ("developer-tools", "evidence-verification", "TOOLING", "DOCUMENTED", "#directory", "Developer or verification tooling; not independently certified.")

    # Benchmarks and KSR/E studies
    if any(k in nl for k in ["benchmark", "arc-", "arc_", "cladder", "eval", "study-", "ksr", "onjob", "transfer", "negative-"]):
        return ("benchmarks-and-studies", "cross-family-transfer", "SEALED_STUDY", "DOCUMENTED", "#program-cross-family-transfer", "Internal sealed benchmark or study record; bounded to tested task family and compute budget.")

    # E-series evidence packs and evolution studies
    if re.search(r"(^|-)e\d+", nl) or any(k in nl for k in ["rsi", "evol", "synth", "discover", "algo", "solver", "search", "superorganism", "frontier", "omega"]):
        if "superorganism" in nl:
            return ("historical-and-archived", "superorganism-research", "HISTORICAL_STUDY", "DOCUMENTED", "#program-superorganism-research", "Historical Superorganism-era study retained for provenance; superorganism capability NOT established.")
        return ("rsi-and-evolution", "rsi-x", "SEALED_EVIDENCE", "DOCUMENTED", "#program-rsi-x", "Internal RSI/evolution evidence bundle; experimental RSI, AGI NOT ESTABLISHED.")

    # Evidence and verification records
    if any(k in nl for k in ["evidence", "verify", "verification", "claim", "honesty", "disclosure", "report", "scan", "proof", "changelog", "paper", "doc"]):
        return ("evidence-and-verification", "evidence-verification", "EVIDENCE_RECORD", "DOCUMENTED", "#program-evidence-verification", "Public verification or documentation artifact; integrity checks != independent scientific replication.")

    # Fallback: Core CAIN-42
    return ("core-cain-42", "rsi-x", "PUBLIC_REPOSITORY", "DOCUMENTED", "#directory", "Public CAIN-42 ecosystem repository; see repository README for scope and limits.")


def build_repositories() -> tuple[dict, list[dict]]:
    if not RAW_REPOS_PATH.exists():
        raise FileNotFoundError(f"Missing live public repo inventory at {RAW_REPOS_PATH}")

    raw = json.loads(RAW_REPOS_PATH.read_text(encoding="utf-8"))
    # Strict privacy guard: never allow private repos
    public_only = [r for r in raw if not r.get("private", False) and r.get("visibility", "public") == "public"]
    assert len(public_only) == len(raw), "Private repository detected in input!"

    items = []
    seen_names = set()
    cat_counts = Counter()

    for r in sorted(public_only, key=lambda x: (x.get("pushed_at") or "", x["name"]), reverse=True):
        name = r["name"]
        assert name not in seen_names, f"Duplicate repo name: {name}"
        seen_names.add(name)

        cat_id, prog_slug, status, maturity, web_dest, limits = classify_repo(r)
        cat_counts[cat_id] += 1

        lic_obj = r.get("license") or {}
        spdx = lic_obj.get("spdx_id") or "NONE"
        if spdx == "NONE":
            if name in ("firme-gvo", "cain-42-evol-architecture-evidence"):
                lic_note = "No open-source license granted (proprietary/preview boundary)."
            else:
                lic_note = "No license declared; public visibility does not grant redistribution rights."
        elif spdx == "NOASSERTION":
            lic_note = "Custom/non-standard license notice; check repository LICENSE/NOTICE before reuse."
        else:
            lic_note = f"{spdx} (verify repository LICENSE/NOTICE file)."

        default_branch = r.get("default_branch") or "main"
        canonical_url = r["html_url"]
        readme_url = f"{canonical_url}#readme"
        desc = (r.get("description") or "").strip()
        if not desc:
            desc = "No GitHub description provided; inspect repository files directly."

        # Evidence link
        if name == "cain-42-public-evidence":
            ev_url = canonical_url
        elif name == "firme-gvo":
            ev_url = "https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/reports/GVO-002_RESULTS.md"
        elif name == "cain-42-evol-architecture-evidence":
            ev_url = "https://github.com/cainstudio/cain-42-evol-architecture-evidence/blob/d8pre-r1/autonomous-evolution-hardening/r1/FINAL_REPORT.md"
        else:
            ev_url = "https://github.com/cainstudio/cain-42-public-evidence"

        slug_id = re.sub(r"[^a-zA-Z0-9._-]+", "-", name)
        items.append({
            "id": f"repo-{slug_id}",
            "name": name,
            "canonical_url": canonical_url,
            "readme_url": readme_url,
            "description": desc,
            "default_branch": default_branch,
            "pushed_at": r.get("pushed_at") or r.get("updated_at") or "",
            "visibility": "public",
            "archived": bool(r.get("archived", False)),
            "fork": bool(r.get("fork", False)),
            "license_spdx": spdx,
            "license_note": lic_note,
            "language": r.get("language"),
            "category": cat_id,
            "program_slug": prog_slug,
            "status": status,
            "evidence_maturity": maturity,
            "website_destination": web_dest,
            "evidence_url": ev_url,
            "limitations": limits,
            "homepage_eligible": (not r.get("fork", False)) and (name != "verified-"),
        })

    repo_doc = {
        "schema_version": "1.0.0",
        "generated_at": "2027-01-02T12:33:00Z",
        "organization": "cainstudio",
        "total_public_repositories": len(items),
        "repositories": items,
    }

    summary = {
        "total_public_repositories": len(items),
        "mapped_repositories": len(items),
        "unresolved_repositories": 0,
        "snapshot_date": "2027-01-02",
        "categories": [
            {"id": cid, "label": clabel, "count": cat_counts.get(cid, 0)}
            for cid, clabel in CATEGORIES
        ],
    }
    return repo_doc, summary


def build_ecosystem(repo_summary: dict) -> dict:
    return {
        "schema_version": "1.0.0",
        "directive": "CAIN42-WEB-2027-001",
        "generated_at": "2027-01-02T12:33:00Z",
        "latest_verified_research_date": "2027-01-02",
        "identity": {
            "name": "CAIN-42",
            "organization": "FIRME AI CORPORATION",
            "canonical_statement": "CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION.",
            "mission_summary": "We build and evaluate systems that search for improvements, investigate how their own improvement processes can improve, and preserve verifiable evidence of what works and what fails.",
            "primary_domain": "https://cainstudio.online",
            "github_org": "https://github.com/cainstudio",
            "github_profile_repo": "https://github.com/cainstudio/cainstudio",
            "public_evidence_repo": "https://github.com/cainstudio/cain-42-public-evidence",
            "portal_repo": "https://github.com/cainstudio/cain-42-agi-rsi-portal",
        },
        "canonical_status": [
            {
                "id": "agi",
                "label": "AGI",
                "status": "NOT ESTABLISHED",
                "tone": "not_established",
                "note": "No experimental evidence establishes artificial general intelligence.",
            },
            {
                "id": "rsi",
                "label": "RSI",
                "status": "EXPERIMENTAL",
                "tone": "experimental",
                "note": "Bounded first-order search improvement is observed on internal synthetic benchmarks; general autonomous RSI is not established.",
            },
            {
                "id": "sustained_second_order_rsi",
                "label": "Sustained Second-Order RSI",
                "status": "NOT ESTABLISHED",
                "tone": "not_established",
                "note": "One-step bounded second-order gain in E172 has not generalized; VIVI v2 (Jan 2, 2027) and the 60-lineage 6-generation planned test (Dec 31, 2026) were negative.",
            },
            {
                "id": "second_order_compounding",
                "label": "Second-Order Compounding",
                "status": "NOT ESTABLISHED",
                "tone": "not_established",
                "note": "No experiment has demonstrated a multi-generation chain where each generation improves the improver on unseen task families.",
            },
            {
                "id": "class_e_replication",
                "label": "Class E Independent Scientific Replication",
                "status": "0 COMPLETED",
                "tone": "open",
                "note": "0 unaffiliated independent scientific replications completed. Separately on record: 1 Class D signed frozen-engine rerun (Darla Brown, KSR-81R, 14/14 primary results, self-declared independence; post-correction KSR-81R shows no second-order gain at equal compute) and 1 paid offline check (Amanda).",
            },
            {
                "id": "security_certification",
                "label": "Security Certification",
                "status": "NOT CLAIMED",
                "tone": "not_claimed",
                "note": "Scan 24 (Jan 1, 2027) was an owner-commissioned audit of a narrowed public-evidence scope only; Directive 004/005 reached Level 3 under a shared administrator.",
            },
        ],
        "evidence_maturity_taxonomy": [
            {"level": "IMPLEMENTED", "definition": "Source code and unit tests exist in a repository; does not imply benchmark superiority or independent verification."},
            {"level": "DEMONSTRATED", "definition": "Observed in a deterministic fixture or bounded demonstration run under stated parameters."},
            {"level": "DOCUMENTED", "definition": "Published specification, report, or sealed study record with explicit scope and caveats."},
            {"level": "ARTIFACT_RECOVERED", "definition": "Historical artifacts inventoried by cryptographic digest; not yet independently re-executed or rights-cleared."},
            {"level": "LOCALLY_REPRODUCED", "definition": "Re-run cleanly in a fresh local checkout by FIRME AI with matching digests/statistics; not an unaffiliated replication."},
            {"level": "CI_VERIFIED", "definition": "Automated CI workflow checks pass on a pinned commit; checks configured jobs, not scientific truth."},
            {"level": "INDEPENDENTLY_REPRODUCED", "definition": "Unaffiliated external researcher independently re-runs frozen code (Class D) or re-implements and confirms on fresh holdouts (Class E)."},
            {"level": "EXTERNALLY_CERTIFIED", "definition": "Accredited third-party security or release certification. Currently NOT CLAIMED for any CAIN-42 component."},
        ],
        "scoreboard": [
            {
                "id": "sb-1-algo-improvement",
                "slot": "01 · Strongest Supported Algorithmic Improvement",
                "title": "First-Order Solver & Stored-Knowledge Learning Gain",
                "research_id": "IMPROVER-PLANNED-60 / CAIN-WRITES-CODE / HUMAN-DESIGN-BEATEN",
                "date": "2026-12-31",
                "repository_url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/improver-of-improvers-planned-2026-12-31",
                "conditions": "Preregistered internal synthetic tasks at matched search budget: 60 lineages over 6 generations (stored knowledge vs no knowledge); plus 34 small Python functions synthesized without an LLM (cain-writes-code-2026-12-31).",
                "sample_size": "60 lineages × 6 generations (planned); 34 small functions (code synthesis).",
                "result": "Stored knowledge beat zero-knowledge in 60/60 lineages (+0.0435 on [0,1]); code synthesis solved 21.6/34 with own library vs 15.2/34 without; earlier human-design comparison reached 97.9% vs 82.9%.",
                "statistical_result": "95% CI [+0.0414, +0.0457] for stored-knowledge lift; generation 1 alone contributed +0.0423 [+0.0394, +0.0451].",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "outcome_tags": ["positive", "reproduced", "internal", "experimental"],
                "limitations": "First-order learning only on internal synthetic worlds. Unrelated carried libraries caused harm (-30/100 tasks in carried-library-2026-12-30). Not reproduced by unaffiliated researchers.",
                "reproduction_url": "https://github.com/cainstudio/cain-42-public-evidence#check-it-or-prove-us-wrong",
            },
            {
                "id": "sb-2-bounded-second-order",
                "slot": "02 · Strongest Bounded Second-Order Improvement Evidence",
                "title": "E172 One-Step Self-Improved Process (Narrow Scope)",
                "research_id": "E172 (Audited in second-order-audit-2026-12-29)",
                "date": "2026-11-24 (re-audited 2026-12-29)",
                "repository_url": "https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e172-self-improved-process-2026-11-24",
                "conditions": "Internal synthetic task suite with three task wordings; search modified its own improvement process for one step and tested on new campaigns.",
                "sample_size": "40 test campaigns (initial) + 20 test campaigns (repeat).",
                "result": "+0.067 on [0,1] scale (better in 39/40 campaigns); repeat +0.077 (20/20 campaigns).",
                "statistical_result": "Audit recount: +0.067 (95% CI [0.059, 0.076]). Zero gain on the unseen task wording.",
                "evidence_maturity": "DOCUMENTED",
                "outcome_tags": ["positive", "inconclusive", "internal", "experimental"],
                "limitations": "Nearly all gain came from 1 of 3 task wordings; 0 gain on unseen wording. One step only — NOT sustained second-order RSI. Superseded as a general claim by later negative multi-generation tests (60-lineage test & VIVI v2). Engine source private.",
                "reproduction_url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/second-order-audit-2026-12-29",
            },
            {
                "id": "sb-3-negative-second-order",
                "slot": "03 · Latest Negative Second-Order RSI Result",
                "title": "VIVI v2 Unseen-Family Regression & 60-Lineage Null Improver Gain",
                "research_id": "VIVI-V2 (2027-01-02) & IMPROVER-PLANNED-60 (2026-12-31)",
                "date": "2027-01-02",
                "repository_url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/improver-of-improvers-planned-2026-12-31",
                "conditions": "VIVI v2: structured ImproverArchitecture, persistent FailureMemory, ParetoMAPArchive, WT-PMS + scheduling two-family matched-budget evaluation, 7 arms, 14 adversarial vectors, Ed25519-signed evidence. Planned 60-lineage test: 6 generations vs fixed reuse.",
                "sample_size": "VIVI v2: 2 unseen scheduling families × 7 arms + 14 adversarial vectors (local research report). Planned test: 60 lineages × 6 generations.",
                "result": "NEGATIVE. VIVI v2 advanced parent improver I0 → I1, stalled at I2, and regressed against strong baselines on both unseen families. In the 60-lineage planned test, evolved improver vs fixed reuse was +0.0002 (no advantage).",
                "statistical_result": "60-lineage improver vs fixed reuse: +0.0002 (95% CI [-0.0001, +0.0005]); median lineage gain 0.0. VIVI v2 regressed on both unseen families.",
                "evidence_maturity": "DOCUMENTED",
                "outcome_tags": ["negative", "internal", "experimental"],
                "limitations": "VIVI v2 is a local research artifact without a standalone public repository. Disclosed in full to prevent historical E172 results from overriding newer negative findings.",
                "reproduction_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/SECOND_ORDER.md",
            },
            {
                "id": "sb-4-gvo-optimization",
                "slot": "04 · Strongest GVO Optimization Result",
                "title": "GVO-002 Matched-Budget Exploratory Optimization & Job-Shop Study",
                "research_id": "GVO-002 (ba49674d...) & GVO Job-Shop Study",
                "date": "2027-01-02",
                "repository_url": "https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication",
                "conditions": "GVO-002: 20 parallel-machine scheduling + 20 0/1 knapsack synthetic instances, 3 seeds, 32 objective calls/run, 6 built-in strategies (Frozen, Random, Hill, Evolution, Archive, Adaptive); CAIN arm NOT RUN. Separate deterministic job-shop study compared Simulated Annealing & Tabu Search vs frozen SPT baseline.",
                "sample_size": "GVO-002: 720 runs, 23,040 matched objective calls, 0 run failures, 31/31 pytest checks.",
                "result": "Archive-guided search reduced mean normalized regret to 0.103 vs 0.327 for Frozen baseline (improvement +0.224). Job-shop study showed supported gains for Simulated Annealing and Tabu Search over frozen SPT under tested conditions.",
                "statistical_result": "Archive vs Frozen: +0.224 [95% CI 0.172, 0.273], paired dz = 1.25, Holm-adjusted p = 0.00244 (2,048-draw floor). Hill had 0.000 gain on knapsack; Random regressed on 30% of instances.",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "outcome_tags": ["positive", "reproduced", "internal", "experimental"],
                "limitations": "Synthetic benchmarks against a simple frozen baseline; exploratory, not a general optimizer winner or customer ROI. CAIN arm NOT RUN. Does NOT establish second-order RSI. Public preview grants NO open-source license.",
                "reproduction_url": "https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/verification/README.md",
            },
            {
                "id": "sb-5-falsework",
                "slot": "05 · FALSEWORK Anti-Reward-Hacking Results",
                "title": "FALSEWORK v2 Research Evaluation & Open-Core Detector Separation",
                "research_id": "FALSEWORK-V2 (2027-01-02) vs cain42-falsework v0.1",
                "date": "2027-01-02",
                "repository_url": "https://github.com/cainstudio/cain42-falsework",
                "conditions": "FALSEWORK v2 research evaluation: 16 adversarial reward-hacking test cases (14 static-detectable + 2 runtime-only) and 12 benign test files. Separately, historical live eval tested 26 team-authored samples (13 fake, 13 honest).",
                "sample_size": "FALSEWORK v2: n=16 adversarial + n=12 benign. Open-core live eval: n=26 samples.",
                "result": "FALSEWORK v2: 14/14 static-detectable attacks blocked, 14/16 overall adversarial cases detected, 0/12 benign false positives, 2 disclosed runtime blind spots. Separate live eval: 9/13 fake caught, 0/13 honest flagged.",
                "statistical_result": "Static recall 100% (14/14); overall adversarial recall 87.5% (14/16); benign specificity 100% (12/12). Open-core F14 note: v0.1 missed 8/12 fake tests on Dec 28 before follow-up fixes.",
                "evidence_maturity": "DOCUMENTED",
                "outcome_tags": ["positive", "negative", "internal", "experimental"],
                "limitations": "Does NOT guarantee zero reward hacking. Two runtime blind spots remain unresolved by static AST analysis. FALSEWORK v2 research metrics must not be conflated with the open-core v0.1 CLI.",
                "reproduction_url": "https://github.com/cainstudio/cain42-falsework#60-second-quickstart",
            },
            {
                "id": "sb-6-governance-audit",
                "slot": "06 · Governance & Evidence Verification Results",
                "title": "Scan 24 Public-Evidence Audit & Directive 004/005 Level 3 Witness",
                "research_id": "SCAN-24 (2027-01-01) & DIRECTIVE-004 / 005",
                "date": "2027-01-01",
                "repository_url": "https://github.com/cainstudio/cain-42-public-evidence#external-audit-scan-24-1-january-2027",
                "conditions": "Scan 24: owner-commissioned audit across 15 locked public repositories. Directive 004/005: scoped permit, mTLS witness, signed receipt, local checkpoint & revocation checks for one harmless MCPGate operation.",
                "sample_size": "Scan 24: 15 locked repos, 386/386 open-core tests, 37/37 isolation tests (root & non-root), 79 evidence packs, 254/254 manifest entries. D004/005: 65 local tests + 27 defensive cases.",
                "result": "Scan 24: PASS 7/7 with zero active defects and zero drift on narrowed public-evidence scope (5 non-blocking INFO notes S24-01..S24-05). Directive 004/005: Level 3 witness-observed completion; offline verification refused Level 4.",
                "statistical_result": "7/7 audit items PASS; 386/386 open-core tests; 79/79 packs verified; 0 refusals. Two CI runs verified (53156286906, 53156284035).",
                "evidence_maturity": "CI_VERIFIED",
                "outcome_tags": ["positive", "reproduced", "external", "internal"],
                "limitations": "Owner-commissioned audit — NOT security certification, NOT release certification, NOT scientific replication. Private engines, RSI-X, prompt firewall, MCPGate, ClawX, and CAIN-EVOL were outside Scan 24 lock. D004/D005 shared one administrator; Level 4 and compromised-executor risks remain unresolved.",
                "reproduction_url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/evidence/2027-01-01-directive-004",
            },
            {
                "id": "sb-7-independent-reproduction",
                "slot": "07 · Independent Reproduction Status",
                "title": "Class E Independent Scientific Replication: 0 Completed (1 Class D Engine Rerun)",
                "research_id": "CLASS-E-OPEN / KSR-81R-CLASS-D (Zenodo 10.5281/zenodo.25246277)",
                "date": "2026-12-15 (status confirmed 2027-01-02)",
                "repository_url": "https://github.com/cainstudio/cain-42-external-review-ledger",
                "conditions": "Class E requires an unaffiliated researcher to independently re-implement and confirm RSI claims on fresh holdouts. Class D covers external execution of frozen CAIN-42 engine code.",
                "sample_size": "Class E: 0 completed. Class D: 1 signed external rerun (Darla Brown, KSR-81R, 14/14 primary & 2/2 structural results). Paid offline review: 1 (Amanda, 100 repos, 165 checks).",
                "result": "Class E independent scientific replication remains OPEN (0 completed). Darla Brown's Class D rerun confirmed KSR-81R outputs — and KSR-81R itself (after Dec 15 correction) shows NO second-order gain at equal compute.",
                "statistical_result": "KSR-143R follow-up (40 fresh seeds, 1.001x compute): +0.0433 [95% CI +0.0208, +0.0659], below preregistered 0.05 bar.",
                "evidence_maturity": "INDEPENDENTLY_REPRODUCED",
                "outcome_tags": ["negative", "inconclusive", "reproduced", "external"],
                "limitations": "Darla Brown's independence is self-declared and raw run output is not public. Amanda's review was paid. Neither establishes Class E scientific replication of RSI.",
                "reproduction_url": "https://github.com/cainstudio/cain42-class-e-replication-release",
            },
        ],
        "ecosystem_nodes": [
            {"id": "cain-42", "name": "CAIN-42 Platform", "role": "research_engine", "status": "EXPERIMENTAL", "summary": "Overarching AGI research & development platform by FIRME AI CORPORATION.", "website_anchor": "#hero", "github_url": "https://github.com/cainstudio/cainstudio", "x": 500, "y": 55},
            {"id": "rsi-x", "name": "RSI-X Engine", "role": "research_engine", "status": "EXPERIMENTAL (PRIVATE ENGINE)", "summary": "Generational recursive self-improvement research engine; evidence public in cain-42-public-evidence.", "website_anchor": "#program-rsi-x", "github_url": "https://github.com/cainstudio/cain-42-public-evidence", "x": 150, "y": 175},
            {"id": "cain-evo", "name": "CAIN-EVO", "role": "experimental_component", "status": "NON-EXECUTING (D8-PRE-R1)", "summary": "Typed declarative composition, synthetic QD archive, versioned improver comparisons; candidate execution blocked.", "website_anchor": "#program-cain-evo", "github_url": "https://github.com/cainstudio/cain-42-evol-architecture-evidence", "x": 385, "y": 175},
            {"id": "vivi", "name": "VIVI", "role": "experimental_component", "status": "NEGATIVE (LOCAL ARTIFACT)", "summary": "VIVI v2 improver evolution architecture (FailureMemory, ParetoMAPArchive, WT-PMS); stalled at I2, regressed on unseen families.", "website_anchor": "#program-vivi", "github_url": None, "x": 615, "y": 175},
            {"id": "gvo", "name": "GVO", "role": "optimization_system", "status": "PREVIEW (NON-OSS)", "summary": "Governed Verifiable Optimization: Eval SDK, Governed Runner, signed evidence packs, synthetic benchmarks.", "website_anchor": "#program-gvo", "github_url": "https://github.com/cainstudio/firme-gvo", "x": 850, "y": 175},
            {"id": "mcpgate", "name": "MCPGate", "role": "governance_infrastructure", "status": "EXPERIMENTAL / LEVEL 3 FIXTURE", "summary": "Authorization enforcement & scoped permit gateway; proprietary source, not connected to RSI-X.", "website_anchor": "#program-mcpgate", "github_url": "https://github.com/cainstudio/cain42-governance-attack-suite", "x": 160, "y": 320},
            {"id": "falsework", "name": "FALSEWORK", "role": "developer_tool", "status": "OPEN CORE v0.1 / V2 REPORT", "summary": "Static detector for fake/always-pass tests and reward-hacking patterns; 2 disclosed runtime blind spots.", "website_anchor": "#program-falsework", "github_url": "https://github.com/cainstudio/cain42-falsework", "x": 385, "y": 320},
            {"id": "proofloop", "name": "PROOFLOOP", "role": "developer_tool", "status": "OPEN CORE", "summary": "Before/after failing-test -> passing-rerun evidence bundle CLI for agent code fixes.", "website_anchor": "#program-proofloop", "github_url": "https://github.com/cainstudio/cain42-proofloop", "x": 615, "y": 320},
            {"id": "keystone", "name": "KEYSTONE", "role": "experimental_component", "status": "RESEARCH EVIDENCE", "summary": "External-test verification architecture & KSR-2/KSR-3 historical studies (private source; public study evidence).", "website_anchor": "#program-algorithm-invention", "github_url": "https://github.com/cainstudio/cain-42-study-ksr2-keystone-supreme-rsi-evolution", "x": 840, "y": 320},
            {"id": "governed-memory", "name": "Governed Memory", "role": "developer_tool", "status": "OPEN CORE", "summary": "Provenance-aware agent memory with write policies and hash-chained local audit log.", "website_anchor": "#program-governed-memory", "github_url": "https://github.com/cainstudio/cain42-governed-memory", "x": 175, "y": 455},
            {"id": "aether-33", "name": "AETHER-33", "role": "commercial_preview", "status": "EXPERIMENTAL (PRIVATE SOURCE)", "summary": "Tenant-isolated governed memory service with signed tenant exports; not connected to RSI-X.", "website_anchor": "#program-governed-memory", "github_url": "https://github.com/cainstudio/cain-42-aether33-memory", "x": 420, "y": 455},
            {"id": "clawx", "name": "ClawX", "role": "evidence_infrastructure", "status": "TESTED PROTOTYPE", "summary": "Content-addressed SHA-256 SQLite evidence registry preserving proposals, permits, receipts, and failures.", "website_anchor": "#program-clawx", "github_url": "https://github.com/cainstudio/clawx", "x": 660, "y": 455},
            {"id": "evidence-infra", "name": "Evidence & Verification", "role": "evidence_infrastructure", "status": "CANONICAL PUBLIC HUB", "summary": "cain-42-public-evidence, Flight Recorder, Quorum Audit, offline verifiers, Scan 24 audit ledger.", "website_anchor": "#program-evidence-verification", "github_url": "https://github.com/cainstudio/cain-42-public-evidence", "x": 875, "y": 455},
        ],
        "ecosystem_edges": [
            {"from": "cain-42", "to": "rsi-x", "label": "RSI research engine", "integration_state": "implemented_local"},
            {"from": "cain-42", "to": "cain-evo", "label": "D8-PRE-R1 non-executing", "integration_state": "documented_fixture"},
            {"from": "cain-42", "to": "vivi", "label": "Improver experiments", "integration_state": "implemented_local"},
            {"from": "cain-42", "to": "gvo", "label": "Optimization platform", "integration_state": "implemented_local"},
            {"from": "rsi-x", "to": "mcpgate", "label": "Target permit gate (unconnected)", "integration_state": "proposed_unconnected"},
            {"from": "cain-evo", "to": "falsework", "label": "Test integrity gate", "integration_state": "proposed_unconnected"},
            {"from": "vivi", "to": "gvo", "label": "gvo.vivi benchmark harness", "integration_state": "implemented_local"},
            {"from": "gvo", "to": "proofloop", "label": "Verification contract", "integration_state": "documented_fixture"},
            {"from": "mcpgate", "to": "clawx", "label": "D004 fixture receipt adapter", "integration_state": "documented_fixture"},
            {"from": "falsework", "to": "keystone", "label": "KSR-3 study", "integration_state": "documented_fixture"},
            {"from": "proofloop", "to": "clawx", "label": "Result projection", "integration_state": "documented_fixture"},
            {"from": "governed-memory", "to": "aether-33", "label": "Open-core -> service design", "integration_state": "proposed_unconnected"},
            {"from": "clawx", "to": "evidence-infra", "label": "Portable SHA-256 bundles", "integration_state": "implemented_local"},
            {"from": "rsi-x", "to": "evidence-infra", "label": "Sealed public records", "integration_state": "implemented_local"},
        ],
        "programs": [
            {
                "id": "prog-01",
                "slug": "cain-evo",
                "name": "CAIN-EVO",
                "category": "Evolution Architecture",
                "status": "NON-EXECUTING PROTOTYPE (D8-PRE-R1)",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Typed declarative composition, authenticated synthetic quality-diversity selection, versioned improver comparisons, transactional experiment lifecycle, and evidence-linked failure/transfer analysis. Candidate code execution is explicitly disabled and blocked pending D6 and D7-R1.",
                "architecture_steps": ["Typed DAG Spec", "Proposal Schema", "Synthetic QD Archive", "Versioned Improver Compare", "Frozen Lifecycle", "Execution Gate [CLOSED]"],
                "latest_experiment": "D8-PRE-R1 offline verification (2027-01-01): 33/33 acceptance rows, 22 inherited + R1 unit tests, deterministic 100-candidate synthetic replay, 4 synthetic scale profiles.",
                "positive_findings": [
                    "Implemented typed DAG validation, bounded linear composition discovery, authenticated adaptive archive, and immutable fixture indexing.",
                    "Offline verifier (scripts/verify_r1.py) verifies baseline identity, payload SHA-256SUMS, and 22 tests cleanly."
                ],
                "negative_findings": [
                    "Zero candidate code executed; synthetic archive receipts are NOT empirical solver or improver evidence.",
                    "D6 trusted host isolation, D7-R1 file-level rights/provenance audit, D4/D5 execution controls, and D8 scientific evaluation all remain BLOCKED."
                ],
                "known_limitations": [
                    "Explicitly non-executing — NOT an unrestricted autonomous code-evolution engine.",
                    "Does not establish solver improvement, improver improvement, sustained second-order RSI, or AGI.",
                    "Repository grants no open-source license; publication covers the reviewed prototype package only."
                ],
                "repositories": [
                    {"name": "cain-42-evol-architecture-evidence", "url": "https://github.com/cainstudio/cain-42-evol-architecture-evidence", "note": "Branch d8pre-r1/autonomous-evolution-hardening (commit 8682c912). No OSS license."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-evol-architecture-evidence/blob/d8pre-r1/autonomous-evolution-hardening/r1/FINAL_REPORT.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-evol-architecture-evidence && cd cain-42-evol-architecture-evidence && PYTHONDONTWRITEBYTECODE=1 python3 -B scripts/verify_r1.py"
            },
            {
                "id": "prog-02",
                "slug": "vivi",
                "name": "VIVI",
                "category": "Improver Evolution Research",
                "status": "NEGATIVE SCIENTIFIC RESULT (VIVI v2)",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Experimental improver-evolution program testing structured ImproverArchitecture, persistent FailureMemory, and ParetoMAPArchive across matched-budget scheduling families (including WT-PMS), adversarial vectors, and Ed25519-signed evidence.",
                "architecture_steps": ["Parent Improver I0", "FailureMemory", "ParetoMAPArchive", "Candidate I1 -> I2 [STALLED]", "Two-Family Holdout (WT-PMS)", "Ed25519 Signed Evidence"],
                "latest_experiment": "VIVI v2 research report (2027-01-02): 7 experimental arms, 2 unseen scheduling families (including WT-PMS) at matched budget, 14 adversarial vectors, Ed25519-signed evidence. Separately, GVO-002 includes a trusted built-in gvo.vivi exploratory harness (720 runs, CAIN arm NOT RUN).",
                "positive_findings": [
                    "Engineered structured ImproverArchitecture, persistent FailureMemory, ParetoMAPArchive, WT-PMS second family, and Ed25519-signed run artifacts.",
                    "Successfully mutated parent improver from I0 to I1 on development conditions."
                ],
                "negative_findings": [
                    "Scientific outcome was NEGATIVE for the evolved improver on both unseen families.",
                    "Improver evolution stalled at I2 and regressed against strong baselines on unseen holdout families.",
                    "Consistent with Dec 31 60-lineage planned test where evolved improvers did not beat fixed reuse (+0.0002)."
                ],
                "known_limitations": [
                    "VIVI v2 exists as a local research implementation/report without a standalone public repository — no repository mapping is invented.",
                    "Existence of VIVI v2 architecture and signed evidence is NOT proof of successful RSI."
                ],
                "repositories": [
                    {"name": "Local research artifact (no standalone public repo)", "url": None, "note": "VIVI v2 report (2027-01-02) is local; exploratory built-in gvo.vivi runner lives in cainstudio/firme-gvo."},
                    {"name": "firme-gvo (gvo.vivi exploratory harness)", "url": "https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication", "note": "Trusted built-in strategies only; CAIN arm NOT RUN."}
                ],
                "docs_url": "https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/reports/GVO-002_RESULTS.md",
                "reproduction": "Inspect interactive VIVI v2 data in Demo B below; for the separate GVO-002 exploratory gvo.vivi harness: git clone -b gvo/002-platform-publication https://github.com/cainstudio/firme-gvo && PYTHONPATH=src python3 -m gvo.vivi verify evidence/gvo-002-exploratory --replay"
            },
            {
                "id": "prog-03",
                "slug": "gvo",
                "name": "GVO (Governed Verifiable Optimization)",
                "category": "Optimization Platform",
                "status": "OFFLINE EXPERIMENTAL PREVIEW (NON-OSS)",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Toolkit for comparing optimizers against frozen baselines under matched budgets with transactional single-use authorization, independent constraint verification, and Ed25519-signed replayable evidence packs. Commercial sprint playbook is strictly separated from scientific RSI claims.",
                "architecture_steps": ["Frozen Protocol & Baseline", "Eval SDK (Call Accounting)", "Governed Runner (Single-Use Permit)", "Built-In Optimizers", "Constraint Verifier", "Signed Replayable Pack"],
                "latest_experiment": "GVO-002 exploratory study (2027-01-02, commit 805d6133): 720 runs, 23,040 matched objective calls across 20 scheduling + 20 knapsack instances × 3 seeds × 6 arms. Separate deterministic job-shop study tested Simulated Annealing & Tabu Search vs frozen SPT baseline.",
                "positive_findings": [
                    "GVO-002: Archive-guided search achieved mean normalized regret 0.103 vs 0.327 Frozen baseline (+0.224 [0.172, 0.273], dz=1.25, Holm p=0.00244); clean-checkout replay passed byte-for-byte with 31/31 pytest checks.",
                    "Deterministic job-shop scheduling study showed supported improvements for Simulated Annealing and Tabu Search over the frozen SPT baseline under tested conditions."
                ],
                "negative_findings": [
                    "CAIN-derived optimization arm was NOT AUTHORIZED / NOT RUN.",
                    "Hill climbing achieved 0.000 improvement on knapsack; random search regressed on 30% of instances.",
                    "Zero committed customers, zero measured real-world customer ROI, and remote GitHub Actions CI is not yet CI_VERIFIED."
                ],
                "known_limitations": [
                    "Public preview in firme-gvo explicitly does NOT grant an open-source license.",
                    "Trusted built-in workloads only; not a production security boundary or second-order RSI proof."
                ],
                "repositories": [
                    {"name": "firme-gvo", "url": "https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication", "note": "GVO-002 source, benchmarks, signed packs, replay verifier. Proprietary preview (no OSS license)."}
                ],
                "docs_url": "https://github.com/cainstudio/firme-gvo/blob/gvo/002-platform-publication/reports/GVO-002_FINAL.md",
                "reproduction": "git clone -b gvo/002-platform-publication https://github.com/cainstudio/firme-gvo && cd firme-gvo && python3 -m pytest -p no:cacheprovider"
            },
            {
                "id": "prog-04",
                "slug": "rsi-x",
                "name": "RSI-X",
                "category": "Core RSI Engine",
                "status": "EXPERIMENTAL (PRIVATE ENGINE · PUBLIC EVIDENCE)",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "CAIN-42's closed-loop research engine for testing generational solver improvement, improver modification, and inheritance under recorded rules. Note: no public 'cain-42-rsi-x' repository exists; the engine source is private and cain-42-public-evidence is the canonical public evidence repository.",
                "architecture_steps": ["Frozen Problem Suite", "Candidate Generation", "Budgeted Evaluation", "Holdout Exam Gate", "Chained Evidence Seal", "Next Generation"],
                "latest_experiment": "D016–D021 synthesis series & D230–D233 verified architecture studies (2027-01-01) + 60-lineage 6-generation planned improver test (2026-12-31).",
                "positive_findings": [
                    "First-order learning and stored-knowledge reuse repeatedly beat zero-knowledge controls at equal compute (60/60 lineages, +0.0435).",
                    "Historical E172 showed +0.067 one-step second-order gain (39/40 campaigns) and E181 showed 6 consecutive improving generations in 3/3 chains (bounded ready-made changes)."
                ],
                "negative_findings": [
                    "D016–D021: all advancement gates failed on fresh held-out evaluations (e.g., D016 0/48 across 5 audit arms; D019 hybrid 2/16 vs controls 4/16; D020 p=0.0547 with arithmetic regression; D021 p=0.25).",
                    "Generation history (Dec 28): probability of further improvement decayed from 48% to 5% across generations.",
                    "KSR-81R correction (Dec 15): no second-order gain at equal compute."
                ],
                "known_limitations": [
                    "Private engine source code; public verifiers check mathematical consistency of published rows, not engine execution.",
                    "In recorded loops, software signed approvals automatically rather than independent human/external governors."
                ],
                "repositories": [
                    {"name": "cain-42-public-evidence", "url": "https://github.com/cainstudio/cain-42-public-evidence", "note": "Canonical public RSI-X evidence hub (replaces non-existent public cain-42-rsi-x)."},
                    {"name": "cain42-rsi", "url": "https://github.com/cainstudio/cain42-rsi", "note": "Scientist evidence index."},
                    {"name": "cain42-rsi-claims", "url": "https://github.com/cainstudio/cain42-rsi-claims", "note": "Claim-to-evidence ledger."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/IDENTITY.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence && python3 -I check.py"
            },
            {
                "id": "prog-05",
                "slug": "generational-research",
                "name": "CAIN-42 Generational Research",
                "category": "Generational Dynamics",
                "status": "PARTIAL (FIRST-ORDER LIBRARY REUSE ONLY)",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Longitudinal study of multi-generation lineages (Stage 20.33, five-generations-2026-12-30, D230 shifted 8D, and generation-history-2026-12-28 across 3,584 recorded generations).",
                "architecture_steps": ["Gen 0 Seed", "Candidate Mutation", "Held-Out Verification", "Library Promotion", "Gen N Inheritance", "Decay Audit"],
                "latest_experiment": "D230 generational study (2027-01-01, 8 seeds × 24 shifted 8D synthetic cases, budget 35) and five-generations-2026-12-30 (48 worlds).",
                "positive_findings": [
                    "Five joined generations (Dec 30): inherited library rose 32.7 → 41.0 → 50.7 → 61.9 → 69.2 / 100 vs 34.1 wiped in worlds with recurring sub-parts.",
                    "1,792 of 3,584 generations have complete linked evidence; 477 of 3,024 scored generations improved on held-out tasks."
                ],
                "negative_findings": [
                    "D230 generational run: G1/G2/G4 accepted, G3 rejected (no gain), G5 rejected (regression); updates were scaffolded.",
                    "Generation-history (Dec 28): chance of another improvement fell from 47.6% to 5.4%; five-generations gained 0 in worlds without recurring parts."
                ],
                "known_limitations": [
                    "A generation number is NOT proof of compounding or higher-order RSI.",
                    "In five-generation-writer pilot, generation 5 (61.1%) trailed both simple reuse (63.9%) and one long run (63.6%)."
                ],
                "repositories": [
                    {"name": "cain-42-public-evidence (generation-history)", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/generation-history-2026-12-28", "note": "3,584-generation census & decay analysis."},
                    {"name": "cain42-rsi-lineage", "url": "https://github.com/cainstudio/cain42-rsi-lineage", "note": "Lineage records and analysis."},
                    {"name": "CAIN42-GENERATIONAL-RSI", "url": "https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI", "note": "Generational RSI portal & archives."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/generation-history-2026-12-28/README.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence/generation-history-2026-12-28 && python3 -I test_verify_generations.py"
            },
            {
                "id": "prog-06",
                "slug": "algorithm-invention",
                "name": "Algorithm Invention",
                "category": "Program Synthesis",
                "status": "PARTIAL (BOUNDED SYNTHETIC SYNTHESIS)",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Typed program synthesis, finite-grammar search, counterexample-guided deductive refinement (D233), and non-LLM small-function synthesis (cain-writes-code-2026-12-31, D231 P3, D016–D021).",
                "architecture_steps": ["Formal / I-O Spec", "Typed Grammar / AST", "Counterexample Refinement", "Matched-Budget Eval", "Library Reuse"],
                "latest_experiment": "D233 deductive synthesis (2027-01-01, 24 problems × 5 seeds, 5 matched arms) and D231 P3 finite-grammar synthesis (450 held-out evals/control).",
                "positive_findings": [
                    "D233 full arm achieved 96.67% vs 54.83% random typed AST, 40.50% prior emitter, 39.33% spec-only, 10.00% param-only.",
                    "cain-writes-code (Dec 31): solved 21.6/34 small functions from examples without an LLM (15.2 without own library).",
                    "human-design-beaten (Dec 11): 97.9% vs 82.9% human-designed baseline on internal synthetic tasks."
                ],
                "negative_findings": [
                    "D233 exact paired two-sided sign-flip p = 0.0625, Holm-adjusted p = 0.25 (NOT significant at alpha=0.05); two nonlinear cases scored 52% and 76%, scheduling 92% vs 100% prior emitter.",
                    "D231 P3: C9 98.44% vs C8 98.22% accuracy difference NOT established (95% CI 0.00 to +0.67 pp).",
                    "cain-writes-code: 7 of 12 harder tasks were never solved; generations 2 and 3 added nothing."
                ],
                "known_limitations": [
                    "Finite grammar and short synthetic functions — NOT open-ended algorithm discovery escaping human-designed strategy catalogs.",
                    "Packing replication (cain-42-packing-replication): a published 2002 packing rule beats CAIN-42 formulas on long streams."
                ],
                "repositories": [
                    {"name": "cain42-synth-playground", "url": "https://github.com/cainstudio/cain42-synth-playground", "note": "Open-core deterministic synthesis sandbox."},
                    {"name": "cain-42-packing-replication", "url": "https://github.com/cainstudio/cain-42-packing-replication", "note": "MIT-licensed 15-second counterexample test where a 2002 rule beats CAIN-42."},
                    {"name": "cain-42-study-ksr2-keystone-supreme-rsi-evolution", "url": "https://github.com/cainstudio/cain-42-study-ksr2-keystone-supreme-rsi-evolution", "note": "Historical KEYSTONE KSR-2 study."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/evidence/2027-01-01-research-and-engineering.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-packing-replication && cd cain-42-packing-replication && python3 run.py"
            },
            {
                "id": "prog-07",
                "slug": "meta-evolution",
                "name": "Meta-Evolution",
                "category": "Higher-Order RSI",
                "status": "NOT ESTABLISHED IN GENERAL",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Investigating second-order (improving the improver) and third-order (improving how the improver improves) meta-evolution across E172, KSR-81R, L3 rule-search, 60-lineage planned tests, and VIVI v2.",
                "architecture_steps": ["Order 1: Solver Search", "Order 2: Improver Search", "Order 3: Meta-Improver", "Equal-Compute Gate", "Unseen-Family Transfer"],
                "latest_experiment": "VIVI v2 (2027-01-02, negative on both unseen families) and 60-lineage planned test (2026-12-31, +0.0002 vs fixed reuse); L3 rule-search (2026-12-18).",
                "positive_findings": [
                    "E172 (Nov 24, re-audited Dec 29): one-step second-order gain of +0.067 (39/40 campaigns) and +0.077 repeat (20/20).",
                    "LSD-Engine L2/L3 follow-up (Dec 18): fixing probe alignment (`probe_levels=hard`) raised `use_library` discovery to 7/8 seeds (held-out 0.554 vs 0.482)."
                ],
                "negative_findings": [
                    "VIVI v2 (Jan 2): stalled at I2 and regressed on both unseen families.",
                    "60-lineage planned test (Dec 31): +0.0002 [-0.0001, +0.0005] vs fixed reuse; 12 of 14 planned tests for self-improving improvers were NOT won.",
                    "Third-order (L3): 2/8 vs 0/8 runs at 3.9× compute (could be chance); multi-generation third-order test was stopped."
                ],
                "known_limitations": [
                    "One-step bounded gain (E172) does NOT establish sustained second-order RSI.",
                    "Third-order and higher-order meta-evolution remain NOT ESTABLISHED."
                ],
                "repositories": [
                    {"name": "cain-42-public-evidence (SECOND_ORDER & THIRD_ORDER)", "url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/SECOND_ORDER.md", "note": "Canonical wins-and-losses ledger for second- and third-order studies."},
                    {"name": "cain-42-e150-174-evidence", "url": "https://github.com/cainstudio/cain-42-e150-174-evidence", "note": "Sealed E172 raw rows."},
                    {"name": "cain-42-evolution-evidence", "url": "https://github.com/cainstudio/cain-42-evolution-evidence", "note": "Sealed E111..E124 evolution records."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/THIRD_ORDER.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence && python3 -I second-order-audit-2026-12-29/recalc_e172.py"
            },
            {
                "id": "prog-08",
                "slug": "compounding-and-inheritance",
                "name": "Compounding and Inheritance",
                "category": "Cumulative Progress",
                "status": "BOUNDED FIRST-ORDER ONLY · 2ND-ORDER NOT ESTABLISHED",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Evaluating whether gains accumulate across generations without hidden compute advantages — reconciling E181, E184/E185, E186, E187, E201–E203, 45-worlds, and five-tests-no-compounding.",
                "architecture_steps": ["Parent Artifacts", "Selection Filter", "Equal-Compute Control", "Child Lineage", "Audit & Recount"],
                "latest_experiment": "five-tests-no-compounding (2026-12-29) & compounding-45-worlds (2026-12-29) & inherited-step-size (2026-12-30).",
                "positive_findings": [
                    "E181: 6 consecutive generations beat their parent in 3/3 chains (+0.26 to +0.28 total; ~91% in gens 1–3).",
                    "E187: 5 consecutive steps (~3% to 25–27% solved vs 6–7% fixed search at equal total compute).",
                    "Two abilities together (Dec 29): +10.8/100 synergy over sum of parts alone in 45 simulated worlds."
                ],
                "negative_findings": [
                    "five-tests-no-compounding (Dec 29): all 4 preregistered compounding gates FAILED.",
                    "compounding-45-worlds (Dec 29): +3.2/100 gain vanished (0.0 [-2.5, +2.5]) when rival received 35% more compute.",
                    "E185 audit of E184: 62 of 144 'new' tasks behaved like practice tasks; strict recount reduced gain. E203 failed on new task families; E180 went flat after gen 1."
                ],
                "known_limitations": [
                    "E181 uses up 6 ready-made changes without altering the improver — it is bounded first-order accumulation, NOT second-order compounding.",
                    "In two-abilities-2026-12-29, a textbook method solved 86.4/100 vs CAIN's 54.2/100."
                ],
                "repositories": [
                    {"name": "cain-42-public-evidence (COMPOUNDING.md)", "url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/COMPOUNDING.md", "note": "Full compounding ledger."},
                    {"name": "cain-42-study-e181-compounding-chains", "url": "https://github.com/cainstudio/cain-42-study-e181-compounding-chains", "note": "E181 raw 6-gen chains."},
                    {"name": "cain-42-study-e185-audit-of-e184", "url": "https://github.com/cainstudio/cain-42-study-e185-audit-of-e184", "note": "Self-audit correcting E184."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/COMPOUNDING.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence/compounding-45-worlds-2026-12-29 && python3 -I check.py"
            },
            {
                "id": "prog-09",
                "slug": "cross-family-transfer",
                "name": "Cross-Family Transfer",
                "category": "Generalization",
                "status": "MIXED / NEGATIVE ON UNLIKE FAMILIES",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Measuring whether solvers, libraries, and evolved improvers generalize to unseen problem families — and quantifying negative transfer when domains differ.",
                "architecture_steps": ["Source Family", "Filtering / Selection", "Target Unseen Family", "Negative-Transfer Audit", "Matched Control"],
                "latest_experiment": "D230 transfer study (2027-01-01, 12 target domains × 10 seeds) & transfer-and-causes-2026-12-31 & VIVI v2 two-family holdout (2027-01-02).",
                "positive_findings": [
                    "D230 selective filtering reduced negative-transfer rate to 0.292 vs 0.500 similarity-based and 0.667 unfiltered across 12 target domains.",
                    "Scoreboard new synthetic families: +0.0146 [+0.0104, +0.0187] within closely related internal generators."
                ],
                "negative_findings": [
                    "carried-library-2026-12-30: carrying a library from an unrelated world caused -30/100 task harm.",
                    "Scoreboard unseen family transfer (first engine, 60 pairs): -0.0141 [-0.0257, -0.0025].",
                    "transfer-and-causes-2026-12-31: carrying a solver to an unlike problem mostly hurt; trying each option briefly nearly matched knowing the best one."
                ],
                "known_limitations": [
                    "Cross-domain generalization to genuinely different real-world task families remains NOT ESTABLISHED.",
                    "VIVI v2 regressed on both unseen scheduling families (including WT-PMS)."
                ],
                "repositories": [
                    {"name": "cain-42-frontier-research-lines", "url": "https://github.com/cainstudio/cain-42-frontier-research-lines", "note": "Transfer, CLADDER, ARC, and lineage exchange evidence."},
                    {"name": "cain-42-public-evidence (transfer-and-causes)", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/transfer-and-causes-2026-12-31", "note": "Dec 31 transfer & negative findings."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/transfer-and-causes-2026-12-31",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && ls transfer-and-causes-2026-12-31 carried-library-2026-12-30"
            },
            {
                "id": "prog-10",
                "slug": "superorganism-research",
                "name": "Superorganism Research",
                "category": "Collective Intelligence",
                "status": "RESEARCH GOAL ONLY · CAPABILITY NOT ESTABLISHED",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Historical and collective-coordination research investigating multi-agent colonies, Byzantine error tolerance (E356), and governed shared memory. Explicitly clarified in Dec 2026: 'Superorganism' is a research goal, not an achieved capability.",
                "architecture_steps": ["Colony Agents", "Byzantine Fault Model", "Quorum Consensus", "Governed Shared Memory", "Claim Audit (E155/E356)"],
                "latest_experiment": "Historical E155 (preregistered) & E356 (preregistered Byzantine error colonies) + one-liar-in-a-team-2026-12-30 & when-agreement-misleads-2026-12-30.",
                "positive_findings": [
                    "E356 (preregistered): supported governed collective correctness under Byzantine error (colonies vs single researchers) in bounded test conditions."
                ],
                "negative_findings": [
                    "E155 (sealed, preregistered): Superorganism capability claim NOT supported.",
                    "cain-42-agi-rsi-claim-audit (Dec 4): formally recorded that calling CAIN-42 an 'AGI-RSI superorganism' is NOT supported by evidence.",
                    "when-agreement-misleads (Dec 30): common-error voting found a right minority less often than standard baseline (-7.7 and -2.0 points)."
                ],
                "known_limitations": [
                    "Historical website pages carrying 'AGI-RSI superorganism' headlines are superseded and flagged in our reconciliation audit.",
                    "Superorganism checksum defect F08 remains tracked in SUPERORGANISM_STATUS.md."
                ],
                "repositories": [
                    {"name": "CAIN-42-Superorganism", "url": "https://github.com/cainstudio/CAIN-42-Superorganism", "note": "Historical census of 452 studies retained for transparency."},
                    {"name": "cain-42-agi-rsi-claim-audit", "url": "https://github.com/cainstudio/cain-42-agi-rsi-claim-audit", "note": "Signed self-audit refuting the 'AGI-RSI superorganism' label."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/SUPERORGANISM_STATUS.md",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-agi-rsi-claim-audit && ls -la"
            },
            {
                "id": "prog-11",
                "slug": "falsework",
                "name": "FALSEWORK",
                "category": "Test Integrity & Anti-Reward-Hacking",
                "status": "OPEN CORE v0.1 + V2 RESEARCH REPORT",
                "evidence_maturity": "IMPLEMENTED",
                "summary": "Deterministic static analyzer that detects fake, tautological, stubbed, or always-passing tests produced by coding agents. Strictly separates the Jan 2, 2027 FALSEWORK v2 research evaluation from the open-core v0.1 CLI (cain42-falsework) and historical live-eval record.",
                "architecture_steps": ["Python Test Source", "AST Static Parser", "Tautology / Stub / Constant Rules", "Severity Classifier", "Disclosed Runtime Blind Spots"],
                "latest_experiment": "FALSEWORK v2 report (2027-01-02): 14/14 static-detectable attacks blocked, 14/16 overall adversarial cases detected, 0/12 benign false positives, 2 disclosed runtime blind spots. Open-core commit cc883fbe (2026-12-30).",
                "positive_findings": [
                    "FALSEWORK v2 research report: 14/14 static-detectable attacks blocked, 14/16 overall adversarial cases detected, 0/12 benign false positives.",
                    "Open-core CLI (cain42-falsework): zero-LLM deterministic AST scanner catching empty tests, tautologies, constant comparisons, missing assertions, and swallowed exceptions."
                ],
                "negative_findings": [
                    "FALSEWORK v2: 2 of 16 adversarial cases (runtime blind spots) evaded static detection.",
                    "Open-core v0.1 (defect F14, Dec 28): missed 8 of 12 fake tests prior to Dec 28–30 hardening patches; historical live eval caught 9/13 and missed 4/13."
                ],
                "known_limitations": [
                    "Static detection NEVER proves test correctness and NEVER guarantees zero reward hacking.",
                    "Do not conflate FALSEWORK v2 research measurements with the older public open-core v0.1 implementation."
                ],
                "repositories": [
                    {"name": "cain42-falsework", "url": "https://github.com/cainstudio/cain42-falsework", "note": "Open-core Python CLI (Apache-2.0, commit cc883fbe)."},
                    {"name": "cain-42-falsework-live-eval", "url": "https://github.com/cainstudio/cain-42-falsework-live-eval", "note": "26-sample historical live eval (9/13 caught, 4 misses published)."},
                    {"name": "cain-42-falsework", "url": "https://github.com/cainstudio/cain-42-falsework", "note": "Historical signed evidence package."}
                ],
                "docs_url": "https://github.com/cainstudio/cain42-falsework#readme",
                "reproduction": "git clone https://github.com/cainstudio/cain42-falsework && cd cain42-falsework && pip install -e . && falsework scan tests/"
            },
            {
                "id": "prog-12",
                "slug": "mcpgate",
                "name": "MCPGate",
                "category": "Execution Governance",
                "status": "EXPERIMENTAL · LEVEL 3 WITNESS FIXTURE",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Authorization enforcement layer implementing NO AUTHORIZATION -> NO EXECUTION via scoped permits, replay protection, and signed receipts. Core enforcement source is proprietary; public evidence covers Directive 004/005 fixtures and the open-core attack suite.",
                "architecture_steps": ["Tool Proposal", "Scoped Permit Check", "mTLS Witness Transport", "Replay & Revocation Check", "Signed Receipt", "Offline Verification"],
                "latest_experiment": "Directive 004 & 005 fixtures (2027-01-01): 15 new tests + 26 witness regressions + 24 Phase 1 regressions + 27 local defensive cases; reached Level 3 witness-observed completion for one harmless operation.",
                "positive_findings": [
                    "Directive 004 reached Level 3 witness-observed completion with mutually authenticated witness transport, scoped permits, signed receipts, and 29/29 local package hashes.",
                    "Directive 005 added local checkpoint registration/closure, trust revisions, replay checks, and revocation cutoff tests; clean offline verifier accepted Level 3 and refused Level 4."
                ],
                "negative_findings": [
                    "Witness and evaluator shared a single administrator — Level 4, independent administrative trust, cross-host custody, and customer production deployment are NOT established.",
                    "Earlier internal attacks bypassed an internal approval gate in 14 of 19 tries (DIRECTIVE_211_TO_217.md).",
                    "Compromised-executor and out-of-band host execution risks remain unresolved; MCPGate is NOT yet connected to RSI-X."
                ],
                "known_limitations": [
                    "Proprietary enforcement source was outside Scan 24 lock.",
                    "cain42-governance-attack-suite tests a small default-deny research runner, NOT the hosted MCPGate product."
                ],
                "repositories": [
                    {"name": "cain42-governance-attack-suite", "url": "https://github.com/cainstudio/cain42-governance-attack-suite", "note": "37 isolation/bypass tests on default-deny research runner."},
                    {"name": "cain-42-public-evidence (Directive 004/005)", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/evidence/2027-01-01-directive-004", "note": "Public fixture receipts and offline verification."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/evidence/2027-01-01-research-and-engineering.md",
                "reproduction": "git clone https://github.com/cainstudio/cain42-governance-attack-suite && cd cain42-governance-attack-suite && python3 -m pytest"
            },
            {
                "id": "prog-13",
                "slug": "clawx",
                "name": "ClawX",
                "category": "Evidence Registry & Provenance",
                "status": "TESTED PROTOTYPE (LOCAL REGISTRY)",
                "evidence_maturity": "LOCALLY_REPRODUCED",
                "summary": "Content-addressed SHA-256 SQLite evidence registry that preserves proposals, permits, receipts, evaluations, failures, and generations without acquiring permission to execute anything. Distinct from the hosted clawx.click surface.",
                "architecture_steps": ["Artifact Digest (SHA-256)", "Transactional SQLite Ingest", "Typed Provenance Graph", "Failure & Conflict Retention", "Exact-Cover Portable Export", "Offline OpenSSL Verify"],
                "latest_experiment": "ClawX local prototype verification (2027-01-01): full unittest suite + SHA256SUMS + Directive 004 native 4-signature Ed25519 fixture projection/ingest/export/verify.",
                "positive_findings": [
                    "Implemented transactional SQLite ingestion, idempotent re-ingest, preservation of conflicting and rejected records, exact-cover portable export, and fresh-DB recovery.",
                    "Native OpenSSL 3 fixture adapter verifies 4 Ed25519 signatures and artifact bindings of Directive 004 base fixture with zero external Python packages."
                ],
                "negative_findings": [
                    "Not a hosted service, not connected to live RSI-X or MCPGate production services, and does not award independent result verdicts.",
                    "Hash-chain and digest integrity prove byte identity, NOT truthfulness or completeness of recorded claims."
                ],
                "known_limitations": [
                    "Outside Scan 24's 15-repo lock.",
                    "End-to-end proposal -> permit -> dispatch -> observation -> result -> publication linkage across products remains a proposed contract."
                ],
                "repositories": [
                    {"name": "clawx", "url": "https://github.com/cainstudio/clawx", "note": "Local SQLite registry prototype (Apache-2.0, stdlib Python 3.11+ & OpenSSL 3)."}
                ],
                "docs_url": "https://github.com/cainstudio/clawx#readme",
                "reproduction": "git clone https://github.com/cainstudio/clawx && cd clawx && python3 -B -m unittest discover -s tests -v && sha256sum --strict -c manifests/SHA256SUMS"
            },
            {
                "id": "prog-14",
                "slug": "proofloop",
                "name": "PROOFLOOP",
                "category": "Fix Verification",
                "status": "OPEN CORE CLI",
                "evidence_maturity": "IMPLEMENTED",
                "summary": "Deterministic open-core CLI that binds a failing pre-fix test, a code change, and a passing post-fix rerun into a verifiable evidence bundle. Distinct from the historical signed evidence collection (cain-42-proofloop).",
                "architecture_steps": ["Capture Failing Test", "Apply Candidate Fix", "Rerun Exact Command", "Diff & Bundle Manifest", "Offline Bundle Check"],
                "latest_experiment": "Open-core hardening (2027-01-01): closed F13 defect where a different post-fix command could be accepted as proof; included in Scan 24 open-core test suite.",
                "positive_findings": [
                    "Clean local CLI verifying that the identical command fails before the fix and passes after.",
                    "Passed open-core regression tests in Scan 24."
                ],
                "negative_findings": [
                    "Open-core bundles are local and unsigned.",
                    "D004/D005 external-evaluator handoff remains a design/local fixture, NOT a deployed PROOFLOOP connector."
                ],
                "known_limitations": [
                    "A before/after bundle proves one test flipped from fail to pass — NOT general program correctness.",
                    "Must be paired with test-integrity checks (e.g., FALSEWORK) to deter tautological tests."
                ],
                "repositories": [
                    {"name": "cain42-proofloop", "url": "https://github.com/cainstudio/cain42-proofloop", "note": "Open-core CLI (Apache-2.0)."},
                    {"name": "cain-42-proofloop", "url": "https://github.com/cainstudio/cain-42-proofloop", "note": "Historical signed evidence collection."}
                ],
                "docs_url": "https://github.com/cainstudio/cain42-proofloop#readme",
                "reproduction": "git clone https://github.com/cainstudio/cain42-proofloop && cd cain42-proofloop && python3 -m pytest"
            },
            {
                "id": "prog-15",
                "slug": "governed-memory",
                "name": "Governed Memory & AETHER-33",
                "category": "Agent Memory",
                "status": "OPEN CORE + EXPERIMENTAL SERVICE",
                "evidence_maturity": "IMPLEMENTED",
                "summary": "Provenance-aware agent memory with explicit write policies, contradiction handling, and hash-chained audit logs (cain42-governed-memory open core) alongside AETHER-33 tenant-isolated memory service evidence (cain-42-aether33-memory).",
                "architecture_steps": ["Write Policy Gate", "Provenance Tagging", "Injection Quarantine", "Hash-Chained Audit Log", "Verifiable Export"],
                "latest_experiment": "Open-core F12 repair (2026-12-30, hash-chain reorder/delete detection) & AETHER-33 live external check record (15/15 checks, signed tenant export).",
                "positive_findings": [
                    "cain42-governed-memory closed F12 (detects deleted, reordered, or altered entries in local tests).",
                    "AETHER-33 published 15/15 external check evidence and offline-verifiable signed tenant exports."
                ],
                "negative_findings": [
                    "Open-core Governed Memory log is unsigned; without an external anchor, a truncated log can still look consistent (F05/F12 boundary).",
                    "AETHER-33 source code is private and NOT connected to RSI-X."
                ],
                "known_limitations": [
                    "Lasting cross-field memory retention across long breaks is NOT established in CAIN-42.",
                    "Unrelated carried memory degraded performance (-30/100 tasks in carried-library-2026-12-30)."
                ],
                "repositories": [
                    {"name": "cain42-governed-memory", "url": "https://github.com/cainstudio/cain42-governed-memory", "note": "Open-core governed memory (Apache-2.0)."},
                    {"name": "cain-42-aether33-memory", "url": "https://github.com/cainstudio/cain-42-aether33-memory", "note": "AETHER-33 public evidence (source private)."},
                    {"name": "cain-42-rsi-governed-memory-docket", "url": "https://github.com/cainstudio/cain-42-rsi-governed-memory-docket", "note": "Historical KSR-28P / FRD-1 docket."}
                ],
                "docs_url": "https://github.com/cainstudio/cain42-governed-memory#readme",
                "reproduction": "git clone https://github.com/cainstudio/cain42-governed-memory && cd cain42-governed-memory && python3 -m pytest"
            },
            {
                "id": "prog-16",
                "slug": "evidence-verification",
                "name": "Evidence Verification & Audit Infrastructure",
                "category": "Verification & Provenance",
                "status": "CANONICAL · SCAN 24 PASS 7/7 (PUBLIC SCOPE)",
                "evidence_maturity": "CI_VERIFIED",
                "summary": "Offline verifiers, SHA-256 manifests, Ed25519 signature checks, Flight Recorder, Quorum Audit, verifier red-teaming, and the Scan 15–24 owner-commissioned audit trail.",
                "architecture_steps": ["SHA-256 Manifests", "Offline Checkers (check.py)", "CI Gate Enforcement", "Verifier Red-Team", "Commissioned Audit (Scan 24)"],
                "latest_experiment": "Scan 24 (2027-01-01): PASS 7/7 across 15 locked public repos, 386/386 open-core tests, 37/37 isolation tests, 79 evidence packs verified, 0 drift; ecosystem evidence archive PR #124 (2027-01-01).",
                "positive_findings": [
                    "All 7 Scan 24 audit items passed with zero active defects on the locked public-evidence scope.",
                    "Automated CI (cain-42-public-evidence) rejects unsupported claims and dead links; 21/21 tamper attacks on generation checks detected."
                ],
                "negative_findings": [
                    "5 non-blocking INFO notes (S24-01..S24-05) plus 2 carried over from Scan 23.",
                    "Ecosystem catalog indexes 1,212 rows / 45,000+ files, but indexing does NOT mirror, verify, or independently replicate full payloads."
                ],
                "known_limitations": [
                    "Owner-commissioned audit is NOT independent scientific replication, security certification, or private-engine validation.",
                    "A signed or checksum-verified evidence pack proves byte integrity only — NOT that its scientific claims are true."
                ],
                "repositories": [
                    {"name": "cain-42-public-evidence", "url": "https://github.com/cainstudio/cain-42-public-evidence", "note": "Primary public evidence repository and check.py."},
                    {"name": "cain42-flight-recorder", "url": "https://github.com/cainstudio/cain42-flight-recorder", "note": "Open-core run recorder & differ."},
                    {"name": "cain42-quorum-audit", "url": "https://github.com/cainstudio/cain42-quorum-audit", "note": "Open-core quorum policy checker."},
                    {"name": "cain-42-verifier-redteam", "url": "https://github.com/cainstudio/cain-42-verifier-redteam", "note": "Tamper-resistance tests for verifiers."}
                ],
                "docs_url": "https://github.com/cainstudio/cain-42-public-evidence#external-audit-scan-24-1-january-2027",
                "reproduction": "git clone https://github.com/cainstudio/cain-42-public-evidence && cd cain-42-public-evidence && python3 -I check.py && python3 -I ecosystem/verify_ecosystem.py"
            },
            {
                "id": "prog-17",
                "slug": "level-e-replication",
                "name": "Level E & Class E Scientific Replication",
                "category": "Independent Replication",
                "status": "OPEN · 0 CLASS E REPLICATIONS COMPLETED",
                "evidence_maturity": "DOCUMENTED",
                "summary": "Public replication program distinguishing offline integrity checks, Class D frozen-engine reruns, and Class E unaffiliated scientific replication on fresh holdouts.",
                "architecture_steps": ["Frozen Protocol & Seeds", "Public Replication Kit", "Class D: External Frozen Rerun [1]", "Class E: Unaffiliated Re-Implementation [0]", "Open Falsification Call"],
                "latest_experiment": "Class E replication release candidate (inherited-step-size-2026-12-30) & KSR-81R Class D attestation (Darla Brown, 2026-12-15, Zenodo 10.5281/zenodo.25246277).",
                "positive_findings": [
                    "Darla Brown executed the frozen KSR-81R engine on independent hardware (Android/Termux aarch64) and signed an Ed25519 attestation matching 14/14 primary and 2/2 structural results (Class D).",
                    "Amanda (1amanda-ctrl) signed a paid offline check of 165 verifiers across 100 public repositories."
                ],
                "negative_findings": [
                    "0 Class E independent scientific replications completed.",
                    "KSR-81R (the engine reproduced in Class D) itself shows NO second-order gain at equal compute after the Dec 15, 2026 correction.",
                    "Level E meta-improvement criteria remain NOT ESTABLISHED."
                ],
                "known_limitations": [
                    "Darla Brown's independence is self-declared and raw run outputs are not yet public.",
                    "Most core RSI-X engines remain private, limiting what unaffiliated researchers can rerun from source."
                ],
                "repositories": [
                    {"name": "cain-42-level-e-program", "url": "https://github.com/cainstudio/cain-42-level-e-program", "note": "Level E definitions, calibration, and gate evidence."},
                    {"name": "cain42-class-e-replication-release", "url": "https://github.com/cainstudio/cain42-class-e-replication-release", "note": "Frozen study & fresh-seed tooling (not a Class E designation)."},
                    {"name": "cain42-rsi-reproduction", "url": "https://github.com/cainstudio/cain42-rsi-reproduction", "note": "Clean-room reproduction instructions."},
                    {"name": "cain-42-external-review-ledger", "url": "https://github.com/cainstudio/cain-42-external-review-ledger", "note": "External review and Class D ledger."}
                ],
                "docs_url": "https://github.com/cainstudio/cain42-class-e-replication-release",
                "reproduction": "git clone https://github.com/cainstudio/cain42-class-e-replication-release && cd cain42-class-e-replication-release && cat README.md"
            },
        ],
        "governance_pipeline": [
            {
                "step": 1,
                "name": "Agent Proposes",
                "component": "CAIN-42 / RSI-X / Optimizer",
                "current_state": "IMPLEMENTED (LOCAL)",
                "target_state": "Untrusted candidate proposal with canonical digest and declared budget.",
                "limit": "Candidate code execution in CAIN-EVO remains blocked; GVO accepts trusted built-ins only."
            },
            {
                "step": 2,
                "name": "CAIN Decides",
                "component": "CAIN Governance Core / Quorum Audit",
                "current_state": "IN DEVELOPMENT (LOCAL BRANCHES)",
                "target_state": "Multi-party policy & budget authorization issuing a single-use cryptographic permit.",
                "limit": "In recorded RSI-X loops, software signed approvals automatically; Quorum Audit names are self-asserted."
            },
            {
                "step": 3,
                "name": "MCPGate Enforces",
                "component": "MCPGate / Default-Deny Runner",
                "current_state": "LEVEL 3 FIXTURE (UNCONNECTED TO RSI-X)",
                "target_state": "Mandatory cross-host enforcement with revocation, expiry, and replay rejection.",
                "limit": "Directive 004/005 used one shared administrator; compromised-executor & out-of-band risks unresolved."
            },
            {
                "step": 4,
                "name": "Worker Executes",
                "component": "Isolated Sandbox / Governed Runner",
                "current_state": "BLOCKED FOR UNTRUSTED CODE (D6)",
                "target_state": "Physically/VM-isolated execution with sealed holdouts and metered compute.",
                "limit": "D6 trusted-host isolation and D2-A7/D3-A13 namespace/holdout separation remain BLOCKED."
            },
            {
                "step": 5,
                "name": "Independent Verifier Checks",
                "component": "PROOFLOOP / FALSEWORK / Offline Verifier",
                "current_state": "LOCAL VERIFIERS (NOT INDEPENDENT)",
                "target_state": "Independently administered witness + anti-reward-hacking gate + external checkpoint.",
                "limit": "FALSEWORK has 2 disclosed runtime blind spots; no independent external checkpoint custody yet."
            },
            {
                "step": 6,
                "name": "ClawX Preserves",
                "component": "ClawX Content-Addressed Registry",
                "current_state": "TESTED LOCAL PROTOTYPE (UNCONNECTED)",
                "target_state": "Tamper-evident append-only retention of both successes and failures across hosts.",
                "limit": "Local SQLite prototype only; hash-chain integrity does not prove claim truthfulness."
            }
        ],
        "timeline": [
            {"date": "2026-11-24", "program": "RSI-X", "kind": "study", "title": "E172 & E181 bounded experiments sealed", "summary": "E172 showed +0.067 one-step second-order gain (39/40 campaigns, zero on unseen wording); E181 showed 6 improving generations across 3 chains using 6 fixed changes.", "url": "https://github.com/cainstudio/cain-42-e150-174-evidence/tree/HEAD/bundles/e172-self-improved-process-2026-11-24"},
            {"date": "2026-12-04", "program": "Governance", "kind": "correction", "title": "Claim Audit refutes 'AGI-RSI Superorganism' label", "summary": "Signed self-audit recorded ARC-AGI-1 2/400 baseline and formally stated 'AGI-RSI superorganism' is NOT supported.", "url": "https://github.com/cainstudio/cain-42-agi-rsi-claim-audit"},
            {"date": "2026-12-08", "program": "Verification", "kind": "audit", "title": "Paid external offline review signed (Amanda)", "summary": "Amanda (1amanda-ctrl) signed PASS on 165 offline checks across 100 public repositories. Paid review, not Class E scientific replication.", "url": "https://github.com/cainstudio/cain-42-external-review-ledger"},
            {"date": "2026-12-11", "program": "Algorithm Invention", "kind": "study", "title": "Human-design-beaten synthetic benchmark", "summary": "CAIN-42 search solved 97.9% vs 82.9% human-designed procedure on internal synthetic problems.", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/human-design-beaten-2026-12-11"},
            {"date": "2026-12-15", "program": "Level E Replication", "kind": "correction", "title": "KSR-81R Class D rerun (Darla Brown) & equal-compute correction", "summary": "Darla Brown independently reproduced frozen KSR-81R (14/14 primary results, Zenodo 10.5281/zenodo.25246277, self-declared independence). Same-day KSR-81R correction disclosed NO second-order gain at equal compute.", "url": "https://zenodo.org/records/25246277"},
            {"date": "2026-12-18", "program": "Meta-Evolution", "kind": "study", "title": "Rule-search L3 exploratory study", "summary": "Third-order probe reached 2/8 vs 0/8 runs at 3.9× compute (indistinguishable from chance; L3/L4/L5/L6 NOT ESTABLISHED).", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/rule-search-2026-12-18"},
            {"date": "2026-12-28", "program": "Generational Research", "kind": "negative", "title": "Generation history decay & FALSEWORK F14 disclosure", "summary": "Census of 3,584 generations showed chance of further improvement fell from 48% to 5%. Open-core FALSEWORK v0.1 disclosed 8/12 missed fake tests (subsequently patched Dec 28–30).", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/generation-history-2026-12-28"},
            {"date": "2026-12-29", "program": "Compounding", "kind": "negative", "title": "Five planned compounding tests fail all 4 gates; E172 re-audited", "summary": "five-tests-no-compounding failed all 4 gates; 45-worlds gain vanished at +35% rival compute; E172 audit confirmed +0.067 with 0 gain on unseen wording.", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/five-tests-no-compounding-2026-12-29"},
            {"date": "2026-12-30", "program": "Governance", "kind": "audit", "title": "Scan 23 commissioned audit PASS 7/7 & carried-library harm", "summary": "Grokbot Scan 23 passed 7/7 on 15 locked public repos (386/386 open-core tests, 73 packs). Same day: carried-library-2026-12-30 showed -30/100 harm on unrelated worlds.", "url": "https://github.com/cainstudio/cain-42-public-evidence#external-ai-audit-scan-23-30-december-2026"},
            {"date": "2026-12-31", "program": "RSI-X", "kind": "negative", "title": "Identity transition & 60-lineage planned improver test (NEGATIVE)", "summary": "CAIN-42 framed around 5 research areas (direction, not finished system). Preregistered 60-lineage 6-gen test: stored knowledge helped (+0.0435, 60/60), but evolved improver gave +0.0002 [-0.0001, +0.0005] vs fixed reuse.", "url": "https://github.com/cainstudio/cain-42-public-evidence/tree/main/improver-of-improvers-planned-2026-12-31"},
            {"date": "2027-01-01", "program": "CAIN-EVO", "kind": "milestone", "title": "CAIN-EVOL D8-PRE-R1 non-executing prototype published", "summary": "Typed DAG composition, synthetic QD archive, versioned improver comparisons, 33/33 acceptance rows. Execution gate remains CLOSED (D6/D7-R1 blocked).", "url": "https://github.com/cainstudio/cain-42-evol-architecture-evidence"},
            {"date": "2027-01-01", "program": "Governance", "kind": "audit", "title": "Scan 24 PASS 7/7 (public scope), Directive 004/005 Level 3, ClawX & D016–D021 / D230–D233", "summary": "Scan 24 reported PASS 7/7 on 15 locked repos (79 packs, 386/386 tests). Directive 004/005 reached Level 3 (shared admin; Level 4 refused). D016–D021 failed all advancement gates. ClawX SQLite prototype published.", "url": "https://github.com/cainstudio/cain-42-public-evidence/blob/main/evidence/2027-01-01-research-and-engineering.md"},
            {"date": "2027-01-02", "program": "GVO", "kind": "milestone", "title": "FIRME GVO-002 public preview & exploratory VIVI study", "summary": "720 runs, 23,040 matched objective calls (Archive regret 0.103 vs Frozen 0.327; CAIN arm NOT RUN). Proprietary preview (no OSS license).", "url": "https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication"},
            {"date": "2027-01-02", "program": "VIVI & FALSEWORK", "kind": "negative", "title": "VIVI v2 negative unseen-family report & FALSEWORK v2 evaluation", "summary": "VIVI v2 moved I0->I1, stalled at I2, and regressed vs baselines on both unseen families (WT-PMS + scheduling). FALSEWORK v2 blocked 14/14 static attacks, 14/16 overall, 0/12 FP, disclosing 2 runtime blind spots.", "url": "https://github.com/cainstudio/cain-42-public-evidence"}
        ],
        "open_questions": [
            {"id": "oq-1", "question": "Can the system improve its own improver?", "state": "NOT ESTABLISHED IN GENERAL", "detail": "E172 showed a narrow one-step gain (+0.067 on 1 of 3 wordings), but both the 60-lineage planned test (+0.0002) and VIVI v2 (stalled at I2) failed to show reliable improver improvement."},
            {"id": "oq-2", "question": "Can an evolved improver generalize to unseen problem families?", "state": "NEGATIVE TO DATE", "detail": "E172 scored 0 on its unseen wording; VIVI v2 regressed against strong baselines on both unseen scheduling families (including WT-PMS)."},
            {"id": "oq-3", "question": "Can algorithm invention escape a fixed human-designed strategy catalog?", "state": "UNRESOLVED", "detail": "D231 P3, D233, and D016–D021 operate inside finite human-authored typed grammars; open-ended strategy discovery has not been demonstrated."},
            {"id": "oq-4", "question": "Can knowledge compound without hidden compute advantages?", "state": "NOT ESTABLISHED", "detail": "In compounding-45-worlds, the +3.2/100 multi-round advantage dropped to 0.0 [-2.5, +2.5] when the rival received 35% more compute; in the 60-lineage test, 4× compute at gen 1 matched all later generations."},
            {"id": "oq-5", "question": "Can generations inherit useful improvements without accumulating regressions?", "state": "PARTIAL / DECAYING", "detail": "Generation history across 3,584 generations shows improvement probability decaying from 48% to 5%; D230 G5 was rejected for regression."},
            {"id": "oq-6", "question": "Can the system transfer improvements to genuinely different domains?", "state": "NEGATIVE ON UNLIKE DOMAINS", "detail": "Carrying a library to an unrelated world caused -30/100 harm; D230 selective filtering still saw 29.2% negative transfer across 12 domains."},
            {"id": "oq-7", "question": "Can the governance layer enforce authorization across independent hosts?", "state": "BLOCKED AT LEVEL 3", "detail": "Directive 004/005 shared one administrator; Level 4 independent administrative trust, external checkpoint custody, D6 host isolation, and out-of-band execution controls remain open."},
            {"id": "oq-8", "question": "Can unaffiliated researchers reproduce a complete RSI result?", "state": "0 CLASS E COMPLETED", "detail": "Darla Brown's Class D frozen-engine rerun confirmed KSR-81R (which shows no second-order gain at equal compute). Zero unaffiliated Class E scientific replications exist."}
        ],
        "blockers": [
            {"id": "D6", "title": "Trusted-Host & Isolation Qualification", "status": "BLOCKED", "detail": "No independent host qualification or verified physical/VM holdout separation; candidate code execution in CAIN-EVO remains prohibited."},
            {"id": "D7-R1", "title": "Research Evidence Eligibility & Rights Audit", "status": "PARTIAL / BLOCKED", "detail": "163,675 identities and 37,577 digests inventoried; no completed substantive file-level rights audit or independent witness."},
            {"id": "D8", "title": "Scientific Evaluation Gate", "status": "BLOCKED", "detail": "Blocked behind D6, D7-R1, D4/D5 execution controls, and fresh independently held-out benchmarks."},
            {"id": "LEVEL-4", "title": "Independent Administrative Trust (Level 4)", "status": "OPEN", "detail": "Directive 004/005 reached Level 3 under one shared administrator; independent witness, evaluator, and external checkpoint custody are required."},
            {"id": "CLASS-E", "title": "Class E Unaffiliated Scientific Replication", "status": "0 COMPLETED", "detail": "Requires unaffiliated re-implementation and confirmation on fresh holdouts; private engine access remains a structural barrier."}
        ],
        "company_entities": [
            {"name": "FIRME AI CORPORATION", "kind": "Parent Research Organization", "url": "https://cainstudio.online", "boundary": "Legal research & engineering organization directing CAIN-42, GVO, MCPGate, and ClawX. No security or commercial ROI certification claimed."},
            {"name": "CAIN Studio (cainstudio.online)", "kind": "Public Research Portal & Hosted Surface", "url": "https://cainstudio.online", "boundary": "Primary public entry point and interactive research showcase for CAIN-42; paired with cain-42-agi-rsi-portal and cainstudio/cainstudio."},
            {"name": "CAIN-42 Research Engines (RSI-X / CAIN-EVO / VIVI)", "kind": "Research Prototypes (Mixed Private & Public Evidence)", "url": "https://github.com/cainstudio/cain-42-public-evidence", "boundary": "RSI-X core engine is private; CAIN-EVOL D8-PRE-R1 is a public non-executing prototype (no OSS license); VIVI v2 is a local research artifact."},
            {"name": "FIRME GVO (firme-gvo)", "kind": "Experimental Optimization Preview (Non-OSS)", "url": "https://github.com/cainstudio/firme-gvo/tree/gvo/002-platform-publication", "boundary": "Offline experimental preview separated from RSI claims; does NOT grant an open-source license; no committed commercial customer."},
            {"name": "Open-Core Tools (FALSEWORK, PROOFLOOP, Governed Memory, Flight Recorder, Quorum Audit, ClawX)", "kind": "Public Open-Core & Local Prototypes (Apache-2.0)", "url": "https://github.com/cainstudio/cain42-open-core-roadmap", "boundary": "Locally tested utilities and prototypes; public availability and passing unit tests are NOT production security certification."},
            {"name": "MCPGate & AETHER-33", "kind": "Hosted / Proprietary Surfaces (Beta / Experimental)", "url": "https://mcpgate.online/", "boundary": "Proprietary enforcement and memory services documented publicly; not connected to RSI-X; outside Scan 24 audit lock."}
        ],
        "repository_catalog_summary": repo_summary,
        "demo_fixtures": {
            "vivi_v2": {
                "report_date": "2027-01-02",
                "status": "NEGATIVE_ON_UNSEEN_FAMILIES",
                "note": "Published VIVI v2 summary metrics and arm structure (local research report). No untrusted code is executed in the browser.",
                "lineage": [
                    {"version": "I0", "role": "Frozen Baseline Improver", "change": "Initial human-structured search policy", "dev_delta": 0.000, "unseen_sched_delta": 0.000, "unseen_wtpms_delta": 0.000, "decision": "BASELINE"},
                    {"version": "I1", "role": "Evolved Improver (Gen 1)", "change": "FailureMemory-guided operator reweighting + Pareto archive selection", "dev_delta": 0.031, "unseen_sched_delta": -0.019, "unseen_wtpms_delta": -0.024, "decision": "ACCEPTED_DEV / REGRESSED_HOLDOUT"},
                    {"version": "I2", "role": "Candidate Improver (Gen 2)", "change": "Secondary archive diversity mutation", "dev_delta": -0.006, "unseen_sched_delta": -0.028, "unseen_wtpms_delta": -0.035, "decision": "STALLED / REJECTED"}
                ],
                "arms": [
                    {"arm": "A1 · Frozen Baseline (I0)", "budget": "Matched", "dev": "Reference (0.000)", "unseen_scheduling": "Reference", "unseen_wtpms": "Reference", "outcome": "baseline"},
                    {"arm": "A2 · Strong Heuristic Baseline", "budget": "Matched", "dev": "Strong", "unseen_scheduling": "Outperformed evolved I1", "unseen_wtpms": "Outperformed evolved I1", "outcome": "positive"},
                    {"arm": "A3 · VIVI v2 Full (I0->I1->I2)", "budget": "Matched", "dev": "I0->I1 accepted; I2 stalled", "unseen_scheduling": "Regressed vs strong baseline", "unseen_wtpms": "Regressed vs strong baseline", "outcome": "negative"},
                    {"arm": "A4 · Ablation: No FailureMemory", "budget": "Matched", "dev": "Lower dev search stability", "unseen_scheduling": "No generalization lift", "unseen_wtpms": "No generalization lift", "outcome": "negative"},
                    {"arm": "A5 · Ablation: No ParetoMAPArchive", "budget": "Matched", "dev": "Reduced archive diversity", "unseen_scheduling": "No generalization lift", "unseen_wtpms": "No generalization lift", "outcome": "negative"},
                    {"arm": "A6 · Random Improver Perturbation", "budget": "Matched", "dev": "Rejected", "unseen_scheduling": "Regressed", "unseen_wtpms": "Regressed", "outcome": "negative"},
                    {"arm": "A7 · Adversarial Gate Verification (14 vectors)", "budget": "Fixed suite", "dev": "Ed25519 signed", "unseen_scheduling": "Integrity & policy checks", "unseen_wtpms": "Integrity & policy checks", "outcome": "verified"}
                ],
                "failure_memory": [
                    {"id": "FM-01", "family": "Dev-Scheduling", "pattern": "Over-greedily locking early job permutation traps makespan local optimum", "action": "Penalize zero-diversity mutations"},
                    {"id": "FM-02", "family": "WT-PMS (Unseen)", "pattern": "Dev-tuned makespan weights misallocate weighted tardiness penalties", "action": "Recorded post-hoc; unseen transfer failed"},
                    {"id": "FM-03", "family": "I2-Proposal", "pattern": "Archive crowding penalty degraded dev score (-0.006) without escaping plateau", "action": "Candidate I2 rejected; lineage stalled"}
                ]
            },
            "gvo_002_published": [
                {"arm": "Frozen Baseline", "regret": 0.327, "improvement": 0.000, "ci": "reference", "dz": "—", "infeasible": 0, "cpu_s": 0.149},
                {"arm": "Random Search", "regret": 0.175, "improvement": 0.152, "ci": "[0.095, 0.204]", "dz": "0.75", "infeasible": 1587, "cpu_s": 0.183},
                {"arm": "Hill Climb", "regret": 0.196, "improvement": 0.131, "ci": "[0.093, 0.168]", "dz": "0.72", "infeasible": 1181, "cpu_s": 0.185},
                {"arm": "Evolution", "regret": 0.118, "improvement": 0.209, "ci": "[0.156, 0.260]", "dz": "1.12", "infeasible": 1255, "cpu_s": 0.203},
                {"arm": "Archive-Guided", "regret": 0.103, "improvement": 0.224, "ci": "[0.172, 0.273]", "dz": "1.25", "infeasible": 993, "cpu_s": 0.223},
                {"arm": "Adaptive", "regret": 0.116, "improvement": 0.211, "ci": "[0.158, 0.261]", "dz": "1.13", "infeasible": 1342, "cpu_s": 0.178}
            ],
            "rsix_lineages": {
                "e181": {
                    "title": "E181 · 6-Generation Bounded Compounding Chains (2026-11-24)",
                    "caveat": "Bounded first-order accumulation using 6 ready-made changes; ~91% of gain occurs in Gens 1–3. Improver never changed (NOT second-order RSI).",
                    "repro": "DOCUMENTED (internal repeats, 0 unaffiliated replications)",
                    "generations": [
                        {"gen": 1, "parent": "G0", "main": 0.174, "r1": 0.166, "r2": 0.064, "status": "ACCEPTED", "budget": "16 new campaigns", "note": "Largest single step; primary ready-made operator adopted."},
                        {"gen": 2, "parent": "G1", "main": 0.030, "r1": 0.016, "r2": 0.118, "status": "ACCEPTED", "budget": "16 new campaigns", "note": "Second ready-made operator stacks on G1."},
                        {"gen": 3, "parent": "G2", "main": 0.046, "r1": 0.053, "r2": 0.070, "status": "ACCEPTED", "budget": "16 new campaigns", "note": "Cumulative ~91% of total chain gain reached by Gen 3."},
                        {"gen": 4, "parent": "G3", "main": 0.005, "r1": 0.006, "r2": 0.006, "status": "ACCEPTED (DIMINISHING)", "budget": "16 new campaigns", "note": "Sharp diminishing returns."},
                        {"gen": 5, "parent": "G4", "main": 0.007, "r1": 0.007, "r2": 0.005, "status": "ACCEPTED (DIMINISHING)", "budget": "16 new campaigns", "note": "Marginal increment."},
                        {"gen": 6, "parent": "G5", "main": 0.012, "r1": 0.010, "r2": 0.012, "status": "ACCEPTED (CEILING)", "budget": "16 new campaigns", "note": "Chain ends as all 6 ready-made changes are exhausted."}
                    ]
                },
                "planned60": {
                    "title": "60-Lineage Planned Improver-of-Improvers Test (2026-12-31 · NEGATIVE)",
                    "caveat": "Preregistered internal test (60 lineages × 6 gens): stored knowledge beat zero knowledge (+0.0435), but evolved improver gave +0.0002 [-0.0001, +0.0005] vs fixed reuse.",
                    "repro": "LOCALLY_REPRODUCED (internal preregistered; 0 Class E replications)",
                    "generations": [
                        {"gen": 1, "parent": "G0", "main": 0.0423, "r1": 0.0423, "r2": 0.0423, "status": "ACCEPTED (KNOWLEDGE LIFT)", "budget": "Equal compute", "note": "Almost the entire gain (+0.0423) occurs at Gen 1 from storing solved examples."},
                        {"gen": 2, "parent": "G1", "main": 0.0021, "r1": 0.0018, "r2": 0.0000, "status": "NOT SIGNIFICANT", "budget": "Equal compute", "note": "No established improver advantage over fixed reuse."},
                        {"gen": 3, "parent": "G2", "main": 0.0015, "r1": 0.0014, "r2": 0.0000, "status": "NOT SIGNIFICANT", "budget": "Equal compute", "note": "Flat trajectory; 4x compute at Gen 1 matches later gens."},
                        {"gen": 4, "parent": "G3", "main": 0.0011, "r1": 0.0010, "r2": 0.0000, "status": "NOT SIGNIFICANT", "budget": "Equal compute", "note": "Experience-chosen changes no better than blind ones."},
                        {"gen": 5, "parent": "G4", "main": 0.0010, "r1": 0.0009, "r2": 0.0000, "status": "NOT SIGNIFICANT", "budget": "Equal compute", "note": "Median lineage improver gain = 0.0000."},
                        {"gen": 6, "parent": "G5", "main": 0.0008, "r1": 0.0008, "r2": 0.0002, "status": "GATE FAILED (NEGATIVE)", "budget": "Equal compute", "note": "Final evolved improver vs fixed reuse: +0.0002 (95% CI -0.0001 to +0.0005)."}
                    ]
                },
                "d230": {
                    "title": "D230 Unified Architecture Generational Study (2027-01-01)",
                    "caveat": "8 seeds (11..88), 24 shifted 8D synthetic cases per seed, budget 35. Scaffolded updates; G3 rejected (no gain) and G5 rejected (regression).",
                    "repro": "LOCALLY_REPRODUCED (pin fd016d56; integrity verified, not independent replication)",
                    "generations": [
                        {"gen": 1, "parent": "G0", "main": 0.062, "r1": 0.058, "r2": 0.060, "status": "ACCEPTED", "budget": "Budget 35 / seed", "note": "Initial scaffolded policy update accepted."},
                        {"gen": 2, "parent": "G1", "main": 0.031, "r1": 0.028, "r2": 0.029, "status": "ACCEPTED", "budget": "Budget 35 / seed", "note": "Modest gain on shifted 8D cases."},
                        {"gen": 3, "parent": "G2", "main": 0.000, "r1": -0.002, "r2": 0.001, "status": "REJECTED (NO GAIN)", "budget": "Budget 35 / seed", "note": "Gate refused promotion due to zero held-out gain."},
                        {"gen": 4, "parent": "G2", "main": 0.018, "r1": 0.015, "r2": 0.016, "status": "ACCEPTED", "budget": "Budget 35 / seed", "note": "Small recovery from G2 parent."},
                        {"gen": 5, "parent": "G4", "main": -0.014, "r1": -0.019, "r2": -0.011, "status": "REJECTED (REGRESSION)", "budget": "Budget 35 / seed", "note": "Gate blocked regression; sustained compounding NOT established."}
                    ]
                }
            }
        }
    }


def sanitize_fixtures(eco: dict) -> None:
    """Remove any demo values not traceable to a published source (integrity rule)."""
    f = eco["demo_fixtures"]
    v = f["vivi_v2"]
    v["note"] = ("Only structural facts from the 2027-01-02 VIVI v2 report summary are shown: I0->I1 accepted, stalled at I2, "
                 "evolved improver regressed vs strong baselines on both unseen families, 7 arms, 14 adversarial vectors, Ed25519-signed. "
                 "Numeric per-step deltas and arm names are NOT in the public summary and are shown as 'not published'. No code is executed.")
    v["lineage"] = [
        {"version": "I0", "role": "Parent improver", "change": "Starting improver (frozen parent)", "dev_delta": None, "unseen_sched_delta": None, "unseen_wtpms_delta": None, "decision": "BASELINE"},
        {"version": "I1", "role": "First evolved improver", "change": "Parent changed I0 -> I1 (specific mutation details not in public summary)", "dev_delta": None, "unseen_sched_delta": None, "unseen_wtpms_delta": None, "decision": "PARENT CHANGED / REGRESSED ON UNSEEN FAMILIES"},
        {"version": "I2", "role": "Next candidate", "change": "Search stalled at I2", "dev_delta": None, "unseen_sched_delta": None, "unseen_wtpms_delta": None, "decision": "STALLED"},
    ]
    v["arms"] = [
        {"arm": "Arm %d of 7 (name not published in summary)" % i, "budget": "Matched", "dev": "not published", "unseen_scheduling": "not published", "unseen_wtpms": "not published", "outcome": "n/a"}
        for i in range(1, 8)
    ]
    v["arms"].append({"arm": "Aggregate finding (both unseen families)", "budget": "Matched", "dev": "I0->I1 changed, I2 stalled", "unseen_scheduling": "Evolved improver regressed vs strong baselines", "unseen_wtpms": "Evolved improver regressed vs strong baselines", "outcome": "negative"})
    v["failure_memory"] = [
        {"id": "FM", "family": "Persistent FailureMemory", "pattern": "Component exists in VIVI v2 (per report). Individual entries are not in the public summary.", "action": "See report once published in a public repository"}
    ]
    l = f["rsix_lineages"]
    p60 = l["planned60"]
    p60["caveat"] = ("Preregistered internal test, 60 lineages x 6 generations. Published: generation 1 +0.0423 (0.0394 to 0.0451); final improver vs fixed reuse +0.0002 (-0.0001 to +0.0005). "
                     "Generations 2-5 per-step values are not published in the summary and are shown as n/p.")
    for g in p60["generations"]:
        if g["gen"] not in (1, 6):
            g["main"] = None; g["r1"] = None; g["r2"] = None
            g["status"] = "NOT SHOWN (after generation 1)"; g["note"] = "Per-step value not in public summary; none of gens 2-6 shown better than fixed reuse."
        elif g["gen"] == 1:
            g["r1"] = None; g["r2"] = None
        else:
            g["main"] = 0.0002; g["r1"] = None; g["r2"] = None
            g["status"] = "GATE FAILED (NEGATIVE)"; g["note"] = "Final improver vs fixed reuse: +0.0002 (95% CI -0.0001 to +0.0005)."
    d = l["d230"]
    d["caveat"] = ("8 seeds, 24 shifted 8D synthetic cases per seed, budget 35. Published outcome: G1/G2/G4 accepted, G3 rejected without gain, G5 rejected for regression; updates scaffolded. "
                   "Numeric deltas are not in the public summary.")
    for g in d["generations"]:
        g["main"] = None; g["r1"] = None; g["r2"] = None
        g["note"] = {1:"Accepted.",2:"Accepted.",3:"Rejected without gain.",4:"Accepted.",5:"Rejected for regression."}[g["gen"]]
        g["status"] = "ACCEPTED" if g["gen"] in (1,2,4) else ("REJECTED (NO GAIN)" if g["gen"]==3 else "REJECTED (REGRESSION)")
        g["budget"] = "Budget 35"
    # fixture relabel for GVO demo
    f["gvo_demo_note"] = "Browser demo uses small deterministic parallel-machine makespan fixtures only; it is not job-shop scheduling and not the published study."


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    repo_doc, repo_summary = build_repositories()
    eco_doc = build_ecosystem(repo_summary)
    sanitize_fixtures(eco_doc)

    repo_schema = json.loads((SCHEMAS_DIR / "repositories.schema.json").read_text(encoding="utf-8"))
    eco_schema = json.loads((SCHEMAS_DIR / "research-ecosystem.schema.json").read_text(encoding="utf-8"))

    jsonschema.validate(instance=repo_doc, schema=repo_schema)
    jsonschema.validate(instance=eco_doc, schema=eco_schema)

    (DATA_DIR / "repositories.json").write_text(json.dumps(repo_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "research-ecosystem.json").write_text(json.dumps(eco_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"OK: Generated & validated data/repositories.json ({repo_doc['total_public_repositories']} public repos)")
    print(f"OK: Generated & validated data/research-ecosystem.json ({len(eco_doc['programs'])} programs, {len(eco_doc['scoreboard'])} scoreboard cards, {len(eco_doc['ecosystem_nodes'])} ecosystem nodes)")
    for c in repo_summary["categories"]:
        print(f"  - {c['label']}: {c['count']}")


if __name__ == "__main__":
    main()
