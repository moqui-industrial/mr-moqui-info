# MR Moqui security review round 2, chunk 2: the server as a visitor reaches it (demo profile first)

Run 2026-12-20 23:28 to 2026-12-21 01:45 UTC in a cloud container (4 cores, 15 GB, Ubuntu 24.04.5, procps
2:4.0.4-4ubuntu3.3, `pid_max` 32768, outbound HTTPS through a proxy). Plan: `../chunk2-proposal.md` (items A to F),
picked by David ("Yes, demo first"); root in the container for the test network approved by David. Findings are leads
with a judgment note, not verdicts. Unreleased security information: keep inside the project. Nothing was pushed,
posted or filed.

## Pinned commits (master heads, 2026-12-20)

| Repository | Commit | Past v0.1.0-rc2 |
| --- | --- | ---: |
| mr-moqui | `5c22ecc4a` | 13 |
| mr-mantle | `95c44f1a` | 8 |
| mr-boss | `4657e03f` | 9 |
| mr-pass | `bc2948f` | 4 |
| mr-marble | `2742e791` | 2 |
| mr-l10n | `588ce52` | 1 |
| mr-gpl-helper | `211424d` | 1 |

demo.moqui.org runs rc2 plus patches, as of just before the commit that corrected the acceptance tests (David): by
commit times that is before mr-boss `c4f90ecf` (2026-12-20 14:47 -0600), so before the kill fix `d21b12cd8` (17:10).

## Results by item

| Item | Folder | Result |
| --- | --- | --- |
| Kill fix | `kill-fix/`, `../chunk2-proposal.md` §2 and §5 | All four sites call kill(2) (rustix). Proofs on master with PDF Chromium and no wrapper: 73 of 84 passed, 0 failed; the server's Chromium groups (ids 10323, 11449, starting with 1) ended by `kill(-pgid)`; no `kill` program started, no `kill(-1)`. New detail: procps 4.0.4 turns `-NNNN` into `kill(-<first digit>)`, so the kill-all hit only groups starting with 1 |
| A, entry points (item 9) | `a-entry-points/` | 3,734 screen URLs, 13,231 transitions, 1,792 other entries (REST, token routes, public-site mounts, root screens, remote services, Rust routes); odd ones in `p1-odd-ones.md` |
| B, demo John Doe | `b-demo-exposure/` | John Doe opens 3,125 of 3,490 screens (refused 8); a stranger opens no screen that needs a sign-in; the 12 stubs hold. **Medium leads:** the demo guard checks only the base components' ADMIN grants, while mr-mantle (168 permissions) and mr-boss (30 all-action authz) give ADMIN much more, unchecked; any visitor can publish text on demo-shop and demo-community (moqui.org hosts) through the staff apps; `isInGroup("ADMIN")` gates ignore the lock-down |
| C, request corpus (item 10) | `c-request-corpus/` | 222 requests each from loopback and another address: no bypass, no traversal; only `/health` and `/metrics` differ (loopback only). The demo-server conf's hosts route as its README says; foreign hosts get 421. `conf/MoquiDemoConf.xml` takes any Host (lead) |
| D, remote proofs | `d-remote-proofs/` | On `MoquiDemoConf.xml`: 46 passed, 5 failed (3 by the demo's design, 2 proof assumptions); **the sign-in, burst and new-address limit proofs all fail** (web protection off without trusted proxies: chunk 1's E4-20, now shown live). On the project's demo-server conf: those three pass; the full suite trips the server's own login limit (proofs need pacing) |
| E, custom search rules (item 15) | `e-search-rules/` | 9 rules, Semgrep offline. 17 run-as-system sites listed (4 new since rc2); all 154 JS authz disables restore; 12 HTTP clients outside `moqui_lib::http` all use its resolvers; about 60 unescaped LIKE terms (Low); no dropped Rust guard; the kill pattern rule finds nothing |
| F, small leads | `f-small-leads/` | The `www.google.com` requests most likely come from the test client's browser, which has no proxy flag (the server's PDF browser has a dead one). Whether the demo image has `/usr/bin/kill`: not checked |
| Scripts | `scripts/` | every script and shell file used, each run with `python3 -I` or `bash` |

## Leads worth a decision before the next demo deploy

1. Widen `Demo.spec.js`'s guard to every component the demo server loads, or end the add-on ADMIN grants a visitor does
   not need (B lead 1).
2. Decide whether visitors may publish to the community forum and the Shop on moqui.org hosts; if not, take
   `publishForumReply` / `COMMERCE_PUBLISH` and the wiki and theme writes from ADMIN in the demo data (B lead 3).
3. For `conf/MoquiDemoConf.xml` and any directly reached production server: turn web protection on when no proxy is
   in front, or say so in Run-Deploy (D, chunk 1 E4-20).

## What did not run, or ran differently, and why

- **Writes as John Doe** were not tried (GET of screens only); the publishing lead is from the code and the README.
- **The full proof suite on the project's demo-server conf** stopped at the login limit (D). Its opt-in limit proofs ran.
- **No Docker daemon**, so the client was a network namespace and the demo image itself (Debian 13, chromium package)
  was not built or inspected.
- **`kill -KILL -<pid>` run by the kill program as root** was refused by this session's safety mode (it could have
  killed every process); the repro ran as a throwaway user instead. A removal with a variable in its path was refused
  by a safety check and done another way.
- **Not run:** the backup and CI runner kill paths live (code read only), Rust unit tests, acceptance specs, community
  Semgrep rules, items 5 (unsafe), 11 (limits) and the rest of 12 (history): chunk 3, as the proposal says.

## Tools

| Tool | Version | From |
| --- | --- | --- |
| Rust | 1.100.0 | rust-toolchain.toml |
| Chromium | snapshot 1778728 | `./moq chromium-download --latest` (approved for this review in chunk 1) |
| Semgrep | 1.190.0 | PyPI, venv, `--metrics=off`, no network |
| strace | 6.8 | Ubuntu |
| iproute2 | 6.1.0 | Ubuntu apt, for the network namespaces |
| Python | 3.13.18 | system, scripts with `-I` |
