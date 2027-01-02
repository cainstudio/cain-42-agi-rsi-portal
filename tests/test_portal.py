"""
Complete verification test suite for CAIN-42 Frontier Research Portal (CAIN42-WEB-2027-001).
Run via: python3 -m pytest -v tests/test_portal.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path
import jsonschema

PORTAL_ROOT = Path(__file__).resolve().parent.parent
PROFILE_README = PORTAL_ROOT.parent / "cainstudio" / "README.md"


def load_json(rel: str) -> dict:
    return json.loads((PORTAL_ROOT / rel).read_text(encoding="utf-8"))


def test_schemas_validate():
    eco = load_json("data/research-ecosystem.json")
    eco_schema = load_json("schemas/research-ecosystem.schema.json")
    jsonschema.validate(instance=eco, schema=eco_schema)

    repos = load_json("data/repositories.json")
    repo_schema = load_json("schemas/repositories.schema.json")
    jsonschema.validate(instance=repos, schema=repo_schema)


def test_complete_public_catalog_zero_private_leaks():
    repo_doc = load_json("data/repositories.json")
    eco = load_json("data/research-ecosystem.json")
    repos = repo_doc["repositories"]

    assert len(repos) == 803
    assert repo_doc["total_public_repositories"] == 803
    assert eco["repository_catalog_summary"]["total_public_repositories"] == 803
    assert eco["repository_catalog_summary"]["mapped_repositories"] == 803
    assert eco["repository_catalog_summary"]["unresolved_repositories"] == 0

    names = [r["name"] for r in repos]
    assert len(names) == len(set(names)), "Duplicate repository names found"
    assert all(r["visibility"] == "public" for r in repos), "Non-public repository leaked"

    # Explicitly confirm private repositories are absent
    for private_name in ("Cain-42", "aether-33-core", "cain-42-ip-legal-docs", "cain-42-heartforge"):
        assert private_name not in names, f"Private repo {private_name} leaked!"


def test_non_oss_licenses_respected():
    repo_doc = load_json("data/repositories.json")
    by_name = {r["name"]: r for r in repo_doc["repositories"]}
    for non_oss in ("firme-gvo", "cain-42-evol-architecture-evidence"):
        assert by_name[non_oss]["license_spdx"] == "NONE"
        assert "No open-source license" in by_name[non_oss]["license_note"]


def test_required_17_programs_present():
    eco = load_json("data/research-ecosystem.json")
    slugs = {p["slug"] for p in eco["programs"]}
    required = {
        "cain-evo", "vivi", "gvo", "rsi-x", "generational-research",
        "algorithm-invention", "meta-evolution", "compounding-and-inheritance",
        "cross-family-transfer", "superorganism-research", "falsework",
        "mcpgate", "clawx", "proofloop", "governed-memory",
        "evidence-verification", "level-e-replication",
    }
    assert required.issubset(slugs)


def test_required_7_scoreboard_cards_and_negative_results():
    eco = load_json("data/research-ecosystem.json")
    assert len(eco["scoreboard"]) == 7
    all_text = json.dumps(eco)
    assert "VIVI v2" in all_text
    assert "stalled at I2" in all_text
    assert "14/14 static-detectable" in all_text
    assert "14/16 overall" in all_text
    assert "0/12 benign false positives" in all_text
    assert "non-executing" in all_text.lower()
    assert "Scan 24" in all_text
    assert "0 COMPLETED" in all_text


def test_html_semantics_accessibility_and_security():
    html = (PORTAL_ROOT / "index.html").read_text(encoding="utf-8")
    assert 'lang="en"' in html
    assert '<a class="skip-link" href="#main-content">' in html
    assert '<main id="main-content">' in html
    assert '<header class="site-header"' in html
    assert '<footer class="site-footer"' in html
    assert 'aria-label="Primary navigation"' in html
    assert 'role="tablist"' in html
    assert html.count("<h1") == 1

    # Verify all target="_blank" external links have rel="noopener noreferrer"
    blank_links = re.findall(r'<a\b[^>]*target="_blank"[^>]*>', html)
    assert len(blank_links) >= 10
    for tag in blank_links:
        assert 'rel="noopener noreferrer"' in tag, f"Missing noopener noreferrer: {tag}"

    # Verify canonical identity and status appear in static HTML
    assert "CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION." in html
    assert "AGI" in html and "NOT ESTABLISHED" in html
    assert "Class E Replication" in html and "0 COMPLETED" in html


def test_all_5_demos_present():
    html = (PORTAL_ROOT / "index.html").read_text(encoding="utf-8")
    demos_js = (PORTAL_ROOT / "assets/js/demos.js").read_text(encoding="utf-8")
    for demo_id in ("demo-a", "demo-b", "demo-c", "demo-d", "demo-e"):
        assert f'id="{demo_id}"' in html
    assert "DEMO_A_SCENARIOS" in demos_js
    assert "runGvoSolver" in demos_js
    assert "scanFalseworkLocal" in demos_js
    assert "BLIND SPOT" in demos_js


def test_github_profile_readme_sync():
    assert PROFILE_README.exists()
    md = PROFILE_README.read_text(encoding="utf-8")
    assert "CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION." in md
    assert "https://cainstudio.online/" in md
    assert "https://cainstudio.online/#directory" in md
    assert "https://cainstudio.online/#program-cain-evo" in md
    assert "https://cainstudio.online/#program-vivi" in md
    assert "https://cainstudio.online/#program-gvo" in md
    assert "https://cainstudio.online/#program-rsi-x" in md
    assert "803" in md
    assert "VIVI v2" in md
    assert "Scan 24" in md


def test_preserved_legacy_portal_pages():
    for page in ("evidence.html", "investors.html", "lab/index.html", "LICENSE"):
        assert (PORTAL_ROOT / page).exists(), f"Preserved file missing: {page}"
