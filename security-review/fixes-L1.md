# L1 fixes: sign-in, routes, row filters (2026-11-16)

Branch `worktree-agent-a4b97d5c6567b7348` (worktree `.claude/worktrees/agent-a4b97d5c6567b7348`), on master 55dd15d65.
Commits: 8a271bf02 (WEB-05, WEB-06), 68a63d939 (WEB-13), 19ae280ce (RTE-09), 21e1edfc5 (RTE-12), 441476173 (RTE-13),
66f8c000d (DAT-10), 28e2389c4 (DAT-11 framework part), 248fe1c3f (map lines, docs). Nothing pushed.

Fail-before check: the source changes were reverse-applied (tests kept) and the eleven new or changed Rust tests all
failed; reapplied, all pass. The spec feature was checked the same way with only the UserServices.xml change reverted.

## SEC-WEB-05: sign-ins that keep the session id
- **Status:** fixed (partly: the cookie name, see below), 8a271bf02.
- **Fix:** Every sign-in moves a session the client brought to a new id when it held another user or none: `login.rs`
  `internal_login` (internalLoginUser of the forced password change, a second factor's code, a key, an app password,
  an identity provider) calls `rotate_on_password_login` unless the session was made for this request
  (`session_made_for_request`) or the worker is queued; `login_external_user` relies on it. Test: `user::session`
  `every_sign_in_moves_a_brought_session_to_a_new_id` (and `password_login_rotates_and_a_failed_password_keeps_the_id`,
  `login_key_header_logs_in_and_an_expired_key_does_not` updated).
- **Test:** failed before (the planted id stayed signed in), passes after.
- **Behaviour:** an `api_key`/login-key request that brings a cookie of an anonymous session gets a new cookie; a request
  with no cookie (a session made for it) does not. An SSO sign-in for the user the session already holds keeps the id
  (before, every SSO login rotated).
- **Not done (question):** the cookie name has no `__Host-` prefix and the first `moqui.session` pair wins. Renaming the
  cookie to `__Host-moqui.session` (https only) signs every session out once and needs a plain-http fallback name; owner
  decision.
- **Map:** Web.md sessions paragraph updated.

## SEC-WEB-06: logout keeps the session; a password change ends nothing
- **Status:** fixed (partly: the hasLoggedOut race and the key offer deferred), 8a271bf02.
- **Fix:** Logout ends the bound session with its attributes (`session::renew_after_logout`: the id retired, its row
  deleted and the end published to the cluster, a new empty session of no user and no visit, the visitor kept), and
  `update#PasswordInternal` ends the account's other sessions on every server (`UserSecurityChecks.endUserSessions`; the
  current one stays; a failure is logged and the password stands). `end_user_sessions` with no visit list now reads
  only the user's open visits (`thruDate` null; signed-in session rows are still found by `userId`). Tests:
  `user::session` `a_logout_ends_the_session_and_its_attributes`, `framework/test/PasswordChangeGate.spec.js` "a new
  password ends the account's other sessions".
- **Test:** both failed before, pass after.
- **Behaviour:** after a logout the browser gets a new session cookie and token (attributes such as a pending
  `returnTo` are gone; `sso_app` sets its PENDING_APP after the logout, into the new session). A password change signs
  the account out on its other browsers and devices' cookie sessions.
- **Deferred (questions):**
  - The `hasLoggedOut` race: any person sign-in, including every `api_key` request, clears the flag, so a session that
    made no request in between stays signed in after a logout elsewhere. Proposed: either a logout also ends the user's
    other sessions now (`end_user_sessions(user, None)`; Java ends them only at their next request), or key and app
    password logins stop clearing `hasLoggedOut` (`person` false for them in `recorded_login`). Which does the owner want?
  - "Offer to end the keys" at a password change is UI (Account and admin password screens): a checkbox calling
    `revoke#AccountAccess` style revocation of login keys and app passwords. Owner to place it.
- **Map:** Web.md sessions paragraph updated.

## SEC-WEB-13: an operator's session_cookie_key is not checked
- **Status:** fixed, 68a63d939.
- **Fix:** The server does not start with a `session_cookie_key` that still ends in `CHANGEME`, is not standard base64,
  or decodes to under 32 bytes (`context/factory.rs` `check_session_cookie_key`, after `apply_default_properties` and in
  `set_conf_property` for a reload); the message names the property, not the value. Test: `context::tests`
  `a_weak_session_cookie_key_stops_the_boot`.
- **Test:** failed before (boot started), passes after.
- **Behaviour:** an install whose operator set a short key fails to start until the key is 32 bytes or removed (then
  one is generated). Release note.
- **Map:** Web.md line on `session_cookie_key` updated.

## SEC-RTE-09: lastStandalone takes parents out of the user check
- **Status:** fixed, 19ae280ce.
- **Fix:** `check_authentication` and `redirect_to_login` ask `path_requires_authentication`, every screen of the path
  (`path_defs`), so a screen under a parent that requires a user needs one as a `lastStandalone` fragment and for its
  transitions; `render_defs` stays for what is drawn. Test: `screen::tests::render`
  `a_screen_under_a_parent_that_needs_a_user_needs_one_as_a_fragment`.
- **Test:** failed before (200 fragment for nobody), passes after.
- **Behaviour:** none for a full page (its parents render); `ScreenTreeNested` now needs a user. No base, dev or addon
  screen marked public sits under a required parent with `standalone="true"` (checked by grep).
- **Map:** Routes.md "How a path is resolved" and the `ScreenTreeNested` lines updated.

## SEC-RTE-12: anonymous /listViewColumns and /statusBar
- **Status:** fixed, 21e1edfc5.
- **Fix:** `listViewColumns` and `statusBar` (webroot.xml) answer 401 without a user, as `shellCounts` does; `statusBar`
  takes at most 500 ids of each list. Test: `screen::tests::shell` `the_board_and_status_bar_transitions_answer_only_a_user`
  (reads the transitions from webroot.xml).
- **Test:** failed before (200 for nobody), passes after.
- **Behaviour:** a server-static page shown to nobody signed in no longer gets a board's columns or a status bar's flow
  from these; a public page that needs one names its values server-side.
- **Map:** Routes.md rows updated.

## SEC-RTE-13: answers that tell an anonymous caller what exists
- **Status:** fixed, 441476173.
- **Fix:** For nobody signed in a missing screen path is `screen path not found` with no name or location (`url.rs`
  `not_found`) and an unknown Service REST resource is `Resource not found` with no names (`rest.rs` `Node::finish`);
  every `/rest/sm` refusal (unknown type or remote, missing or wrong signature, token or login, stale, replayed or
  unparseable timestamp) is 403 `System message not accepted` with the reason logged (`message.rs` `refuse`), and a 500
  is `Error receiving message, id <n>` with the detail logged under that id, on every instance purpose. Tests:
  `screen::tests::render` `a_missing_screen_is_a_plain_not_found_for_nobody`, `service::rest`
  `basic_enum_types_returns_fixture_rows_and_a_service_runs`, `service::system_sync`
  `a_refused_receive_tells_nothing_of_what_exists`; client spec `framework/test/client/SecurityAccess.spec.js` /rest/sm
  features now assert the one text (it can no longer skip on a missing fixture, since that answer is the same 403).
- **Test:** the three Rust tests failed before, pass after. The client spec was not run alone (test-framework runs it).
- **Behaviour:** a `/rest/sm` SmatLogin remote with no user is 403, not 401; an unknown type or remote is 403, not 400; a
  remote whose receive service fails no longer sees the service's errors in the answer (they are logged under the id).
  The redirect-or-401 versus 404 difference for an existing protected path is unchanged (as Java).
- **Map:** Routes.md 404 paragraph, `/rest/sm` row and Service REST paragraph updated.

## SEC-RTE-17: Login page password verification and one-click admin
- **Status:** deferred (as the brief says: the demo relies on it).
- **Proposed fix:** run the `testUserAccount`/`hasTestLogin` actions and `TestLoginSection` only when `instance_purpose`
  is `dev` or `test`, or when a conf switch the demo component sets is on (for example `demo_test_login=true` in the
  demo's conf, or `!demo_disabled`); and cache the result of the `moqui` verification for a minute keyed by the stored
  hash, so an anonymous render does not run a slow hash each time.
- **Question:** what `instance_purpose` does the public demo run with? If `production`, should the demo turn the
  section on by its own switch?

## SEC-ADM-10: owner services under OperationServices with inherited authorization
- **Status:** deferred (needs the application's grants in the same change).
- **Why:** the owner services the registrations name have no grant of their own; they run only by inheriting
  `AdminOperationServices`' ALL_USERS ALLOW: mr-mantle `StoreChannelServices.find#MessageRecoveryTargets`,
  `recover#StoreMessage`, `MessageServices.find#MailOutcomeOwners`, `recover#OwnedMailOutcome`,
  `forum.DeliveryWorkerServices.find#MailOutcomeOwners`, and the framework's own
  `OperationServices.find#MessageJobRunItems` (not in the AdminOperationServices patterns). A non-inheritable call step
  alone would refuse them all to every operator.
- **Proposed fix:** `org.moqui.admin.OperationServices.call#OwnerService` (allow-remote false; the service name must be
  one a registration names: RecoveryDescriptor `describeService`/`recoverService`/`itemsService`, the mail owner rows'
  `ownerService`/`recoverService`; parameters passed as now), in an artifact group `AdminOperationCall` with
  `inheritAuthz="N"` and an ALL_USERS ALLOW, as `DataTransferServices.call#TargetService`; `OperationLib.js`
  `callOwner` uses it for those five call sites (OperationRecovery.js 105 and 295, OperationMail.js 154 and 438,
  OperationJobs.js 1133), while the framework's own internal steps (CLAIM, SEND, APPLY, send/consume) keep
  `callRegistered`. In the same change: `find#MessageJobRunItems` joins the AdminOperationServices group, and mr-mantle
  grants its five owner services (each checks its own permission and gets an ALL_USERS ALLOW, or a grant to the groups
  that hold ADMIN_OPERATION_*). Test: a spec with a registered owner service that has no grant, refused through
  execute#Recovery for an operator, and one that has a grant, run.
- **Question:** which grant should the mantle owner services carry (their own permission check plus ALL_USERS, or the
  operator groups)? The framework and mantle parts must merge together.

## SEC-DAT-10: text that is not ciphertext is read as a value
- **Status:** fixed, 66f8c000d.
- **Fix:** Stored text of an encrypted field with no colon that is not hex reads as `_DECRYPT_FAILED_` (logged; a write
  refuses it and `rewrite#EntityEncryptedFields` skips the row) unless `entity-facade` `crypt-read-plain` is true
  (`entity_ds_crypt_read_plain=true` in MoquiDefaultConf.xml; `EntityFacade::set_crypt_read_plain`), for a migration of
  values stored before their field was encrypted: then each such read is a logged warning (`field_rw.rs`
  `decrypt_fields`). Test: `service::tools` `plain_text_in_an_encrypted_field_is_read_only_for_a_migration`.
- **Test:** failed before (the planted text read as the value), passes after.
- **Behaviour (release note):** an install with values stored as plain text in a field that is now `encrypt="true"`
  reads them as `_DECRYPT_FAILED_` until the operator sets `entity_ds_crypt_read_plain=true`, runs
  `rewrite#EntityEncryptedFieldsAll`, and turns it off. mr-mantle's `migrate#BankAccountNumbers` reads by SQL and is
  not affected.
- **Map:** Data.md "A read that fails to decrypt", the tamper row and the known-gap row updated.

## SEC-DAT-11: row filters fail open on allowMissingAlias
- **Status:** partly fixed (framework part), 28e2389c4; the data part is the application's.
- **Fix:** A find a filter term is left out of because the view has no alias for its field and the set has
  `allowMissingAlias="Y"` is logged: a warning naming the view, the entity and the field the first time for each, then
  debug (`filter.rs` `note_missing_alias`). Test: `user::filter` `a_filter_term_left_out_for_a_missing_alias_is_logged`.
- **Test:** failed before (no log line), passes after.
- **For agent A / the lead (mr-mantle, not in this worktree):** set `allowMissingAlias="N"` on
  `MANTLE_PRIVATE_CONTACT` (`runtime/components/addon/mr-mantle/data/MantleSetupData.xml`, ~line 555); a view over
  `mantle.party.Party` that does not alias `privateOwnerUserId` then fails closed (`1 = 0`), so run test-apps and add
  the alias to any view that needs it. The applyCond-false skip of `MANTLE_ACTIVE_ORG` and the unfiltered paths
  (authz disabled, write by key, search index) are as designed and unchanged.
- **Map:** Data.md filter paragraph updated; Apps-BOSS.md line 38 to change with the mantle data.

## SEC-RTE-09 follow-up: allow-web-request and the device route check (found here, fixed at the lead's request)
- **Status:** fixed, 94ae325b4.
- **Fix:** A parent's `allow-web-request="false"` refuses a web request for a screen below it, as a `lastStandalone`
  fragment too (`render.rs` `check_web_settings` reads `path_defs`), and a device's route check exempts a file only when
  no screen of the whole path needs a user (`device.rs` `check_route`, `ScreenUrlInfo::path_requires_authentication`,
  which the user check now shares). Tests: `screen::tests::render`
  `a_parent_that_allows_no_web_request_refuses_a_fragment_below_it`, `user::device`
  `a_file_below_a_parent_that_needs_a_user_is_in_the_device_route_check`.
- **Test:** both failed with the source change reversed (200 fragment; the file passed the device check), pass after.
  `cargo test -p moqui-core --lib -- screen:: user::` 629 passed; `cargo lint` clean.
- **Behaviour:** none for a full page; a fragment or a device file request below such a parent is now refused.
- **Map:** Routes.md "How a path is resolved" could add: `allow-web-request` and the device route check read the whole
  path too. Not edited (map edits were committed earlier); the lead may add it.
- Left as is: `redirect_to_https` (`require-encryption`) still reads `render_defs`; it only redirects to https.

## Test results
- Touched tests: `cargo test -p moqui-core -p moqui-entity`: all pass (moqui-core lib 1915 passed, 4 ignored; entity 385).
- `./moq test framework --debug --spec PasswordChangeGate`: 4 passed.
- `cargo lint`: clean.
- `./moq test-framework --debug` (log `target/sec-runs/test-framework-L1.log` in the worktree): moq-test.sh 424
  passed; moqui test (framework) 645 features passed; demo 11 passed; test-client webroot offline 475 passed; dev-aide
  offline 49 passed; test-client --serve 159 passed. `cargo test --workspace` had one failure, mine:
  `moqui-host` `it` `field_rw::encrypt_audit_and_localized_reads` pinned the old plain-text read (SEC-DAT-10); updated
  (35a267fc7) and rerun alone with `system_sync::` (also updated for RTE-13, 33db59633): 3 passed. Every other workspace
  test passed in the run. `cargo lint` clean after.
- Budget: framework spec time 5.7 s of 6 s client, +0.05 s server (PasswordChangeGate's new feature); no raise needed.
- Commits also: 33db59633 (host /rest/sm gate test), 35a267fc7 (host field read test).
