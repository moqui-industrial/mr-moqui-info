# Application validation, 4 December 2026

The combined application pre-commit check used the supplied release executable after the final BOSS, Mantle and PASS changes. Individual acceptance scenarios are reported separately in each application’s activity ledger.

| Check | Result |
| --- | --- |
| `./moq test-apps --release --nobuild` server regressions | 5,084 passed and 2 failed in 769 specs. No skipped tests. All four component timing budgets passed. BOSS used 368.8 s of 415 s. |
| Client regressions in the same command | 50 of 50 features passed across 24 specs. |
| Client proofs in the same command | 31 features passed, 3 skipped and 0 failed across 14 specs. |
| `target/release/moqui lint --screens` | 2,449 files and 71,551 expression sites. Zero parse failures, 177 sites flagged for idioms or hazards, 2,891 template bodies compiled. |
| `git diff --check` in mr-boss | Clean after the review ledger updates. |

Both server failures concerned the existing work-item assignment notification. In `mr-mantle/test/work/WorkProjectItems.spec.js:400` the assignment produced zero notifications for Wendy where one was expected. Two isolated invocations of WorkProjectItems each passed 11 of 11. In `mr-boss/test/Projects/WorkItems.spec.js:281` the quick-add assignment produced zero notifications where one was expected. Two isolated invocations of WorkItems each passed 10 of 10. The combined command exited 1 for those two failures. The prior Forum failure passed all 13 features twice in isolation and passed in this final combined run.

For the Manufacturing print paths, the focused work-order and schedule specs went from 7/9 to 9/9. Browser checks followed both output-label links and the schedule snapshot and examined all three PDFs. For the kit reversal, the focused SupportedAssembly spec passed 4/4 after limiting cost output. A corresponding unauthorised user's diagnostic is documented with its values redacted.
