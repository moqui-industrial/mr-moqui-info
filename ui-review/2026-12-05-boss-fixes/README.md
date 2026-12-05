# Seven BOSS finding fixes, December 5, 2026

The [previous release review](../2026-12-05-boss-verification/README.md) recorded five P2 findings and two P3 findings. The fixes and rechecks below use isolated demo data. Browser and terminal observations use ordinary application accounts and the identified records.

| Finding | Result | Verification |
| --- | --- | --- |
| CS-UI-007 · P2 | The Material Draft dialog inherited the right row scope. The service administrator edited the label and reopened the saved value. The service manager saw the new label with no Edit control. | [Material save and reopen](commercial/CS-UI-007.json) |
| DC-UI-047 · P2 | Removing a managed attachment now keeps the original association with the file in trash. An authorized user restored the attachment to the same request and recovered both versions. The read-only user could not restore it. | [Removal, restore and version reads](people-projects/records-trash-browser.json) · [Authorization, collision and expiry checks](people-projects/checks.json) |
| MKT-UI-004 · P2 | The former Newsletters and Segments bookmarks take the administrator to populated Material lists. Both Standard redirects point to the same destinations. The author’s Segments bookmark enforces the destination’s audience permission. | [Administrator](coordinator/MKT-bookmarks-marketing.admin.json) · [Author](coordinator/MKT-bookmarks-marketing.author.json) |
| PR-UI-038 · P2 | Opening the wizard against an active project now shows the existing project’s notice and link in the terminal. Starting a new project still offers the creation form. | [Active project in terminal](people-projects/wizard-terminal-active.txt) · [Planning project](people-projects/wizard-terminal-plan.txt) · [New project in terminal](people-projects/wizard-terminal-new.txt) · [Browser](people-projects/wizard-browser.json) |
| SAL-UI-002 · P2 | With both date filters empty, the Sales manager opened Win/loss and printed the same October 1–December 31 quarter. | [Report and print](commercial/SAL-UI-002.json) |
| ADM-UI-006 · P3 | The checked-in AdminProtocolsUsable scenario asserts the Comms and Admin owner links from the webroot. Both features passed, including the SMTP setting, retry and settlement assertions. The integration administrator opened the Comms accounts list and checked the “While it runs” settings. | [Scenario results](coordinator/named-checks.json) · [Live screen](coordinator/ADM-protocols.json) |
| PUR-UI-008 · P3 | The supplier workbook contains numeric 9 with a two-decimal format and USD in its own cell. A spreadsheet sum returned 9. The screen still showed $9.00, and the CSV matched the original export byte for byte. | [Workbook, CSV and cell inspection](operations/README.md) |

For an older record attachment removed before association snapshots existed, an authorized drive user can recover the stored file and its versions. Reattaching it requires identifying the original record and attachment details. For new managed attachments, removal is refused before any change when the configured storage cannot preserve a recoverable copy.

## Pre-commit verification

The release built successfully. Screen lint parsed 71,584 expressions across 2,450 screens with zero parse failures. The application suite passed all 5,105 server and 51 browser checks. Its security proofs had 31 passes and three skips.

The first full framework run reported an XMPP archive timeout and a browser timing failure. The XMPP case passed twice alone, then the complete Rust workspace passed. All 171 served framework browser checks passed when rerun together with other suites idle. The basic-comms and framework timings still produced warnings below the failure threshold. The validation record includes the source commit IDs. [Validation results](coordinator/validation.json) · [Projects fixture investigation](coordinator/projects-spec-isolation.json)
