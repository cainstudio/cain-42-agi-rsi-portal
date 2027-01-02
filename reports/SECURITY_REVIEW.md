# SECURITY REVIEW

Directive `CAIN42-WEB-2027-001`, Phase Six/Section 08 boundary. Static source + runtime review of the generated portal (client-side only). Checked 2027-01-02.

Scope: this vendor-commissioned review covers the **public website artifacts** (HTML/CSS/JS/data/registry in `cain-42-agi-rsi-portal`). It is **not** a security certification of CAIN-42 engines, of the hosting infrastructure, or of any private system. It does not establish production security posture.

## Verified (source + runtime)

| Check | Result |
|---|---|
| Secrets/credentials in committed files | None found (`ghp_`/`gho_`/keys/passwords/token literals scanned) |
| `eval`, `new Function`, dynamic code execution | **None** — the FALSEWORK demo analyzes user snippets *statically* (no execution) |
| XHR/fetch endpoints | Only `api.github.com` (2 unauthenticated calls) and 2 local JSON files |
| Third-party scripts / trackers / analytics | None |
| Cross-site scripting via generated content | HTML built with `esc()`; repository metadata string-escaped before `.innerHTML` |
| `target="_blank"` links | Carry `rel="noopener noreferrer"` (asserted by pytest) |
| FALSEWORK demo data egress | None — analysis is local, labeled "ZERO NETWORK UPLOAD · STATIC HEURISTIC ONLY" |
| Dashboard caching | 15-minute `localStorage` cache with explicit "Cached API"/"Stale" labels |
| Integrity verification of data files | `registry/SHA256SUMS`, `reports/SHA256_MANIFEST.txt`, `sha256sum` reproducible |

## Gaps / recommendations (not yet implemented)

1. **No Content-Security-Policy** and no `X-Frame-Options`/permissions headers are emitted. These must be set at the host (Traefik/`nginx`) level — **not modified in this work** (production infrastructure changes require separate owner approval).
2. **Dashboard API is unauthenticated and unauthenticated-data-verified.** It displays live GitHub data read client-side; it should not be treated as evidence of scientific validity (the site labels it as "live status", distinct from verification).
3. **SRI not used** on the local scripts (they are same-origin, so this is minor).
4. **Subresource supply chain**: `data/repositories.json` is generated from a local inventory; the generation path (`build_registry.py`) should be pinned and re-audited when the underlying `gh api` inventory updates.

## Deliberate limitations of the dos and don'ts respected
- No enforcement/"security certification" language is included; the governance section distinguishes *implemented* from *proposed* architecture.
- `NO AUTHORIZATION → NO EXECUTION` is presented as the design principle, with the current single-owner/single-host reality disclosed (not claimed as cross-host enforcement).
