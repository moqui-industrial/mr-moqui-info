# P5 variants: round 1's High and Medium fix shapes, searched again over today's tree

Plan item 12, second half (plans/Security-Review2.md, pass P5 and row G7). Written 2026-12-21. These are leads with a judgment note, not verdicts.

## Method

1. **Extract.** `scripts/p5/extract.py` read the area tables of `plans/archive/Security-Review.md` (one row per finding: id, location, title, severity, status) and the entries in `Security-Review.md` and `Security-Review-Medium.md` (the **Fix** line, and any commit hash in it). That gave 202 High and Medium rows: 24 High and 178 Medium. The Counts table says 177 Medium; the extra row is SEC-CLI-131, which has a table row but no Medium entry. Six of the 13 "do not hold on a second path" items are Low or Info, so they were added: 208 rows in `out/p5/p5-round1-fixes.csv`. Status: 205 fixed, 2 fixed in part, 1 proposed.
2. **Shapes.** I gave each row one shape by hand (`scripts/p5/shapes.py`). The 24 shapes are my own grouping, not round 1's. A row that fits two shapes is listed under the first.
3. **Search.** `out/p5/p5-variant-rules/rules.json` holds 50 ripgrep rules, 1 to 5 per shape. The same rules are written out as plain `rg` commands in `rg-commands.txt`. Shape S15 uses a small Python pass instead (`S15-self-recursion.py`): it finds Rust functions that call themselves and have no depth or limit word. `scripts/p5/scan.py` ran every rule over all seven repos. It dropped tests, specs, `plans/`, `docs/`, archives, `*.md` and `target/`, and marked each hit three ways:
   - **file changed**: the file appears in `git log --since=2026-11-27 --name-only`. Almost every hit file has changed since then (3,762 mr-moqui commits alone), so this column says little. I also recorded **line new**: the hit's line text is not in the file at the last commit before 2026-11-27.
   - **demo**: whether the hit's line text is in the file at the demo commits (mr-moqui 4db19b6d2, mr-mantle d71aecfa, mr-boss eb7255a1, mr-pass 44a3e7f, mr-marble 2742e791). Today's heads are only 0 to 7 commits past those, and every hit line was also present at the demo commit. So whatever is said below about today's code also applies to demo.moqui.org, unless a lead says otherwise.
4. **Triage.** I read the hits by hand, the new lines first. For the large rules (S04d, S06a, S12a), `scripts/p5/ctx.py` first kept only hits with no guard word within ±12 to 15 lines. I then read a sample of those.
5. **Do the fixes still hold?** `scripts/p5/holds.py` checked the 13 second-path items. For each one, the guard functions, lists and tests named in the original fix and in the fix of the finding that reopened it must still exist today and at the demo commit (`out/p5/holds.json`). Where a guard was missing, I read the code. I also spot-checked 15 High and Medium fixes.

Semgrep 1.190.0 was present, but I did not use it. Each rule here is a single-line or bounded multiline regex over Rust, JS and screen XML, and ripgrep with PCRE covered all of them.

## Shapes

"Line new" counts hit lines added since 2026-11-27. "Likely variants" counts hits that I would read as the round-1 bug again. Everything else in the sample was guarded or a false positive.

| Shape | Round-1 ids | Rules (pattern in rules.json) | Hits | Line new | Likely variants |
|---|---|---|---:|---:|---|
| S01 record or request text expanded as script/template | TLS-01 SCR-01 SCR-05 SCR-81 BAP-81 BAP-83 BAP-87 MAIL-61 SCR-02 SCR-06 AI-82 TLS-91 | S01a `ec.resource.(expand\|template\|expression\|condition\|script)(x.y,` (not a literal, not `ec.l10n`); S01b the same in XML attributes; S01c Rust `script::expand(field(...))` | 24 | 1 | 0. Each record field still expanded is one that SCR-06's entity rules guard: menu titles, DataDocument link url and label, EmailTemplate fromAddress, `SystemMessageRemote.sendUrl` |
| S02 host process or SQL from a stored field | TLS-02 TLS-03 SCR-04 OUT-08 TLS-86 TLS-88 DAT-04 | S02a `Command::new(<non-literal>)`; S02b `runTokenCommand(` in scripts (0 hits: it is gone); S02c `execute(&format!`/`statement` | 73 | 13 | 0. Every program comes from an env var, a fixed path list or the code |
| S03 state change on GET / no session token | WEB-04 RTE-04 RTE-05 TLS-04 MAIL-03 MAIL-62 FIL-01 BOS-03 RTE-01 PSF-01 | S03a/b a `read-only="true"` transition whose body calls a writing service or `.create()/.update()`; S03c Rust GET arm that writes | 12 | 3 | 2 weak (lead 2) |
| S04 caller-chosen file location / content root / traversal / symlink | TLS-06 PFS-82 BAP-82 SCR-84 PSS-01 PSS-82 BAP-138 RTE-83 FIL-08 GIT-01 GIT-81 TLS-83 CLI-84 PSS-21 | S04a `getPreference('mantle.content.root'…)` (0 hits); S04b/c `getLocationReference(` or `dbresource:`/`file:` + variable; S04d Rust `.join(&name…)`; S04e CI runner file opens | 199 | 60 | 0 in sample. Upload names are cut to `[A-Za-z0-9._ -]` (RequestServices.xml:949-950, :1438); snapshots use `isSafeSinglePathSegment` |
| S05 outbound to a user-chosen host without the address guard | MAIL-02 TLS-12 TLS-13 OUT-02 OUT-03 BAP-01 BOS-90 COM-81 COM-10 MAIL-84 ADM-82 ADM-83 OUT-82 | S05a hand-built `reqwest::Client::builder()` outside moqui-lib/http.rs; S05b `.allowInternal(<expr>)` (0 hits); S05c raw `TcpStream::connect`; S05d `allowPrivateNetwork !== "N"` | 27 | 8 | 0. Every server-side hand-built client sets a `PublicOnly`/`NotLinkLocal`/`NotMetadata` resolver (ipp.rs:105-112, smtp.rs:2279-2284, mx.rs:1496-1500); XMPP s2s uses `GuardedConnector` (s2s.rs:455-476). S05d is OUT-02's fix as designed (lead 4) |
| S06 generic entity tools / entity REST reach restricted entities | TLS-05 TLS-11 TLS-81 TLS-82 TLS-84 TLS-85 TLS-87 RTE-03 RTE-06 OUT-81 TLS-92 | S06a `ec.entity.find(parameters.x / entityName…)`; S06b `name('create#' + entity…)` | 95 | 16 | 0 in sample. 48 of 68 S06a hits have no guard word nearby; the 10 I read all take the entity name from a constant or a relationship list |
| S07 secret or encrypted field returned in clear | DAT-01 DAT-02 DAT-03 MAIL-04 TLS-89 DEV-01 BAP-02 SCR-03 BAP-140 | S07a `xToken: y.xToken` / `xPassword:` into an answer map; S07b `selectField('password'…)` (0 hits); S07c `std::env::vars()` | 25 | 3 | 0. The hits pass a caller's own input on, or a share token to its creator |
| S08 credential check with no lockout / limit bypassed | WEB-02 WEB-03 WEB-87 ADM-02 PSA-01 COM-12 WEB-07 ADM-03 | S08a 4-8 digit code formats and `hash === digest(` compares in scripts; S08b Rust `secret == presented` (0 hits); S08c login-family `<rate-limit>` | 11 | 2 | 0. The order change code counts tries (ExternalAccess.js:494-512); the mesh link code is limited per key and per radio in the adapter (moqui-channels mesh/inbound.rs:487-493) |
| S09 account disabled flag rewritten | WEB-01 ADM-01 WEB-08 | S09a `disabled: 'N'` | 57 | 11 | 0. Re-enables go through `check#AccountAction` (UserServices.xml:459) or Identity.js's lock-only reset, which refuses a disabled-for-good account (Identity.js:767) |
| S10 service acts on a caller-supplied id | ADM-04 ADM-81 ADM-89 RTE-81 MAIL-64 BOS-86 BOS-87 BOS-100 PSS-81 MAIL-63 RTE-02 BOS-85 BOS-96 BAP-95 | S10a `userId \|\| ec.user.userId`; S10b `service-call … in-map="true"` on a write; S10c `_isMulti` | 182 | 19 | 0 in sample. S10b's whole-context calls are covered by RTE-81's framework fix (`multi_forms`, definition.rs), which still holds |
| S11 permission/grant escalation | ADM-05 ADM-06 ADM-91 BOS-84 DEV-06 | S11a scripted writes of `UserGroupMember`/`UserGroupPermission`/`ArtifactAuthz` | 1 | 1 | 0 (CodeServices.xml:1200, a project-scoped permission row) |
| S12 organization scope missing or too wide | BOS-01 BOS-02 BOS-81 BOS-82 BOS-94 BOS-95 BOS-97 BOS-101 BAP-86 BAP-88 BAP-89 BAP-92 PSS-83 BAP-08 BAP-85 BOS-89 BOS-92 BOS-93 PSS-42 PFS-84 TLS-94 TLS-90 | S12a `find('mantle.(account\|ledger\|order\|humanres\|work\|request…)…').disableAuthz()`; S12b one-by-id from a parameter, authz off (0 hits) | 142 | 36 | 1 by decision (lead 1). 74 of 142 S12a hits have no org word nearby; the 10 I read follow a checking service (e.g. PayAdjustments.xml:79 → `decide#Adjustment`; ProcedureDetail.xml:43 → `get#WorkProcess`) |
| S13 search/lookup answers what the caller may not read | DAT-81 DAT-82 DAT-98 COM-01 BOS-98 BOS-99 BOS-88 PSS-41 PSS-61 BAP-94 AI-83 PFS-83 | S13a lookup/search/suggest code with `.disableAuthz()`; S13b party found by a typed email (0 hits) | 5 | 4 | 0 |
| S14 unbounded memory/time before a check | RTE-07 RTE-82 RTE-91 GIT-03 … FIL-100 COM-13 COM-82 TLS-93 TLS-117 BOS-83 CLI-83 FIL-83 COM-14 (26) | S14a `read_to_end`/`read_to_string`/`to_bytes` with no `take`; S14b `with_capacity(len…)`; S14c terminal size | 244 | 90 | Not triaged past a scan of the new lines. The pattern is too wide for a regex; the hit list is in scan2.json for P6 |
| S15 recursion depth unbounded | TLS-95 TLS-118 FIL-82 SCR-82 | self-recursive Rust fns with no depth word (Python) | 447 | n/a | 0 found. MNode parsing is bounded (`node/parse.rs` `MAX_DEPTH`), serde_json keeps its default limit of 128 (no `unbounded_depth` anywhere), so walkers over those are bounded |
| S16 sender identity from a forgeable header or typed field | PFS-81 BAP-84 PSS-28 MAIL-81 MAIL-82 MAIL-01 PFS-85 MAIL-08 BAP-96 COM-25 | S16a `message.fromAddress` matched to a party; S16b Rust display-name or Sender reads in mail and forum | 82 | 2 | 0 in sample. Matches feed `senderVerified` (lead 6 lists one to read) |
| S17 active content or remote resource in the app origin | FIL-03 AI-81 CLI-82 COM-02 PSS-62 CLI-81 CLI-131 CLI-129 CLI-01 | S17a `send*Response(…, inline/text/html)`; S17b Rust Content-Type from a stored value; S17c `v-html`/`innerHTML =` | 74 | 14 | 0. Receipts go inline only for png/jpg/gif/webp/heic/pdf/txt (Expense.js:59-60, :920); chat `forwardOf.body` is server-made from the safe body (ChatEntities.xml:231-234) |
| S18 CI runner trust | GIT-02 GIT-98 | S18a step env with TOKEN/SECRET, fixed `/tmp/` dirs | 7 | 0 | 0 |
| S19 git reachability | GIT-82 GIT-07 | S19a shallow/want/deepen next to object lookups | 44 | 5 | Not triaged (needs reading, P6) |
| S20 secret over cleartext / weak transport | OUT-01 OUT-07 | S20a `http://` defaults, `danger_accept_invalid_certs(true)` | 2 | 0 | 0. mysql.rs:130 is the operator's `sslMode=require`, libpq's meaning |
| S21 alternate sign-in path skips ipAllowed / second factor | COM-11 FIL-02 PFS-61 | S21a Rust `fn *login*/authenticate*` entry points | 78 | 19 | Not triaged. The list of entry points is input for P6 |
| S22 approval/workflow bypassed or run as another user | AI-01 AI-02 BOS-91 BAP-90 BAP-91 BAP-93 | S22a `internalLoginUser(<expr>)` | 54 | 7 | 0 in sample. The new ones re-check `ec.user.userId === account.userId` (CommunicationServices.xml:4684, Invitations.js:990, ChatBridgeServices.xml:1350) |
| S23 process-wide flag toggled by one request | DAT-83 SCR-83 DEV-05 | S23a `disableEntityEca`/`disableAuditLog` and `static AtomicBool` | 61 | 12 | Not triaged |
| S24 patched dependency not used by a build | CLI-126 | S24a Cargo.toml lines that name yrs or stun-proto | 8 | 3 | 0. The workspace `[patch.crates-io]` and moqui-desktop and moqui-mobile all pin the moqui forks (Cargo.toml:637, :643; moqui-desktop/Cargo.toml:153, :157; moqui-mobile/Cargo.toml:112) |

## Leads, ranked by how far an anonymous or remote caller can reach them

No search turned up a variant that an anonymous or remote caller can reach. The leads below start with the one a signed-in caller reaches most broadly.

1. **SEC-BOS-02's organization binding is superseded, so the round-1 guards on the chart and the posting path no longer limit a seeded app administrator.** Signed-in app administrator. Demo: likely applies (mr-mantle a8090156 and mr-boss 6ecb5806, 2026-12-18, are ancestors of the demo commits).
   - Where:
     - mr-mantle `service/mantle/ledger/AccountingPolicy.js:38` sets `allOrganizations: domain.areaAdmin("ACCOUNTING")`. Before, this was the permission `ACCOUNTING_ALL_ORGANIZATIONS`, which was seeded on ADMIN only; it is now gone from every repo.
     - `service/mantle/Access.js:63-80` gives `areaAdmin` to any group that holds an ALWAYS/ALL root-screen grant whose filter sets are Active only.
     - mr-boss `data/BossSetupData01GroupsAndLaunchers.xml:262-264` seeds exactly that for `BOSS_ACCOUNTING_ADMIN` (`BOSS_ACCOUNTING_APPADMIN`, MANTLE_ACTIVE_ORG, no MANTLE_USER_ORG). The same pattern, MANTLE_ACTIVE_ORG with no MANTLE_USER_ORG, is on all 18 seeded `*_APPADMIN` grants in that file (Commons :116, Comms :129, Sales :141, Marketing :167, Customer Service :184, Commerce :192, Purchasing :209, Warehouse :226, Manufacturing :244, Maintenance :253, Accounting :263, People :274, Insights :288, Admin :300, and four Products grants :317, :363, :457, :483). Only MANTLE_USER_ORG and MARBLE_USER_ORG are Member-scoped filter sets.
   - Why it looks like the shape: this was round 1's finding (an app administrator not bound to an organization). `chartAccountRefusal`, `requireAssignableAccount` and `everyOrganizationAdmin` (AccountingPolicy.js:161-198) now pass for any holder of the seeded group. So the fixes of SEC-BOS-94 (a chart account shared with another organization) and SEC-BOS-140 (posting to another organization) no longer limit an organization's own Accounting administrator.
   - Judgment: this is a recorded owner decision. mr-boss `docs/security/Attack-Surface-Apps-BOSS.md:234` says "This decision supersedes SEC-BOS-02", and an org-limited administrator now needs a Member binding added. So this is not a code regression. What to check:
     - whether the seeded groups should carry MANTLE_USER_ORG by default;
     - whether demo users who hold `BOSS_ACCOUNTING_ADMIN` were meant to be org-limited (the demo data comment on this was removed in 6ecb5806);
     - and that `GrantGuard.mayGive` (GrantGuard.js:18-24) keeps a delegated access administrator from adding members to these now-protected groups (SEC-BOS-84's shape).
2. **Read-only transitions that still write.** Signed-in victim, cross-site GET. Demo: likely applies.
   - Where: mr-boss `template/MarketingAudiences.xml:203-206` (`exportMembers`, `read-only="true"`, calls `org.moqui.admin.DataTransferServices.run#Export`, whose outputs include `transferId` and `repeated`, so it records a transfer); mr-boss `screen/People/Reports.xml:37-44` (`exportCsv`, `read-only="true" method="get"`, `run#Report`).
   - Why it looks like the shape: SEC-WEB-04's fix (`render.rs` `cross_site_write`) refuses a cross-site GET only for a transition that is not read-only. A read-only transition still takes URL parameters cross-site, and SEC-TLS-01's fix removed `read-only` from Export for this reason.
   - Judgment: weak. The file goes only to the victim's own browser, and the writes are an audit or transfer record. I did not read whether `run#Export` writes anything more. Worth one look, then a rule: a read-only transition may call only `get#`/`find#` services.
3. **`SystemMessageRemote.sendUrl` is still expanded as script.** Administrator or data load. Demo: likely applies.
   - Where: mr-moqui `crates/moqui-core/src/service/system_sync/message.rs:138` (`crate::script::expand(&field(&remote, "sendUrl"))`). The guard is `framework/entity/Security.eecas.xml:199-200` (`assertStoredTemplate` on create or a changed sendUrl).
   - Why it looks like the shape: SCR-05/SCR-06's class, record text run as script. SCR-06's own fix says a data load with authorization off is not checked.
   - Judgment: guarded for the paths I found. mr-mantle StoreChannels.js and the Tools ConnectionDetail screen don't set `sendUrl` from a raw string past the rule. Read the paths that load data with authorization off, such as the partner and EDI onboarding flows, to confirm none takes a caller's `sendUrl`.
4. **Configuration rows reach internal addresses on any instance that is not production.** Administrator. Demo: applies if the demo's `instance@purpose` is not `production`.
   - Where: mr-moqui `framework/service/org/moqui/admin/ConfigurationConnections.js:45`, `ConfigurationProviders.js:195`, `maps/MapGeocoders.js:61`, `maps/MapProviders.js:66`, `maps/MapSources.js:519` (`allowPrivateNetwork === "Y" || (allowPrivateNetwork !== "N" && !production())`).
   - Judgment: this is SEC-OUT-02's fix as written ("N only, elsewhere"). It matters for the demo only if the demo is not set to production. Check the demo's purpose setting.
5. **A purchase order's sender address is expanded from its EmailTemplate.** Database administrator. Demo: likely applies.
   - Where: mr-mantle `service/mantle/order/PurchaseOrderDocuments.js:443` (`ec.resource.expand(template.fromAddress, …)`).
   - Judgment: guarded. SCR-06's rule needs `DATABASE_ADMIN` to write an expression into the EmailTemplate sender. It is the only S01 line added since 2026-11-27.
6. **Party matching by From address in mr-boss's inbox.** Remote mail sender. Demo: likely applies.
   - Where: mr-boss `service/ironstone/comms/InboxServices.xml:1075` (`match#Addresses` with `[message.fromAddress]`).
   - Why it looks like the shape: SEC-BAP-84 and SEC-PFS-81 (a forged From taken as a known party).
   - Judgment: not read beyond the line. It is the one S16 hit outside the Mantle request intake, which BAP-84's fix rewrote. Check whether its result is used as an identity, or only to show a name.

I read these and found them guarded: S02 (`external_agent.rs:26-50`, the argv comes from `MOQUI_EXTERNAL_AGENT_COMMAND`), S04 (`ThemeAuthoring.js:313-329` bounded extraction; `Letters.js:112-114` cleans the file name), S05 (all server-side reqwest builders), S08 (ExternalAccess.js counted tries; Mesh.js link codes limited by key and radio in the adapter), S01 (ForumCore.js:1473 and WorkProcesses.js:470 run scripts named in code registries, not in records).

## Do the 13 second-path fixes still hold?

"Holds": every guard and test named in the original fix and in the fix of the finding that reopened it exists today and at the demo commit. "Moved": the guard was replaced in another form.

| Item (and what reopened it) | Guard checked today (file:line) | Status |
|---|---|---|
| SEC-WEB-07 (WEB-81) | `guard_conf.rs:332` `screen_path`; `guard.rs:709` `check_reached`; `render.rs:1977` `refused_transition_path`; `/ReAuth/password` in the `login` limit (MoquiDefaultConf.xml:925); test `tests/it/web_protection.rs:195` | holds |
| SEC-RTE-07 (RTE-82) | `http/upload.rs:301` `upload_has_user` (moved from `http.rs`); `login.rs:1062` `credential_user`; `multipart.rs` `fields_total`/`memory_total`; test `multipart_tests.rs:354` | holds (moved file) |
| SEC-ADM-05 (ADM-81) | `admin/Identity.js:246` `heldBeyond`; `UserServices.xml:139` `signInChanged`; `entity/sensitive.rs:40` `USER_ACCOUNT_IDENTITY_FIELDS` (names `externalAuthFlowId`); `require#RecentAuth` (19 callers) | holds |
| SEC-TLS-02 (TLS-85) | `InstanceServices.xml:184` `INSTANCE_ADMIN`; `sensitive.rs:314` `is_host_config_entity`; `service/call.rs:1989` `generic_entity_refusal`, `:2017` `account_write_refusal` | holds |
| SEC-TLS-11 (TLS-85) | `sensitive.rs:149`/`:819` `SERVICE_WRITTEN_ENTITY_KEYS` includes `RecoveryAction`; `recovery/execute.rs:709` `refused_by_decision` | holds |
| SEC-MAIL-02 (MAIL-94) | `moqui-mail/src/inbound.rs:1248` `connect_tcp(host, port, deny_internal)`; `implementation.rs:2083-2087` `deny_private_network`; `implementation.rs:2807` `shown_failure`, `:2840` `response_code`, `:2850` `test_failure_kind` | holds |
| SEC-MAIL-08 (MAIL-87) | `delivery.rs:1139` `same_message`; `edge_mail.rs:483` `inbound_item_trusting` | holds |
| SEC-FIL-61 (FIL-84) | `ssh/sftp_fs.rs` `Held`, `READ_WINDOW`, `:359` `read_window`; `ssh/server.rs:77` `MAX_SESSION_CHANNELS = 8` | holds |
| SEC-COM-10 (COM-88) | `moqui-lib/src/http.rs:404` `https_only`, used by the SMS adapter client (8 non-test callers) | holds |
| SEC-PSS-28 (PSS-87, BOS-103, BAP-84) | `RequestServices.xml:869` marks project forms `senderVerified` N; `SupportPortal.js:302` refuses an unverified case without its token; `Channels.js:930`; mr-boss shows "not verified" (`CustomerServiceCaseDetail.xml:212`) | holds |
| SEC-PSS-62 (PSF-83) | `script/theme/markup.rs:189` (`referrerpolicy` denied), `:195` `META_NAMES`, `:213` `meta_allowed`; test `theme/tests.rs:783` | holds |
| SEC-BOS-02 (BOS-94, BOS-105, BOS-140, BAP-86) | `ACCOUNTING_ALL_ORGANIZATIONS`: 0 hits in any repo (removed with the other `*_ALL_ORGANIZATIONS` permissions in mr-boss 6ecb5806). For BAP-86, Customer Service's administrator now reaches every organization by the same rule. `AccountingPolicy.js:38` now derives it from `Access.js:63` `areaAdmin`; `chartAccountRefusal`/`requireAssignableAccount`/`everyOrganizationAdmin` present at :161-198 but pass for every seeded app admin | **moved**: superseded by the owner's decision of 2026-12-18 (lead 1). The guard code for BOS-94 and BOS-140 is present, but it no longer limits a seeded Accounting administrator |
| SEC-BAP-08 (BOS-81) | mr-mantle `ext/account/NachaServices.xml` `import#NachaReturn` with `paymentIdList` and the `check#BankAccess` calls (58 hits) | holds (the names exist; I did not re-read the per-entry checks) |

Sample of other High and Medium fixes (guard still present): RTE-81 `multi_forms`; WEB-04 `cross_site_write`, `started_by_another_site`; SCR-81 `check#WikiPageType`; BAP-83 `StorePromotionDescriptionScript`; PFS-82/BAP-82 (no script reads `mantle.content(.large).root` as a preference any more: 0 hits); MAIL-61 `ScreenAttachment.expand_name` (implementation.rs:1266/1310); SCR-05 `DataDocumentTitleTemplate`; TLS-01 (Export.xml:70-80 `JSON.parse`, transition `EntityExport` not read-only); SCR-06 `translation_adds_expression`; BAP-81 `ackBlockUsable`; OUT-02 `deny_private_network`; WEB-02 `gate_password`; WEB-01 `write_failed_increment`; ADM-01 `update_password_fields`. All hold.

## Not done

- S14, S19, S21 and S23 were scanned but not triaged; their hit lists are in `out/p5/scan2.json`. They need reading, not regex.
- For S04d, S06a, S10b and S12a I read samples only: about 10 hits each of 118, 68, 150 and 142.
- The commits since the archive whose message names a security matter (the other half of P5) were not read.
- Nothing was run against the demo.

## Notes for the proof tests (recommendations, not done)

One proof test per shape would keep a fix from reopening on a second path:
- S03: assert that every `read-only` transition calls only `get#`/`find#` services.
- S01: assert that no script expands a record field outside a list of fields the entity rules guard.
- S12: for each app's administrator group as seeded, assert which organizations it reaches with none active. This would have caught lead 1 as a deliberate change.
- S04: assert that every `getLocationReference` built from a variable passes `isSafeSinglePathSegment` or the name-cleaning regex.
- S05: assert that every `reqwest` builder outside moqui-lib sets a guarded resolver.
- For the 13 second-path items: keep the `holds.py` marker list as a test, so that a renamed guard shows up as moved instead of disappearing silently.
