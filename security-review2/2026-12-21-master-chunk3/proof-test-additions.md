# Proof test additions: notes for later (none written)

The 8 proposed extensions from `../plan.md` ("Proposed extensions to the proof tests"), updated with what chunks 1 to
3 learned, then the smaller additions that came out of the runs. For each: what it would prove, a rough size, what it
needs, and an order. Nothing here was built, and no proof test or spec was changed.

Today's proofs: 16 spec files, about 2,100 lines, in `runtime/components/base/framework/test/proofs/` (V1 to V16), run
by `moqui test-client framework --proofs` with `--serve` (fixtures on loopback) or `--server <url>` (a deployment).
On `--serve` they give 73 of 84 passed, 0 failed, 11 skipped (chunks 1 and 2).

## The 8 from the plan

| # | Extension | What it proves | What chunks 1 to 3 learned | Size | Needs |
| --- | --- | --- | --- | --- | --- |
| 1 | **A non-loopback profile** | The per-client limits, bans, forwarded-address handling and Referrer-Policy hold for a client that is not 127.0.0.1, with web protection on, so those proofs stop skipping on the project's own run | It works without Docker: a network namespace with a veth pair (about 15 lines of shell, chunk 2 D, `rc2-chunk2/scripts/`), and a TCP forwarder for host-name confs. On `MoquiDemoConf.xml` the three limit proofs **fail** (web protection follows `trusted-proxies`); on the demo-server conf they pass. P4 adds: with `client-ip-header` set and no trusted proxies the header is believed from anyone, so a client can claim 127.0.0.1 and get the loopback exemption (`moqui-core/src/web/address.rs:17-19`, `:195-197`), which this profile is the place to prove. **Pacing is needed**: every spec signs in, so the full suite trips the server's own login limit (ten a minute) from the second spec on | Medium: a `--profile remote` (or a `moq` wrapper) that makes the namespace, starts the server bound to its address, and runs the client inside; plus pacing (next row) | root or CAP_NET_ADMIN in CI (or rootless `unshare -rn` with slirp4netns); iproute2 |
| 1a | **Pacing or one session per user** (new, needed by 1) | That the deployment profile can run against a server with web protection on, as every real deployment has | Found in chunk 2: four runs stopped at 429 from the second spec | Small: reuse one signed-in session per user across specs, or wait between sign-ins under a `--pace` flag | Nothing new |
| 2 | **A request corpus proof (P2)** | V4/V5 input handling: encoded and odd paths, dot segments, repeated parameters, letter case, trailing slashes and Host / forwarded header variants reach no file or screen they should not, and a deployer can run it with `--server` | Chunk 2 C ran 222 requests from loopback and from another address: no bypass, no traversal; only `/health` and `/metrics` differ by client (as designed). `conf/MoquiDemoConf.xml` takes any Host; the demo-server conf answers foreign hosts 421. `.xml` renders anonymous screens as XML with the component path in error text | Medium: `rc2-chunk2/scripts/corpus.py`'s list turned into a spec that compares against expected status classes, not exact codes | The corpus; a fixtures list of protected paths per component |
| 3 | **An entry-point table check (P1)** | No new anonymous route, transition or REST resource lands without a stated control; report-only at first | Chunk 2 A built the table: 3,734 screens, 13,231 transitions, 1,792 other entries, with `p1-odd-ones.md`. P5 found read-only transitions that still write (`MarketingAudiences.xml:203`, `People/Reports.xml:37`), which skip the cross-site GET refusal: a column for that belongs in the table | Medium to large: the extraction scripts (`screens.py`, `other_entries.py`) as a Rust or JS test over the loaded model (`moqui autodoc` gives it without a database), compared with a committed CSV | A committed baseline and a rule for when a diff fails |
| 4 | **Advisories in the pipeline** | A new RustSec or npm advisory on a shipped lock shows up within a day | Chunk 1: cargo deny found 0 advisories on all locks (ring 0.17.14 only as an unused optional dependency), npm audit 0. `ci.xml` still has no advisory job; `release-audit` and `deny-apps` run by hand | Small: a nightly `check` job running `cargo deny check advisories` per lock and `audit-js`, report-only | Network for the advisory database (GitHub) and the npm registry in CI |
| 5 | **The unsafe-site test widened** | V1 1.4.1's statement becomes true for the release, not the server only | Chunk 3 E5: the host test's server list matches master exactly (20 sites, 10 files). Not covered: 37 client sites (+6 in tests), 13 sites the desktop's tauri-runtime-cef patch adds (8 without a SAFETY comment), and 771 unchanged upstream sites in the two vendored crates. 32 of the 45 crates have no unsafe at all | Small: a second listed map for the client crates; for the patches, count only lines the patch adds (a diff against the published crate, `scripts/e5_vendored.py`), and assert the wry patch adds none. Cheaper still: `#![forbid(unsafe_code)]` on the 32 crates with none, which the compiler then enforces | The published crate sources (crates.io) for the patch diff, or a committed list of the patch's own lines |
| 6 | **A localized message lint** | A translation cannot add markup, a handler, a link or an expression unnoticed | Chunk 1 E7: no High candidates. But 668 Chinese messages translate the string literals inside `${}`, so the framework's exact-match rule refuses them at render and shows English, logging a warning each time: a lint would have caught that functional bug too | Small: `rc2-chunk1/e7-l10n/l10n_scan.py`'s comparison as `moqui lint --l10n`, using the same rule as `translation_adds_expression` (`crates/moqui-core/src/l10n.rs:443`) | A decision first on whether literal-only differences are allowed |
| 7 | **A threat-model symbol check** | Every `Enforced:` path and symbol of Threat-Model.md (64 lines) still exists, so the document fails loudly when code moves | Chunk 1 P6 did it by script: all present at rc2. Two counting statements were stale (the proofs' "four named forks", now seven repositories; the unsafe count scoped to the server). P5 adds: keep the 13 second-path fixes' guard names (`out/p5` `holds.json`) in the same test, so a renamed guard shows as moved, not silently gone | Small: a Rust test that parses the `Enforced:` lines and greps for each symbol | Nothing new |
| 8 | **gitleaks in `release-audit`** | No secret lands in history before a release | Chunk 1: 7 hits after the allow list, none live (test fixtures, demo passwords). The allow list is `rc2-chunk1/secrets/gitleaks-allowlist.toml` | Small: a `release-audit` step and the allow list committed | gitleaks binary (Go module proxy) |

## Smaller additions from the runs

| # | Addition | From | Size |
| --- | --- | --- | --- |
| 9 | 6.2.6 counts password inputs per form, so a demo's Test Login form does not fail it | chunk 2 D | Tiny |
| 10 | 4.4.1 skips when the server has no plain-http listener (it got 401, not a refusal) | chunk 2 D | Tiny |
| 11 | The opt-in limit proofs (`brute`, `flood`, 15.3.4) part of the demo-server conf's release check, from an address outside `trusted-proxies` | chunk 2 D | Small, with 1 |
| 12 | One test per global HTTP bound, at the bound and one past it (414, 431, 413, 408, the queue's 503, 504), and the loopback / trusted-proxy exemptions | chunk 3 P4 | Medium |
| 13 | Bounds where P4 found none: an endless POP3 line or RETR stops at a byte cap; a 20 MiB `/termws` frame is closed like the other sockets'; with shedding on, `POST /cluster/x` on the public listener is shed; a script array `length` of 2^32-1 gives an error, not an abort; a CI step printing 1 GiB without a newline is capped | chunk 3 P4 (`p4/p4-unbounded-leads.md`) | Small each; these are regression tests for fixes, so they follow the fixes |
| 14 | One check per round-1 fix shape: read-only transitions call only find/get services; every `reqwest` builder outside moqui-lib sets a guarded resolver; every `getLocationReference` from a variable passes the single-segment check; each seeded app-administrator group's organization reach with none active (would have flagged SEC-BOS-02's superseding) | chunk 3 P5 (`p5/p5-variants.md`) | Small to medium each; several are lints rather than proofs |
| 15 | The custom Semgrep rules of chunk 2 (`rc2-chunk2/e-search-rules/semgrep-rules.yml`: run-as-system list, authz disables restored, HTTP clients, LIKE terms) as a report-only `check` step | chunk 2 E | Small; needs Semgrep in the build image |
| 16 | Proofs that need what this workspace lacks: TLS (4.4.1, 12.2.1, 12.2.2) with a real certificate; Chromium for PDF and postMessage (now available here, so these can join the default run) | plan, chunk 1 | Depends on a test host with a certificate |

## Suggested order

1. **1a pacing, 9, 10** first: tiny, and they turn today's false failures and skips on a protected server into real results.
2. **1 the non-loopback profile, with 11**: the biggest gain. It is the only way the per-client limits are proven on
   the project's own run, and it would have caught `MoquiDemoConf.xml`'s missing limits (chunk 2) before a deployer did.
3. **7 symbol check and 5 unsafe test widened** (or `forbid` on the 32 crates): small, and they keep the proofs'
   own statements true.
4. **4 advisories and 8 gitleaks**: small pipeline jobs, report-only.
5. **6 the l10n lint**: after the owner decides on literal-only differences.
6. **2 request corpus**, then **12** the bound tests: medium, needed for a deployer's own proof run.
7. **3 entry-point table** and **14, 15** the shape checks: the largest, and the ones most likely to need a baseline
   and some tuning before they can fail a build.
8. **13**: each with its fix, if the owner decides the P4 leads need one.
