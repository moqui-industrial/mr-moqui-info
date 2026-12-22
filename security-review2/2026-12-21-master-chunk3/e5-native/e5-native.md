# E5: native code inventory (plan item 5)

Read at mr-moqui `84d9310f5` and mr-gpl-helper `211424d` (master, 2026-12-21). Scripts: `scripts/e5_unsafe.py` (the
inventory), `scripts/e5_vendored.py` (marks each vendored site upstream or patch, by a diff against the published
crate), `scripts/e5_annotate.py` (the untrusted column). Leads with a judgment note, not verdicts.

## Counting rule

A site is counted the way `the_server_has_unsafe_code_only_at_the_listed_reviewed_sites` (`crates/moqui-host/src/
lib_tests.rs:446`) counts: the word `unsafe` followed by `{`, `fn `, `impl`, `extern `, `trait ` or an `#[unsafe(`
attribute (Rust 2024's `#[unsafe(no_mangle)]` included), text after `//` ignored. So the totals count sites, not lines,
and are higher than the plan's 683 lines.

## Totals

| Area | Sites (not tests) | Sites in tests | Note |
| --- | ---: | ---: | --- |
| Server crates (as the host test defines them) | 20 in 10 files | 17 | **Exactly the host test's list**, file by file: the test still holds at master |
| Client crates (moqui-browser, moqui-client, moqui-desktop, moqui-mobile, the two SIM plugins) | 37 | 6 | Outside the host test; no test lists them |
| Vendored patches: wry 0.58.2 (mobile) | 546 | 0 | 0 added by the patch; 25 compile for Android, the mobile app's target (the rest are iOS/macOS 359, Windows 134, Linux 28) |
| Vendored patches: tauri-runtime-cef 3.0.0-alpha.8 (desktop) | 238 | 1 | 13 added by the patch (8 without a SAFETY comment, the upstream style); 225 published source unchanged |
| Dev components, mr-gpl-helper | 0 | 0 | mr-gpl-helper sets `unsafe_code = "forbid"` and clippy `undocumented_unsafe_blocks = "deny"` in `[lints]` |
| **All** | **841** | **24** | 864 rows in `e5-unsafe-inventory.csv` (by kind: 459 blocks, 153 attributes, 151 fns, 65 impls, 34 extern fns or blocks, 2 lint lines) |

The vendored share is 784 of 841 non-test sites (93%), but only 13 of those are the project's own lines, and on the
mobile app only 25 wry sites are built at all.

**Exports** (`e5-exports.csv`, 99): 65 JNI exports (moqui-mobile 46, tauri-plugin-sim-sms 14, tauri-plugin-sim-dialer
5), the browser build's 11 wasm exports and the vault's 6, one Win32 window procedure in moqui-desktop, and 16 callbacks
inside the vendored crates. **FFI import blocks** (`e5-ffi-imports.csv`): 12.

**No crate of mr-moqui forbids `unsafe`.** 32 of its 45 crates have no unsafe site at all (among them moqui-lib,
moqui-entity, moqui-mail, moqui-llm, moqui-git, moqui-sip, moqui-xmpp, moqui-mesh, moqui-media, moqui-dav), so
`#![forbid(unsafe_code)]` there costs nothing and would stop a new site landing unreviewed. No fuzz targets, property
tests or sanitizer runs; release profiles set no `overflow-checks` (as the plan said).

## Which sites see untrusted bytes

From reading each non-test own site and patch site with its callers (the `untrusted` and `note` columns):

| Judgment | Sites | Where |
| --- | ---: | --- |
| yes, wasm | 21 | `moqui-vault/src/wasm.rs` (the vault's exports take request bytes from the page's JS) and `moqui-browser/src/exports.rs`, `fetch.rs` (request JSON from the page, WebSocket frames from the server). In the wasm sandbox: a bug corrupts that module's memory only, but the vault's memory is where its secrets are. The code reads ptr/len, decodes lossy UTF-8 and catches panics; looks careful |
| yes, file | 1 | `moqui-ml/src/weights/gguf.rs:139`: a model file mapped whole; the GGUF parser that reads tensors from the map is safe code, so its bounds are what a hostile model file meets. Truncating a mapped file in place gives SIGBUS (the SAFETY comment says so and puts it on the helper process) |
| indirect | 4 | `moqui-drivers/src/mysql.rs`: a result stream's lifetime widened to `'static` with `transmute`, and a leaked `Conn`. Rows come from the DB server. Soundness rests on every connection path calling `ensure_idle`; worth one reader's careful look, since a missed path is a use-after-free |
| os | 7 | `moqui-desktop` screen picker and screen-lock notifications: OS APIs, other apps' window titles |
| no | 37 | process and fd plumbing, mlock, clock, JNI context pointers, the patch's GLib/X11/AVFoundation calls |

**JNI exports take network bytes, but into safe code.** For example `Java_org_moqui_simsms_SimSmsNative_mmsPush` and
`mmsDownloaded` (`tauri-plugin-sim-sms/src/android.rs:413`, `:427`) hand a WAP push or MMS PDU from the carrier
network to `on_mms_push` / `on_mms_downloaded`; `Native_meshData` (`moqui-mobile/src/radio.rs:255`) hands radio frames
to the mesh decoder; `Native_shared` takes another app's share intent. The bodies use the `jni` crate's safe API
inside `with_env(..).resolve::<LogErrorAndDefault>()`. Whether that wrapper catches a panic (a panic across
`extern "system"` aborts the app) was **not checked** against the jni crate's source here: a lead for the B units,
together with fuzzing `on_mms_push`, the MMS PDU parser and the mesh frame decoder.

## Leads

1. **The client and patch sites have no test that lists them** (43 client sites, 13 patch sites). The proofs' V1 1.4.1
   statement is true for the server only. See `../proof-test-additions.md` item 5. Low.
2. **mysql.rs lifetime transmute** (above): read every path that reuses the connection while a stream is open. Low to
   Medium if a path is missed (the server's own DB connection; MySQL is not the default database). demo.moqui.org:
   does not apply (the demo container holds its embedded Postgres, `runtime/conf/demo-server/README.md`).
3. **Fuzz candidates before the release** (the plan asks whether fuzzing a few is worth it): the MMS PDU parser, the
   mesh frame decoder, the GGUF header and tensor table reader, the vault's request decoder. All are safe Rust, so the
   risk is a panic or a wrong bound, not memory corruption.
4. **`forbid(unsafe_code)` on the 32 crates with none**: hardening, cheap.
5. Two files lack a SAFETY comment on an `unsafe extern` declaration: `moqui-desktop/cef-helper/src/main.rs:222` and
   `moqui-desktop/src/client/screen_lock.rs:224`. The browser exports' `unsafe fn` declarations have `# Safety` doc
   sections instead (the scanner only looks for `SAFETY:` comments). Informational.

**demo.moqui.org:** the server's 20 sites are unchanged since rc2 and run there; the vault wasm runs in visitors'
browsers. The client crates and vendored patches are not part of the demo server.
