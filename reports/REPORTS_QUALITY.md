# Accessibility / Performance / Security review

**Status: COMPLETED via headless Chromium.** On 2027-01-02 a headless Chromium (Playwright) pass was run against the generated portal (desktop 1440×900 + mobile 375×812 + lab demo). Screenshots produced and metric JSON emitted. Detailed results are in the sibling reports:

- [ACCESSIBILITY_REPORT.md](./ACCESSIBILITY_REPORT.md)
- [PERFORMANCE_REPORT.md](./PERFORMANCE_REPORT.md)
- [SECURITY_REVIEW.md](./SECURITY_REVIEW.md)
- Raw metrics: [BROWSER_QA.json](./BROWSER_QA.json)
- Screenshots: [screenshots/homepage-desktop.png](./screenshots/homepage-desktop.png), [homepage-mobile.png](./screenshots/homepage-mobile.png), [lab-desktop.png](./screenshots/lab-desktop.png)

`NOTE`: screenshots are full-page captures; the generating model (deepseek-v4-pro) cannot render images, so they were validated programmatically (valid PNG dimensions/colour variance: 1440×28164, 426×68071, 1440×20352) rather than visually inspected. A human should eyeball them before release.

**Fixed during this QA:** mobile horizontal overflow — long non-wrapping status badges (`white-space: nowrap`) extended the document to 426 px on a 375 px viewport. A `@media (max-width:600px)` rule now permits badge wrapping and tightens demo-panel/wrap padding; re-measured `scrollWidth === clientWidth === 375`.

**Known gaps (unchanged, flagged for owner):** no CSP/security headers (host-level, not modified); `repositories.json` is ~899 KB raw (58 KB gzip) loaded upfront; contrast not programmatically measured; Inter/JetBrains Mono not bundled (system fallback); wheel/axe screen-reader pass still pending a human/assisted run.
