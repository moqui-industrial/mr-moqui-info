# D1 F1 fixes: sign-in, admin and install (owner decisions, batch 1; 2026-11-16)

Branch `worktree-agent-a3c90248191e7f1ac` (worktree `.claude/worktrees/agent-a3c90248191e7f1ac`), on master ce42f442c.
Commits: 23a478718 (WEB-05), 833f6b5ad (WEB-05: the host /notws origin test's https cookie), 806142bca (WEB-06), b6437d069 (RTE-17), 4591ccf8c (WEB-10), aa6954cad (OUT-13),
1f756d031 (ADM-10 framework half). Nothing pushed. Map lines in `docs/security/` are updated in the same commits.

Fail-before check: for the Rust items the behaviour was put back with the new names kept so the tests compile
(`session_cookie_name` always the plain name, `recorded_login` always a person's, `origin_credentialed_by` the same as
`origin_allowed_by`, the IP-entry rule off, the dev conf's `*`), and the five new or changed tests all failed; restored,
all pass. ADM-10's spec was run with `callOwner` calling the owner directly, as before: it failed; restored, it passes.
The new specs of RTE-17 and WEB-06 call services that did not exist before.

## SEC-WEB-05: the session cookie's name
- **Status:** fixed, 23a478718.
- **Fix:** Over https the session cookie is `__Host-moqui.session` (Secure, Path=/, no Domain), so no other host of the
  domain and no plain-http page can plant or shadow it, and an https request reads only that name: a plain
  `moqui.session` there is no session (`user::session_cookie_name`, `format_session_cookie`, `web::session_cookie_of`,
  the host's `notws::session_cookie` with `RequestSite::https` for `/notws`, `/termws`, the Assist event stream and the
  upload check); plain http keeps `moqui.session`. The edge's sticky cookie, when it is the session cookie's name, reads
  `__Host-moqui.session` first. Tests: `user::session` `a_bad_mac_is_an_unknown_session`, `web`
  `an_https_request_reads_only_the_host_prefixed_session_cookie`, `edge_link::web`
  `the_sticky_cookie_is_read_from_every_cookie_header`.
- **Test:** failed before (the plain name was read over https; the https cookie was `moqui.session`), passes after.
- **Behaviour:** every browser on https signs in once again after the upgrade (release note). A client that keeps the
  cookie by name over https must take `__Host-moqui.session`.
- **Map:** Attack-Surface-Web.md sessions paragraph, Cluster-Edge balancing, Proof-Tests, Run-Deploy (sessions, edge
  sticky row) updated.
- **Client specs:** SecurityHeaders, SecurityAuthn, SecurityDevice take the name by `server.secure`. Not changed (an
  acceptance test, which I would then have to run): `framework/test/acceptance/client/LoadBasic.spec.js:70` names
  `moqui.session` and would miss the cookie against an https server. The host's fixture client specs
  (`crates/moqui-host/tests/fixtures/test-component/test/client/{Http,Sessions,Load}.spec.js`) run over http and are
  unchanged.
- **App-side follow-ups (addon repos, not in this worktree):**
  - `mr-pass/service/pass/Transport.js:443`: the REST transport keeps the authority's session cookie only when it
    matches `/^moqui\.session=|^JSESSIONID=|^moquiSession=/`; against an https authority the cookie is now
    `__Host-moqui.session` and would be dropped (the frontend loses the authority session). Add `^__Host-moqui\.session=`.
  - `mr-pass/screen/Shared/Headers.js:89` and `mr-pass/screen/Shop/ShopCart.js:91`: `SESSION_COOKIES` regex, add
    `__Host-moqui\.session` (the public-cache decision for a request with a session cookie).
  - `mr-pass/test/acceptance/client/MarketingTrackingHttp.spec.js:46`, `mr-pass/test/Smithy/Smithy.spec.js:729`
    (http, probably fine), `mr-boss/plan/impl-commerce.md:1367` (text).
  - `docs/security/Attack-Surface-Apps-PASS.md` line 31 names the cookies of that public-cache rule; update with the
    mr-pass change.

## SEC-WEB-06: hasLoggedOut and "sign out everywhere"
- **Status:** fixed (framework); the Security page's button is app-side, 806142bca.
- **Fix:** Only an interactive sign-in clears `UserAccount.hasLoggedOut` (a password, a second factor's code, SSO, an
  SSH key at the host); a login key, `api_key` header or app password signs its request in and leaves the flag set
  (`login.rs` `recorded_login(username, person)`). `IdentityServices.revoke#OwnAccess` is the account's "sign out
  everywhere and end my keys and app passwords": the caller's own account, no permission but `require#RecentAuth`,
  every session on every server (the current one at its next request through `hasLoggedOut`), its login keys and app
  passwords, through `revoke#AccountAccess`'s path (`Identity.js` `endAccess`) with its evidence row; SSH keys and
  phones are left. Tests: `user::login` `a_key_or_app_password_login_leaves_has_logged_out_set`, AdminSessions
  "revoke#OwnAccess signs the account out everywhere and ends its keys and app passwords after a recent sign-in".
- **Test:** the Rust test failed before (a key login set the flag back to N), passes after; the spec's service is new.
- **Behaviour:** after a logout, a client that authenticates each request with a key keeps working, but a cookie
  session that only a key login had revived now stays signed out.
- **Choice made (check):** an SSH key sign-in at the host is treated as interactive and still clears the flag (the
  existing test `an_ssh_key_sign_in_is_a_persons_and_clears_has_logged_out` and its doc say so); a git push or SFTP
  sync over SSH therefore still clears it. If the owner counts SSH keys as "keys", `login_ssh_key_user` should pass
  `person` false and that test changes.
- **Map:** Attack-Surface-Web.md (sessions) and Attack-Surface-Admin.md (P4 paragraph) updated.
- **App-side follow-up:** the own sessions list is mr-boss `screen/Commons/Settings/Account.xml` (Where you are signed
  in; `signOutSession` calls `revoke#Sessions`). Add a transition calling
  `org.moqui.admin.IdentityServices.revoke#OwnAccess` (no parameters; its reauthRequired answer carries
  `X-Moqui-Reauth`, which the browser form answers by asking and sending again) and a confirm button "Sign out
  everywhere and end my keys and app passwords" in the sessions section; after it the browser signs in again.

## SEC-RTE-17: Test Login
- **Status:** fixed, b6437d069.
- **Fix:** The Login screen's Test Login (john.doe / moqui) and its password check run only when `instance_purpose` is
  dev or test or `demo_test_login=true`, which the demo component's `MoquiConf.xml` sets; the check's answer is kept a
  minute in the local cache `webroot.login.test`, keyed by a digest of the stored hash
  (`UserServices.get#TestLoginOffered`, called by `Login.xml`). Tests: LoginSetup "the Test Login is offered only on a
  dev or test instance or a demo, and its password check is cached", Demo "the demo's conf turns on the Login screen's
  Test Login".
- **Test:** the rule is new (before, the Login screen offered it on every instance); passes after.
- **Behaviour:** a production instance that is not the demo no longer shows the button.
- **Map:** Attack-Surface-Routes.md Login paragraph updated.

## SEC-WEB-10: dev conf origins
- **Status:** fixed, 4591ccf8c.
- **Fix:** `MoquiDevConf.xml` allows only `localhost` and `127.0.0.1` origins, any port and scheme
  (`webapp_allow_origins=localhost,127.0.0.1`; an IP address entry no longer allows hosts under it), and `*` never
  comes with credentials on any conf: `web::origin::origin_credentialed_by` (the allow list without `*`) decides
  `Access-Control-Allow-Credentials` in `apply_cors` and the sockets' origin check (`notws::origin_allowed`, for
  `/notws`, `/termws` and the Assist stream). Tests: `web::origin`
  `a_wildcard_origin_carries_no_credentials_and_the_dev_conf_allows_only_this_machine`, `screen::tests`
  `redirect_json_list_security_headers_and_cors`.
- **Test:** failed before (credentials with `*`; the dev conf's `*`), passes after.
- **Behaviour:** a dev front-end server elsewhere than this machine must be named in the dev conf; a conf on `*` gets
  cross-site reads without cookies only. The MCP transport's origin check (`moqui-llm` `mcp/server.rs`) still counts
  `*` (it authenticates by bearer, not cookie); not changed.
- **Map:** Attack-Surface.md, Attack-Surface-Process.md (dev conf row), Attack-Surface-Web.md (CORS), Web-Scripts,
  JS-Test-Client, Run-Deploy updated. SecurityCors and SecurityAccess comments updated (the dev conf now passes the
  evil-origin probe and fails only the other-port proofs).

## SEC-OUT-13: systemd unit and image
- **Status:** fixed, aa6954cad.
- **Fix:** `systemd/moqui.service` has `ProtectSystem=strict`, `ReadWritePaths=/opt/moqui /opt/moqui/components` and
  `ReadOnlyPaths=/opt/moqui/moqui -/opt/moqui/MoquiConf.xml -/opt/moqui/conf`; the image has the binary and confs
  root's and not writable to uid 1000, `components/` uid 1000's, and `/opt/moqui` root's, group moqui, mode 1775
  (sticky), which the entrypoint no longer chowns; `docs/Run-Deploy.md`'s install and upgrade steps make the binary and
  conf root's. Test: `scripts/moq-test.sh` deploy-file checks.
- **Test:** the ReadOnlyPaths, image and entrypoint checks fail on the old files, pass after.
- **Behaviour:** a server that writes under `/opt/moqui` outside the runtime's own paths (anything is fine but the
  binary, `MoquiConf.xml` and `conf/`) keeps working; a conf edit is made as root. Not verified on a live systemd or
  podman here (no root); `ReadOnlyPaths` nested in `ReadWritePaths` relies on systemd applying the deeper path last.
- **Map:** Attack-Surface-Process.md systemd paragraph updated.

## SEC-ADM-10: owner services (framework half)
- **Status:** fixed (framework half), 1f756d031; the app half is agent A's (mr-mantle grants) and must merge with it.
- **Fix:** An owner's registered service is called only through `OperationServices.call#OwnerService` (allow-remote
  false; a service a `RecoveryDescriptor` or `MailOutcomeOwner` row names, any other refused) in the `AdminOperationCall`
  group (inheritAuthz N, ALL_USERS ALLOW), so the `AdminOperationServices` grant does not carry into it and it is
  authorized for the caller as a direct call is; `OperationLib.js` `callOwner` at the five owner sites, the framework's
  own steps keep `callRegistered`; `find#MessageJobRunItems` joins `AdminOperationServices`. Test: AdminOwnerCall "an
  owner service the operator holds no grant to is refused through execute#Recovery, a granted one runs".
- **Test:** failed before (the ungranted operator's owner service ran), passes after. AdminRecovery, AdminMailOutcomes
  and AdminJobs pass.
- **Behaviour:** until mr-mantle's five owner services have their ALL_USERS ALLOW, an operator's recovery, mail outcome
  owner claims and owner actions on Mantle records fail with an authorization error (OWNER_REFUSED / unanswered).
- **Map:** Attack-Surface-Admin.md recovery paragraph updated.

## Budgets
- framework server budget 21 s unchanged (the new features add well under a second: AdminOwnerCall 0.02 s, the
  AdminSessions feature 0.02 s); webroot has no server budget; demo 2 s unchanged (0.3 s measured).

## Test results
- Touched tests while working: the new and changed Rust tests (moqui-core 11, moqui-host sticky), the specs
  AdminOwnerCall, AdminRecovery, AdminMailOutcomes, AdminJobs, AdminSessions, LoginSetup, Demo, and
  `scripts/moq-test.sh` (430 passed), all pass.
- `cargo lint` clean (twice, the second after the last test fix), `cargo lint-min` clean.
- `./moq test-framework` once: every suite passed but `cargo test --workspace`, which failed in moqui-core on two tests
  that pass alone and touch nothing changed here (flakes): `script::oxide::memory_tests::
  a_runtime_its_peak_left_fragmented_starts_fresh` ("cannot read property 'length' of undefined") and
  `service::chat_tests::an_agent_member_gets_each_message_through_its_entry_point` (the agent's delivery was queued).
  Since cargo stops at the first failing crate, the rest was run with `cargo test --workspace --no-fail-fast --exclude
  moqui-core`: one real failure, the host's `notws::notws_and_cors_compare_the_scheme_host_and_port_of_the_origin`
  (an https upgrade behind the proxy brought only `moqui.session`, now no session: WEB-05's rule), fixed in the test
  (833f6b5ad) and passing; everything else passed.
- Spec suites: moqui test (framework) 651 features passed (framework 18.5 s of 21), demo 12 passed, test-client
  webroot offline 476, dev-aide offline 49, --serve (framework) 159 passed.
