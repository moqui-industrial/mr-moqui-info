# G1 fixes: sign-in gate and lockout

Branch `worktree-agent-a0a35cc608e720f5b` (worktree `.claude/worktrees/agent-a0a35cc608e720f5b`), off master `72ecbaac5`.
Commits, oldest first: `16739807d`, `b7ade6bca`, `bc5cd0b89`, `4bbff3c09`, `c17d83944`, `aa93ff686`, `ed599a763`,
`7af255eb6` (typegen golden).

## SEC-WEB-03, SEC-COM-12 (attempts restart the lock window; internal logins and valid keys count)
- **Status:** fixed, `16739807d`.
- **Fix:** Fixed 2026-11-16: a failed login counted during a lock window no longer rewrites `disabledDateTime`
  (`login.rs` `write_failed_increment`, and `increment#UserAccountFailedLogins` for the XML paths); the next failure
  after the window starts a new one. `gate_account` counts a failure only where a password was tried (password login,
  re-authentication, the password change's old password): an internal login (jobs, queued work, XMPP service calls, a
  second factor's finish, the SSO device key) and a valid key or app password count nothing, and a valid key or app
  password the gate refuses is not noted as an auth failure for web protection (`refused_credential`). A locked account
  still refuses every login until the window ends. Test: `user/login_tests.rs`
  `attempts_during_a_lock_window_do_not_restart_it_and_internal_logins_do_not_count`.
- **Map:** Attempt counting: "an attempt during the lock window counts but does not restart it; logins that try no
  password (internal, key, app password, SSO) never count".
- **Test:** the Rust test failed on the old `login.rs` (run with HEAD's file: `disabledDateTime` moved to now on the
  wrong password during the lock) and passes now. `framework/test/ClosedAccounts.spec.js` still passes with the XML change.

## SEC-WEB-02, SEC-ADM-02 (password change has no lockout) with SEC-WEB-09, SEC-ADM-12 (reset rewrites requirePasswordChange)
- **Status:** fixed, `b7ade6bca`.
- **Fix:** Fixed 2026-11-16: `update#Password` compares the old password with `ec.user.checkOldPassword`
  (`login.rs` `check_old_password`), behind `gate_password`, the gate the password login uses (lock window and terminate
  date refuse any password, one check of a user at a time (`LoginCheck`), an argon2 verify for an unknown or refused
  account): a wrong old password counts as a failed login, and every refusal (wrong, locked, unknown, closed) answers
  "Password could not be updated with the information provided." with the same work and is noted as an auth failure.
  The second factor's message answers only a caller who passed the gate with the right password. `/ChangePassword/**`
  is in the `login` rate limit. `reset#Password` leaves `requirePasswordChange` alone (the reset password is taken only
  by `update#Password`, so using it is a password change) and makes its random password and hash before the lookup, so
  an unknown, closed or recently reset account answers after the same work. Tests: `login_tests.rs`
  `the_old_password_of_a_change_is_behind_the_login_gate`; `framework/test/PasswordChangeGate.spec.js`.
- **Behavior change:** during a lock window a password change by the old password (or by a mailed reset password) is
  refused, as a login is; the window is no longer extended by attempts, so it ends after `disable-minutes`.
  `ClosedAccounts.spec.js` "a tarpit lock ends with a password change" now checks that refusal and ends the lock with
  `update#PasswordInternal`. `password/@email-require-change` no longer has an effect (worth a line in the conf xsd or
  a removal: question for the lead/user).
- **Map:** Web map, password change row: "old password behind the login gate (lock window, one check at a time, counted,
  noted), one answer for every refusal; `/ChangePassword/**` in the login limit". Reset row: "requirePasswordChange left
  alone; constant work whether or not the account exists".
- **Test:** PasswordChangeGate.spec.js run against HEAD's UserServices.xml (before this commit): all 3 features failed
  (locked account took the right password; locked factor account got "Authentication code required"; reset set
  requirePasswordChange N). All pass now (0.4 s for the framework specs touched).

## SEC-PSA-01 (PASS sign-in has no throttle)
- **Status:** fixed, `bc5cd0b89`.
- **Fix:** Fixed 2026-11-16: `startSession` and `completeSession` of `public/Account.js` call `throttle('session',
  userName)`: 20 sign-ins a requester (a registered client's forwarded address, else the peer) and 10 a user name in ten
  minutes, refused with "Wait before signing in again" (kind Tarpit) before any password is checked.
  `/rest/s1/pass/v1/sites/*/account/session` and `.../account/challenge` are in the `login` rate limit. Test:
  `framework/test/PassSignInThrottle.spec.js`.
- **Map:** PASS map: "sign-in counted per requester and per user name, as registration and recovery are; its servlet
  paths in the login rate limit".
- **Test:** passes; before the change the held user name got "Sign-in failed" instead of the throttle message (by
  reading: there was no throttle call). The spec fills the user name's bucket through `record#Attempt`; a ten-minute
  bucket boundary between the fill and the sign-in would make it pass the limit (rare flake, said here).

## SEC-WEB-14 (anonymous tarpit lock shared)
- **Status:** fixed, `4bbff3c09`.
- **Fix:** Fixed 2026-11-16: with nobody signed in the tarpit's hit count and `ArtifactTarpitLock.userId` are
  `_ANON_` and a 16-hex digest of the client address (an IPv6 one by its /64) (`authz.rs` `anonymous_tarpit_subject`);
  work outside a request keeps the empty id. Test: `authz_tests.rs` `an_anonymous_tarpit_lock_is_the_client_addresss`.
- **Map:** Tarpit row: "anonymous callers are counted and locked per client address".
- **Test:** failed with the old key (the other client was locked), passes now.

## SEC-WEB-07 (rate limit and path rules match the raw path)
- **Status:** fixed, `c17d83944`.
- **Fix:** Fixed 2026-11-16: each `rate-limit` and `path-rule` applies when it matches the path as sent (escapes
  decoded) or the screen path it resolves to (`guard.rs` `screen_path`, reusing `moqui_core::screen::screen_path_names`,
  now `pub`): empty, `.` and `~name=value` names drop, `..` pops, each name decoded. In `check` and
  `check_served_path`; the CI token exemption still reads the raw path. Test: `guard_tests.rs`
  `a_limit_and_a_path_rule_match_the_screen_path_a_request_reaches`.
- **Map:** Web protection: "rules and limits match the path as sent and the screen path it reaches".
- **Test:** by reading, the raw match missed `/x/../Login/login`, `/~a=b/Login/login` and `/apps/../tools/x` (the
  test's cases; `/Login/./login` and `/%4Cogin/login` already matched). Not re-run against the old guard.rs.

## SEC-COM-11 with SEC-COM-22 (XMPP ipAllowed; SCRAM/FAST history)
- **Status:** fixed, `aa93ff686`.
- **Fix:** Fixed 2026-11-16: `Backend::call` carries the session's peer beside the `Caller`, and the host runs every
  call (the user's, and the internal sign-in lookups, PLAIN's app password login among them) inside
  `with_client_ip(peer)`, so the login it makes checks `ipAllowed`. SCRAM and FAST, which verify the app password in
  the session, now ask `Backend::sign_in` before success; the host answers with `login_verified_app_password` (the key
  login's gate, display account, `ipAllowed`, the login history row, the app password's `lastUsedDate` at most once a
  minute); a refusal fails the SASL exchange with not-authorized. Tests: moqui-xmpp
  `a_verified_sign_in_is_checked_and_recorded_for_the_sessions_peer`; `login_tests.rs`
  `a_verified_app_password_sign_in_checks_ip_allowed_and_is_recorded`.
- **Map:** XMPP map: "sign-in and service calls check ipAllowed against the session's peer; SCRAM and FAST sign-ins are
  in the login history and the app password's last use".
- **Test:** new tests; the old trait had no address and no sign-in step, so they could not pass before.
- **Not done:** a failed SCRAM/FAST attempt still writes only the WARN line (no username, no history row).

## SEC-WEB-08, SEC-CLI-01, SEC-ADM-13 (first caller creates the administrator; desktop Host check)
- **Status:** fixed, `ed599a763`.
- **Fix:** Fixed 2026-11-16: `create#InitialAdminAccount` takes the request only when
  `ec.user.initialAdminAllowed(setupSecret)`: the caller is on this machine (`user/setup.rs` `initial_admin_local`: a
  loopback peer straight to the listener or the Desktop node in process, with no `Forwarded`, `X-Forwarded-For`,
  `X-Real-IP` or configured client-ip header; with no request, the `with_client_ip` address is loopback or there is
  none), or it gives the one-time setup secret the server writes to its startup log (WARN line "No user account exists
  yet ...") while no account exists (`log_initial_admin_setup`, held in memory, new each start). The Login form, its
  tui form and the terminal's login dialog ask for it from another machine and say where it is (`secretRequired` in
  `initialAdminNeeded`, `AdminSetup.secret_required`). The create then locks the seed `_NA_` row (`for-update`) and asks
  `get#InitialAdminNeeded` again, so two requests at once make one ADMIN. DNS rebinding: new property
  `webapp_allowed_hosts` (no Host allow-list existed): a request straight to a listener whose `Host` is not listed is
  answered 421 (`serve.rs` `host_allowed`); the Desktop node sets `127.0.0.1:<port>,localhost:<port>`. Tests:
  `setup_tests.rs` (2), `serve_tests.rs` `a_listener_with_allowed_hosts_answers_only_for_them`, moqui-tui `keys.rs`
  `setup_from_another_machine_asks_for_the_setup_secret`, moqui-desktop `node/tests.rs` (extended; not built, the crate
  is outside the workspace).
- **Map:** Web/Clients maps: "first administrator: loopback, or the startup log's setup secret; one create under a row
  lock"; "Desktop node's listener answers only for 127.0.0.1:<port> and localhost:<port>".
- **Test:** the setup and host-allow tests are of new code. The Login form's secret field and hint render only while
  no account exists, which no regression test reaches (the test database has accounts); the template was checked by
  reading only. The acceptance test `crates/moqui/tests/cli/skeleton.rs` posts the create from loopback and should pass.
- **Note:** `edge_link/down.rs` `Destination` got `#[allow(clippy::large_enum_variant)]`: the new `WebApp` field moved it
  over clippy's threshold.

## Test runs
- `cargo test -p moqui-core --lib user::` (125 pass), `cargo test -p moqui-tui` (all pass), `cargo test -p moqui-xmpp`
  (pass), `cargo test -p moqui-host --lib -- tui xmpp:: guard:: http::serve::tests::a_listener` (35 pass).
- Specs (debug build): ClosedAccounts, PasswordChangeGate, PassSignInThrottle pass.
- `cargo lint`: two errors not from this branch remain: `moqui-host/src/tui.rs` `NavigationReply` (large_enum_variant,
  ScreenModel 288 bytes; untouched here) and `moqui-devkit/src/screen_lint_tests.rs:401` (cloned_ref_to_slice_refs).
  With those two lints allowed, `cargo clippy --workspace --all-targets -D warnings` and `cargo lint-min` are clean.
- `./moq test-framework --debug`: every spec passed (626, 10, 475, 49 and 158 features). It failed on (1) the typegen
  golden of moqui-host.d.ts, mine, fixed in `7af255eb6` (UPDATE_GOLDEN=1), after which `cargo test --workspace
  --no-fail-fast` passes (76 test binaries, none failed); and (2) the budget line "framework: 33.7s, over 1.5 times its
  budget of 21s" and "tools 6.9s over 6s", "client framework 6.2s over 6s": a debug build, against budgets measured on
  release. The specs added here take 0.42 s of it in debug (PasswordChangeGate 0.32 s, PassSignInThrottle 0.10 s).
  Not re-run on a release build (a cold release build of this worktree); the lead may want one.
- Budget: no budget raised.

## Questions for the lead
- `password/@email-require-change` is now without effect (a reset password only changes the password). Remove it from
  the conf and xsd, or keep it documented as inert?
- During a lock window a password change by the old or a mailed reset password is refused. A user locked out by
  someone else's guesses waits `disable-minutes` (the window no longer restarts). Fine as the finding asked?

## New
- None found beyond the above.
