# December 5 BOSS finding fixes and rechecks

Four reviewers rechecked eight P2s and three P3s. They shared one demo database on ext4 and used separate browser sessions for actors with different permissions. The server reloaded changed service definitions against the same database. The reviewers closed the server after the last browser check.

| Finding | Verified behavior |
| --- | --- |
| ACC-UI-043 · P2 | Disposal took the forklift’s displayed net book value from $24,000 to $0 in both the book and register. Reversing disposal restored $24,000. [Book and register](accounting/asset-book.json) |
| ACC-UI-044 · P2 | The invoice follower clicked separate Updates for a note and a reply. Each opened the correct invoice conversation and showed its entry. [Follower destinations](accounting/invoice-follower.json) |
| ACC-UI-045 · P2 | The credit creator saw the approval requirement. A separate finance approver finalized the $5 credit. [Role comparison](accounting/credit-approval.json) |
| ACC-UI-047 · P2 | Printing the same invoice twice produced two distinct PDFs. Reopening the original download returned its original SHA-256. [Download hashes](accounting/batch-prints.json) |
| COM-UI-007 · P2 | Order again refused a withdrawn-only order. On the mixed order, it named the excluded item and reopened an unpaid cart containing the available product at its current price. [Order and cart](order-bom/COM-UI-007.json) |
| MFG-UI-008 · P2 | Correcting and resubmitting a partially successful BOM file added only the missing lines. Replaying the whole file skipped both methods. A separate approver released both, each with one component at its expected quantity. [Import, approval and readback](order-bom/MFG-UI-008.json) |
| PR-UI-042 · P2 | Team Planner returned candidates before a role was selected and validated the selected project. The requester reopened the saved three-hour-per-week Project Manager allocation. [Request and saved allocation](people-comms/team-planner.json) |
| DC-UI-049 · P2 | Stopping Assist showed “Canceled” and kept the audio call connected. Retry remained available on a failed run. [Completed, canceled and failed runs](people-comms/assist.json) |
| ADM-UI-007 · P3 | The administrator read a logged note on the selected account, replied there and reopened the saved reply. The reader retained access to their own timeline under the existing permissions. [Account discussion](coordinator/admin-discussion.json) |
| INS-UI-003 · P3 | Chatter, Files and Knowledge each returned HTTP 403 with the policy content withheld when Commons access was removed. All three returned HTTP 200 and the policy after access was restored. [Original refusals](coordinator/ins-before.json) · [Access and restoration](coordinator/ins-after.json) |
| ChatLabels · P3 | The WhatsApp bridge disclosure matched the shipping UI on both phone and desktop. [ChatLabels acceptance](people-comms/chat-labels.txt) |

The final focused results were 169 server regression checks across 18 specs, 14 server acceptance checks including their prerequisites, and 78 browser checks. The screen linter scanned 2,462 files with zero expression parse failures. [Per-spec results and screen lint](coordinator/focused-checks.json)

Starting revisions were mr-moqui `15b6f29f5`, mr-boss `c9d8091d` and mr-mantle `f4d2ebbd`.

## Repository checks

All eight framework gate stages passed. The application server gate recorded 5,093 passes, four failures and 12 skipped features. AdminRelays, ContactsDuplicates, MarketingReports and Forum each passed twice when run individually with their declared prerequisites. ProductsMethods passed its assertions and took 21.38 seconds against the 15-second limit. This spec also exceeded that limit in the preceding review. All 51 application browser checks passed. The application proof run had 31 passes and three skips. [Full gate results](coordinator/gates.json) · [Isolated reruns](coordinator/isolated-reruns.json)

The commits for this pass run from `69acba607` through `9ed5957bc` in mr-moqui, `af821dba` through `9ee8665b` in mr-mantle, and `521cac7c` through the ledger commit `9792b929` in mr-boss.
