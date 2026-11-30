# Lead notes, round 3

Working record of the lead: which units are launched and done, and the lead's check of each High and Medium
candidate. Register edits happen after each wave. Ids for this round start at 81 in each area.

## Units

Wave A launched: A1 A2 A3 A4 A5 A6 A7 A8. Done: A6.
Still to launch in wave A: A9 A10 A11 A12 A13 A14 A15 A16 A17 A18 A19. Then waves B, C, D (plan:
`~/.claude/plans/complete-the-code-review-velvet-marble.md`).

## Lead checks

### A6 (Mail)

- Medium "a manager of a mail account points its server at another host and receives the stored password or OAuth
  token": **confirmed (lead)**. Read `EmailClientServices.xml:448-476`: the loop over `serverGiven` skips
  `mailPassword` and `smtpPassword` when not given and sets the other fields, so a new `storeHost` keeps the stored
  password; nothing between `:448` and `server.update()` clears a credential on a host, port or user change, and
  `oauthRefreshToken` is cleared only when the type leaves `EatOAuth2`. `sync.rs:530-548` signs in to
  `server.host` with the stored password or the access token. Not read by the lead: who counts as a manager
  (`:95-130`), the SMTP side.
- Medium "a mail server a user names can exhaust memory": **likely (lead)**. Read `inbound.rs:1122-1137`
  (`read_until(b'\n')` into a `Vec` with no cap) and `:900-915` (`pop_read_dot` appends until a lone dot, no cap).
  POP3 path stands. IMAP path rests on the `imap` crate, not read by the lead.

Update: done A2 A3 A4 A6. Launched A9 A10 A11 A12 (running with A1 A5 A7 A8). To launch: A13-A19.

### A2 (Web/Admin)

- High "a posted `_isMulti=true` with `userId_0` overrides the `userId` a screen's always-actions set (mr-marble My
  Account `updateUser`)": **likely (lead)**. Read `screen/definition.rs:396-407` (the shortcut `service-call` gets
  `in-map="true"` and `multi="parameter"` by default), `XmlActions.js:306-311` (`multi="parameter"` turns the multi
  flag on when `ec.web.parameters._isMulti === 'true'`; in-map `true`/`context` is `ec.context`),
  `service/call.rs:254-272` (each row takes `<parameter>_<index>` first and falls back to the plain name only when
  the row has none), `mr-marble/screen/MyAccount/User/Account.xml:19-25`, `PartyServices.xml:790-801`
  (`update#Account` passes its context to `update#UserAccount`). Guard read: `UserServices.xml:136-150` and
  `check#AccountAction` `:656-671`: with `permissionId: 'NONE'` another user's account is allowed unless
  `heldBeyond` (it holds access the caller lacks), and an email change asks only the caller's own recent sign-in.
  So one My Account user changes the email address of another of the same standing, then `reset#Password`.
  Not read by the lead: that `parameters` in `call.rs` holds the request's `userId_0` when the in-map is the
  context; `Identity.js` `heldBeyond`. Framework-wide lead for the application units (whole-context shortcut
  transitions under a screen that pins an id): given to A10 onward in their prompts.

### A3 (Outbound/Web)

- Medium "an ACME challenge, name or certificate row written through the generic entity tools is served": **likely
  (lead)**. Read `entity/sensitive.rs:46-119`: no `acme*` key in any restricted list; `acme/store.rs:262-289`
  loads every unexpired `AcmeChallenge` row. Who may write: a holder of the generic entity tools (Tools › Data,
  entity REST). Not read: `:452-479` (hostName as a path), whether a generic write reaches these entities' authz.
- Medium "a mail OAuth provider row's `tokenUrl` receives the client secret and refresh tokens": **likely (lead)**.
  Read `oauth.rs:150-188` (`token_url` straight from the row), and `sensitive.rs`: `emailoauthprovider` is in no
  list (`emailserver` is). Not read: `:431`, `:758-768`.

### A4 (Scripts) — High candidates still to check

- High "wiki editor chooses `wikiType`, a `fancy` type runs as server script" (`WikiServices.xml:592`, `:205`,
  `:720`; `mr-marble/.../Wiki/wiki.xml:229`, `:267`; `script/template.rs:107`).
- High "CI runner reads a job's report or artifact path through a symbolic link as the runner's user"
  (`ci/runner/mod.rs:297`, `:716`; `ci/runner/http.rs:127`; `ci/runner/archive.rs:40-42`).
- Medium "multipart body holds the upload limit in memory outside the spool total" (`web/multipart.rs:660-664`,
  `:773`, `:537`; `web/mod.rs:2006`), reviewer confirmed in code.

Update: done A1 A2 A3 A4 A6 A7. Running: A5 A8 A9 A10 A11 A12 A13 A14. To launch: A15-A19.

### A4 checked

- High wiki `wikiType`: **likely (lead)**. Read `WikiServices.xml:592` (`wikiType` a free parameter, default `md`),
  `:716-721` (only an `html` page is cleaned; an existing page keeps its type), `mr-marble/.../Wiki/wiki.xml:228-230`
  (the Add Page form offers `ec.resource.getTemplateRendererExtensionSet()` as the type) and `:267-268` (the page
  is rendered with `template="true"` from `pageLocation`), `script/template.rs:107-117` (`FancyRenderer` runs with
  the live context, `ec` and `sri`). Not read: which extension maps to the live renderer for a wiki location, the
  fancy compiler, who may edit in a space.
- High (where a step user is configured) CI runner symlink: **likely (lead)**. Read `ci/runner/mod.rs:288-299`
  (a pattern segment is kept when `symlink_metadata()` succeeds, so a link is kept, not refused; the comment says
  otherwise), `:712-717` (`path.is_file()` follows the link), `ci/runner/http.rs:125-127` (`File::open` follows
  it), `archive.rs:34-43` (`follow_symlinks(false)` holds for a directory walk; a named file is appended by path).
  Not read: how a stored report is served back, the step user setup.
- Medium multipart memory: **likely (lead)**. Read `multipart.rs:655-668` (after a boundary the buffer is kept
  until `\r\n` while it is white space, no cap seen there) and `:768-774` (a text field up to `field_limit` in
  memory). Not read: the count limits and `web/mod.rs:2006`.

### A7 checked

- Medium SSH terminal size: **likely (lead)**. Read `ssh/server.rs:764-772` (`window` clamps each of columns and
  rows to `u16::MAX` only) and `term/apps.rs:338-345` (the session takes them with a lower bound only). Not read:
  where the reviewer's 10 million cell bound comes from, the cost of a frame.

### A1: four Low, none to check. Lead for wave B/D: which transitions call `require#RecentAuth` inside a
disabled-authorization scope. A7 lead: `finish_login` resets `successiveFailedLogins` on every internal login
(`user/login.rs:1653-1657`).

Update: done A1-A7. Running: A8-A15. To launch: A16-A19.

### A5 checked (Mail; 3 Medium, 7 Low, 2 Info)

- Medium DMARC not applied to a From with two domains or none: **likely (lead)**. Read `auth.rs:643-664`: the
  action is Reject or Quarantine only for `DmarcResult::Fail`; any other result (None included) is Accept, and the
  results line and the shown sender use `first_from_address()`. That `mail-auth` answers None for such a From is
  the reviewer's reading of the crate, not the lead's.
- Medium DKIM signature for any address of a hosted domain: **likely (lead)**. Read `implementation.rs:1658-1672`:
  `sign_for` is asked only whether the From domain is hosted, not whether the sender owns the address. Not read:
  what limits an identity's From address (`:1666` callers).
- Medium MX session held by the recipient's server: **likely (lead)**. Read `mx.rs:1150-1160`: `step()` tests the
  deadline when a command starts and gives each a minute. Not read: the reply reader and its line bound.

Update: done A1-A8. Running: A9-A16. To launch: A17 A18 A19.

### A8 checked (Files; 1 High, 4 Medium, 4 Low, 1 Info)

- High (reviewer) nested `BEGIN` lines overflow the stack on drop: **likely (lead); severity set to Medium by the
  lead**, as the register's other availability findings by a signed-in user are (SEC-GIT-03, SEC-GIT-05). Read
  `pim/ics.rs:31-36` (`Component` owns `children: Vec<Component>`, derived drop, so the drop recurses a level for
  each nesting) and `:54-98` (`components` nests with no depth limit, building on a heap stack). Not measured:
  the stack one level takes; whether a thread's overflow ends the process here (in Rust it aborts).
- Medium DAV LOCK by a view-level user: **likely (lead)**. Read `dav/files.rs:319-337`: LOCK calls
  `locks::check_write(&location, user, false)` and then `locks::lock`; no drive write-level check is in these
  lines. Not read: `locks.rs:99-158` (what `check_write` tests).
- Medium SFTP read window: **confirmed (lead)**. Read `ssh/sftp_fs.rs:374-401`: `want` is the smaller of the bytes
  left and `max(READ_WINDOW, len)`, `len` the client's `u32`, and the per-user count `held` is set after the read.
- Medium recurrence period built whole (`rrule.rs:353-379`, `450-475`) and Medium PROPFIND answer per child
  (`dav/mod.rs:646-711`): not read by the lead yet.
- Medium recurrence period: **confirmed (lead)** for the cost. Read `rrule.rs:353-379` (`times` is every
  BYHOUR x BYMINUTE x BYSECOND, up to 86,400) and `:450-475` (a yearly period pushes every time of every matching
  day into one `Vec` before any limit). Not read: where a stored rule is expanded and for whom.
- Medium PROPFIND: left as reported (likely); `dav/mod.rs:646-711` not read by the lead.

Update: done A1-A8, A14. Running: A9-A13, A15, A16, A17. To launch: A18 A19.

### A14 checked (Git; 2 Medium, 4 Low)

- Medium `shallow <id>` lines widen a fetch past the want check: **confirmed (lead)** for the order. Read
  `server/upload.rs:486-496` (`request.check(advertised, wanted)` runs, then `sender.shallow(&mut request)`),
  `:127-128` (a `shallow` line's id is taken as sent) and `server/plan.rs:128-165` (a client shallow id is kept if
  the store holds the object, with no reachability test, and with `deepen` its parents are pushed onto `wants`).
  Not read by the lead: which commits a store holds that a given reader may not read (hidden refs, a job token's
  ref scope `job_fetch.rs:55-81`, a shared store). The reviewer asks for a test to confirm.
- Medium v0 upload-pack `ok_to_give_up` cost (`server/upload.rs:246-282`, `:567-576`): left as reported (likely).

Update: done A1-A9, A14. Running: A10-A13, A15-A18. To launch: A19.
A9 (Comms; 5 Low, 2 Info): nothing High or Medium, no lead check needed.

Update: all 19 wave A units launched. Done A1-A9, A11, A14. Running: A10 A12 A13 A15 A16 A17 A18 A19.

### A11 checked (Comms; 2 Medium, 2 Low, 2 Info)

- Medium XMPP stanza over the limit before sign-in: **likely (lead)**. Read `framing.rs:89-104`: bytes are not
  counted when the stream is open, the tree's depth is 1 and the parser answers `NeedMoreData`; a start tag cut
  mid-attribute is that case if minidom's depth stays 1 until the tag closes and rxml consumed the bytes. Both
  rest on the crates (reviewer read them, not run). A test settles it.
- Medium one user stalls chat pushes: **likely (lead)**. Read `chat_push.rs:318-328` (one `moqui-chat-push`
  thread) and `:1092-1102` (rows delivered one after another by `deliver_one`). Not read: `web_push.rs:190-274`
  (subscription count), the post timeout, the endpoint host rules.

Update: done A1-A9, A11, A13, A14. Running: A10 A12 A15 A16 A17 A18 A19, and B1 (wave B started in a free slot).
A13 (Cluster-Edge; 6 Low, 1 Info): nothing High or Medium. One says SEC-CLU-02's fix line claims a byte cap the
code does not have (`edge/caps.rs:135`, `replica.rs:708`).
Wave B to launch: B2-B17.

Update: done A1-A9, A11-A14. Running: A10 A15 A16 A17 A18 A19, B1, B2. Wave B to launch: B3-B17.
A12 (Cluster-Edge; 6 Low, 2 Info): nothing High or Medium.

Update: done A1-A14. Running: A15 A16 A17 A18 A19, B1 B2 B3. Wave B to launch: B4-B17.
A10 (Comms; 4 Low, 4 Info): nothing High or Medium. One says SEC-COM-10's fix does not hold on the send path
(`chat_bridge.rs:1159-1164`). `_isMulti` lead: no affected transition in its screens.

Update: done A1-A14, A16. Running: A15 A17 A18 A19, B1 B2 B3 B4. Wave B to launch: B5-B17.
A16 (AI; 5 Low, 2 Info): nothing High or Medium.

Update: done A1-A14, A16, A17. Running: A15 A18 A19, B1-B5. Wave B to launch: B6-B17.
A17 (AI; 3 Low): nothing High or Medium. Follow-up lead outside the unit: `store#AgentTrigger` takes as run-as
user any user some agent names (`trigger.rs:248-259`); whether an `AgentAdmin` can put any user on an
`AgentDefinition` was not read (give to A19's follow-up or check when recording).

Update: done A1-A14, A16-A18. Running: A15 A19, B1-B6. Wave B to launch: B7-B17.

### A18 checked (AI; 2 Medium, 3 Low)

- Medium `screen-xml` canvas on a dev instance: **confirmed (lead)** for the lines. Read `ui/screen_xml.rs:47-66`
  (`header_named` checks only that `at` starts with `component://`; `path` is taken as written) and
  `WebrootAssistCanvas.js:1362-1373`, `:1389` (`src` is `path` plus the preview token, set on an `iframe` with no
  `sandbox`). Not read: `render.rs:790-796` (what the preview token renders), that the dialect is dev-only.
- Medium Vue SFC canvas navigates its frame to send data out: **likely (lead)**. Read `ui/vue_sfc.rs:1294-1301`
  (the frame's CSP has `connect-src 'none'`, `form-action 'none'`, and no `navigate-to`),
  `WebrootAssistSandbox.js:18-26` (its own comment: the component's code "cannot be stopped from navigating the
  frame in every way") and `WebrootAssistCanvas.js:1156-1164` (the watchdog closes the frame on its next load,
  after the request has gone). A known limit of the design, wider than SEC-AI-05; not run.
- Follow-up lead: `tools/lazy.rs:938` leaves a secret-named parameter out of a write's approval rows.

Update: done A1-A14, A16-A19. Running: A15 (last of wave A), B1-B7. Wave B to launch: B8-B17.

### A19 checked (AI; 1 Medium, 5 Low, 1 Info)

- Medium Evals › Runs shows every user's prompts and replies without `AgentAudit`: **confirmed (lead)** for the
  screen. Read `System/Llm/Evals/Runs.xml:16-44`: the actions find `AgentRun`, `AgentMessage` and
  `AgentMessagePart` with `disableAuthz()` for any run (the 50 latest, or a `runId` from the request) and put the
  input and output text in the rows; the only permission read is `MONITOR_EVAL` for `canEdit`. Not read: which
  group the Evals screens' authorization needs, and that nothing logs the view.

Update: done A1-A14, A16-A19, B3. Running: A15, B1 B2 B4 B5 B6 B7 B8. Wave B to launch: B9-B17.

### B3 checked (Admin/Tools; 1 Medium, 3 Low)

- Medium a whole-database archive goes where an administrator names, with no `ADMIN_BACKUP_DOWNLOAD` check:
  **likely (lead)**. Read `service/backup.rs:84-113`: the service takes `backupDir` and `systemMessageRemoteId`
  from its parameters and mirrors to that remote; no permission is read in these lines. Not read: `:213-271`, the
  three doors named (ConnectionDetail, JobDetail, Service Run) and what each requires. Bites only where `ADMIN`
  and `ADMIN_BACKUP_DOWNLOAD` are held apart (the seed gives both).

Update: done A1-A14, A16-A19, B1 B2 B3. Running: A15, B4-B11. Wave B to launch: B12-B17.

### B1 checked (Routes; 2 Medium, 3 Low)

- Medium `PATCH /rest/s1/moqui/users/{userId}` changes any account's email past `update#UserAccount`'s guard
  (SEC-ADM-05's fix not on this path): **confirmed (lead)** for the path. Read `moqui.rest.xml:235-241` (the patch
  is `<entity name="users" operation="update"/>`, not the service) and `service/rest.rs:673-693` (for a
  `UserAccount` the secrets are removed and, for a caller not in `ADMIN`, the identity fields; an `ADMIN` keeps
  them, and the call is the entity-auto `update#users`). So `heldBeyond` and the recent sign-in of
  `update#UserAccount` are not asked. Not read: the resource's own authorization; the takeover step.
- Medium `print#ResourceDocument` sends any readable file to a caller-defined printer: **likely (lead)**. Read
  `service/tools.rs:157-180`: `resourceLocation` goes to `resource().get` and its bytes to `print#Document`, with
  no location rule in these lines. Not read: who reaches the REST resource, what a printer row may name.
- REST service calls are never multi calls (`rest.rs:613`, `call.rs:185-187`): the `_isMulti` override is a
  screen-transition matter only. The REST wiki services are ADMIN-only reads.

### B2 checked (Admin; 2 Medium, 5 Low)

- Medium `ADMIN_CONNECTION_MANAGE` repoints the `SYSTEM` mail relay and receives reset mail: **likely (lead)**.
  Read `ConfigurationConnections.js:363-403`: an endpoint change clears the stored secrets and disables the
  connection until a test passes, which holds as designed, and the holder supplies their own server and
  credentials, so the test passes. The reach past the permission (reset mail of an account holding more) is the
  reviewer's trace of `UserServices.xml:453-523`, not read by the lead.
- Medium a relay's `webBaseUrl` changed with no test: **likely (lead)**. Read `:883-889`: `webBaseUrl` is a
  plain audited field, not marked `endpoint` or `retest`. Not read: `implementation.rs:101-103`, `:602-603`.
- B2 note for the `_isMulti` finding: a shortcut with an explicit `in-map` is silently not called when
  `_isMulti=true` is posted (map lacks). No administration transition is affected by the override.

## Wave A complete (A1-A19). Running: B4-B11. Wave B to launch: B12-B17.

### A15 checked (Git; 1 High, 7 Low, 2 Info)

- High runner symlink, traced to the readers (the same weakness as A4's; one entry): **confirmed (lead)** for a
  report. Besides the runner lines read for A4, read `ci/artifact.rs:248-249` (the upload is stored as a blob as
  sent) and `ci/service/mod.rs:152-162` (`readable_with`: anyone with `view` on the repository reads a run that
  is not hidden). Holds only in `--step-user` mode, where the runner is root and steps are another user. Not
  read: the artifact path, the token file's location.

## Recording

Writers (WRITER-BRIEF.md) draft one fragment per area in `round3/register/<AREA>.md` and edit that area's map
file; the lead merges fragments into the three register files. Areas whose units are all in: MAIL (A5 A6),
FIL (A7 A8), COM (A9 A10 A11), CLU (A12 A13), GIT (A14 A15 + A4's runner/archive items), AI (A16-A19),
WEB (A1 A2). Later, after wave B: RTE (A1 routes items, A4 body limits, B1), ADM (A2 admin items, B2, B3),
OUT (A3, B12), SCR (A4, B6 B8 B9), TLS (B3 backups, B4-B8), DAT (B10-B12), CLI (B13-B15), DEV (B16 B17).
Area assignment of cross-unit findings: A2's `_isMulti` High -> RTE (framework mechanism); A2's SSO Lows -> WEB;
A3 ACME and OAuth-provider Mediums -> OUT; A4 wiki High -> SCR; A4 multipart Medium -> RTE; A8 -> FIL; A7 -> FIL.
Writers launched: (none yet)

Owner's instruction (2026-11-17, during wave B): update files as you go, save and commit batches. So: merge each
batch of fragments into the register and commit (docs only; on master, as the earlier review commits are; no push).
Writers launched: MAIL FIL COM CLU GIT AI WEB (first batch). When all seven are back: merge, recount, commit.

Committed 765a6d5b2: the register's round-3 status paragraph and Method step 7 (so the owner sees a change).
Update: wave B done B1 B2 B3 B5. Running: B4 B6-B12, and writers MAIL FIL COM CLU GIT AI WEB. To launch: B13-B17.

### B5 checked (Tools; 2 Medium, 2 Low, 1 Info)

- Medium a database job runs the SQL its statement rows hold, and the generic tools write those rows:
  **confirmed (lead)** for the run. Read `jobs.rs:641-642` (`statementText` of the row is run) and `:852-858`
  (`conn.execute(sql, &[])`); `sensitive.rs:46-119` has no job or statement entity in any list. Not read:
  `call.rs:1534`, and a generic write was not driven.
- Medium an ETL entity source answers encrypted fields in clear: **likely (lead)**, with a caveat. Read
  `etl/source.rs:255-268`: a row's fields are filtered by `access::is_secret_field(name)` and the source's own
  `secrets` list, so a filter exists; the reviewer's claim is that an `encrypt="true"` field whose name is not a
  secret name (`secretValue`, `targetToken`, `accessToken`, `apiKey`, `privateKeyPem`) passes it. Not read:
  `access.rs` (what the name rule and `secrets` cover), `transform.rs:348-369`, `service.rs:764-767`.

Merged and committed: WEB (SEC-WEB-81..86, 6 Low) with the Web map. Merge tool: `round3/merge_fragment.py AREA`
(table rows, High/Medium/Low entries, Found sound; prints COVERAGE, which the lead puts in the Coverage table at
the end from each fragment's `## COVERAGE`). Counts table and status paragraph: recount at the end of each wave.
WEB writer left for the RTE and ADM writers: a list of Routes-map and Admin-map items from A1 and A2 (in the
reports' own sections; the RTE writer gets A1, A2, A4, A10's Routes:22 item, B1; the ADM writer gets A2, B2, B3).

Update: wave B done B1-B5. Running: B6-B13; writers MAIL FIL COM CLU GIT AI. To launch: B14-B17.

### B4 checked (Tools; 1 High, 4 Medium, 4 Low)

- High Data Load `storeSelected` writes any field of any entity from a posted `rowOps`: **confirmed (lead)** for
  the transition. Read `Tools/Data/Load.xml:100-123`: each `rowOps` item is base64url JSON naming `entity`, `pk`
  and `field`/`value` or `createValues`, and is written with `ec.entity.makeValue(...).setFields(...)` then
  `createOrUpdate()` or `create()`; no restricted-entity test in the script. Not read: whether the entity facade
  itself refuses a restricted entity for a script write (the reviewer says not), the screen's authorization, the
  take-over step.
- Medium Data Load's check answers stored values before the restricted refusal: **confirmed (lead)** for the
  order. Read `load_feed/loader.rs:431-436`: `store_record` returns `check_record` when checking, before
  `refuse_restricted`. Not read: `check.rs:410-418` (`dbValue`), decryption.
- Medium Service Run reaches entity-auto services of refused entities: **confirmed (lead)** for the rule. Read
  `service/call.rs:1529-1538`: `run_entity` refuses only `is_audit_entity`; the identity, host-config and
  service-written lists (SEC-TLS-02, SEC-TLS-11) are not asked there. Not read: `ServiceRun.xml:25` and whether
  another gate stands in front for a Service Run call.
- Medium read-only SQL on the embedded cluster as bootstrap superuser, and Medium a Tools data load sets a
  password hash (`script/host/tools.rs:1868`, `loader.rs:468-471`): left as reported (likely); not read.

Merged and committed: CLU (81-95), FIL (81-98), MAIL (81-97), each with its map. Writers still out: COM GIT AI.
Update: wave B done B1-B6. Running: B7-B15. To launch: B16 B17.
Items writers left for other maps (give to the later writers): Routes map: the gRPC listener's defaults and
timeouts (A13/SEC-CLU-88). Cluster-Edge map: line 55 DKIM sentence and "Limits per pairing" (from A5; needs a
small follow-up edit by the lead or a later writer). Outbound map lines 41 and 79 (A6 answers; OUT writer).
SEC-CLU-02's fix line in the Low file says "rows and bytes"; SEC-CLU-92 says count only (leave the old line, the
new entry names it).

### B6 checked (Tools/Scripts; 1 High, 2 Medium, 2 Low)

- High a dataset's field lookup reads any entity and field with authorization off: **confirmed (lead)** for the
  engine. Read `moqui-report/src/lib.rs:1466-1516`: `lookup` comes from the field's config (`entityName`,
  `keyField`, `displayField`, `conditions`), the find runs on that entity with `use_cache(true)` and
  `limit(1000)` inside `ec.disable_authz()`, and the key and display values go into the field's `mappings`. Read
  `mr-boss/data/BossSetupData.xml:2624-2629`: `BOSS_INSIGHTS_DATA` is allowed all of `org.moqui.report.dataset`.
  Not read: `definitions.rs:407-597` (that save checks nothing of `lookup`), whether an encrypted or password
  field comes back usable, the steward's full path in mr-boss.
- Medium a schedule's transfer hands over referenced definitions of any type: **confirmed (lead)** for the walk.
  Read `delivery.rs:2027-2062`: every definition reached through `REFERENCE` rows that the leaving owner owns is
  re-owned, with no test of its type. Not read: `transfer#AlertRuleOwner`'s pause, `alert.rs:1440-1452`.
- Medium a dataset's `serviceName` and `rowFilterService` called for each viewer: left as reported (likely).

Merged and committed: GIT (81-97; SEC-GIT-81 High). Writers still out: COM AI.
GIT writer noted: the Git map's line 13 still says an SSH push has no limits, against its own "Push mirror
transport" section (SEC-GIT-06 fixed) — fix when finishing. Stale code comment `ci/service/mod.rs:18-19` (not ours
to change in a record-only round).
Running: B7-B15. To launch when slots free: B16 B17, then writers for RTE ADM OUT SCR TLS DAT CLI DEV.

## 2026-11-18: after the limit and the upstream merge

The 5-hour limit stopped the run on 2026-11-17 near midnight. The owner then merged other work upstream; the merge
`40c0b234e` (conflicts in seven maps: upstream renamed every setting to its conf selector) is committed, with the
AI and COM batches (`94faee501`; the maps were committed by the owner in `ae4185abb`) and the method note on which
commit each unit read (`b248ef77c`). Round-3 register entries keep the old setting names as read; the maps use
selectors. BRIEF.md now names the merged commits.
Reports complete before the limit (hand-back lost): B7 B8 B9 B11. Lost, relaunch: B12 B13 B14 B15. Not started: B16 B17.

### Wave B checks, 2026-11-18 (read at f6a7de2f9, the commit B1-B11 read)

- A4 + B9 High, wiki page of a fancy type runs as server script: **confirmed (lead)**, one entry (SCR). Besides the
  A4 lines: `MoquiDefaultConf.xml:1034-1035`, `:1043-1044` (`fancy` -> class `fancy`, `html.fancy` -> `fancy-html`,
  `md.fancy` and `markdown.fancy` -> `markdown-fancy`, "a trusted fancy template"), `script/template.rs:343-353`
  (`fancy` and `fancy-html` are `FancyRenderer`, the live one) and `:451-461` (`renderer_for` takes the longest
  registered extension the location's file name ends with, so the stored name alone decides). `update#WikiPage`
  (`WikiServices.xml:607-640`) checks `pageName` and nothing of `wikiType`. Not read: the space editor check.
- B9 Medium `wikiType` joined into the page's location: **likely (lead)**. `WikiServices.xml:205` builds
  `${dirLocation}/${name}.${wikiType}`; `context/resource.rs:1093` joins a component location's rest with
  `root.join(relative)` and `:542-547` writes after `create_dir_all(parent)`, which makes the missing directory a
  `..` then climbs out of. Not read: `file` and `runtime` paths, `dbresource`, `git`.
- B9 Medium template-literal recursion in the tokenizer: **likely (lead)**. `script/template.rs:827-834`: inside a
  template literal a `${` calls `scan` again, with no depth count in these lines. Not run.
- B9 Medium promise jobs left in a locked render's sandbox: **likely (lead)**. `oxide/templates.rs:345-366` calls
  the function and turns the result to text; nothing in these lines runs or drops queued jobs. Not read: the
  sandbox's job queue elsewhere.
- B10 Medium Marble names any document type: **likely (lead)**. mr-marble `QuickSearch.xml:41-46` calls
  `search#MantleFiltered` with `in-map="context"`, so a request's `documentType` reaches it; mr-mantle
  `GeneralServices.xml:238-260` sets an organization filter set only for no type, `MantleParty` or
  `MantleProduct`. Not read: whether `ec.search` applies a document's entity authorization (`search.rs:143`).
- B10 Medium universal search counts what it hides: **likely (lead)**. `UniversalSearchServices.xml:257-259`
  (`total = page.total` from the index) and `:378-380` (only live types reset the total to the shown rows).
- B11 Medium load flags: **confirmed (lead)** for the order. `script/host/tools.rs:1886-1889` sets the facade's
  ECA, audit and feed flags from the request and `:1919-1921` restores the values read before, so of two loads that
  overlap the later restore can leave them off. Not read: that the facade's flags are process-wide.
- B11 Mediums on Data Load are the same as B4's (`storeSelected`, the check): one entry each (TLS), citing both.
  Severity of `storeSelected`: **High (lead)**, as SEC-TLS-02 was: the restricted lists exist to refuse these rows
  "an ADMIN's included", and they include the hosted-instance rows (host command execution) and `UserAccount`'s
  password fields.
- B8 Medium co-edit markdown recursion: **likely (lead)**. `moqui-collab/src/markdown.rs:572-590`
  (`render_blocks_in` recurses into children with no depth parameter). B8 Medium room scope: left as reported.
  B8 Medium huge `clear` edit: left as reported. B7 Medium steward rewrites a DataDocument: left as reported.

## Recording, second batch: areas and what each writer takes

- RTE (Routes map): A1's non-multipart body Low; A2's `_isMulti` High (the framework mechanism, shown on
  mr-marble's My Account; likely (lead)); A4's multipart Medium; B1 except its `PATCH users` Medium; B11's `//`
  search-path miss map Low; the Routes-map items other writers left (A1, A2, A10's `Routes:22`, A13's gRPC
  listener defaults).
- ADM (Admin map): B1's `PATCH /rest/s1/moqui/users/{userId}` Medium (names SEC-ADM-05; confirmed (lead)); B2; B3;
  A2's Admin-map items.
- SCR (Scripts map): A4 except its CI runner and multipart items; B9; the CSV items of B8 (the two formula-injection
  Lows) and the Scripts-map items of B6 and B8.
- TLS (Tools map): B3's backup items (Medium and Lows); B4; B5; B6; B7; B8 except its two CSV Lows; B11's two Data
  Load items, merged with B4's.
- DAT, OUT, CLI, DEV: after B12-B17.

Merged and committed: RTE (89605e649), SCR and ADM (9cd104fc5; SEC-SCR-82's stack sizes corrected by the lead:
a request worker 8 MiB, a service or job worker 2 MiB in release, `service/pool.rs:60`).

### B13 checked (Clients; read at b248ef77c)

- Medium one server's page queues chat sends that another account's page sends: **likely (lead)**.
  `moqui-client-tauri/src/lib.rs:61-62`: every server's pages are on one origin, `APP_ORIGIN`
  `http://moqui-app.localhost`; `scheme.rs:206-213` keeps the server's pages off the shell origin only.
  `WebrootChat.js:571-590` (`importOutbox`) reads the localStorage key `chat.outboxKey()` and hands each item to the
  host's `chat-send`, which sends as the account whose window it is. Not read: `outboxKey()`'s prefix, the host
  outbox, whether a hostile server's page can write another account's key (the reviewer says the prefix is the
  page's own choice).

B12 (Data/Outbound; 4 Low, 1 Info): nothing High or Medium. It settles B4's Medium on read-only SQL on the embedded
cluster: the cluster's only role is the bootstrap superuser `postgres` (`embedded.rs:742`, `entity_facade.rs:93`),
the connection of the Tools SQL runner, grid SQL and ETL SQL sources, and a read-only run only sets `SET TRANSACTION
READ ONLY` (`driver.rs:206-208`). The TLS entry for it cites B12 as the second reading (lead to add if the TLS writer
did not).
DAT writer: B10, B11 (except its two Data Load Mediums and its `//` miss-map Low, recorded as TLS and SEC-RTE-88),
B12's Data-map items and its weaknesses on database TLS, server messages and error text. B12's trunk credential
Low goes to COM? No: keep it in DAT's fragment? It is the SIP trunk (Comms map); give it to the OUT writer with
the other outbound credential items.
OUT writer (after B17): A3, B12's TLS-to-database and trunk items for the Outbound map, B17's download items.

### B14 checked (Clients; read at b248ef77c)

- Medium rich text keeps any image source, so a same-site image runs a GET with the reader's session: **likely
  (lead)**. `moqui-lib/src/safe_html.rs:30-37`: the rich-text cleaner is ammonia's default builder plus three span
  attributes (only the chat cleaner, below it, narrows images, SEC-COM-02); `screen/render.rs:2770-2781`: a GET to
  a transition that runs actions is refused only when `web::started_by_another_site`, which a same-origin image
  request is not; mr-boss `Shared/Chatter.qvue:302` renders a stored body with `v-html`. Not read: ammonia's
  default URL rule for a relative `src` (the reviewer says relative passes), the transitions named.
- B14's item 13 (a server's service worker on the shared app origin; "High if it holds, to check") and B13's
  Medium (the shared outbox) are one cause, every server's pages on one origin: one CLI entry, Medium, the outbox
  part likely (lead), the worker part to check (High if CEF runs a worker there).

### B17 checked (Dev/Process; read at b248ef77c)

- Medium the CI runner's default work directory is a fixed name in the shared temp directory: **likely (lead)**.
  `moqui-host/src/ci_run.rs:271` (`--work` defaults to `std::env::temp_dir().join("moqui-ci")`), `:286-288` (each
  job's directory is `work.join(job)`, removed then remade), `ci/runner/mod.rs:607` (`create_dir_all` of the
  workspace, with the umask), `:661-664` (the job's secrets go into the steps' environment). Not read: whether the
  runner checks the owner or mode of `work` (the reviewer says not); not run. Area GIT (the runner): the OUT writer
  writes it as a separate fragment `register/GIT2.md`, id SEC-GIT-98.
OUT writer: A3; B12's SIP trunk credential Low and its Outbound-map items; B17's download, `moq`, OpenSearch child,
temp file and podman items, and the Process-map items. DEV writer (after B16): B16; B17's test client, ready file
and profile items and its Dev-map items.

### B15 checked (Clients/SSH; read at b248ef77c)

- Medium a bracketed paste kept in memory with no cap: **confirmed (lead)**. `moqui-tui/src/decode.rs:91-104`:
  inside a paste every read is appended to `paste` and the whole buffer is searched again for the end marker;
  `:72-76` no deadline applies inside a paste. Not read: the input channel's bound (`term/apps.rs:304`, `:392`).
- Medium the browser terminal's 500x500 clamp is passed by a window size in the input bytes: **confirmed (lead)**.
  `decode.rs:300-305` turns `ESC[8;rows;cols t` into `Decoded::Resize` with the numbers as parsed (`u16`, so up to
  65,535), and `ui/session_loop.rs:240-257` resizes the session and the screen with no clamp. The frame cost is as
  SEC-FIL-81 (likely).
- B15's other two Mediums (a workbook's frozen-row count, a Windows download name): left as reported (likely).
CLI writer: B13, B14, B15. B15's two confirmed Mediums are reachable through SSH and the browser terminal: write
them as a second fragment `register/FIL2.md`, ids SEC-FIL-99 and -100, SSH map items in `Attack-Surface-SSH.md`.

Merged and committed: TLS (03a8666ea; SEC-TLS-86 cites B12), DEV (46b8ea150), DAT (c3051078c).
C3 (PASS Shop; 1 Low, 3 Info): nothing High or Medium. Worth telling the owner as a working bug, not a weakness:
adding a card and every download link end in a framework refusal (`/PaymentMethods/relay` has no route;
`PaymentMethods/return?setup=` and `Downloads/file?grant=` are refused for URL parameters; the provider's return is
a cross-site GET, refused). C3 leaves a lead for C9: `Registration?token=` keeps a URL capability in the session.
C1 (PASS frontend; 1 Low, 4 Info): nothing High or Medium; the HTML sweep of these apps is clean. Its Low (a member
bio's relative `<img src>` runs GET writes as same-origin, a gap in SEC-PSF-02's fix) has the same framework cause
as B14's rich-text Medium (same-origin GETs pass SEC-WEB-04's rule; ammonia keeps relative image sources): the PSF
writer cites the CLI entry. Working bug for the owner: PASS Login's `startSso` and Settings' `joinSite` are refused
by `View.save` as unknown form actions, so neither is reachable.

Merged and committed: OUT + GIT2 (cb4a50c7e), CLI + FIL2 (88d655180), SSH map stale lines (c9dae3c95).
Wave B fully recorded. Merge tool takes FILE:AREA for a second fragment.

### C5 checked (Forum; read at mr-mantle 5f5cd403)

- High a display name that holds a member's address is taken as the sender of a mailed post: **likely (lead)**.
  `moqui-mail/src/inbound.rs:1165-1169` keeps the first From mailbox as `address_text`, which `:1205-1213` writes
  as `"<name>" <address>` when the name holds `<`, `>`, `@` and the like, so the name's text stays in `from`;
  mr-mantle `Forum.js:5035-5040` (`bareAddress`) takes the first `<...@...>` anywhere in that text, which for
  `"Bob <member@gmail.com>" <attacker@gmail.com>` is the member's; `:5266` uses it as the sender; `:5176-5186` holds
  a message to DMARC only by comparing `header.from` with that sender's domain, which an attacker with any mailbox
  at the same domain (gmail.com) passes. Not read: how `mail_parser` decodes a quoted or encoded name; where
  `domain` in `:5183` is set.
- C5's Medium (a site owner routes another account's hosted mailbox): left as reported (likely).

### C4 checked (PASS authority, Forum; mr-mantle 5f5cd403)

- Medium a site owner's content rule turns every private message into a review item staff read: **confirmed
  (lead)** for the path. `ForumCore.js:1656-1663`: the rule gate answers `flag: flag || (!!g.isPrivate && approve)`,
  so a private message under a rule that approves is flagged; `Forum.js:1509-1517` files a flagged post with
  `review(..., 'post', postId, 1, 'rule')`. Not read: `ForumModeration.js:279-326`, `:2143-2178` (what the review item
  shows with it).
- Medium a site owner's `export-site` includes private groups' and repositories' topics: **likely (lead)**.
  `ForumOperations.js:264-269` (`topicFind`: every `category` topic of the site) and `:521-524` (`exportTopic`
  checks only the site and the kind); no visibility test in these lines. Not read: how a private Smithy group's
  topics are marked.
- C4's route-domain Medium is C5's: one entry. C4's revision-compare Low is C2's: one entry.
- `handle#Call` lead settled: only the gRPC listener (after the secret) and the edge link set `clientVerified`.

### C6 checked (Smithy; mr-mantle 5f5cd403, mr-moqui 9cd104fc5) — the most serious finding of the round so far

- High (reviewer; "you may judge it Critical") the release write location is the caller's own preference
  `mantle.content.root`: **likely (lead), severity High, Critical where a self-registered account can sign in to
  the server's web**. Read:
  - `webroot/screen/webroot/apps.xml:15-28`: `apps.xml` is `require-authentication="false"`, and its
    `setPreference` transition checks only `ec.user.userId` before `ec.user.setPreference(preferenceKey, value)`.
  - `crates/moqui-core/src/user/preference.rs:130-155` (`set_preference`): any key, refused only for an appearance key
    a theme locks; `:55-72` (`get_preference_for`): a process property of the key's name wins, else the user's row,
    else a group's. No conf sets `mantle.content.root` (mr-mantle `MoquiConf.xml:4-8` only names it).
  - mr-mantle `work/ProjectServices.xml:1804-1806` (`store#ReleaseNotes`): with no stored notes the location is
    `<root>/work/<workEffortId>/release-notes.md` and `putText(notesText)` writes the caller's text there;
    `smithy/SmithySite.js:826-830` calls it when a release is stored with `notes`; `:906-910` (`assetRoot`) and
    `:1077-1078` put release files under the same root.
  - `crates/moqui-core/src/context/resource.rs:1056-1080`: `file_ref`, `runtime_ref` and `component_ref` all
    `strip_hash(location)`, so a root of `component://mr-mantle/service/mantle/smithy/SmithyCore.js#` makes the
    location the script itself; `:1008-1019` (`writable_path`) writes `file`, `runtime` and `component` locations.
  So a signed-in user who may store a release with notes overwrites a server script with text of their own: code
  execution when it loads. Not read: `storeRelease`'s own caller check (the reviewer: a Maintainer, which a
  self-registered account is of its own repository); whether a PASS public account can sign in on the server's web
  to reach `/apps/setPreference` (or any other path that sets a preference); `git://` roots
  (`moqui-git/src/lib.rs:1829-1837`). 37 files in mr-mantle and mr-boss services read `mantle.content.root` (44
  uses): the cause is the preference as a write root, not Smithy alone. Area: PFS (Smithy) entry, and the cause
  named for the framework (the user-settable preference read as a server write location).
C7 (PASS sites and themes; 1 Low, 3 Info): nothing High or Medium; no cross-site path. Its Low says SEC-PSS-62's
fix does not hold (a `<meta>` with `charset` or `itemprop` passes, and `referrerpolicy` is not denied) and SEC-SCR-91's
evidence is stale. Working bug for the owner: `/trk/*` is refused on a site host under `framework-routes="refuse"`,
so tracking links break with the example conf.

### C8 checked (PASS Shop services; mr-mantle 5f5cd403)

- Medium a promo code applied by its record id: **confirmed (lead)** for the match. `order/ShopCart.js:544-556`
  (`storeCodeOf`): a shopper's text is matched as `promoCode` (ignoring case) and also as `promoCodeId`, and the only
  filter is the code's store; no test of whether customers may enter it in these lines. `:430-435` answers the code's
  text. Not read: how ids are sequenced on a deployment.
- Medium a product content row's location is read and published: **confirmed (lead)** for the read.
  `product/ShopCatalog.js:250-260`: `ec.resource.getLocationText(row.contentLocation, false)` for the shop's name and
  description rows, whatever the location. Not read: who writes `ProductContent.contentLocation` (the store editor,
  per the reviewer), mr-marble's `downloadContent`.
- Medium a delegated integration administrator reaches another organization's gateway: **likely (lead)**.
  `account/GatewayConnections.js:303-310` (`listKeys`): with no `organizationPartyId` it lists every gateway
  config (500); with one it checks `scopeIds()`. Not read: the per-connection read, change and test checks.
C wave complete (C1-C9). PSS writer: C3's Mantle items (`getCheckoutPaymentForm`), C7 (except its Low and Info
taken by the PSF writer), C8, C9.

### D3 checked (People payroll; mr-mantle 5f5cd403)

- Medium a payroll approver decides one run or configuration with another request's approval: **confirmed
  (lead)**. `humanres/Approvals.js:1288-1301` (`recordDecision`): with a `peopleApprovalId` the approval is that row,
  checked only against `approvalKindEnumId`; `:1302-1330` runs the self-approval and approver checks against that
  approval's own source, and never compares its `sourceId` with the caller's `sourceId`. `PayrollRuns.js:1550-1574`
  (`decideRun`) passes the caller's `peopleApprovalId` with the run it was handed and, when the decision completes,
  approves that run. So an approver of run X approves run Y, their own pay included. Not read: `decidePublication`
  (`PayrollConfiguration.js:1015-1027`), the D4 callers `Training.js:953` and `Reviews.js:1335` (same pattern, per D3).
D4 (People time and leave; 4 Low): nothing High or Medium.

Merged and committed: PFS (fa3b6a883; SEC-PFS-82 the content-root write, SEC-PFS-81 the display-name sender).

### D1 checked (BOSS access model; mr-moqui c3051078c)

- Medium a folder share link makes the server build the whole folder's zip in memory on each download:
  **confirmed (lead)**. `FileServices.xml:2852-2867`: a folder is walked to 20,000 entries and 32 levels and
  written by `ec.resource.writeZip`; `script/host/files.rs:851-895` (`files_write_zip`) reads each file whole and
  writes into a `Cursor<Vec<u8>>`, with no byte limit, before the result is written to `runtime://tmp`. Not read:
  the share route's own limits beyond SEC-FIL-05's token count.
- D1's SEC-RTE-81 survey: eight whole-context shortcuts in mr-boss (Commons/Settings/Account.xml 2,
  Comms/Moderation/Review.xml 2, template/ContactRecord.xml 4); none is affected.

### D7 checked (Projects and Comms; mr-boss 4c8d1e6d) — area BOS

- Medium recipient search lists every account's name and address: **confirmed (lead)**.
  `comms/ComposeServices.xml:443-445`: `UserAccount` by username, name or address, any account with an address,
  `.disableAuthz()`, no organization condition.
- Medium an internal message reaches any party by a `party:<id>` chip: **confirmed (lead)** for the check.
  `ComposeServices.xml:698-702` (`visibleParty` tests only that the party is not another user's private contact)
  and `:753-758` (a `party:` value passing it becomes a recipient). Not read: `create#Message` (`:1206-1243`).
- Medium a Projects manager reads another organization's sales orders to a shared customer: **confirmed (lead)**
  for the find. `projects/BillingServices.xml:1420-1429`: after `get#ProjectAccess` `canManage`, `OrderPart` rows of
  the project's customers are read inside `disableAuthz()` with no vendor or organization condition. Not read: the
  `link#OrderLine` -> `get#OrderDetail` path (`:1597-1676`).
- Medium the contact card gives any party's name and addresses by id: **confirmed (lead)**.
  `comms/InboxServices.xml:1103-1112`: `PartyDetail` by the request's `partyId` with `disableAuthz()`, only another
  user's private contact refused.
- D7's other three Mediums (milestone files, timesheet approver policy "any", rates with no organization): left as
  reported.

Merged and committed: PSF (53822a86c; the duplicate local-mode download item joined into SEC-PFS-87, which now cites
C1; PSA's two found-sound items added by hand, no PSA entry).

### D6 checked (Mantle accounting; mr-mantle 5f5cd403) — area BOS

- High (reviewer) any party related to the organization counts as its customer or supplier, so AR, AP and treasury
  users read and change employees' identification numbers and payroll bank accounts: **confirmed (lead)** for the
  scope test and the identification read and write; severity High. `account/CustomerFinanceServices.xml:76-90`: with
  no invoice, order or supplier profile, any `PartyRelationship` in either direction between the organization and
  the party passes the scope (an employment is one); `:270-277` reads every `PartyIdentification` of the party with
  authorization off when `canEditIdentifications`; `:318-322` creates or updates one from the request with
  authorization off. `party/SupplierServices.xml:222-232` reads them the same way for a supplier. Not read: the
  relationship types (none is filtered here), the payment method (bank account) write, the rollup path across
  organizations, and which permission gives `canEditIdentifications`.
- D6's three Mediums (the payroll mark skipped in three places; chart accounts other organizations post to):
  left as reported.

Merged and committed: PSS (363658868). Waves A, B, C fully recorded.

### D2 checked (BOSS Admin and Commons) — area BOS

- Medium an access administrator of one organization gives app administrator bundles that carry
  `*_ALL_ORGANIZATIONS`: **likely (lead)**. `admin/Access.js:106-108` (`delegable`): a bundle may be given when it
  names no `delegablePermissionId` (or the actor holds it) and is not a privileged group's (or the actor is in it);
  `:828-862` (`applyGrants`) adds each permission of the preview. Not read: the bundles' rows in
  `BossSetupData.xml:5320`, `:5325` (that they name no delegable permission and are not privileged).
- Medium a member-restricted Knowledge page read and written by naming its file with its extension: **likely
  (lead)**. mr-boss `commons/KnowledgeServices.xml:74-81`: the page's access is asked by `wikiPageId` when the
  path resolved to one, else by the space alone. Not read: that a path with the extension resolves to no
  `wikiPageId` (`WikiServices.xml:196-198`).
- D2's other five Mediums (palette id lookup, Chatter titles of any entity, an invitee's address through .ics,
  contact administrator staff relationships, a drive mirror's token to a new URL): left as reported.

### D5 checked (BOSS Accounting banking; mr-mantle 5f5cd403) — area BOS

- High a treasury user's NACHA return import declines or changes any organization's payment: **confirmed (lead)**.
  `account/PaymentRuns.js:780-788` (`importReturn`) calls `import#NachaReturn` with the run's payment method and the
  uploaded text, `.disableAuthz()`; `ext/account/NachaServices.xml:555-560` takes each entry's `paymentId` from the
  file, and `:606-628`, `:640-646` find that `Payment` by id alone and update it to `PmntDeclined` (a return) or
  `PmntAuthorized` (a correction), with no test of the run, the bank account or the organization. SEC-BAP-08's fix
  did not reach it. Not read: the unapply and reversal the reviewer names past the status change.
- D5's Medium (the recurring invoice template choice lists payroll-origin invoices) is the same as one of D6's
  three payroll-mark Mediums (`RecurringInvoices.js`): the BOS writer joins them.
D10 (Warehouse; 4 Low, 2 Info): nothing High or Medium; the Handheld is a personal-session mount, no device group.
BOS writer: D1-D7. BAP writer (after D8-D15, and after the BOS writer, since both edit the Apps-BOSS map): D8-D15.

### D8 checked (Customer Service; mr-mantle 5f5cd403) — area BAP

- High a queue's acknowledgement text block runs as server script for each new mailed case: **likely (lead)**.
  `request/RequestServices.xml:1376-1388` (`send#IntakeConfirmation`): the block's `bodyHtml` is passed to
  `ec.resource.expand(...)`, which `crates/moqui-core/src/script/oxide/resource.rs:228-240` runs as a script
  template when the text holds `$`; `request/Channels.js:196-202` lets a policy editor name any existing
  `EmailTextBlock` as a route's `ackTextBlockId`, and `:582-594` sends it for each new case. Not read: who may write
  an `EmailTextBlock`'s `bodyHtml` (the reviewer: not held by SEC-SCR-06's rule), and whether the intake runs with
  authorization off. Same class as SEC-SCR-05 (record text expanded as script), High as that was.
- D8's Mediums (a forged From joins another customer's case; ChannelSessions lists every customer's sessions; a
  Customer Service administrator with no active organization reads every organization's cases; a knowledge space's
  `publicPageUrl` run as script): left as reported. D8 leaves a lead: mr-marble's wiki expands `publicPageUrl` as
  script for every viewer (`wiki.xml:214`); record it in the BAP fragment as an Info to check.
D9 (Marketing): one Medium (an audience editor reads another organization's party's address through a list,
reported, confirmed path), and a High that is SEC-PFS-82's cause at two more write sites (campaign and send file
uploads under the uploader's `mantle.content.root`, `CampaignServices.xml:663-664`, `CampaignSendServices.xml:690-691`):
the BAP writer makes one High entry for the BOSS write sites of that cause found in wave D, naming SEC-PFS-82, status
likely. Working bug for the owner: every text-send test is refused (the test list takes email addresses only).

### D12 checked (Products; mr-mantle 5f5cd403) — area BAP

- High a store manager's promotion description runs as server script on every cart of the store: **confirmed
  (lead)** for the expansion. `product/PromotionServices.xml:506`, `:621`, `:705`: the three seeded promotion rules
  write each discount line's `itemDescription` as `ec.resource.expand(itemDescription, '')`, so `${...}` in the
  promotion's description runs. Not read: `StorePromotions.js:413-416` (the description written from a
  `COMMERCE_PROMOTION_EDIT` holder's input) and whether the rule runs with authorization off. Same class as
  SEC-SCR-05 and SEC-SCR-06, and the D8 High; the BAP writer may make one entry of the class with both places,
  or two, as is clearest (two, since the writers and permissions differ).
- D12's Medium (a supplier-price row names any quote line as its source): left as reported.
D11 (Manufacturing, Maintenance; 1 Medium reported, 2 Low): its Medium is the shared Chatter and RecordFiles panels
mounted under app roots with no host check (Manufacturing and, by D11, eight more roots).
D13 (credit, refunds, returns; 3 Medium reported, 5 Low, 3 Info). Join for the BAP writer: D13's Medium on a
receiver adding any order's line to an approved return and D10's Low on a return line naming any order line are one
weakness (`add#OrderItemToReturn`, `ReturnServices.xml:371-400`): one Medium entry citing both. D3's approval-id
pattern is not in Sales, Purchasing, order changes, returns or credit.

### D14 checked (Insights, panels; mr-boss 4c8d1e6d, mr-mantle 5f5cd403) — area BAP

- High any staff user writes an uploaded file where their own preference points: **confirmed (lead)** for the
  location. mr-boss `shared/RecordFilesServices.xml:536-546`: a facility file is written by
  `getLocationReference(root + '/facility/<id>/content_<row>/<fileName>').putStream(upload)` with `root` the user's
  `mantle.content.large.root`; mr-mantle `work/WorkEffortServices.xml:1066-1075`: a task file's root is the user's
  `mantle.content.root` (a text file name) or `mantle.content.large.root`. With the resource layer's `#` stripping
  (see C6 checked) the upload's bytes replace the file the root names. Reached by any `BOSS_USERS` member through
  the record files panel (`/qapps/Commons/RecordFiles/upload`) on a record of their own. One BAP High entry for the
  BOSS write sites of SEC-PFS-82's cause: D14's (panel uploads, both preference keys) and D9's (campaign and send
  uploads), status confirmed (lead), naming SEC-PFS-82, and saying the second key `mantle.content.large.root` is a
  root too.
- D14's two Mediums (the Chatter timeline's audited values; the panels' update check passed by every root user):
  left as reported. D14 says self-service users reach what Commons users reach through the panels.
D15 (integrations; 1 Medium reported, 4 Low, 3 Info). Joins for the BAP writer: D15's shipping-gateway Low and D10's
are one entry; D15's label-preview Info and D10's are one entry; D15's Positive Pay line-break Low is in D5's BOS entry
(names in NACHA and Positive Pay records): the BAP writer does not repeat it.
All 60 units reported. BAP writer starts after the BOS writer (both edit Attack-Surface-Apps-BOSS.md).
