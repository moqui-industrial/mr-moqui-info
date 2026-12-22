# Secrets in git history (plan item 8): gitleaks over the full history of the seven release repositories

Tool: gitleaks 8.30.1 (Go module proxy, `go install github.com/zricethezav/gitleaks/v8@latest`), default rules plus
`gitleaks-allowlist.toml` (beside this file). Each repository was scanned as a `git clone --mirror` copy of the rc2
checkout (all refs, so master's 3 commits past rc2 are included), under `unshare -n` (no network):

    unshare -n gitleaks git --no-banner --redact=100 -c gitleaks-allowlist.toml --report-format json --report-path <repo>.json mirrors/<repo>.git

`secrets-gitleaks.json` is the allow-listed run, redacted (the secret is replaced with REDACTED). The unredacted first
run was read in the scratch workspace only and is not kept.

## Counts

| Repository | Commits scanned | Hits, default rules | Distinct values | Left after the allow list | Hits only in history (not in the rc2 tree) |
| --- | ---: | ---: | ---: | ---: | ---: |
| mr-moqui | 8091 | 456 | 122 | 5 | 24 |
| mr-boss | 3095 | 253 | 32 | 1 | 0 |
| mr-mantle | 5501 | 267 | 8 | 0 | 0 |
| mr-marble | 2513 | 49 | 1 | 0 | 0 |
| mr-pass | 450 | 13 | 4 | 1 | 0 |
| mr-l10n | 116 | 0 | 0 | 0 | 0 |
| mr-gpl-helper | 19 | 0 | 0 | 0 | 0 |

**No High candidate.** Every distinct value of the first run was read: none looks like a live credential of a real
service or a key that a deployment uses.

## What the first run found, by kind

- **The demo login** (about 590 hits across five repositories): the SHA-1 hash of the demo password in
  `currentPassword` of demo and test users, and `curl -u john.doe:moqui` examples in REST docs. Expected; it matters only
  if demo data loads in a production instance (see the lead below).
- **Test fixtures:** private keys in `testdata/` (XMPP s2s, the QZ signer test key, which `fcm_tests.rs` and
  `cloud_tests.rs` reuse), the vault and SFrame test vectors (RFC 9605), an age key in `age_tests.rs`, `AKIAABCDEFGHIJKLMNOP`
  style fakes, spec constants (mesh keys, push auth, visitor keys), and golden render files whose `mqDisable_` ids the
  generic rule takes for keys.
- **Vendored libraries:** a Google API key inside the vendored Excalidraw editor (`webroot/libs/excalidraw/editor.js`,
  upstream Excalidraw's own public key) and xterm identifiers.
- **Identifiers the generic rule misreads:** `artifactAuthzId`, `settingKey`, `operationKey`, keyboard shortcut lists,
  empty conf attributes.

## Left after the allow list (7), each judged

| Repository | File | Commit | Judgment |
| --- | --- | --- | --- |
| mr-moqui | `crates/moqui-code/src/egress/scan.rs` | e1b15e0fc (history) | `ASIAABCDEFGHIJKLMNOP` in a unit test of the egress secret scanner. Fake |
| mr-moqui | `scripts/android-vault.py` | f451a29c6 | The Android vault walk's fixture login (`vault.droid` test account of an acceptance spec). Test data |
| mr-moqui | `scripts/test-component-libs.mjs` | 17a8608d4 | A review token in a test of `add-js`. Test data |
| mr-moqui | `runtime/base-component/framework/service/org/moqui/impl/ChatKeys.js` | 2376bd49c | The words `signed_curve25519` in a comment. False positive |
| mr-moqui | `crates/moqui-core/src/user/factor.rs` | 717bc0691 | The RFC 6238 TOTP test secret, inside `#[cfg(test)] mod tests`. Test data |
| mr-boss | `data/demo/34ProjectBilling.xml` | dc6e67f41 | `activeKey` of a demo Approval record (type="demo" data). Demo data |
| mr-pass | `plan/design-shop.md` | 3da6fcb53 | Prose ("token, refund/revocation"). False positive |

## Leads for the readers (not findings)

1. **Demo data in production.** The demo password hash is in `type="demo"` data of mr-boss, mr-mantle, mr-marble and
   mr-pass. Whether a production load or `run-production` can load demo types is for E4 (deployment defaults); see
   `e3-e4-pipelines-deploy/e4-deploy-defaults.md`.
2. **Excalidraw's embedded Google key.** It is upstream's public key for its own collaboration backend. Worth one
   look in the webroot unit: does the vendored build ever call Firebase or the Excalidraw collaboration servers
   (an outbound request the deployment did not ask for)?
3. **One key fixture reused three ways.** The QZ signer test key also serves the FCM and cloud seal tests. Harmless as
   test data; noted so no conf or doc ever points at it.

## Proposed for the repository (from the plan's extension 8)

`gitleaks-allowlist.toml` could live in the repository as `.gitleaks.toml` and run in `release-audit`; after the allow
list the whole history gives 7 hits, so a new real secret would stand out.
