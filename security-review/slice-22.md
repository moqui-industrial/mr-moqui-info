# Slice 22: the development tools

## Read
Tool calls: 59. Map file written: `docs/security/Attack-Surface-Dev.md` (created).

Read in full or nearly: `runtime/components/components.xml`; `crates/moqui-core/src/context/component.rs` lines 100-212 and 262-330 (discovery, purpose); `moq` archive help and lines 5195-5215; the four dev `component.xml` files; dev-aide `MoquiConf.xml`, `data/DevAideSecurityData.xml`, `screen/devstatic.xml`, `screen/DevAide.xml`, `src/tier.rs`, `src/confine.rs`; the transition lists of `Workspace.xml`, `Settings.xml`, `Home.xml`, `Repositories.xml`, `Tasks.xml`; demo `MoquiConf.xml`, `DemoSecurityData.xml`, `Demo.secas.xml`, `DemoUserData.xml`; `runtime/conf/MoquiDemoConf.xml`; `DevToolsSecurityData.xml`; the `aide` resource of `moqui.rest.xml`.

Sampled: `src/workspace.rs` (context, credentials, `store#Root`), `src/services.rs` (`eval#Condition`, `try#Service`, `try#Snippet`, the sim), `src/entities.rs` (`export#Records`), `src/hosting/connect.rs` (start, finish, the `.env` write), `src/vcs.rs` and `src/repo.rs` (tiers, token helper, URL check), `src/git.rs` (environment, by grep), `src/local_run.rs` (header and outline), `src/agent/mod.rs` (header), `src/notify.rs` (by grep), the tier of every service function by grep across `src/`; `crates/moqui-devkit/src/service.rs` (`allowed`, `choose_source`, `get#Artifact`, `apply#XmlOps`, restart); `http_fixtures.rs`, `mail_capture.rs`, `test_peer.rs` (headers and switches); `load_runner/targets.rs` (policy); `moqui_lib::env::update_dotenv_file`; example `MoquiConf.xml` and `PublicLink.xml` by grep; template by grep.

Not reached: the LSP, the test client, `devtools_cmd`, the remote devtools client (`moqui check`/`refs --server`; `crates/moqui-devkit/src/devtools_remote.rs` does not exist at that path), lint, typegen, the file watcher, the agent tools' bodies (`hosting`, `propose`, `vcs`), `src/hosting/client.rs`, the task sources, how `/devstatic` maps a path to a file, what the sim fences, the example's Rust services and Gallery, fixture users and `ClientFixtures`. The demo lock-down was checked only as rows against the base seed's `ADMIN` rows (by grep), not screen by screen; the tools named in the prompt (Data Export expression, System › Instance, CalcGrid, Assist, BasicComms, mr-boss) were not traced to their screens.

## C. Suspected weaknesses
### C1. export#Records returns any entity's records to every Dev AIDE tier, including the stored tokens get#Credentials keeps for ADMIN  severity: Medium  confidence: likely
Where: runtime/components/dev/dev-aide/src/entities.rs:98-131; runtime/components/dev/dev-aide/data/DevAideSecurityData.xml:29-39
Reached by: a member of DEV_AIDE_EXTENDERS or DEV_AIDE_USERS (not ADMIN) on a dev instance, GET /apps/dev/Workspace/exportRecords with an entity name (read-only transition, URL parameters).
What happens: The service needs only the view tier and finds on whatever entity the request names, with no list of refused entities. The DEV_AIDE_APP group is an inheritable ALWAYS/ALL grant for all three groups, so the find below it is permitted for any entity: UserAccount, UserLoginKey, moqui.dev.DevAideCredential, DevAideServer. get#Credentials and store#Credential deliberately require ADMIN and never return the token; this path goes round that.
Evidence: `let context = Context::of(ec, Tier::View)?; let name = entity_name_in(parameters); ... let mut find = context.facade.find(&name)?;` and `<authz artifactAuthzId="DEV_AIDE_APP_EXTENDERS" userGroupId="DEV_AIDE_EXTENDERS" authzTypeEnumId="AUTHZT_ALWAYS" authzActionEnumId="AUTHZA_ALL"/>`
Not confirmed: whether EntityDataWriter emits `encrypt="true"` fields decrypted; whether MAX_EXPORT or the writer excludes any entity. The extend tier can also read the same rows with try#Snippet, so the fix has to cover both.
Suggested fix: Refuse `moqui.security.*`, `moqui.dev.DevAideCredential`, `DevAideServer` and `DevAideTaskSource` (or any entity with an encrypted field) in export#Records below the full tier with ADMIN, and omit encrypted fields from the text.

### C2. eval#Condition runs a caller-supplied expression at the view tier  severity: Low  confidence: to check
Where: runtime/components/dev/dev-aide/src/services.rs:87-117 and 58-82
Reached by: a holder of DEV_AIDE_VIEW (the read tier, which an API key also has) on a dev instance, POST /apps/dev/Workspace/evalCondition.
What happens: `condition` is placed into `<if condition="...">` (or as a condition element) and run with `run_actions` in the sim. The read tier is described as browse, search and read files, but this is expression evaluation in the server with the user's own grants; what it can reach depends on what the sim fences.
Evidence: `let context = Context::of(ec, Tier::View)?; ... let actions = condition_actions(&condition, &object_in(parameters, "against")); moqui_core::script::check_actions(&actions)?; let answer = in_sim(&context, service.name, "Try a rule's condition", move || { moqui_core::script::run_actions(&actions)`
Not confirmed: what `check_actions` refuses and what `run_in_sim_within` fences (file reads, outbound HTTP, getTool); the view tier's sim runs without the DEV_AIDE_APP frame (`sim_within`), which limits entity reads to the user's own grants. No seed row grants DEV_AIDE_VIEW to a group.
Suggested fix: Require the extend tier for eval#Condition, as try#Snippet does.

### C3. State-changing Dev AIDE transitions have no method attribute, so a parameterless GET runs them  severity: Low  confidence: to check
Where: runtime/components/dev/dev-aide/screen/DevAide/Workspace.xml (transition `restart`, last transition of the file); runtime/components/dev/dev-aide/screen/DevAide/Home.xml:31; runtime/components/dev/dev-aide/screen/DevAide/Repositories.xml:23-28
Reached by: a signed-in ADMIN or DEV_AIDE_USERS member of a dev instance who follows a link to /apps/dev/Workspace/restart (or Home/restart, Repositories/pullAll, Repositories/fetchAll) from another site.
What happens: None of the 117 Workspace transitions, nor those of Home, Repositories, Tasks and Settings, has `method="post"`. By the confirmed rule a transition with no method runs on a GET with no query string, with no session token check, and the cookie is SameSite=Lax. restart#Server reads no parameter, so one cross-site navigation restarts the server; pull#All would pull every repository.
Evidence: `<transition name="restart"><service-call name="org.moqui.dev.DevToolsServices.restart#Server" in-map="true" web-send-json-response="true"/>` and `fn restart_server(_parameters: ..., _facade: ...)`
Not confirmed: whether a transition whose body is a single service-call counts as one that runs actions for the GET rule; whether fetch#All, pull#All and publish#Site need a parameter; no guard for the request method was found in `allowed()` (service.rs:50-66).
Suggested fix: Put `method="post"` on every Dev AIDE transition that is not `read-only`.

### C4. The file deny list covers six runtime names; conf, save, sftp and install are readable at the view tier, and store#Root accepts any other host directory  severity: Low  confidence: confirmed in code
Where: runtime/components/dev/dev-aide/src/confine.rs:28; runtime/components/dev/dev-aide/src/workspace.rs:1238-1259
Reached by: any Dev AIDE tier for reads (GET /apps/dev/Workspace/file, search, files) in a root that contains the runtime; a non-ADMIN full-tier user for store#Root.
What happens: `DENIED_RUNTIME` is `db`, `log`, `txlog`, `tmp`, `.env`, `cert`. A root is the git repository that holds the loaded components, which for this repository contains `runtime/`, so `runtime/conf/*.xml` (datasource passwords, crypt pass), `runtime/save` (database copies), `runtime/sftp` and `.env.*` copies beside `.env` resolve. store#Root checks only the same six names, so `/`, a home directory or `~/.ssh` can be made a root that every tier then reads.
Evidence: `pub const DENIED_RUNTIME: &[&str] = &["db", "log", "txlog", "tmp", ".env", "cert"];` and `for denied in confine::DENIED_RUNTIME { if confine::inside(&location, &runtime.join(denied)) { return Err(...) } }`
Not confirmed: what `runtime/save` and `runtime/sftp` hold on a real instance; whether find#Files and search#Files skip untracked or ignored files; get#File answers a binary file without its text.
Suggested fix: Add `save`, `sftp`, `install`, `opensearch` and `.env*` to the deny list, hide conf files from tiers below full, and limit store#Root to ADMIN or to directories under the runtime and the repositories.

### C5. MailCapture.enable() has no test-run gate, unlike HttpFixtures  severity: Medium  confidence: to check
Where: crates/moqui-core/src/service/mail_capture.rs:176-232; runtime/components/base/framework/conf/MoquiDefaultConf.xml:619
Reached by: any script that can call `ec.factory.getTool('MailCapture')` on any instance purpose, or an operator who sets `mail_capture_sends=true`.
What happens: The tool factory is declared in the default conf and `enable()` sets capture for the whole factory with no check of a test run or of the instance purpose. From then on every send is recorded as sent but kept in memory, and `getMessages()` returns the bodies: password reset links and sign-in codes of any user go to the script instead of the mailbox. HttpFixtures has the gate (`allowed()`, set only by `moqui test`); this tool does not.
Evidence: `"enable" => { capture.set_enabled(Some(true)); Ok(Value::Null) }` and `fn get_instance(&self, _parameters: &[Value]) -> Result<Arc<dyn Tool>, Error> { Ok(Arc::new(MailCaptureTool)) }`
Not confirmed: which script surfaces reach `ec.factory.getTool` for a user who is not already a code author (Dev AIDE try#Snippet on dev does; report, CalcGrid and agent tool scripts were not traced).
Suggested fix: Gate `enable()` and the `mail_capture_sends` property on the same process flag the test runner sets for HttpFixtures.

### C6. The demo lock-down leaves many ADMIN grants and permissions in place that were added after it  severity: Medium  confidence: to check
Where: runtime/components/dev/demo/data/DemoSecurityData.xml:21-59
Reached by: anyone signed in as the shared `john.doe` ADMIN on a public demo server.
What happens: The demo data makes ADMIN view-only on nine artifact groups and ends ten permissions. The base seed also gives ADMIN ALL on DASHBOARDS_APP, CALC_GRID, CALC_GRID_AUTHOR, BASIC_COMMS, four REPORT_* groups, TOOLS_DATABASE_LOAD (`run#LoadWrap`) and AIDE_PROJECTS, and the permissions ADMIN_BACKUP_RUN, ADMIN_BACKUP_DOWNLOAD, ADMIN_CONNECTION_MANAGE, ADMIN_TRANSFER_RUN, ADMIN_SETTINGS_MANAGE, ADMIN_IDENTITY_MANAGE, ADMIN_ACCESS_MANAGE, AgentAdmin, AgentSkillAuthor, GIT_CI_ADMIN, ChatBridgeAdmin, VoiceAdmin, MONITOR_EVAL_RUN, MONITOR_REPLAY, REST_SCHEMA, which the demo data does not touch. Any screen outside Tools and System that reaches the services behind them is open to every visitor.
Evidence: demo data ends only `SearchRemote, DashboardRemote, ADMIN_PASSWORD, SSH_SFTP, SSH_GIT, MONITOR_INGEST, REPORT_SAVE_LOCATION, MONITOR_RECOVER, MONITOR_RECOVER_ADMIN, MONITOR_SETTINGS`; base seed has `<moqui.security.UserGroupPermission userGroupId="ADMIN" userPermissionId="ADMIN_BACKUP_DOWNLOAD" fromDate="0"/>` and `TOOLS_DATABASE_LOAD_ADMIN ... AUTHZT_ALWAYS ... AUTHZA_ALL`.
Not confirmed: the screens that call these services were not traced; the `org.moqui.admin` backup, connection and transfer services are called from `tools/screen/System/` screens, which the view-only SYSTEM_APP row covers for transitions that are not read-only. BasicComms chat bridges and voice screens are under `basic-comms/screen/System/` and BasicComms; CalcGrid authoring and the Assist agent were not read.
Suggested fix: Walk each remaining grant on a demo server and end what a visitor does not need; add a spec in the demo component that fails when the base seed gains an ADMIN grant the demo data does not name.

### C7. The extend tier is code execution as the server, wider than its description  severity: Info  confidence: confirmed in code
Where: runtime/components/dev/dev-aide/src/services.rs:338-447; runtime/components/dev/dev-aide/src/local_run.rs:336-377; runtime/components/dev/dev-aide/data/DevAideSecurityData.xml:23
Reached by: a member of DEV_AIDE_EXTENDERS on a dev instance.
What happens: DEV_AIDE_EXTEND is described as "write site components, publish". It also runs any service for real (try#Service with real and confirm), runs JavaScript in the sim inside the DEV_AIDE_APP inheritable ALWAYS frame, runs specs, loads seed files, and starts a `sh` script from `ci.xml` in a host terminal session. An operator who gives the group to a less trusted person gives them the server.
Evidence: `if flag(parameters, "real") { let context = Context::of(ec, Tier::Extend)?; ... let result = moqui_core::service::sync(&name, &call);` and `fn sim_within(tier: Tier, caller: &str) -> Option<&str> { (tier >= Tier::Extend).then_some(caller) }`
Not confirmed: the Terminal's own TERMINAL_HOST check behind start#LocalRun was not read.
Suggested fix: Say so in the permission's description and in the lock-down advice; consider the full tier for a real run and for start#LocalRun.

### C8. A demo archive needs --with-dev, which ships Dev AIDE beside the demo component  severity: Info  confidence: confirmed in code
Where: moq:5206-5208; runtime/conf/MoquiDemoConf.xml:17-19
Reached by: an operator who builds a demo server archive; then anyone who can set `instance_purpose` (environment, `runtime/.env`, conf) on that server.
What happens: The demo conf names `components/dev/demo`, which a default archive leaves out with the rest of the dev set, so a demo server is built with `--with-dev` and carries dev-aide, example and template. Dev AIDE stays off only because the purpose is production; one `instance_purpose=dev` line in `.env` loads it for the shared ADMIN login, which is the full tier.
Evidence: `if [ -z "$with_dev" ]; then excludes+=("$name/$DEV_SET" "$name/$DEV_SET/*")` and `<component name="demo" location="components/dev/demo"/>`
Not confirmed: whether a deploy path other than `./moq archive` is used for the demo server.
Suggested fix: Move the demo component out of the dev set (its own set or `addon`), or let archive keep one named dev component.

## E. For other slices
- Index (`Attack-Surface.md`): the file table has no row for `Attack-Surface-Dev.md`; the "Public demo server" list of ended permissions omits `MONITOR_RECOVER`, `MONITOR_RECOVER_ADMIN` and `MONITOR_SETTINGS`, which `DemoSecurityData.xml` also ends.
- Web: confirm whether a transition whose body is one `service-call` (no `<actions>`) runs on a parameterless GET; C3 rests on it. Also how a static mount (`/devstatic`, `anonymous-view`, only `<subscreens-active/>`) maps a path to a file.
- AI: what `moqui_llm::approval::preview::run_in_sim_within` fences decides C2; the dev agent's `hosting` tool (remote server text as tool output) was not read.
- Mail: C5 (`MailCapture.enable()` ungated, `mail_capture_sends` property) changes what "sent" means for `send#EmailMessage` on any instance.
- Tools: `org.moqui.dev.DevToolsServices.restart#Server` checks `allowed()` only (dev instance, DEV_AIDE or ADMIN) and not how the request logged in, so an API key restarts a dev server; the load runner reaches any URL and SSH host on a dev instance (`TargetPolicy.any`).
- Admin/Data: `moqui.devtools.DevArtifactProject.directory` is any host directory an ADMIN allows; with it an `AIDE_READ` API key reads that directory's artifact index on a production instance. Which screen writes the row was not traced.
- Outbound: Dev AIDE group server and task source URLs (`src/hosting/client.rs`, `src/tasks.rs`) send stored tokens to user-given hosts at the view tier; the URL checks (`on_server`, `checked_url`) were not read.
