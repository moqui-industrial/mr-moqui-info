# MR Moqui security review round 2: the kill fix on master, and a proposal for chunk 2

Written 2026-12-20 (23:30 to about 00:30 UTC) in a fresh cloud container (4 cores, 15 GB, Ubuntu 24.04, procps
2:4.0.4-4ubuntu3.3, `pid_max` 32768). Check and proposal only: no chunk 2 scan ran, nothing was pushed or posted.
Unreleased security information: keep inside the project. Chunk 2 ran from this proposal on 2026-12-21: `rc2-chunk2/index.md`.

## 1. What moved since rc2 (master on 2026-12-20)

| Repository | Head | Commits past v0.1.0-rc2 | Security-relevant |
| --- | --- | ---: | --- |
| mr-moqui | `5c22ecc4a` | 13 | the kill fix (`d21b12cd8`, `6131c5c54`); the demo server conf (`ce69a3a62`, `5ffd470b0`); demo visits keep no address (`b6989e818`); tx-commit rules run one by one (`00e04cbdb`); the archive README's first start (`9620dd93f`) |
| mr-mantle | `95c44f1a` | 8 | three calls now run as the system or unchecked (below) |
| mr-boss | `4657e03f` | 9 | Products' import opened to price, supplier price and stock-planning editors (`af1bd562`); Sales and Marketing menus; method editing moved to Manufacturing |
| mr-pass | `bc2948f` | 4 | a site with no Account app shows no sign-in (`d116d66`) |
| mr-marble | `2742e791` | 2 | demo company name only |
| mr-l10n | `588ce52` | 1 | version only |
| mr-gpl-helper | `211424d` | 1 | version only |

## 2. The kill fix

**Commits:** `d21b12cd8` "A process group is killed by kill(2), not the kill program" and `6131c5c54` (Cargo.lock, rustix
for moqui-drivers).

**The four sites of chunk 1's finding, all fixed in code.** Each now calls `rustix::process::kill_process_group(pid,
Signal::KILL)` with the pid converted by `i32::try_from` and `Pid::from_raw` (no negative or zero pid can reach it):

| Site | Now |
| --- | --- |
| `crates/moqui-host/src/chromium/process.rs` `kill_tree` (Drop of the PDF browser) | kill_process_group |
| `crates/moqui-drivers/src/backup.rs` `kill_group` | kill_process_group (rustix added to moqui-drivers) |
| `crates/moqui-git/src/ci/runner/mod.rs` `end_group` (as root) | kill_process_group |
| `crates/moqui-host/src/test_client/cdp.rs` `kill_process_group` | kill_process_group |

**The rest of the tree.** Searched mr-moqui (Rust, shell, scripts, XML, JS, docs), the five add-on repositories and
mr-gpl-helper for a negative pid given to `kill`, `killpg`, `process.kill(-`, `os.killpg`, and any `kill` program call:

- No other negative pid goes to the `kill` program. `crates/moqui-host/src/search.rs` (OpenSearch stop) passes `--`
  before `-<pid>`, which procps reads correctly (checked below).
- Every other `Command::new("kill")` passes a positive pid or `-0` (liveness checks on non-Linux, tests): unaffected.
- The test client's watcher keeps `sh -c 'kill -KILL "-$1"'`, the shell's builtin. Checked here: dash's and bash's
  builtins kill only that group; dash refuses `--` there ("Illegal number"), as the commit says. If `sh` were a shell
  without a builtin `kill` (none common) it would fall to the program again; test client only.
- `runtime/components/dev/dev-aide/src/container_run/mod.rs` `with_time_limit` runs `kill -TERM -1; kill -KILL -1` on
  purpose, inside a run's container, to end everything there. Safe only while that script always runs in its own PID
  namespace; not checked that no path runs it on the host. Dev AIDE only (not loaded on production). Small lead.
- The CI runner's `end_leftovers` kills leftover processes by positive pid, never as root (it returns when the uid is
  0). Unaffected.
- Nothing in the add-on repositories or mr-gpl-helper signals a process group.

**A sharper description of the bug (new here).** procps 4.0.4's `kill -KILL -NNNN` makes `kill(-<first digit of
NNNN>, SIGKILL)`, traced with strace as a throwaway user: `-2415` became `kill(-2)`, `-10000` became `kill(-1)` and
killed every process of that user. So the old code killed everything of the user only when the group id began with 1
(one pid in three on a host with `pid_max` 32768, as here and in many containers; about one in four over a full cycle
of a 4194304 host). Otherwise it signalled group 2 to 9 (usually none) and left the browser's group running. The
first form is the outage chunk 1 saw (Chromium pid 15233); the second is a quiet process leak that also needs the fix,
and the fix covers both.

**Live check on master:** passed; details in section 5.

**What could not be checked:** the Debian 13 build image's procps revision (the commit says Debian's 4.0.4-8 fixed
it; not checked here); macOS and the BSDs (the fix uses killpg there too, so the program no longer matters);
Windows paths (unchanged, `taskkill`).

## 3. Other follow-ups that touch the review

- **The demo server (`runtime/conf/demo-server/`) is the most security-relevant change.** It is a public, internet-facing
  instance where every visitor is John Doe, who keeps ADMIN with the demo component's lock-down (a deny list: Tools'
  SQL, load, export, snapshots, Service Run, speed test and DB activity stubbed; SSH, WebDAV, MCP, A2A and the LLM
  gateway off; ADMIN made VIEW-only on Tools, System, the REST API, git and more). Still open by its own README: every
  app, Data Grid and Browse of every entity, System views, Dashboards, CalcGrid and reports, Comms, Assist, PDF, and
  the browser terminal (`/termws`). Its trust in `CF-Connecting-IP` from Cloudflare's address list, the seal passphrase
  kept in the container (`/root/seal-passphrase`, not the server user's), and `allowed-hosts` including
  `127.0.0.1:8443` are worth a check. A deny-list lock-down for "everyone is an admin" is exactly where a missed
  capability (code, outbound requests, files, other visitors' data) becomes remote code execution or a pivot.
- **Which release does the demo run?** `build.sh` builds from a published release archive. If that is rc2, the old kill
  code is in it, but its Containerfile (debian:13-slim) installs no procps, so there is no `/usr/bin/kill`: the
  spawn fails and the Chromium group is simply left running after each PDF (a leak under `mem_limit: 5g`, with
  `init: true` reaping). Not checked whether the chromium package pulls in procps.
- **New run-as-system or unchecked calls since rc2 (mr-mantle):** `6363dd56` (`cancel#FailedConfirmationSend` with
  `disable-authz`, from an EECA on every failed send), `196c5538` (Shop fulfillment and the approved-email check run as
  the system), `496a3284` (`send#EventInvitations` as the system, with the caller's `message` and `eventUrl`, after the
  work order's checks). Each widens what a caller can cause; the inputs each takes from the caller need a look (the
  third sends a caller-written message and URL to the event's invitees). mr-boss `af1bd562` opens Products' import
  services to three more groups with their grant filters.
- **`00e04cbdb`** changes transaction semantics of tx-commit rules (each in its own transaction, failures retried
  alone). A rule that enforces something (an audit row, a ledger posting) can now fail alone while the main write
  commits; worth a reading note in the history pass, not a finding.
- **Chunk 1's leads still open:** the 10 Medium leads in `rc2-chunk1/e3-e4-pipelines-deploy/`, the 668 zh messages that
  fall back to English, the unsigned AUTHORS in three repositories, the Chromium request to `www.google.com:443` seen
  during the proofs (now relevant to the demo, where PDF stays on), Gradle not resolved.

## 4. Proposal for chunk 2

**Recommendation: "the server as a visitor reaches it", with the demo lock-down as the first deployment profile.** It
takes items 9 and 10, the non-loopback proof profile, and the custom-rule half of item 15, and points them at the
profile that is about to face the internet. Items 5 (unsafe inventory), 11 (limits), the rest of 12 and the community
Semgrep rules wait for chunk 3: they are large, mostly reading, and do not change before the demo goes up.

| # | What | Produces | Reading | Depends on |
| --- | --- | --- | --- | --- |
| A | **Item 9, entry-point table.** Every screen with its `require-authentication` (about 238 anonymous declarations in 228 files today), transitions with method and `read-only`, `*.rest.xml` resources (about 490), `allow-remote` services, the axum routes and listeners in moqui-host, and the websockets (`/termws`, `/notws`). One row per entry, a column per control the code states, plus two columns from B: reachable anonymously, reachable as demo John Doe | `p1-entry-points.csv`, `p1-odd-ones.md` | Large (the handler-level controls in Rust are reading) | the release build; `moqui autodoc` and `lint --screens` |
| B | **Demo profile exposure.** Start a scratch server with `conf/MoquiDemoConf.xml` plus the demo-server conf (https off, loopback), all data; sign in as john.doe through Test Login; request every entry from A and record the status. Then list what stays open that can run code (scripts in reports, dashboards, CalcGrid formulas, templates, the terminal), make outbound requests (PDF of a URL, feeds, webhooks, image fetches, git mirrors, LLM providers), write files, or show one visitor's data to the next (Comms, Assist conversations, Data Grid over entities with keys or tokens) | `demo-exposure.csv`, `demo-exposure.md` | Medium; any High candidate stops for a reproduction note | A, the build, Chromium (downloaded here) |
| C | **Item 10, request corpus**, against the B server and a production-profile server: path variants (`.`, `..`, `%2e`, `%2f`, `//`, `;`, case, trailing slash), repeated parameters, Host and forwarded headers (including `CF-Connecting-IP` and `X-Forwarded-For` from a non-trusted address) | `p2-requests.jsonl`, `p2-report.md` | Medium | the build; the non-loopback client from D |
| D | **The non-loopback proof profile.** Docker's daemon is not running in this container, so use a network namespace with a veth pair (root, inside the container only) for a client that is not loopback; then run the proofs with web protection on, so the per-client limit, ban and Referrer-Policy proofs stop skipping | `p6-proofs-nonloopback.md` | Small | the build; root for `ip netns` here |
| E | **Item 15, custom rules only.** Semgrep (PyPI) and ripgrep rules for: `disable-authz`/`runAsSystem`/`disable_authz` with a caller-supplied id or text (the four new ones above first), a group name used as a permission, raw `%term%` LIKE, HTTP clients outside `moqui_lib::http`, secret compares outside `constant_time_eq`, and the kill pattern (a negative pid to a program) so it stays fixed | `semgrep-custom.sarif`, `authz-bypass-inventory.md` | Medium | none beyond the clone |
| F | **Two small leads from chunk 1:** confirm the `www.google.com` request comes from the test client's browser (section 5 makes that likely), and whether the demo image's Chromium has a `kill` program | a short note in `demo-exposure.md` | Small | Chromium |

**Order:** E first (no build), then A, then B and C together on the same servers, D last. Roughly one container session,
about the size of chunk 1 for the scripted part; A's and B's reading is the large share.

**What this does not do:** probe the live demo hosts (local servers only), run acceptance specs, or reach the units'
full reading. If B finds something that lets a visitor run code or reach the network, I suggest treating it as a
blocker for putting the demo up on that release.

**Questions for David before it runs:**

1. Is demo.moqui.org already up, and on which archive (rc2 or a later one)? That decides whether a B finding is a fix
   before deploy or a live issue.
2. OK to use root for a network namespace in the container for D, or start Docker's daemon instead?

## 5. Live check of the kill fix on master

Release build of `5c22ecc4a` (`./moq build`, 14 min 38 s), Chromium snapshot 1778728 (`./moq chromium-download
--latest`), **no `kill` wrapper** this time. Before the run the pid counter was pushed to 10000, so the browsers' group
ids began with 1, the case that became `kill(-1)` before. Then, as user moq, under `strace -f -e trace=kill,execve`:

```
./moq test-client framework --release --nobuild --proofs --serve -- --out ~/logs/proofs-out
```

| What | Result |
| --- | --- |
| The proof run, with its fixture server and PDF | 84 features: 73 passed, 0 failed, 11 skipped (196 s). Matrix: 48 passed, 2 partial, 0 failed, 9 skipped. Same counts as chunk 1's run with the wrapper. The one reported failure is the framework time budget (12.8 s of 5 s), not a spec |
| The server's PDF Chromium | pid 10323, ended with `kill(-10323, SIGKILL)` then `kill(10323, SIGKILL)` straight from the server; a second one, 11449, the same way. Under the old code `-10323` would have become `kill(-1)` |
| The test client's browser | pid 11259, ended with `kill(-11259, SIGKILL)` |
| The `kill` program | never started (0 `execve` of any `kill`) |
| `kill(-1, ...)` | none |

So the server survives its PDF browser's close on this procps. Not run live: the backup timeout path and the CI
runner's step end (same rustix call, read in code only), and the Rust unit tests.

**Lead F narrowed:** the server's Chromium starts with `--proxy-server=127.0.0.1:9` (a dead proxy), so it cannot reach
the internet. The test client's browser (11259) starts with no proxy flag, and the three `www.google.com:443`
connections the workspace proxy refused came during this run, so most likely from the test client's browser (inferred,
not traced to a connection). Test client only; the demo's PDF browser has the dead proxy.
