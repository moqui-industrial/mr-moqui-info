# MR Moqui 0.1.0-rc2: security review round 2, chunk 1 (scripted checks)

Run 2026-12-20, 15:53 to 17:25 UTC, in a cloud container (4 cores, 15 GB, Ubuntu 24.04.5, outbound HTTPS through a
proxy). Plan: `../plan.md`, items 1, 2, 3, 4, 7, 8, 13, 14 and the advisories part of 6. Findings are leads with a
judgment note, not verdicts. Unreleased security information: keep inside the project.

## High candidate

**One, found while running the proofs:** `kill -KILL -<pgid>` with no `--` in four places (the server's Chromium,
backups, the CI runner, the test client). With procps-ng 4.0.4 (Ubuntu 24.04) it becomes `kill(-1, SIGKILL)` and kills
every process of the user, the server included; the CI runner does it as root. Reproduced here.
`found-while-running/kill-minus-one.md`.

No other High candidate. Medium-looking leads are listed in each report; the main ones are in
`e3-e4-pipelines-deploy/` (10) and `e7-l10n/e7-l10n.md` (668 Chinese messages fall back to English).

## Pinned commits (each repository's v0.1.0-rc2 tag)

| Repository | Commit | Commits in history |
| --- | --- | ---: |
| mr-moqui | 23d8178a656822c22969da809e480d9a24aceaa1 | 8091 |
| mr-mantle | 31f395a3d3759b451d607d3e65008d79ed1074cb | 5501 |
| mr-boss | b90ca17312331be165e7bb6d873ccb6738301995 | 3095 |
| mr-marble | 90502c6a3d4c4550220ac657b16ef394b2f0ea5e | 2513 |
| mr-pass | e13d0f7eef3bd53d53f3486fce531503be7efe2f | 450 |
| mr-l10n | 033e54570f3304d5f875a1465f18a6a85c6e19db | 116 |
| mr-gpl-helper | 01ffdc557bb914b54f45e7970842b0b3862193e9 | 19 |

mr-home and mr-three: out of scope. Setup as in `../../setup-notes.md` (user `moq`, `./moq component-get apps mr-l10n`,
each repository checked out at its tag, mr-gpl-helper cloned to `helpers/`). Release build: `MOQ_GPL_HELPER=0
MOQ_ML_HELPER=0 ./moq build`, 23 min 22 s, `target/release/moqui` 280 MB.

## Tools

| Tool | Version | From | Database or data date |
| --- | --- | --- | --- |
| cargo-deny | 0.22.3 | crates.io, `cargo install --locked` | RustSec advisory-db c5d0516f4250, 2026-12-19 15:52 +01:00 |
| npm (audit) | 10.9.9, Node 22.24.0 | /opt/node22 | npm registry advisories, live on 2026-12-20 |
| gitleaks | 8.30.1 | Go module proxy | default rules + `secrets/gitleaks-allowlist.toml` |
| Rust | 1.100.0 | rust-toolchain.toml | |
| Chromium | 162.0.8230.0, snapshot 1778674 | `./moq chromium-download --latest` | the Stable lookup host (chromiumdash.appspot.com) is refused by this workspace's proxy, so a development snapshot was used |
| systemd-analyze | 255.4 | Ubuntu | used by the E4 scan, `--offline=yes` |
| strace | 6.8 | Ubuntu | used to find the kill |
| Python | 3.13.18 | system | the scan scripts, run with `-I` |

## Reports and commands, by plan item

| Item | Folder | Command (as user moq in ~/mr-moqui unless noted) | Result |
| --- | --- | --- | --- |
| 1, E1 Cargo advisories | `e1-cargo/` | `cargo deny fetch db`; `cargo fetch --locked` per manifest; `cargo deny --frozen [--all-features --target ...x5] [--manifest-path <app>] check -s advisories sources bans`; `./moq deny-apps` | 0 advisories in all four locks and the desktop app |
| 6 (part), E6 helper advisories | `e6-helper/` | `cargo deny --frozen --manifest-path helpers/mr-gpl-helper/Cargo.toml [--all-features ...] check -s` | 0 advisories; leads on its git pin |
| 2, E2 npm and webroot | `e2-npm/` | `npm audit --package-lock-only --json` on copies of `webroot/build/{libs,whiteboard}/package{,-lock}.json` in empty folders (as root); `./moq audit-js`; `./moq verify-js`; `webroot_libs.py` | 0 vulnerabilities (364 and 292 packages); verify-js rebuilt 49 libraries, 859 files, all match; binaries listed |
| 3, E2 Gradle | `e2-npm/e2-gradle.md` | none: fallback list (no Android SDK or Google Maven here) | declared list and leads |
| 4, E3 and E4 | `e3-e4-pipelines-deploy/` | static reading and scripts (a helper session), `systemd-analyze security --offline=yes`; `./moq release-audit --version 0.1.0-rc2` | 56 facts, 0 High, 10 Medium leads; release-audit 49 checks: 24 pass, 20 warn, 3 fail (unsigned AUTHORS in mr-boss, mr-mantle, mr-marble), 1 not run (desktop licenses: an Android crate not fetched offline) |
| 7, E7 l10n | `e7-l10n/` | `python3 -I l10n_scan.py <mr-l10n> <out>` | 74,547 messages; no markup, script or link added; 668 zh translations change literals inside `${}`, which the framework then refuses at render |
| 8, secrets | `secrets/` | `unshare -n gitleaks git --redact=100 -c gitleaks-allowlist.toml ...` on `git clone --mirror` copies | 1,038 hits before the allow list, 7 after, none a live credential |
| 13, P6 proofs and specs | `p6-proofs/` | `./moq test framework --release --nobuild`; `./moq test mr-marble mr-pass --release --nobuild`; `./moq test-client framework --release --nobuild --proofs --serve -- --out <dir>`; `enforced_check.py`; stale-statement greps | specs 918/918 and 542/542; proofs 84 features: 73 passed, 0 failed, 11 skipped; matrix 59 requirements: 48 passed, 2 partial, 0 failed, 9 skipped; all 333 Enforced paths and symbols (I1 to I61, G1 to G3) present |
| 14, check first | `check-first/` | `./moq test mr-mantle mr-boss --spec <36>`; `./moq test tools --spec ReportMounts`; client specs against hand-started servers; `moqui lint --scripts`; `moqui lint --screens` | all pass (374, 5, 49, 1 features); both lints clean |

## The open question from the setup task: do the Chromium failures pass now?

Yes. With Chromium installed, the four that waited on it pass: proof V5FileHandling 5.4.2 (PDF file name), and mr-marble's
and mr-pass's PDF specs (the 542-feature run has 0 failures). The postMessage proof (3.5.5) passes too. ProtectedContent,
the fifth failure of 2026-12-16, was fixed by 7792f61f9 and passes in the 918-feature run.

## What did not run, or ran differently, and why

- **The harness's own servers were killed** by the High candidate above whenever Chromium was installed. To finish,
  a `kill` wrapper that adds `--` was put first in the `moq` user's PATH in this workspace only (not in the repository).
  These ran with it: the project's `--serve` proof run (the one in `p6-proofs/`), the mantle and BOSS specs,
  ReportMounts, release-audit and verify-js. A first proof run against a hand-started server with a fresh database,
  before the wrapper, gave the same counts.
- **Kernel signal tracing** (tracefs) to find the kill's sender was refused by this session's safety mode; strace found
  it instead.
- **Budgets and the speed rule** fail on this 4-core machine (framework 73.5 s of 43 s; proofs 8.1 s of 5 s; two specs
  over 15 s). No `./moq test-baseline` was run. Not security results.
- **Proofs that skip under `--serve`** (11): loopback clients are exempt from per-client limits (2.4.1, 6.3.1, 15.3.4,
  13.4.4), no Referrer-Policy ships (3.4.5), no https listener (4.4.1, 12.2.1, 12.2.2), demo account present (6.3.2), no
  second factor for every account (6.3.3), no second application host (3.5.4). They need a deployment.
- **Gradle resolution** (item 3): no Android SDK or Google Maven here; declared list only.
- **Acceptance specs and Rust tests** of the fix commits: not run (acceptance needs the owner's yes; Rust tests need a
  `cargo test` build).
- **osv-scanner and Semgrep registry rules**: not used (osv.dev and semgrep.dev are refused here; Semgrep is a later
  item).
- **Outbound attempts seen:** during the proof and client runs a browser process tried `www.google.com:443` (3 times)
  and the webroot client specs tried `moqui.test:443` (7 times, a test host name); the proxy refused both. Which
  Chromium made the Google requests was not traced: a small lead for the browser worker unit (A27).
