# CAIN-42 Website & GitHub Synchronization Report

- **Directive:** `CAIN42-WEB-2027-001`
- **Checked at:** `2027-01-02T12:40:00Z`
- **Overall status:** **PASS** (10/10 checks passed)
- **Integrity boundary:** Passing website synchronization checks confirms metadata and structural consistency ONLY; it does not imply scientific evidence verification or independent replication.

| Check | Status | Details |
| --- | --- | --- |
| `json_schema_validation` | **PASS** | Both research-ecosystem.json and repositories.json conform to JSON Schema 2020-12. |
| `privacy_and_uniqueness` | **PASS** | Public repos=803, private_leaks=0, duplicate_names=0, duplicate_ids=0 |
| `catalog_completeness` | **PASS** | repos=803, total=803, mapped=803, category_sum=803, unmapped=0 |
| `internal_anchor_integrity` | **PASS** | Checked all website anchors; broken=0 |
| `local_asset_and_page_links` | **PASS** | Missing local files=0 |
| `bidirectional_readme_website_sync` | **PASS** | readme->site=True, site->readme=True, core_program_links=True |
| `canonical_identity_and_status_sync` | **PASS** | Exact identity preserved=True, canonical status synchronized=True |
| `overclaim_guard` | **PASS** | Forbidden un-negated overclaim hits=0 |
| `negative_results_visibility` | **PASS** | Missing in portal/data=[], missing in README=[] |
| `freshness_and_url_hygiene` | **PASS** | Date synced (2027-01-02)=True, malformed URLs=0 |
