# E. Custom search rules (plan item 15, custom half)

Semgrep 1.190.0 (PyPI, in a venv), run with `--metrics=off` under `unshare -n` (no network), over mr-moqui with the five
add-ons in `runtime/components/addon/` (8,901 files; 122 over 1 MB skipped). Rules: `semgrep-rules.yml` (9 rules,
written for this stack). Raw results: `semgrep-custom.sarif`; non-test hits by rule with file and line: `hits.txt`.
Community rule packs were not run (semgrep.dev is refused here; the plan leaves them for chunk 3).

| Rule | Non-test hits | What came of it |
| --- | ---: | --- |
| `js-run-as-system` (`ec.artifactExecution.runAsSystem`) | 17 | the inventory below; the three new since rc2 are mr-mantle `OrderConfirmations.js:372`, `ShopFulfillment.js:133,736`, `MaintenanceStack.js:465` |
| `xml-disable-authz` (`disable-authz="true"`) | 863 | counted, not read; the new one since rc2 is mr-mantle `entity/OrderConfirmation.eecas.xml` (cancel#FailedConfirmationSend) |
| `js-disable-authz-not-restored-on-throw` | 0 | the Semgrep form missed the code's shape, so `../scripts/restore_check.py` checked it instead: 154 non-test `artifactExecution.disableAuthz()` sites, 11 with no `enableAuthz` in a `finally` within 60 lines; all 11 checked: 4 restore in a `finally` further down (Account.js, SupportNotices.js, PayrollOrigin.js, SupplierPortalDemo.js), and 7 are the save-and-restore of an earlier state (`disableAuthz()` read for its old value then `enableAuthz()`, or `if (wasDisabled) disableAuthz()` inside a `finally`). None leaves authorization off |
| `rust-disable-authz-guard-dropped` (`let _ = ctx.disable_authz();`) | 0 | none: every guard is bound to a name |
| `rust-secret-compare-not-constant-time` | 99 | sampled 40: lengths, flags, parser tokens, ids and internal frame tokens; no secret or MAC compared with `==` in the sample. `crates/moqui-core/src/edge/signal.rs:93` compares an internal route token (a `u64`, not a secret). Not every hit read |
| `rust-http-client-outside-moqui-lib` | 12 | all build a reqwest client with no redirects, `no_proxy()` and a `moqui_lib::http` resolver (`PublicOnly`, `NotMetadata` or `NotLinkLocal`) on the server side (`ipp.rs`, `smtp.rs` Rspamd, `sso.rs`, `mx.rs` MTA-STS); the rest are client, desktop and mobile crates |
| `js-like-with-raw-term` (`"%" + x + "%"`) | 102 | about 60 in mr-boss and mr-mantle build a LIKE value without escaping `%` and `_` (the others escape with `replace(/[\\%_]/g, ...)`). Effect: a search term's `%` or `_` is a wildcard inside rows the caller may already read; Low (G:C-7 asks for the escape) |
| `js-group-as-permission` (`ec.user.isInGroup`) | 19 | the demo point in `../b-demo-exposure/demo-exposure.md` lead 2; elsewhere these are privilege checks on the group itself (Admin's Access.js), as designed |
| `rust-kill-program-negative-pid` | 0 | the kill pattern stays fixed; keep the rule |

## The run-as-system inventory (17 JavaScript sites, all mr-mantle but one)

Each widens what a caller causes. For reading, the question is whether every id and text it takes from the caller is
the caller's to act on:

- New since rc2: `ShopFulfillment.js:133` (fulfillment of an approved Shop order, by `orderId`), `:736` (the approved
  email's skip check), `OrderConfirmations.js:372` (a failed send's cancel, by `emailMessageId` from an EECA),
  `MaintenanceStack.js:465` (`send#EventInvitations` with the caller's `message` and `eventUrl`, after the work order's
  checks: a caller-written text and URL go to the event's invitees as the system's mail).
- Older: `EventRooms.js:62`, `Recruiting.js:1119,1238`, `MarketingAutomations.js:1584`, `MarketingLeads.js:877`,
  `BusinessEvents.js:105`, `Invitations.js:988`, `SupplyPlanning.js:1852`, `SitePages.js:372,1851`,
  `ResourceBookingDecisions.js:233,243`, framework `MeetingBoardAccess.js:60`.
