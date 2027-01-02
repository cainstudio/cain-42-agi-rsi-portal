#!/usr/bin/env python3
"""
Automated Synchronization & Integrity Validator for CAIN-42 Frontier Research Portal.
Checks:
  1. Formal JSON Schema validation for research-ecosystem.json & repositories.json
  2. Zero private repository leakage & zero duplicate repository identifiers
  3. 100% repository inventory completeness (mapped vs total public repos)
  4. Internal HTML anchor validation across index.html, data/, and profile README
  5. Cross-link consistency between cainstudio.online and cainstudio/cainstudio/README.md
  6. Canonical scientific status & non-overclaim integrity across HTML, JSON, and README
  7. Research date freshness & evidence URL format checks

NOTE: Passing website synchronization checks NEVER implies scientific evidence verification.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
import jsonschema

PORTAL_ROOT = Path(__file__).resolve().parent.parent
PROFILE_README = PORTAL_ROOT.parent / "cainstudio" / "README.md"
REPORTS_DIR = PORTAL_ROOT / "reports"

FORBIDDEN_OVERCLAIMS = [
    "agi established",
    "agi achieved",
    "zero reward hacking",
    "security certified",
    "production security certification",
    "beats openai",
    "beats anthropic",
    "beats deepmind",
    "cain-42 intelligence score",
    "cain-42 is an agi-rsi superorganism",
    "cain-42 is an agi–rsi superorganism",
]


def run_checks() -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    checks: list[dict] = []

    def record(name: str, passed: bool, detail: str) -> None:
        checks.append({"check": name, "status": "PASS" if passed else "FAIL", "detail": detail})
        if not passed:
            errors.append(f"{name}: {detail}")

    eco_path = PORTAL_ROOT / "data" / "research-ecosystem.json"
    repo_path = PORTAL_ROOT / "data" / "repositories.json"
    eco_schema_path = PORTAL_ROOT / "schemas" / "research-ecosystem.schema.json"
    repo_schema_path = PORTAL_ROOT / "schemas" / "repositories.schema.json"
    index_path = PORTAL_ROOT / "index.html"

    eco = json.loads(eco_path.read_text(encoding="utf-8"))
    repo_doc = json.loads(repo_path.read_text(encoding="utf-8"))
    eco_schema = json.loads(eco_schema_path.read_text(encoding="utf-8"))
    repo_schema = json.loads(repo_schema_path.read_text(encoding="utf-8"))
    index_html = index_path.read_text(encoding="utf-8")
    readme_md = PROFILE_README.read_text(encoding="utf-8") if PROFILE_README.exists() else ""

    # 1. JSON Schema validation
    try:
        jsonschema.validate(instance=eco, schema=eco_schema)
        jsonschema.validate(instance=repo_doc, schema=repo_schema)
        record("json_schema_validation", True, "Both research-ecosystem.json and repositories.json conform to JSON Schema 2020-12.")
    except jsonschema.ValidationError as exc:
        record("json_schema_validation", False, str(exc.message))

    # 2. Private repo leak & duplicate ID check
    repos = repo_doc["repositories"]
    non_public = [r["name"] for r in repos if r.get("visibility") != "public"]
    names = [r["name"] for r in repos]
    ids = [r["id"] for r in repos]
    dups = len(names) - len(set(names))
    dup_ids = len(ids) - len(set(ids))
    record(
        "privacy_and_uniqueness",
        len(non_public) == 0 and dups == 0 and dup_ids == 0,
        f"Public repos={len(repos)}, private_leaks={len(non_public)}, duplicate_names={dups}, duplicate_ids={dup_ids}",
    )

    # 3. Repository catalog completeness vs summary
    cat_sum = sum(c["count"] for c in eco["repository_catalog_summary"]["categories"])
    total = eco["repository_catalog_summary"]["total_public_repositories"]
    mapped = eco["repository_catalog_summary"]["mapped_repositories"]
    unmapped = [r["name"] for r in repos if not r.get("website_destination") or not r.get("canonical_url")]
    record(
        "catalog_completeness",
        len(repos) == total == mapped == cat_sum and len(unmapped) == 0,
        f"repos={len(repos)}, total={total}, mapped={mapped}, category_sum={cat_sum}, unmapped={len(unmapped)}",
    )

    # 4. Internal HTML anchors check
    static_ids = set(re.findall(r'\bid="([^"]+)"', index_html))
    # Dynamic IDs generated from eco & repos
    dynamic_ids = set(static_ids)
    for sb in eco["scoreboard"]:
        dynamic_ids.add(sb["id"])
    for p in eco["programs"]:
        dynamic_ids.add(f"program-{p['slug']}")
    for r in repos:
        dynamic_ids.add(r["id"])

    broken_anchors = []
    for r in repos:
        dest = r["website_destination"]
        if dest.startswith("#") and dest[1:] not in dynamic_ids:
            broken_anchors.append((r["name"], dest))
    for n in eco["ecosystem_nodes"]:
        dest = n["website_anchor"]
        if dest.startswith("#") and dest[1:] not in dynamic_ids:
            broken_anchors.append((n["id"], dest))
    for href in re.findall(r'href="#([^"]+)"', index_html):
        if href not in dynamic_ids:
            broken_anchors.append(("index.html", f"#{href}"))
    record(
        "internal_anchor_integrity",
        len(broken_anchors) == 0,
        f"Checked all website anchors; broken={len(broken_anchors)}" + (f" sample={broken_anchors[:5]}" if broken_anchors else ""),
    )

    # 5. Relative local file links in index.html
    missing_local_files = []
    for ref in re.findall(r'(?:href|src)="([^"]+)"', index_html):
        if ref.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        clean = ref.split("?")[0].split("#")[0]
        if clean and not (PORTAL_ROOT / clean).exists():
            missing_local_files.append(ref)
    record(
        "local_asset_and_page_links",
        len(missing_local_files) == 0,
        f"Missing local files={len(missing_local_files)}" + (f" {missing_local_files}" if missing_local_files else ""),
    )

    # 6. Bidirectional Website <-> GitHub Profile README cross-links
    has_readme_backlink = "https://cainstudio.online/" in readme_md and "https://cainstudio.online/#directory" in readme_md
    has_site_backlink = "https://github.com/cainstudio/cainstudio" in index_html and "https://github.com/cainstudio/cain-42-public-evidence" in index_html
    has_core_programs = all(f"#program-{slug}" in readme_md for slug in ["cain-evo", "vivi", "gvo", "rsi-x"])
    record(
        "bidirectional_readme_website_sync",
        has_readme_backlink and has_site_backlink and has_core_programs,
        f"readme->site={has_readme_backlink}, site->readme={has_site_backlink}, core_program_links={has_core_programs}",
    )

    # 7. Canonical identity & scientific status consistency
    canon_id = "CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION."
    id_ok = canon_id in index_html and canon_id in readme_md and eco["identity"]["canonical_statement"] == canon_id
    status_ok = (
        "NOT ESTABLISHED" in index_html
        and "NOT ESTABLISHED" in readme_md
        and "EXPERIMENTAL" in index_html
        and "0 COMPLETED" in index_html
        and "0 COMPLETED" in readme_md
    )
    record(
        "canonical_identity_and_status_sync",
        id_ok and status_ok,
        f"Exact identity preserved={id_ok}, canonical status synchronized={status_ok}",
    )

    # 8. Forbidden overclaim guard across index.html, README.md, and JSON (context-aware for explicit negations)
    overclaim_hits = []
    neg_markers = ("not ", "no ", "never ", "no composite ", "not a ", "does not guarantee ", "not claim", "not supported", "refut")
    for label, text in [("index.html", index_html), ("cainstudio/README.md", readme_md), ("research-ecosystem.json", json.dumps(eco))]:
        low = text.lower()
        for phrase in FORBIDDEN_OVERCLAIMS:
            start = 0
            while True:
                idx = low.find(phrase, start)
                if idx == -1:
                    break
                ctx = low[max(0, idx - 45): idx + len(phrase) + 30]
                if not any(m in ctx for m in neg_markers):
                    overclaim_hits.append((label, phrase, ctx.strip()))
                start = idx + len(phrase)
    record(
        "overclaim_guard",
        len(overclaim_hits) == 0,
        f"Forbidden un-negated overclaim hits={len(overclaim_hits)}" + (f" {overclaim_hits}" if overclaim_hits else ""),
    )

    # 9. Negative results visibility check
    neg_terms = ["VIVI v2", "stalled at I2", "regressed", "14/16", "blind spot", "0.0002", "D6", "D7-R1"]
    missing_neg_html = [t for t in neg_terms if t.lower() not in (index_html + json.dumps(eco)).lower()]
    missing_neg_readme = [t for t in neg_terms if t.lower() not in readme_md.lower()]
    record(
        "negative_results_visibility",
        len(missing_neg_html) == 0 and len(missing_neg_readme) == 0,
        f"Missing in portal/data={missing_neg_html}, missing in README={missing_neg_readme}",
    )

    # 10. Research freshness date & external URL syntax check
    date_ok = eco["latest_verified_research_date"] == "2027-01-02" and "2027-01-02" in index_html and "2027-01-02" in readme_md
    bad_urls = []
    for r in repos:
        if not r["canonical_url"].startswith("https://github.com/cainstudio/"):
            bad_urls.append(r["canonical_url"])
    for sb in eco["scoreboard"]:
        if not sb["repository_url"].startswith("https://"):
            bad_urls.append(sb["repository_url"])
    record(
        "freshness_and_url_hygiene",
        date_ok and len(bad_urls) == 0,
        f"Date synced (2027-01-02)={date_ok}, malformed URLs={len(bad_urls)}",
    )

    report = {
        "directive": "CAIN42-WEB-2027-001",
        "checked_at": "2027-01-02T12:40:00Z",
        "overall_status": "PASS" if not errors else "FAIL",
        "disclaimer": "Passing website synchronization checks confirms metadata and structural consistency ONLY; it does not imply scientific evidence verification or independent replication.",
        "passed_checks": sum(1 for c in checks if c["status"] == "PASS"),
        "total_checks": len(checks),
        "checks": checks,
        "errors": errors,
        "warnings": warnings,
    }

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    (REPORTS_DIR / "SYNC_REPORT.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    md_lines = [
        "# CAIN-42 Website & GitHub Synchronization Report",
        "",
        f"- **Directive:** `{report['directive']}`",
        f"- **Checked at:** `{report['checked_at']}`",
        f"- **Overall status:** **{report['overall_status']}** ({report['passed_checks']}/{report['total_checks']} checks passed)",
        f"- **Integrity boundary:** {report['disclaimer']}",
        "",
        "| Check | Status | Details |",
        "| --- | --- | --- |",
    ]
    for c in checks:
        md_lines.append(f"| `{c['check']}` | **{c['status']}** | {c['detail']} |")
    (REPORTS_DIR / "SYNC_REPORT.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    print(f"SYNC CHECK: {report['overall_status']} ({report['passed_checks']}/{report['total_checks']})")
    if errors:
        for e in errors:
            print("  ERROR:", e)
        sys.exit(1)


if __name__ == "__main__":
    run_checks()
