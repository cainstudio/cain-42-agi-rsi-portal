# FINAL IMPLEMENTATION REPORT

Directive `CAIN42-WEB-2027-001` · CAIN-42 Frontier Research Portal · 2027-01-02

## Sources and lineage

| Item | Value |
|---|---|
| Website source repository | `cainstudio/cain-42-agi-rsi-portal` (local `/root/cain42-web-2027/cain-42-agi-rsi-portal`) |
| Profile README source repository | `cainstudio/cainstudio` (local `/root/cain42-web-2027/cainstudio`) |
| Starting commit (website) | `4037ba5` (`origin/main`) |
| Starting commit (README) | `7d85fee` (`origin/main`) |
| Working branch (both) | `2027/cain42-frontier-homepage` |
| Prior build commit (website) | `481b77f` "Frontier homepage: shared registry, schemas, 803-repo directory, demos, sync tooling, reports" |
| Prior build commit (README) | `96d1300` "Rewrite profile README from shared CAIN-42 research registry" |
| This report's follow-up commit | Browser QA, a11y/perf/security reports, screenshots, mobile-overflow fix (same branch) |

`NOTE`: the directive's named local workspaces (`/root/firme-ai-2027-execution`, `/root/firme-ai-2027-rsi-leadership`, `/root/firme-gvo`, `/root/rsix-028`, `/root/cain42_evidence`, `/root/scan23-prep`) **no longer exist** on this host. Current research workspaces live under `/root/cain-work/*` (hundreds of dated work dirs) and `/root/cain-studio-platform`; the web work lives in `/root/cain42-web-2027`. No repository mapping was invented for the moved/absent paths.

## Research programs inspected

CAIN-42 (flagship RSI-X), CAIN-EVO (D8-PRE-R1 non-executing prototype; D6/D7-R1 blocked), VIVI (v2 negative result), GVO (GVO-002 job-shop study), FALSEWORK (v2 vs open-core v0.1 distinguished), MCPGate, ClawX, PROOFLOOP, KEYSTONE, AETHER-33, governed memory, generational research, algorithm invention, meta-evolution, compounding/inheritance, cross-family transfer, superorganism (research goal only), evidence verification, Level E replication. Reconciliation in [RESEARCH_STATUS_RECONCILIATION.md](./RESEARCH_STATUS_RECONCILIATION.md); claim-by-claim evidence mapping in [HOMEPAGE_CLAIMS_AUDIT.md](./HOMEPAGE_CLAIMS_AUDIT.md).

## Repository inventory

| Metric | Value |
|---|---|
| Public repositories discovered (GitHub API, `gh api /users/cainstudio/repos`) | **803** |
| Mapped into the website catalog (`data/repositories.json`) | **803** |
| Unmapped / unresolved | **0** |
| Private repositories exposed | 0 |
| Duplicate names / ids | 0 |

Each repository has its own card (searchable by name / capability / family; filterable by status, category, last activity; sortable; expandable provenance/license/limits; unique `#repo-<id>` anchor). The `882` figure on the old live site is stale — owner should confirm (flagged in reconciliation).

## What was built / changed

### Sections (12)
Hero · Best Verified Evidence · Ecosystem map · Programs · Complete repository directory (803) · Live dashboard · Demos · Governance · Timeline · Open questions · Participation · Company/ecosystem.

### Interactive demos (5)
A — Governed Execution (approved/rejected/missing-auth/expired/replay + receipt) · B — VIVI Improver Lab (parent/candidate, arms, failure memory, Pareto archive, negative result) · C — GVO Scheduling Lab (deterministic in-browser fixtures) · D — FALSEWORK Test-Integrity Lab (static, 100% local, no `eval`) · E — RSI-X Generation Explorer. All fixtures are **deterministic and labeled simulated**; no untrusted code executes in the browser.

### Live data integrations (2 + 2 local)
`api.github.com/users/cainstudio/repos` and `…/cain-42-public-evidence/actions/runs` (unauthenticated), plus `research-ecosystem.json` / `repositories.json`. 15-minute `localStorage` cache; failures fall back to snapshot with an explicit "Stale" label.

### Shared metadata + schemas + tooling
`data/research-ecosystem.json`, `data/repositories.json`, `schemas/*.json` (JSON Schema 2020-12), `scripts/build_registry.py`, `scripts/generate_readme.py`, `scripts/sync_check.py`, `scripts/validate_links.py`, `scripts/browser_qa.py` (this pass). Registry carries 803 repos with category/status/provenance/license/evidence/website mappings; no secrets or private metadata.

### Reports added this pass
`ACCESSIBILITY_REPORT.md`, `PERFORMANCE_REPORT.md`, `SECURITY_REVIEW.md`, `BROWSER_QA.json`, `screenshots/*.png` (homepage desktop/mobile, lab desktop), updated `REPORTS_QUALITY.md`, `.gitignore` (untracked `.pyc`).

### Claims removed / corrected (nothing deleted, only re-scoped or pinned)
- Removed headline "AGI–RSI superorganism" (kept only as a marked research goal).
- Corrected "882 public repositories" → 803 (API-verified).
- Removed "beats the human-designed mechanism" hero/H2 overclaims; retained only as explicitly scoped historical entries.
- Status line locked to: AGI NOT ESTABLISHED · RSI EXPERIMENTAL · sustained second-order RSI NOT ESTABLISHED · Class E replication 0.

### Negative findings made visible
VIVI v2 stalled at I2 and regressed on both unseen families; FALSEWORK v2 14/16 with 2 disclosed runtime blind spots; KSR-143R equal-compute correction (+0.0433 below the 0.05 bar); E172 one-step-only (zero on unseen wording); E181 first-order compounding of ready-made changes; D016–D021 all gates failed; D233 p=0.0625 not significant after Holm; 60-lineage improver +0.0002 (±0.0006) "not shown".

## Verification results

| Check | Result |
|---|---|
| Test suite (`pytest tests`) | **9/9 passed** |
| Synchronization (`scripts/sync_check.py`) | **10/10 PASS** (schema, privacy/uniqueness, catalog completeness, anchors, bidirectional README↔site, overclaim guard, negative-results visibility, freshness) |
| Link validation (`scripts/validate_links.py`) | **71/71 live HTTP OK**; **803/803** catalog URLs valid |
| Browser QA (headless Chromium) | 0 console errors, 0 page errors; `h1`=1; heading order OK; `lang=en`; no `eval`; mobile overflow **fixed** (was 426→375 px) |
| JSON Schema | Both registries conform to 2020-12 |
| Integrity manifest | `reports/SHA256_MANIFEST.txt` (recomputed this pass) |

## Accessibility / Performance / Security

Summaries in the three dedicated reports. Headline: automated checks pass (single h1, ordered headings, skip link, focus/`prefers-reduced-motion`, 0 unlabeled controls, no horizontal overflow, no third-party scripts). Gaps: no CSP at host level (infra not modified), `repositories.json` ~899 KB raw (58 KB gzip) loaded upfront, contrast not programmatically measured, no axe/screen-reader pass, fonts not bundled.

## Deployment readiness & publication status

- **Not deployed.** No DNS, hosting, mirror, or live-site changes. Production deployment requires separate owner approval (see [DEPLOYMENT_AND_ROLLBACK.md](./DEPLOYMENT_AND_ROLLBACK.md)).
- **Publication:** branches `2027/cain42-frontier-homepage` pushed to `cainstudio` origin and pull requests opened against `main` for both `cain-42-agi-rsi-portal` and `cainstudio`. **No merge, no deploy, no license changes, no restricted/private content.**

## Remaining owner decisions

1. Approve/merge the two PRs (or request changes).
2. Authorize production deploy + mirror/DNS steps (separate from this work).
3. Supply locatable public artifacts for the Jan-2 **VIVI v2** and **FALSEWORK v2** reports — they were not found in any accessible workspace and are currently cited qualitatively from the directive only (marked `UNVERIFIED BY AGENT` in the claims audit).
4. Confirm the public repository count (API says 803; the old site claimed 882).
5. Decide on host-level CSP/security headers and bundling/splitting `repositories.json`.
6. Human eyeball the screenshots (the generating model cannot render images; only programmatic validation was possible).

## Integrity boundary

A passing build, green tests, or a green sync report does **not** constitute scientific evidence verification or independent replication. Class E (independent scientific replication) remains **0 completed**; the signed external KSR-81R rerun is Class D.
