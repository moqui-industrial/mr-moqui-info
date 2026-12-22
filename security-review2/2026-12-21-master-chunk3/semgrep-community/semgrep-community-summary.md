# Community Semgrep rules (rest of plan item 15)

Semgrep 1.190.0, offline (`unshare -n`, `--metrics=off --disable-version-check`), with the rules of
github.com/semgrep/semgrep-rules at `bcee624` (2026-12-14), the rule files only (test fixtures left out). The registry
packs (`p/rust`, `p/javascript`) cannot be fetched here (semgrep.dev refused by the proxy), so this is the GitHub
rules repository alone. Script: `../scripts/semgrep_community.sh`; summaries with `../scripts/sarif_summary.py` and
`sarif_rows.py`. Semgrep's default ignore list skips test folders; `target`, `node_modules`, `build/libs`, `dist`,
`*.min.js` and `plans` were excluded. Chunk 2's custom rules are in `../../rc2-chunk2/e-search-rules/`.

| Run | Rules | Files | Findings | SARIF |
| --- | ---: | ---: | ---: | --- |
| Rust (mr-moqui crates, mr-gpl-helper) | 10 | 3,316 | 945 | `semgrep-community-rust.sarif` |
| JavaScript and TypeScript (all seven repositories) | 209 | 10,040 (1,082 JS; the rest generic-language rules) | 1,488 | `semgrep-community-js.sarif` |
| Kotlin and Java (the Android app and the SIM plugins) | 27 | 282 | 17 | `semgrep-community-kotlin-java.sarif` |
| Dockerfile, shell, YAML (all repositories) | 100 | 321 | 52 | `semgrep-community-deploy.sarif` |
| HTML | 6 | 5,904 | 5 | `semgrep-community-html.sarif` |

**No High or Medium candidate.** As the plan expected, nearly all findings are noise. What was read:

## Rust (945)

| Rule | Hits | Judgment |
| --- | ---: | --- |
| `unsafe-usage` | 426 | Every `unsafe`; E5's inventory is the better list (`../e5-native/`) |
| `temp-dir` | 462 (423 in test code) | Of the 39 outside test files, 10 run outside tests; each read: random names made owner-only (`report.rs:731`, `grid.rs:1735` with `create_new` and 0600), the embedded Postgres socket directory checked for its owner (`embedded.rs:936-951`), test-only scratch helpers in `moqui-ml` and `moqui-ml-meta` `store/scratch.rs`. No lead |
| `current-exe`, `args`, `args-os` | 35, 13, 6 | Command-line parsing and self-exec; nothing decides a security matter from argv[0]. No lead |
| `insecure-hashes` | 3 | SHA-1 for the WebSocket accept key (RFC 6455, required) and a script's `sha1` digest helper (caller's choice); MD5 in PBEWithMD5AndDES (`moqui-entity/src/entity/crypto.rs:254`), Moqui's legacy field encryption. **Low lead:** that scheme still encrypts, not only decrypts, when a conf names it (`crypt_bytes`, :233-240); the default is PBEWithHmacSHA256AndAES_128. Worth checking that nothing ships with the DES scheme and that what the constant default salt (`DEFAULT_SALT`, :39, used when a conf gives no salt, :168) is used for |
| `reqwest-accept-invalid`, `rustls-dangerous`, `ssl-verify-none`, `reqwest-set-sensitive` | 0 | None |

## JavaScript (1,488)

Noise (judged by sampling): `unsafe-dynamic-method` 572, `i18next-key-format` 325, `missing-template-string-indicator`
206, `no-stringify-keys` 85, `insecure-object-assign` 51, `html-in-template-string` 45 (the templates escape with
`h```), `detect-non-literal-regexp` 35, `unsafe-formatstring` 31, `detect-redos` 42 (sampled: fixed patterns over
error text), `detect-insecure-websocket` 37 (`ws://` follows the page's scheme or is the local desktop shell).

Read in full:

| Rule | Where | Judgment |
| --- | --- | --- |
| `insecure-innerhtml` | `webroot/js/WebrootChat.js:1020` `plainText` | **Low lead:** parses HTML in a `div` made from the live document, where an `<img onerror>` runs; `ownImages` beside it uses a `<template>` for exactly that reason. The only caller is `sealMessage` with the sender's own composed HTML, so at most self-XSS. Use a `<template>` here too |
| `insecure-innerhtml` | `WebrootChat.js:1066` (template), `moqui-html.js:299` (template), `:794` (restores the node's own HTML), `moqui-highlight.js:42, :51` (the highlighter's escaped output) | Guarded by design |
| `wildcard-postmessage-configuration`, `insufficient-postmessage-origin-validation` | `framework/template/mcp-app/bridge.js:13, :24`; `WebrootAssistCanvas.js:1174`; `WebrootAssistSandboxHost.js:21, :28`; `WebrootAssistSandbox.js:64` | By design: each checks `event.source` against its parent or frame, and the canvas frame is opaque-origin, so `"*"` is the only target (a nonce in the frame's URL is checked). The MCP Apps bridge posts the tool's data to whatever host frames it, as the protocol does; the panel holds no write. Informational |
| `prototype-pollution-*`, `remote-property-injection` | `WebrootReport.js:920, :1054` (the report editor's own paths), `Registry.js:1046`, `Forum.js:6158`, `readContactRows.js:296`, `PayrollExchange.js:211` | Keys come from the editor's controls or fixed patterns; a pasted `__proto__` path in the report editor would pollute only that page. Low, not followed further |
| `js-open-redirect-from-function` | `WebrootVue.qvt.js:971` | Navigation to an in-app path; the router's own check was not read. Lead for the web carry-over unit |
| `unknown-value-with-script-tag`, `prohibit-jquery-html`, `jquery-insecure-selector`, `express-data-exfiltration` | mr-pass Smithy and Shop, `moqui-html.js:471`, Insights | Server-side templates with escaping, component render functions named `html`, a fixed selector. False positives |

## Kotlin and Java (17)

- `exported_activity` 3: the main activity, `SimDialActivity` and `SimComposeActivity` are exported. Expected for a
  dialer and an SMS app (Android requires it for the default-app roles); what each accepts in its intent is unit B19's.
- `gcm-detection` 14: AES/GCM in `KeyVault.kt` and others, flagged for nonce reuse. Sampled `KeyVault.kt:149-160`: the cipher is
  initialized to encrypt with no IV, so the Keystore picks a random one, stored beside the text. No lead.

## Deployment files (52)

- `github-actions-mutable-action-tag` 4, `third-party-action-not-pinned-to-commit-sha` 2: `.github/workflows/
  windows.yml:31-36` uses actions by tag (`dtolnay/rust-toolchain@stable`, `Swatinem/rust-cache@v2`), as chunk 1's
  E3 report found. Low.
- Shell quoting 46: unquoted expansions in developer and demo scripts (`check-privacy.sh` 9, `completion.sh` 4,
  `build-ffmpeg.sh` 3, ...). Values are the scripts' own; not read further.

## HTML (5)

`robots-denied` 5: pages that ask robots not to index. Informational.

demo.moqui.org: every file named here is at rc2 or unchanged since; the Rust leads and the webroot JS run there.
