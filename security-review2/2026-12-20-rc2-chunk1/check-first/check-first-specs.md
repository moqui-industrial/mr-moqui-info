# Check-first specs and lints re-run at rc2 (plan item 14)

The plan's "State after the fix pass of December 16" table names 105 fix commits across mr-moqui, mr-mantle, mr-boss,
mr-marble and mr-pass. `checkfirst_specs.py` (beside this file) read each with `git show --name-status`: all 105 exist
and are ancestors of their repository's v0.1.0-rc2 tag. The regression specs they added or changed (52 files, acceptance
specs left out) are in `check-first-spec-map.txt` with the row each belongs to.

## Results (all with Chromium installed)

| Set | Command | Result |
| --- | --- | --- |
| mr-mantle and mr-boss, the 36 named specs | `./moq test mr-mantle mr-boss --release --nobuild --spec <36 names>` (40 spec files matched) | **374 features, 374 passed.** The run exits 1 only for the speed rule: `PaymentBillApproval.spec.js` took 22.1 s, over the 15 s a regression spec may take, on this 4-core machine |
| mr-marble and mr-pass (their 6 specs are in the full suites) | `./moq test mr-marble mr-pass --release --nobuild` | **542 features, 542 passed**, exit 0, budgets met (marble 44.7 s of 45, pass 53.0 s of 58) |
| mr-moqui server specs: AdminReadiness, DriveMirror, GitRemoteUrl, MapsOverture, ReportAudience, WikiPageTypes | `./moq test framework --release --nobuild` (the whole framework suite) | **918 features, 918 passed**; exit 1 only for the framework budget (73.5 s of 43 s, no `./moq test-baseline` run on this machine) |
| mr-moqui tools spec ReportMounts | `./moq test tools --release --nobuild --spec ReportMounts` | **5 passed** |
| mr-moqui client specs: WebrootVue.qvt, .qvt.entry, .qvt.fields | `./moq test-client webroot --server <hand-started framework fixture server> --profile fixtures` | **49 features, 49 passed**; WebrootVue.qvt took 15.95 s (speed rule) |
| basic-comms client spec ChatViewOnceOpen | against a hand-started basic-comms server (CallClientFixtures, CryptoClientFixtures) | **1 passed** (against the framework server it failed only because its users are basic-comms fixtures) |

The client specs ran against servers started by hand (`moqui test <component> --spec <fixtures> --db fresh --serve`)
because the harness's own `--serve` was killed here; see `../found-while-running/kill-minus-one.md`. The mantle and
BOSS run used a `kill` wrapper in the workspace PATH for the same reason.

## Lints

| Lint | Result |
| --- | --- |
| `moqui lint --scripts` (dropped find-map key, G:B1-2; `unmarked-refusal`, R:A2) | 6,937 files, **0 errors, 0 warnings**; 224 finds of an entity with no definition (information) — `lint-scripts.txt` |
| `moqui lint --screens` (read-only transition that writes, anchor to a write, G:A2-4) | exit 0, 2,610 files, 80,936 expression sites, 0 parse failures; no read-only write reported — `lint-screens-report.txt` |

## Not re-run

The acceptance specs the commits touched (they need the owner's yes, per the setup notes), and the Rust tests the
commits added (`cargo test`, not built here).
