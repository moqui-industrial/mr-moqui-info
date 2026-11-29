# G4 fixes: script host and expression-bearing inputs

Branch `worktree-agent-aad992dddb07e152b` (worktree `.claude/worktrees/agent-aad992dddb07e152b`). This file is in the
worktree (the sandbox does not let this agent write the main tree's copy); copy it to the main tree's
`plans/security-review-evidence/fixes-G4.md`. The branch started at `3ee4c1ae3` (an origin commit master does not have
yet), so master (`4e02dbaf5`, G1 and G3 merged) was merged into it first (`9b11b91df`).

## SEC-AI-12 and SEC-OUT-09 (Low: child processes inherit the environment)
- **Status:** fixed, `fa6a0cc71`.
- **Fix:** `moqui_lib::env::limit_child_env` clears a child's environment and passes only `CHILD_ENV_NAMES` (PATH, HOME,
  USER, LOGNAME, LANG, LC_ALL, LC_CTYPE, TZ, TMPDIR and the Windows start-up names) plus the caller's: the external agent
  adapter the names `MOQUI_EXTERNAL_AGENT_ENV` lists (comma separated), Chromium (`pdf.rs` `CHROMIUM_ENV`: XDG, fontconfig,
  display, D-Bus), OpenSearch (`JAVA_HOME`, `OPENSEARCH_*`, `DISABLE_*`), the registry token command none. Tests
  `env_tests.rs` `a_child_keeps_only_the_named_environment`, `external_agent.rs`
  `the_adapter_does_not_see_the_servers_environment`.
- **Not changed:** `term` host sessions (a shell for TERMINAL_HOST holders, G7's area) and `layout.rs`'s `git` version
  probe.
- **Map:** Process, Child processes: "each child gets a named environment, never the server's"; AI: the external agent
  row ("the adapter gets PATH, HOME, the locale and the names MOQUI_EXTERNAL_AGENT_ENV lists").
- **Test:** the external agent test failed with the `limit_child_env` line commented out (the child saw
  `CARGO_PKG_NAME=moqui-core`), passes with it.

## SEC-TLS-03, SEC-SCR-04, SEC-OUT-08 (one weakness), with SEC-TLS-09 and SEC-TLS-10 (Low)
- **Status:** fixed, `138345d93`.
- **Fix:** `ec.resource.runTokenCommand` is gone from the script host (`tools.rs`, `JS-Core-API.md`; it was never in the
  d.ts). The new Rust service `org.moqui.dev.InstanceServices.get#RegistryToken` (`service/registry_token.rs`,
  `allow-remote="false"`) needs the sealed `INSTANCE_ADMIN` (unless authorization is off, as for a job) and runs the conf's
  `instance-hosting` `token-command` whose `name` the image's `authTokenCmd` holds; a value that names no entry is refused,
  so a row's text is never run. The command is split on white space, no shell, stdin closed, the named environment, 30
  seconds. `init#InstanceDocker` calls it, and refuses to send a registry login (an image with `authTokenCmd` or
  `password`) over plain `http` to a host that is not loopback. The conf element is in `MoquiDefaultConf.xml` (empty, an
  example in the comment), the XSD and the merge (`conf.rs`, by `name`; `conf_reload/catalog.rs` Live). Tests
  `registry_token_tests.rs` (`a_token_command_is_named_by_the_conf_only`,
  `the_token_command_returns_its_first_line_and_a_failure_is_an_error`,
  `no_script_starts_a_process_and_the_registry_token_needs_the_conf_and_the_permission`) and `script_ports_tests.rs`
  `a_registry_login_is_not_sent_over_plain_http_to_another_host`.
- **Why the conf and not the row under INSTANCE_ADMIN:** a row is also written by data loads and entity sync, and one
  INSTANCE_ADMIN holder could plant a program for another; the conf names the code the server runs and is behind the
  sealed `CONF_EDIT`.
- **Behavior change:** an existing `authTokenCmd` that holds a command line stops working until the operator adds a
  `token-command` to the runtime conf and puts its name in the row (release note). A Docker host reached over plain http
  on another machine is no longer sent a registry login.
- **SEC-TLS-09:** `init#InstanceDocker` logs the image, Env names and host config names; Tools Service Run logs the result
  names only. No test (log text).
- **SEC-TLS-10:** `create#DatabaseMySQL` refuses a password with `'`, `"` or `\`. No test: the check runs after a MySQL
  admin connection, which the unit tests do not have.
- **Map:** Scripts, host members: remove "Start a process"; Process, child processes: the registry token row is now
  `service/registry_token.rs` `run_first_line`, "the conf's token-command named by the image, INSTANCE_ADMIN"; Tools,
  Instance: "the token command is a conf entry, the row names it"; Outbound, Docker row: "a registry login only over https,
  a unix socket, or loopback http".
- **Test:** the script refusal and the conf lookup are new behavior (the old `runTokenCommand` test is removed); the http
  test failed by reading before (the old code connected to the address and reported a connection error, never "over
  plain http").

## SEC-SCR-02
- **Status:** fixed, `eda10ab80`.
- **Fix:** `print#ScreenDocument` (`service/tools.rs` `print_screen_document`) reads `screenParametersStr` as a JSON
  object (`json_object`); any other text is refused with "screenParametersStr is not a JSON object" before the render, and
  nothing is evaluated. The parameter is kept (REST callers); every caller in the tree (mr-mantle `Printing.js`) passes
  `screenParameters`. Test `service/tools/tests.rs` `screen_parameters_text_is_json_and_never_a_script`.
- **Map:** Scripts, places that run text: remove the `print#ScreenDocument` row.
- **Test:** by reading, the old `eval_map` returned `{a: 1}` and set `planted`, so the "not a JSON object" assertion
  failed before; passes now.

## SEC-SCR-03
- **Status:** fixed, `7b7a8d0e2`.
- **Fix:** `System.getProperty` answers null for a secret (`context/identity.rs` `script_refused_property`): a
  `default-property` the conf marks `is-secret="true"` (read from the merged conf, kept per conf generation), a name
  `secret_parameter` calls a secret's (password, secret, token, credential, cookie, a `_key` ending), or one ending in
  `_pass`/`_pw` or holding `crypt`, in `_` and `.` spellings. `pass_client_secret` stays readable (mr-pass's
  `Transport.js` sends it as a header; it is this deployment's credential at another server). New named host functions
  that never return a secret: `System.isPropertySet(name)`, `System.propertyMatches(name, given)` (digest compare),
  `System.secretCodeHash(name, text)` (only `xmpp_upload_secret`; same token as before). Framework scripts moved to them:
  `XmppServices.xml` get#AttachmentUrls, `public/Account.js` clientRegistered, `ConfigurationConnections.js`
  oauthConfigured, `ConfigurationSettings.js` valueSet of a secret setting. JS-Globals.md, moqui-globals.d.ts (and the
  typegen golden). Tests `identity.rs` `scripts_read_no_secret_property`, `script/runtime_tests.rs`
  `a_script_reads_no_secret_property`; `AdminConfiguration.spec.js` still passes.
- **Question for the lead:** keep `pass_client_secret` readable, or give mr-pass a named function (G9 would change
  `Transport.js:267`)? A named function returning the value is no stronger, so I left it readable.
- **Map:** Scripts: "`System.getProperty` returns no secret property; the named functions say whether one is set or
  compare with it".
- **Test:** the script test checks the crypt pass (`entity_ds_crypt_pass` set as a process property) reads null; it read
  the value before (no filter), so it failed by reading; passes now.

## SEC-SCR-06 (with SEC-SCR-12, Low)
- **Status:** fixed, `7ac95187d`.
- **Fix:** Localized text is still expanded: 59 seed `LocalizedMessage` rows are message keys (`UserAuthcOtpMessage`,
  `PostalAddressSimpleTemplate`, the Mantle order approval messages) whose localized text is the template, so the
  callers rely on it. A translation of a text that is not a key may reorder or drop the original's `${}` placeholders
  but add none: `l10n.rs` `translation_adds_expression`, applied in the lookup (the original is used, with a warning).
  `Security.eecas.xml` checks writes (only a changed value; a data load with authorization off is not checked) with the
  DataDocument rules' permission, `DATABASE_ADMIN`: `LocalizedMessage` (`assertTranslation`: adding an expression, or a
  key's template holding one), `EmailTemplate` fromAddress/fromName/subject and `EmailTemplateAttachment` fileName
  (`assertStoredTemplate`, `${`), its attachmentCondition/forEachIn (`assertStoredExpression`, non-empty),
  `SystemMessageRemote.sendUrl`, `AuthFlowFieldMap.dstFieldExpression` and a srcFieldName that is not a plain claim name,
  `ArtifactGroupMember.filterMap` (the entity sync artifact detail is a view over it), `EntityFilter.filterMap`,
  `EntityFilterSet.applyCond`, `ArtifactAuthzFilter.applyCond`, `SubscreensItem.menuTitle` (SCR-12, same mechanism).
  Rule actions (`rule_actions.rs`) come from `*.secas/emecas/gitecas.xml` files, not records: not a weakness. Tests
  `l10n_tests.rs` `a_translation_that_adds_an_expression_is_not_used`; `framework/test/StoredScript.spec.js`.
- **Why DATABASE_ADMIN, not GROOVY_SHELL_WEB:** it is the permission SEC-SCR-05 chose for script stored in records
  (DataDocument), held by ADMIN_ADV; GROOVY_SHELL_WEB is granted by no seed data (not even declared as a UserPermission
  row). One constant (`security_checks.rs` `DOCUMENT_EXPRESSION_PERMISSION`) if the lead prefers another.
- **Behavior change:** an ADMIN outside ADMIN_ADV can no longer save an email template subject with `${}` through the
  Tools grid, nor a filter map. Specs that write such rows with authorization on need DATABASE_ADMIN or `disableAuthz`
  (the addon specs I saw use `disableAuthz` in setup, not checked: the addons are not in this worktree; run test-apps).
- **Map:** Scripts, C5 (stored script): add these entities and fields, "a template or expression needs DATABASE_ADMIN to
  write"; Admin, localization: "a translation adds no expression; a key's template needs DATABASE_ADMIN".
- **Test:** StoredScript.spec.js passes (0.00 s); before, there were no rules, so every refusal assertion failed (by
  reading). The l10n test returns the planted translation on the old code (by reading).

## SEC-DEV-05, SEC-OUT-10, SEC-MAIL-09
- **Status:** fixed, `8aad62356`, follow-up `71e2bce07`.
- **Fix:** `MailCapture` (`service/mail_capture.rs`) captures only when `mail_capture::allowed()` (its own process flag,
  set by the `moqui test` runner beside `http_fixtures::allow`, never on a server; test-client's servers run under
  `moqui test --serve`; own flag so a Rust test that captures does not also switch on the test run's network refusal): `set_enabled(Some(true))` returns an
  error elsewhere (`may_enable`), `is_enabled()` is false, the `mail_capture_sends` property is ignored, the factory's
  `init` logs a warning when the property is set (ignored, or capturing in a test run), and each `enable()` logs a
  warning. "Refuse in production" is covered: no server process sets the flag. Rust tests that turn the capture on call
  `mail_capture::allow()` first. Test `mail_capture.rs` `the_capture_follows_its_switch_and_keeps_the_latest`
  (`may_enable` refusal).
- **Map:** Dev or Mail: "mail capture only in a moqui test run".
- **Test:** the refusal is new behavior (the old `set_enabled` took any value); passes.

## SEC-TLS-06
- **Status:** fixed, `eeff2b4d0`.
- **Fix:** `context/save_location.rs` `report_save_location_problem`: a location must be under a root of the conf's
  `report` `save-roots` (`${report_save_roots}`, default `dbresource://report/`), with no `..` segment, no `%2e`/`%2f`/`%5c`
  or backslash, not `component:`, no `conf` segment and no `.env` file. `create#Schedule` refuses another
  (`schedule.rs` `check_save_location`) and the delivery checks each file again. The legacy `run#ScreenScheduled` save
  (`ScreenServices.xml`) checks it (`WebUtilities.reportSaveLocationProblem`) and no longer expands the location as a
  template. `REPORT_SAVE_LOCATION` is sealed (conf `sealed-permissions` and `DEFAULT_SEALED_PERMISSIONS`). Conf, XSD,
  JS-Globals.md, moqui-host.d.ts. Test `save_location_tests.rs` `a_report_is_saved_only_under_a_save_root`;
  `CalcGrid.spec.js` sets `report_save_roots` to `runtime://tmp/` and passes; the moqui-host it tests
  (`report_schedule_lock`, `monitor_edge`) set it to `/` (not run: they need embedded Postgres; compiled).
- **Merge note:** G2 may also change the sealed permission list (`security_checks.rs` constant, the conf attribute):
  REPORT_SAVE_LOCATION is appended at the end of both.
- **Map:** Tools/Dashboards: "a report file only under the conf's report save-roots; REPORT_SAVE_LOCATION sealed".
- **Test:** the rule is new; the old code had no check.

## SEC-RTE-02
- **Status:** partly fixed, `c52a5192f`.
- **Fix:** `GET {screen}/actions` answers the screen package only for a screen eligible as a server-static template
  (`statics.rs` `sends_package`: `eligibility_of` with the qvt macro module of the path, or a forced static report);
  another screen answers 404 and runs no actions, so `/Login/actions` no longer answers the AuthFlow rows or the demo
  account (Login is not marked server-static). Form-list rows and tree nodes (`{screen}/actions/{name}`) are unchanged:
  the html and tui clients read them for any screen. The qvt client reads the package only in `staticComponent`. Test
  `screen/tests/statics.rs` `only_a_server_static_screen_answers_its_actions_package`; all 391 screen tests pass.
- **Deferred:** "send only the names its template reads". The template's read set is not recorded today; doing it
  means recording the scope names the static generator (`ScreenQvtStatic.js`, `build_template`) reads and keeping them
  with the cached template, and the package request can arrive before this process built the template (a browser that
  cached it). A design beyond the finding's suggestion; for now the exposure is the context of the screens marked
  `server-static="qvt"` (9 in base and dev, plus the apps'), which their authors wrote to be read.
- **Map:** Routes: "the actions package only for a server-static screen".
- **Test:** before, `/Plain/actions` answered 200 with `checkedRow` (by reading); now 404.

## Test infrastructure: the crypt pass travels with the test snapshot (for SEC-BAP-02)
- **Status:** fixed, `8ab816bb4`.
- **Fix:** `test_cmd/fixture.rs`: when a run saves the `--db snapshot` dump it copies the loader's scratch `.env` (the
  secrets the load generated, `entity_ds_crypt_pass` among them) to `runtime.env` beside the dump
  (`keep_runtime_env`), and a run that restores the dump (each worker of `./moq test-apps`) copies it into its scratch
  runtime before boot (`restore_runtime_env`), so encrypted demo data decrypts in every worker. A snapshot made before
  this has no `runtime.env` and restores as before; it is superseded on its next day or file change (or delete
  `runtime/save/test-*`). Test `fixture_tests.rs` `a_snapshot_carries_the_loaders_runtime_env`.

## New (found, not fixed)
- mr-marble `MyAccount/User/ScheduledFinds/EditScheduledFind.xml` `updateScreenScheduled` calls
  `update#moqui.screen.ScreenScheduled` with `in-map="context"`, so a request can set any field of the user's own
  scheduled find (`saveToLocation`, `screenPath`, `userGroupId`, `emailTemplateId`), though the form shows few. With this
  branch a `saveToLocation` is held to the report save roots and no longer expanded, but the transition should pass only
  the form's fields (G9).
- The other Docker services of `InstanceServices.xml` (start, stop, remove, status, log) still default to plain http on
  2375 to any host; they send no registry login, but the Docker API itself is full control of that host. Requiring https
  or a unix socket for a non-loopback host there too is a product decision (existing hosts would stop working).

## Tests run
- `./moq test-framework` on `71e2bce07`: every suite passed (cargo test --workspace, moq-test.sh, moqui test framework
  and demo, the three test-client runs). An earlier run failed only by "No space left on device" (the disk filled while
  agents built); that run also caught the mail capture's shared flag (the unsubscribe test of moqui-mail), fixed in
  `71e2bce07`. No file of this worktree was truncated (checked `git status`/`git diff` after the lead's note).
- While working: the Rust tests named in each section; `./moq test framework --spec StoredScript --spec
  DocumentExpression --spec AdminConfiguration --spec ReportAudience`, `./moq test tools --spec CalcGrid`: pass.
- Not run: `./moq test-apps` (the add-on components are not in this worktree). The lead should run it after merging:
  SEC-SCR-06's write rules and SEC-SCR-03's secret refusal (mr-pass reads `pass_client_secret`, still allowed) could
  touch application specs; SEC-TLS-06 refuses a `saveToLocation` outside `dbresource://report/` in any app spec that
  makes a schedule with one.
- The moqui-host it tests that turn the mail capture on or save a report (`report_schedule_lock`, `monitor_edge`,
  `report_alerts`) were compiled, and run as part of cargo test --workspace above.

## Test budget
No budget raised (one new framework spec, StoredScript, 0.00 s).
