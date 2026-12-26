# 13 — Evidence Integrity and Trust Architecture

## 1. Existing controls (inspected)

| Control | Implementation/evidence | Status |
|---|---|---|
| Canonical JSON/hashes | `verification/SHA256SUMS.txt`, offline verifier, manifests | LOCALLY VERIFIED |
| Offline verifier | `verification/offline_verifier.py` PASS (65 checks) | PASS |
| Tamper tests | `verification/tamper_tests/tamper_test.py` exists; README/Stage19 note historical staleness incident | PARTIAL/HISTORICAL ISSUE |
| Signed receipts | governance signing/receipt (Ed25519/HMAC legacy per README) | PARTIAL |
| Hash-chained ledger + checkpoint | `governance/ledger.py`, checkpoint anchor | PARTIAL |
| Atomic consume/revocation/expiry/scope | governance tests 68 PASS | LOCALLY VERIFIED |
| Claim registry machine check | `scripts/verify_claim_registry.py` PASS (19 claims) | LOCALLY VERIFIED |
| Independent eval records/grants | `independent_eval/` | PARTIAL (design/local tests) |

## 2. Adversarial integrity cases

| Case | Expected | Evidence | Result |
|---|---|---|---|
| File modification | verifier detects | offline verifier/tamper design + historical Stage 19 stale-hash detection | PARTIAL |
| Manifest substitution | detect mismatch | verifier/checksum model | PARTIAL |
| Receipt replay | deny | governance tests | PASS local |
| Receipt forgery | deny | governance tests | PASS local |
| Ledger truncation/rollback | detect/deny | governance tests | PASS local (not admin-proof) |
| Cross-process replay | deny | governance tests | PASS local |
| Missing anchor/ledger/trust | deny | governance tests | PASS local |
| Altered claim registry/readme mismatch | fail | claim registry tests/verifier | PASS local |

## 3. Trust model (honest)

- **Integrity of present files:** can be checked locally by hashes/verifier.
- **Completeness of evidence package:** only relative to manifest; missing-but-unreferenced evidence is harder to detect.
- **Authenticity of signer:** local trust store model; no real external approver key/HSM.
- **Freshness:** limited; local checkpoint not independent off-host witness.
- **Independence of witness:** NOT ESTABLISHED.
- **Admin compromise resistance:** NOT ESTABLISHED (same-host/root can defeat).

## 4. Required improvements

1. External append-only witness / transparency log (independent operator).
2. Real approver keys with custody policy (HSM/KMS) and rotation records.
3. Signed adoption/release decisions.
4. Mandatory evidence completeness manifest for generation release gate.
5. Reproducible verifier package for third parties.
6. Immutable publication of manifests (release/tag + external anchor).

## 5. Verdict

Evidence integrity is **locally strong for a research repo** and **not yet externally trustworthy**. A hash chain is necessary but insufficient for freshness/independence/admin-compromise claims.
