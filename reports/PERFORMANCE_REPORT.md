# PERFORMANCE REPORT

Directive `CAIN42-WEB-2027-001`, Phase Five. Measured with headless Chromium against a localhost render of `index.html`. Checked 2027-01-02.

## Measured (localhost, warm cache of static assets)

| Metric | Value |
|---|---|
| HTTP request count (initial page) | 7 |
| DOMContentLoaded | ~82 ms |
| `load` event | ~189 ms |
| Total transferred (uncompressed localhost) | ~1.08 MB |
| Transferred with gzip (production proxy estimate) | ~120 KB |
| Console errors / page errors | 0 |
| Mobile render | No horizontal overflow; renders fully |
| Largest asset | `data/repositories.json` 899 KB raw → 58 KB gzip |

## Asset budget (steady-state, gzip)

| Asset | Raw | gzip |
|---|---|---|
| `index.html` | 41.6 KB | 10.6 KB |
| `assets/css/frontier.css` | 19.1 KB | 4.5 KB |
| `assets/js/portal.js` | 31.3 KB | 8.3 KB |
| `assets/js/demos.js` | 34.0 KB | 10.4 KB |
| `data/research-ecosystem.json` | 98.6 KB | 25.0 KB |
| `data/repositories.json` | 899 KB | 57.9 KB |

## Assessment

- **No render-blocking third-party assets.** Zero third-party scripts, fonts, or trackers.
- **Demos are client-side and self-contained**; no network round-trips beyond two unauthenticated GitHub API calls (dashboard) and two local JSON fetches.
- **Network requests and JS weight are modest** (~84 KB of JS gzipped total).
- **The single real cost is `repositories.json` (899 KB raw).** It is loaded once at startup to power the fully client-side search/filter/sort of all 803 repositories. It gzips to ~58 KB, so a correctly configured static host (gzip/brotli) serves it in a single ~60 KB transfer.

## Known gaps / recommendations

1. **Split or lazy-load `repositories.json`.** For the largest deployments, serve the directory via on-demand search (or page it from a small API), rather than one 899 KB upfront payload. Under gzip this is acceptable today but scales poorly beyond a few thousand repositories.
2. **Bundle or self-host fonts.** `Inter` and `JetBrains Mono` are declared in the CSS stack but not bundled; clients fall back to system fonts, which slightly changes the intended typographic character and re-layout.
3. **No CDN**. GitHub Pages / the Traefik mirror serve from a single origin; a CDN with cache headers would improve global TTFB.

No performance regressions were introduced by the mobile-overflow fix (a single CSS media-query block).
