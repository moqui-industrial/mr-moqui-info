# MR Moqui security review round 2, chunk 3: native code, limits, history, community rules, proof test notes

Run 2026-12-21 02:02 to 02:55 UTC in a cloud container (4 cores, 15 GB), static work only: no build, no server, no
test run. Plan items 5 (E5), 11 (P4), 12 (P5) and the rest of 15 (community Semgrep rules) of `../plan.md`, as David
approved ("Go ahead with the remaining scripted items as Chunk 3"), plus written notes on proof test additions (none
built). Findings are leads with a judgment note, not verdicts. Unreleased security information: keep inside the
project. Nothing was pushed, posted or filed, and no proof test or spec was changed.

## Pinned commits (master heads, 2026-12-21)

| Repository | Commit | Past v0.1.0-rc2 | demo.moqui.org (approx.) |
| --- | --- | ---: | --- |
| mr-moqui | `84d9310f5` | 14 | `4db19b6d2` |
| mr-mantle | `95c44f1a` | 8 | `d71aecfa` |
| mr-boss | `4657e03f` | 9 | `eb7255a1` |
| mr-pass | `bc2948f` | 4 | `44a3e7f` |
| mr-marble | `2742e791` | 2 | `2742e791` |
| mr-l10n | `588ce52` | 1 | same |
| mr-gpl-helper | `211424d` | 1 | same |

Only mr-moqui moved since chunk 2: `84d9310f5` (test speed-ups, `--single-build`; test code and scripts). The demo
column is the last commit before mr-boss `c4f90ecf` (2026-12-20 14:47 -0600), the acceptance-spec correction David
named. A batch of commits shares that exact time (mr-moqui `00e04cbdb`, three mr-mantle, mr-boss `9d3ad02f`), so
whether those four are in the demo is uncertain. P4 also found that the demo image is built from the rc2 release
archive with only `runtime/` overlaid (`runtime/conf/demo-server/build.sh:34-35`), so the demo's Rust is rc2's.
Between rc2 and `4db19b6d2` only two Rust test files changed, so **every Rust lead below applies to the demo unless it
says otherwise**.

## Results by item

| Item | Folder | Result |
| --- | --- | --- |
| E5, native code (item 5) | `e5-native/` | 864 unsafe sites (841 outside tests). **The server's 20 sites in 10 files match the host test's list exactly.** Not under any test: 37 client sites and 13 that the desktop's tauri-runtime-cef patch adds; the wry patch adds none, and only 25 of wry's 546 compile for Android. 99 exports (65 JNI, 17 wasm, 17 callbacks). 22 sites see untrusted bytes (the vault and browser wasm exports, the GGUF model map), 4 indirectly (MySQL driver's lifetime transmute). 32 of 45 crates have no unsafe and none forbids it. JNI exports pass MMS PDUs and radio frames into safe parsers (fuzz candidates) |
| P4, limits (item 11) | `p4-limits/` | 4,012 bounds tabled (consts, literals, conf keys, XML attributes, JS). **No reader looks unbounded on an anonymous path**: every router reads its body with its own limit, the decoders carry caps. Leads: POP3 line and RETR with no byte cap (signed-in user's hostile mail server); `/termws` sets no WebSocket message cap (library default 64 MiB; the other sockets set one; on the demo every visitor is signed in); `/cluster/*` exempt from shedding on the public listener; a JS array `length` used as `Vec::with_capacity`. Shedding exempts `/health`, `/metrics`, OTLP paths, `/cluster/*` and `exempt` clients (loopback by default); with `client-ip-header` set and no trusted proxies the header is believed from anyone (`moqui-core/src/web/address.rs:17-19`), so a client can claim loopback |
| P5, history (item 12) | `p5-history/p5-security-commits.md` | Since the archive (2026-11-27): 5,808 commits across seven repositories; 246 match the narrow keyword list on the subject (or name a round-1 id), 1,425 more the wide list. All but the newest few are in the demo |
| P5, variants (item 12) | `p5-history/p5-variants.md` | 202 round-1 High and Medium rows (24 High, 178 Medium) grouped into 24 fix shapes, 50 patterns run over today's tree. **No variant an anonymous or remote caller reaches.** 12 of the 13 "second path" fixes hold; **SEC-BOS-02 was superseded by the owner decision of 2026-12-18** (every seeded `*_APPADMIN` group reaches all internal organizations when none is active), worth confirming as intended. Weak lead: two read-only transitions that write (they skip the cross-site GET refusal) |
| Community Semgrep (rest of item 15) | `semgrep-community/` | 352 rules of the GitHub rules repository (Rust, JS/TS, Kotlin/Java, Dockerfile/shell/YAML, HTML), 2,507 findings, nearly all noise. **No High or Medium candidate.** Low leads: legacy PBEWithMD5AndDES field encryption still encrypts when a conf names it; the chat composer's `plainText` parses HTML in a live-document `div` (self only); `windows.yml` actions pinned by tag (as chunk 1 E3) |
| Proof test notes | `proof-test-additions.md` | The plan's 8 extensions updated with chunks 1 to 3, 8 smaller additions, sizes, needs and a suggested order. Pacing and the non-loopback profile first |
| Scripts | `scripts/` | every script used; Python run with `python3 -I`, Semgrep offline in an empty network namespace |

## Leads worth a decision

1. **SEC-BOS-02 superseded** (P5): confirm that app administrators reaching every internal organization with none
   active is the intended model, and that SEC-BOS-94, SEC-BOS-140 and SEC-BAP-86's guards are meant to pass for them.
2. **`/termws` message cap** (P4 lead 2): set `max_message_size` as the other sockets do. Small.
3. **`client-ip-header` without `trusted-proxies`** (P4): the header is believed from anyone, which also grants the
   loopback exemption. A startup refusal or warning would close it. The demo conf sets both, so the demo is fine.
4. **POP3 byte caps** (P4 lead 1): Low on the demo (mail limited to localhost there), higher on a real server.
5. **Proof test order** (`proof-test-additions.md`): pacing and the non-loopback profile first.

## What the reading work can start from

The plan's reading is 34 new units (A20 to A29, B18 to B27, C10, D16 to D20, E1 to E8), about 12 carried over and
passes P1 to P9. With chunk 1 to 3 done, these units and passes have a scripted start:

| Unit or pass | Starts from |
| --- | --- |
| A20, A21 (model serving and loading) | E5's GGUF map site; P4's ML rows; the helper's sandbox not built here |
| A22, E6 (media, GPL helper) | chunk 1 `e6-helper/` (deny clean, forbids unsafe) |
| A23 (mesh) | E5: `Native_meshData` into the mesh decoder (fuzz candidate); P5 lead 7 (radio link code, guarded) |
| A24 (bridges, federation) | P5 lead 10 (s2s and HTTP client guards hold); P4 lead 9 (JMP channels) |
| A26 (Agent Code), B24 (terminal) | P4 lead 2 (`/termws` cap) |
| A27 (presenter, browser worker) | P4 lead 7 (CDP pipe read); Chromium now downloads here |
| A28 (listeners, shedding) | P4's shedding section and the `/cluster/*` exemption; chunk 2 C and D |
| B18 (desktop) | E5's 13 patch sites (8 without SAFETY) and the desktop's client sites |
| B19 (Android) | E5's 65 JNI exports, the MMS PDU path (fuzz candidate) |
| D16 to D19 (Marble, Mantle, BOSS, access rules) | chunk 2 A and B (entry points, John Doe's reach, ADMIN grants); P5 lead 1 (SEC-BOS-02) and lead 2 (read-only transitions that write) |
| E1 to E4, E7 | chunk 1 reports (done as far as scripts go) |
| P1 entry points | chunk 2 `a-entry-points/` (the table and its odd ones) |
| P2 one input, two readers | chunk 2 `c-request-corpus/` |
| P3 stored state | nothing scripted yet; P5's token and sign-in shapes (S21, untriaged) are a start |
| P4 limits | `p4-limits/` (the table and the ranked leads) |
| P5 history | `p5-history/`: 246 narrow commits to read, the 24 shapes, 4 shapes untriaged |
| P6 invariants | chunk 1 `p6-proofs/` |
| P7 chains | the Low leads of chunks 1 to 3 together (E4-20 limits off without proxies, demo ADMIN grants, `client-ip-header` trust) |

A natural split for several readers is by group (A, B, C, D, E) with one reader per pass beside them, each given the
folder above as its start; P8 (second check) and P9 (second pass, without the first report) need readers who did not
write the first findings.

## What did not run, and why

- No build and no server: every item here reads source. The P4 and P5 leads were not reproduced.
- **E5**: whether the `jni` crate's `with_env(..).resolve` catches panics was not checked in the crate's source; no
  fuzzing (out of scope here, the plan says).
- **P4**: no systematic check of `Vec::push` in loops driven by input; the PDF parser, the media, ML and audio helpers
  were not read; whether a demo visitor can run a script or reach SIP was not checked. The CSV's `kind`, `at_bound` and
  `untrusted` columns are heuristics.
- **P5**: the commit list matches messages, not diffs, and was not read; four variant shapes (unbounded work, git, sign-in
  entry points, global flags) were scanned but not triaged (hits in `scan2.json`); the keyword lists are this chunk's
  own, since the plan names but does not list them.
- **Semgrep**: Semgrep's default ignore list skips test folders; the registry packs (`p/rust`, `p/javascript`) stay out
  of reach (semgrep.dev refused by the proxy), so this is the GitHub rules repository only.

## Tools

| Tool | Version | From |
| --- | --- | --- |
| Semgrep | 1.190.0 | PyPI venv, `--metrics=off --disable-version-check`, run under `unshare -n` |
| semgrep-rules | `bcee624` (2026-12-14) | github.com/semgrep/semgrep-rules, shallow clone |
| wry 0.58.2, tauri-runtime-cef 3.0.0-alpha.8 | published crates | static.crates.io, for the patch diff |
| ripgrep, Python | 3.13.18 | system |

Parts of P4 and P5 were done by two helper agents in this session from written briefs; their reports were checked
against the code at the two leads named above (SEC-BOS-02's superseding note in `mr-boss/docs/security/
Attack-Surface-Apps-BOSS.md`, and `/termws` having no `max_message_size` where the other sockets set one).
