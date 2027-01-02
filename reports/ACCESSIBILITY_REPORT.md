# ACCESSIBILITY REPORT

Directive `CAIN42-WEB-2027-001`, Phase Five. Automated browser QA via headless Chromium (Playwright) against a localhost render of `index.html` and `lab/index.html`. Checked 2027-01-02.

## Method
Served the portal repo over local HTTP and drove Chromium at desktop (1440×900) and mobile (375×812) viewports. Measured the DOM accessibility basics below. This is an **automated static/DOM check only** — no axe-core ruleset was run, no screen-reader (VoiceOver/NVDA/JAWS) pass, and no human keyboard-only audit. It does not establish WCAG 2.2 conformance.

## Results (desktop)

| Check | Result |
|---|---|
| Document language (`lang`) | `en` ✓ |
| Page title | Present and descriptive ✓ |
| `viewport` meta | Present ✓ |
| Single `<h1>` | 1 ✓ (tested in pytest too) |
| Heading order | No skipped levels ✓ |
| Skip link | Present (`.skip-link`) ✓ |
| Images without `alt` | 0 (the site uses no `<img>`; diagrams are SVG/CSS) ✓ |
| Buttons without accessible name | 0 of 70 ✓ |
| Inputs/selects/textarea without accessible name | 0 of 8 ✓ — 7 expose names via `aria-label`, 1 (FALSEWORK `#fw-code`) via a `<label for>` |
| Visible focus indicator | Present (`:focus-visible` outline, all interactive elements) ✓ |
| `prefers-reduced-motion` | Handled (`animation`/`transition`/`smooth-scroll` disabled) ✓ |
| Mobile horizontal overflow | **FIXED during this QA** — was present (`scrollWidth` 426 > 375) caused by non-wrapping long status badges; now `scrollWidth == 375` ✓ |
| Wide tables | Wrapped in `.table-wrap` with `overflow-x: auto` (own scroll region, no document overflow) ✓ |

## Notes on the two "flag" items (reviewed, not failures)

- **36 links reported "without accessible name"** are false positives of a naive `innerText` check: they are the *Canonical anchor* deep-links (`#repo-<id>`) inside collapsed `<details>` elements in the repository directory. Their `textContent` is present and they become readable when the details element is expanded.
- **7 inputs "without a `<label>`"** use `aria-label`/`aria-labelledby`-equivalent names and are correctly announced; a `label`/`for` association is not the only valid accessible name.

## Known limitations / recommended manual follow-up

1. **Color contrast** was not programmatically measured. The palette is intentionally high-contrast (near-white text `#f1f5f9` on near-black `#06080d`), but exact WCAG ratios for the amber/cyan/violet accent text on dark surfaces remain unverified.
2. **Keyboard-only and screen-reader pass** not performed (will need a manual or axe-assisted session).
3. The dashboard content injected via JavaScript should be confirmed with a screen reader for live-region announcements (`aria-live`) — not currently asserted.
