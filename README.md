# CAIN-42 AGI–RSI Live Evidence Portal

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

**Open the portal: https://cainstudio.github.io/cain-42-agi-rsi-portal/**

An interactive view of every recursive-self-improvement study CAIN-42 has published. Each row has the verdict
exactly as sealed, its OMEGA seal, and its evidence bundle in
[cain-42-rsi-evidence](https://github.com/cainstudio/cain-42-rsi-evidence). Positive, partial and negative results
are shown the same way.

- **Latest sealed evidence**, newest first, grouped by day.
- **Charts:** verdict classes, cumulative seals over time, every line of work split by verdict.
- **All studies:** search, filter by class or line, sort by any column, download CSV.
- **Verify in your browser:** hashes every file a bundle lists (WebCrypto SHA-256, nothing leaves the browser)
  and compares the bundle's Merkle root with the root in its OMEGA seal.
- **Toolbox:** paired-design power and MDE calculator (the "no MDE, no seal" rule), reproduction commands.
- **Data:** [`data.json`](data.json) holds every row on the page.

The page is rebuilt from the sealed seal index and study index every day and after new seals.

## How to read it

- A seal certifies that the bundle's own verifier passed at sealing time and records its Merkle root. It does
  **not** certify that the scientific claim is true.
- `VERIFIED_BOUNDED` means a preregistered SUPPORTED-class verdict on a constructed or bounded substrate.
- Every substrate is constructed or bounded. No result here is a general capability claim.
- **Independent reproductions: 0.** No external reviewer has completed a review.
- Engine source is not published. Bundles whose source was withdrawn carry `SOURCE_WITHDRAWN.json`, which commits
  to the exact SHA-256 of every withdrawn file, and a withdrawal-aware verifier.

Team: Vincent Noriega (founder) and his two co-founders. FIRME AI CORPORATION.
