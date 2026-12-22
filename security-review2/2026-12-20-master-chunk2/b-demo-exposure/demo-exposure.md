# B. What demo John Doe can reach (the demo lock-down, live on a local server)

Unreleased security information: keep inside the project. Leads with a judgment note, not verdicts.

## How it ran

- Server: master `5c22ecc4a` release build, production purpose, fresh embedded Postgres, all data
  (`./moq run-production --release --nobuild -c conf/MoquiDemoConf.xml`, empty-db-load all, passphrase seal made and
  opened as root on the operator socket, as `runtime/conf/demo-server/entrypoint.sh` does). Later restarted with the
  project's own `conf/demo-server/MoquiDemoServerConf.xml` and `DemoServerData.json` loaded (for C and D).
- Probes: every screen URL of `../a-entry-points/p1-screens.csv` (3,490 in the webroot tree) requested with GET, once as
  John Doe (signed in with `john.doe` / `moqui`) and once with no session, at about 2 a second (the shared `ALL_SCREENS`
  tarpit is 120 a minute per user). Script: `../scripts/probe.py`; per-screen results: `demo-reach.csv`; counts by app:
  `summary.txt`.
- No transition was run in this pass (GET of screens only), so writes were not tried here.

## Results

| | Screens | 200 | 302 | 403 | 404 | 500 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| John Doe | 3,490 | 3,125 | 124 | 8 | 117 | 116 |
| No session | 3,490 | 23 | 3,351 | 0 | 116 | 0 |

- **No screen that needs a sign-in opened without one.** The 23 a stranger got are the anonymous ones (Login, error
  pages, `/assist`, `/sso`, `/Device` and the like); every other screen redirected to `/Login`.
- **The 12 stubbed Tools screens** (SQL, SQL TUI, SQL download, Data Load, Export, Snapshots, Speed Test, Activity,
  Queries, Connections, Service Run, Load) all render the Disabled screen, as the demo component says.
- **John Doe is refused only 8 screens:** System › Components, Conf › Changes, Conf › Logging, Monitor › Recovery,
  Releases, Settings, Sources, and Resource › Trash. Everything else renders, including all 295 Admin app screens, 217
  System screens, the Terminal app, Comms, Dashboards, Insights and Marble ERP. That is the demo's design (views open,
  writes withheld), but it means the lock-down rests on each write being refused, not on the screens.
- **The 404s** are the Dev AIDE and Gallery (not loaded on production), as expected.
- **The 500s** (102 in Insights' Records, 6 in Marble, 8 in My Account) are screens opened with no record id; the body
  is an error id only ("internal error, id ..."), no stack or path. Robustness, Low.

## Leads

1. **The demo guard checks only the base components' ADMIN grants (Medium lead).** `test/Demo.spec.js`
   `baseSeedAdminGrants()` reads ADMIN's grants from framework, tools, webroot and basic-comms only, and fails when one of
   those is neither ended nor allowed. The add-ons that the project's demo server loads give ADMIN, and so John Doe, far
   more (`admin-grants.txt`, read from the data files): **mr-mantle 168 permissions and 3 authz**, **mr-boss 30 `AUTHZA_ALL`
   authz and 9 permissions**, none ended by the demo data and none checked by the spec. Among them:
   `MANTLE_API_ADMIN` (all of Mantle's REST API), `BOSS_ADMIN_ADMIN` (the BOSS Admin app, all actions),
   `BOSS_ADM_TRANSFER_TARGETS` (import summaries, the contact book export), `COMMERCE_PUBLISH`, `COMMERCE_THEME_EDIT`,
   `COMMERCE_THEME_CODE`, `COMMERCE_THEME_PUBLISH` (the public Shop's pages and theme source), `MARKETING_DISPATCH`,
   `MESSAGE_SENDING_CONFIGURE`, `SALES_QUOTE_SEND`, `CARD_NUMBER_EDIT`, `PAYMENT_NUMBER_VIEW`, `PAYROLL_*`,
   `INSIGHTS_DATASET_EDIT`, `INSIGHTS_FLOW_EDIT`, `FISCAL_REOPEN`, `GL_POST_CLOSED`. Most are what a demo of the apps
   needs; the point is that nothing checks them, so a new add-on grant (an outbound connection, a file write, a script)
   would reach every visitor silently. Not each one tested; reading needed for the outbound and code ones.
2. **Group-name gates pass for every visitor (lead).** 19 JavaScript sites decide by `ec.user.isInGroup("ADMIN")` or
   another group (`../e-search-rules/hits.txt`, rule `js-group-as-permission`), for example mr-pass
   `ReportEvidence.js:7`, mr-boss `PriceNotices.js:81,173`, framework `UnitPolicy.js:7` (global unit changes),
   `EndpointSecrets.js:35` (moving a stored secret to another address). John Doe is in ADMIN, and the demo data takes
   permissions and authz away from ADMIN, not the membership, so these gates do not see the lock-down. The
   EndpointSecrets one clears the stored secret when the address changes, so it leaks nothing; the others need a look.
3. **Content any visitor publishes on moqui.org hosts (Medium lead, not tested by a write).** The demo-server README says
   the community is "to read" and turns off its sign-in, and the Shop "takes orders and accounts from anyone". But John
   Doe, on demo.moqui.org, holds the staff side: `publishForumReply` on every RequestDetail (mantle
   `ForumServices.publish#CaseReply`, gated by `caseEdit`), Marble's wiki editing, and `COMMERCE_PUBLISH` / theme
   editing for the Shop. So any visitor can put text and links on demo-community.moqui.org and demo-shop.moqui.org,
   public at once and indexable, until the nightly reset. The theme adapter refuses scripts and event handlers in
   theme source (ThemeServices.xml), so this reads as defacement and phishing text on project domains, not script.
4. **The browser terminal and Assist stay open, as documented.** `/apps/Terminal` renders for John Doe; the anonymous
   REST terminal paths answer "Sign in to use the terminal" (C). Assist has no API key in the demo, so no model calls.
5. **Outbound clients a visitor might point somewhere (lead for reading).** The server-side HTTP clients outside
   `moqui_lib::http` (E) all use its resolvers: IPP printing and SSO allow the private network unless `deny_internal`,
   never link-local or metadata. Whether John Doe can create an IPP printer or an SSO provider on the demo (both are
   admin configuration) was not checked.

## Which of this is live on demo.moqui.org

David says the demo runs rc2 plus patches, as of just before the commit that corrected the acceptance tests (mr-boss
`c4f90ecf` / mr-pass `bc2948f`, 2026-12-20 afternoon). The demo component, the demo-server conf and the add-on grants
above were all in place before that commit (by commit times), so leads 1 to 3 most likely apply to the live demo; its exact patches were not seen here. This run used master, a few hours later; the
commits in between (`d21b12cd8` kill fix and mantle and boss changes) do not touch the demo lock-down.
