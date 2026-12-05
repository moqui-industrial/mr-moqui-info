# BOSS application review branches, December 5, 2026

Four reviewers examined 15 application ledgers starting with framework revision `e564c8723`. The framework checkout advanced to `14e08c424` during the checks. BOSS was at `d865ed77` and Mantle at `37981a5b` before the reminder correction. The [December 4 continuation](../2026-12-04-boss-continuation/README.md) had already visited the 219 entries in its numbered queue. This pass compared all 326 primary activity IDs with dated receipts, then exercised supporting activities and unfinished branches. One activity can have a successful primary workflow and several separately recorded recovery cases.

| Ledgers | Primary activities | Evidence |
| --- | ---: | --- |
| Admin, Insights and Products | 40 | [Admin note and reply](coordinator/ADM-record-note.json), [Insights map and procedure](coordinator/INS-story.json), [Products browser cases](coordinator/PRD-named-checks.json) |
| Commerce, Customer Service, Marketing and Sales | 87 | [Named cases](commercial/named-results.json), [withdrawn product reorder](commercial/COM-23-withdrawn-reorder.json), [Sales files](commercial/SAL-S-files.json) |
| People, Maintenance, Projects and Commons/Drawers | 68 | [Scenario results](people-projects/scenario-results.json), [remaining branches and exclusions](people-projects/remaining-branches.md) |
| Accounting, Manufacturing, Purchasing and Warehouse | 131 | [Activity and evidence index](operations/README.md), [financial branch actions](operations/accounting-branch-actions.json), [independent portal](operations/pass-remote.json) |

All 326 primary activities now have recorded outcomes. The 43 locally actionable follow-ups in Projects and Commons/Drawers are reconciled, including the Dev AIDE file handoff and the Assist action during a connected call. The final Accounting check increased an order from USD 250 to USD 300 after an earlier credit release and verified one new hold. Outstanding scope includes physical devices and printing, external OAuth and carrier services, and the previously deferred browser zoom. [Reconciliation of 43 follow-ups](people-projects/historical-crosscheck.md), [remaining scope](people-projects/remaining-branches.md), [Accounting release and new hold](operations/ACC-18-changed-release.json).

## Confirmed P1 fixes

**ACC-UI-046**. A reminder whose email was created but refused was counted as sent. With SMTP disconnected after taking the message body, delivery could also be uncertain. Mantle now reads the transport outcome. A known refusal leaves the notice eligible for retry. An uncertain result leaves it for explicit settlement and disables automatic resend. Chromium exercised both states with a loopback SMTP receiver, settled the uncertain notice, and verified a single accepted retry. The focused AccountingCollections regression failed before the correction and passed all nine cases afterward. [Refusal, uncertainty and recovery](coordinator/ACC-dunning-transport.json)

**DC-UI-048.** Two staff members edited the same task. Saving a title from the older form used to erase the other editor’s description. The stale save now reports the conflict. Reopening the editor let the user save the title and preserved the description. All 18 Tasks regressions passed. [Two-browser task edit](people-projects/DC-UI-048-task-revision.json)

**PR-UI-041.** The Release and Create tag buttons failed to open their dialogs because a form control shadowed a native browser property. Both dialogs opened after the correction. The manager created a tag and completed a release. An older second form refused the repeated release. [Release and tag verification](people-projects/PR-UI-041-release-forms.json)

Other findings remain in their owning ledgers. In Projects, Team planner retained a selected staffing role but refused the request. The same request succeeded from Project Team. They include disposed-asset value labels, a missing invoice-notification destination, a misleading credit-approval action, a repeated BOM import that appends rows, and a withdrawn product copied by Order again. Admin’s record discussion and Insights’ Commons permission response also have recorded findings. Each receipt identifies the actor, affected data and outcome. A canceled Assist action also displayed “Something went wrong” and offered Retry, although its final state was canceled. The ledgers identify each local check and any external dependency. [Filtered consent export and device sessions](coordinator/DC-consent-sessions-vault.json), [mail time zones](coordinator/DC-mail-zones-and-device.json), [chat retry and attachment](coordinator/DC-chat-tray-retry-forward.json), [consent and playback of recorded media](coordinator/DC-call-recording.json), [server without the vault module](coordinator/DC-vault-server.json).

## Review environment

Idle review servers accumulated while a four-worker application gate was starting. At 10:00 Central, the host had 1.36 GiB available. After the completed servers stopped, available memory recovered to 28 GiB while the gate continued. The corrected Unix runner put a fresh database on the workspace’s ext4 filesystem, served the check through its short Unix socket, and removed the fixture and socket directory when stopped. [Memory and storage measurements](coordinator/review-memory-and-storage.json)

The test-runner change covers Unix `moqui test` and its served client fixtures. Some independent Rust integration tests still allocate short-lived directories under system `/tmp`. Six explicitly retained directories from the previous day remained there (about 2.3 GiB combined).

The application gate had four combined-run assertion failures and exceeded timing budgets. Each failing spec passed in both isolated runs. The Rust integration gate also exercised a Dev AIDE index assertion during a framework pull. That case passed twice when run separately. [Validation results](coordinator/validation.json) and [Dev AIDE index rechecks](coordinator/framework-index-recheck.json).

All 1,248 framework server cases and all 171 served-client cases passed their assertions. Both groups exceeded timing budgets. The framework proof run had 63 passes and 11 skips. Framework fix `08ee9c519`, BOSS fixes `6145f003` and `edbe2cc9`, Mantle fix `d9f692ad`, and BOSS ledgers `88c26587`.
