# G2 fixes: credentials and identity administration

Branch `worktree-agent-acbadb2797bfb4f08` (worktree `.claude/worktrees/agent-acbadb2797bfb4f08`). It started at
`3ee4c1ae3` (#201, not yet in master) and master `f2473156d` (G1 merged) was merged in first (`be878726a`).
Commits, oldest first: `52a547cc4` (ADM-06), `4a9a41ff3` (ADM-08), `85f2033be` (ADM-03, -04, -05, -07, PFS-61, COM-21,
WEB-12: one commit, the findings share UserServices.xml, user_keys.rs and the spec), `669a4b4b3` (follow-up:
check#AccountAction anonymous-all for the REST login's factor info; the client fixture's login key had a description,
which marks an access token; the Rust service registry test).

## Shared rule
- `org.moqui.sso.RecentAuthServices.require#RecentAuth` (`service/recent_auth.rs` `require_recent_auth`): a sign-in in
  the last five minutes (`user::recent_auth`), else the error "Confirm it is you: sign in again to do this", reasonCode
  `reauthRequired`, and the response header `X-Moqui-Reauth: required`. A caller that disabled authorization passes (a
  job, a setup service: Mantle `Invitations.js` adds a TOTP factor for an accepting user that way).
- `org.moqui.impl.UserServices.check#AccountAction` (internal, allow-remote false): the account's own user (with
  `recentAuth` for making or ending codes and factors); another user only with `permissionId` (ADMIN_IDENTITY_MANAGE by
  default, ADMIN_IDENTITY_VIEW for reads, NONE for update#UserAccount) and, when `bounded`, not an account
  `heldBeyond` the caller. No signed-in user (the anonymous-all sign-in services acting for a pre-authenticated user,
  which check that user themselves) and authz disabled pass.
- Browser: `m-form` (`WebrootVue.qvt.js` `submitGo`/`submitRefused`) answers a refusal that carries `X-Moqui-Reauth`
  with `moqui.reauth.confirm()` (password, then the code) and sends the form once more; a cancel shows the refusal.
  hidden-form-links to a transition are m-forms too. So mr-boss `Commons/Settings/Account.xml`, mr-marble
  `MyAccount/User/Account.xml`, `GitAccess.xml`, BOSS `Projects/Code/GitAccess.xml`, `Commons/Settings/Sync.xml` and
  BasicComms Chat apps need no change. The terminal (tui) shows the refusal; its user confirms in BasicComms Settings,
  My devices ("Confirm it is you"), then repeats. Not checked in a browser (no client spec: walks are acceptance).

## SEC-ADM-03 (a signed-in session changes the password with codes it issued)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: a code stands in for the old password of `update#Password` only in a pre-authenticated
  session (`moquiPreAuthcUsername`: the login's password check, or the service's own after a right old password and no
  code), never a signed-in one; a password administrator's own password needs the old one, as anyone's. Issuing single
  use codes, adding a factor (`create#UserAuthcFactorEmail/Sms/Totp`, `setup#UserAuthcFactorTotp` without a factorId)
  and ending one (`invalidate#UserAuthcFactorEntry`) need a sign-in in the last five minutes (`check#AccountAction`
  recentAuth, `require#RecentAuth`), as do SSH keys, access tokens and app passwords (`user_keys.rs`); the browser's
  form asks the user to confirm and sends again. Test: `framework/test/CredentialGuards.spec.js` "a signed-in session's
  code does not stand in for the old password; ...".
- **Map:** Admin/Web maps, password change row: "a code replaces the old password only in a pre-authenticated session";
  account credentials: "codes, factors (add, end), SSH keys, access tokens, app passwords need a recent sign-in
  (require#RecentAuth); a refused browser form asks and resends". Recent-Auth.md: add these actions to the list of what
  the check guards, require#RecentAuth to the services table, and the X-Moqui-Reauth header to "In the browser".
- **Test:** the spec run against HEAD's UserServices.xml and Access.js (swapped in, same binary): all five features
  failed (this one at its first assertion: the code changed the password); all pass now.
- **Behavior change:** the admin-self case (an ADMIN_PASSWORD holder changing their own password now gives the old one)
  goes beyond the finding's text; Tools' User Account page asks for it.

## SEC-ADM-04 (factor services act on any userId or factorId)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: every factor service (`get#UserAuthcFactorInfo`, `validate#UserAuthcFactorCode`, the
  `create#` services, `create#SingleUseAuthcFactor`, `send#AuthcCodeEmail`, `send#AuthcCodeSms` and
  `send#AuthcCodeUserAccountEmail` by the factor's or account's owner, `setup#UserAuthcFactorTotp`,
  `invalidate#UserAuthcFactorEntry`) calls `check#AccountAction`: another user's account needs ADMIN_IDENTITY_MANAGE
  (ADMIN_IDENTITY_VIEW to read its factors) and is refused when it holds access the caller lacks (heldBeyond).
  `setup#UserAuthcFactorTotp` gives no secret (or URI) of a factor once verified, nor of one that is not an
  authenticator's. Test: CredentialGuards.spec.js "another account's factors need ADMIN_IDENTITY_MANAGE, ..." and "a
  verified authenticator's secret is not given again".
- **Map:** Admin map, factor services: "own account, or ADMIN_IDENTITY_MANAGE and not held beyond the caller; a
  verified TOTP secret is never shown again".
- **Test:** as above (failed on HEAD's services, passes now).

## SEC-ADM-05 (ADMIN reaches ADMIN_ADV through another account)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: `update#Password`'s administrator path (ADMIN_PASSWORD on another account), a change of
  another account's sign-in fields in `update#UserAccount` (anything but userFullName, locale, timeZone, currencyUomId)
  and the factor services (`check#AccountAction`) refuse an account that holds access the caller lacks (Identity.js
  `heldBeyond`: a privileged group they are not in, a sealed permission they do not hold). Test: CredentialGuards.spec.js
  (an ADMIN_PASSWORD/ADMIN_IDENTITY_MANAGE holder refused on an account holding SQL_RUNNER_WEB: codes, factor end,
  password, email; allowed on a plain account).
- **Map:** Admin map: "the seal holds against taking over a holder: password, sign-in fields and factors of an account
  holding access the administrator lacks are refused".
- **Not traced:** an ADMIN entity edit of `UserAccount.currentPassword` or a `UserLoginKey` row through Tools' entity
  screens (the finding's own "not confirmed"); if open, it bypasses this.
- **update#UserAccount** asks no permission for another account (Mantle's party edits by staff call it); only heldBeyond.

## SEC-ADM-06 (ADMIN_IDENTITY_MANAGE assigns bundles to the caller)
- **Status:** fixed (framework half), `52a547cc4`.
- **Fix:** Fixed 2026-11-16: `apply#GrantProposal` (`Access.js` `applyGrantProposal`) refuses the caller's own account
  (reasonCode OWN_ACCOUNT) unless the caller holds ADMIN_ACCESS_MANAGE. Test: CredentialGuards.spec.js "an identity
  operator gives no bundle to their own account".
- **For the lead (mr-boss data):** give the administrative bundles (BOSS_ADMIN_CONFIGURE, _INTEGRATIONS, _OPERATIONS,
  _DATA, the apps' administrator bundles) a `delegablePermissionId`, so an identity operator cannot give them to another
  account either. Not done here (mr-boss repo).
- **Map:** Admin map, grant proposals: "never to the caller's own account without ADMIN_ACCESS_MANAGE".

## SEC-PFS-61 and the framework half of SEC-PSF-01 (an access token is the account's whole key)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: `create#UserAccessToken` writes `UserLoginKey.scope` `git` (`user::ACCESS_TOKEN_SCOPE`);
  `check_login_key` reads a token made before (a description, no deviceName, empty scope) as `git` too (`key_scope`), so
  no migration is needed. Git over HTTP (`moqui-git` `authenticate_with`: Bearer, Basic token, api_key, now
  `login_user_key_for(key, "git")`) and the git REST (`/rest/s1/moqui/git/...`, `/rest/s1/moqui/hosting/...` by the
  resolved screen path, `user::request_key_scope`, passed to `apply_header_keys`) take it; the web, the rest of REST,
  sockets (`login_key_user_by_hash`), A2A and PASS pages refuse it. `ec.user.loginKeyKind` still says `token`. Test:
  `service::user_keys_tests` `credentials_need_a_recent_sign_in_and_an_access_token_is_for_git_alone`;
  `user::session_tests` `a_key_login_names_its_kind_...` updated.
- **For G9 (PSF-01 PASS local mode):** the member exists already: `ec.user.loginKeyKind` (`device`, `token`, `session`,
  `scoped`; null for a password, cookie or any non-key login; this request only). No new member added. A git token can
  no longer sign in on a PASS page at all; a device key still can, which is G9's rule.
- **Behavior change for the lead:** a token no longer signs a script in to the general REST API. mr-boss
  `Commons/Settings/Account.xml` says "A token signs a script or an app in to the REST API" (AccountNoTokens label):
  that text needs changing (mr-boss repo). Scripts that used a token on other REST paths need a device key (app login)
  or an app password. A2A Bearer tokens (moqui-llm) no longer take access tokens.
- **Map:** Git/Clients maps: "an access token is scope git: git over HTTP and the git REST only".

## SEC-ADM-07 (long-lived credentials with no recent sign-in, no expiry bound)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: `create#UserSshKey`, `create#UserAccessToken` and `create#UserAppPassword` need a sign-in in
  the last five minutes (`require_recent_auth`); `expireDays` of a token is at most 366 (refused above). Test:
  `user_keys_tests` `credentials_need_a_recent_sign_in_and_an_access_token_is_for_git_alone`.
- **Note:** `create#UserScopedKey` (the gateway key) is left without the rule: it is made by a dev instance through the
  REST with the account's key, and it is narrower than that key.

## SEC-ADM-08 (login-as leaves no evidence, no bound)
- **Status:** fixed, `4a9a41ff3`.
- **Fix:** Fixed 2026-11-16: Tools' `loginAs` (UserAccountDetail.xml) refuses the caller's own account and an account
  heldBeyond the caller, and before the login writes an EntityAuditLog row on the target (changedFieldName `loginAs`,
  changedByUserId and changedInVisitId of the administrator) and a WARN line. No regression test (a screen transition);
  checked by reading. `UserLoginHistory` is still not written (internal_login).
- **Map:** Admin map, login as: "audited and bounded by heldBeyond".

## SEC-COM-21 (chat apps make a long-lived unscoped credential with no recent sign-in)
- **Status:** partly fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16 (the recent sign-in): `create#UserAppPassword` needs a sign-in in the last five minutes.
- **Deferred:** a scope on `UserAppPassword` (the protocols it may be used with) that each taker checks: needs a design
  (which protocols each app password is for, the takers in XMPP, DAV, SSH/SFTP, git, gateway, A2A, a UI to choose).

## SEC-WEB-12 (a TOTP code works more than once; code sends not limited)
- **Status:** fixed, `85f2033be`.
- **Fix:** Fixed 2026-11-16: `validate#UserAuthcFactorCode` takes an authenticator code only for a step after the
  factor's last one (new field `UserAuthcFactor.lastTotpStep`, written on success; `ec.user.totpCodeStep(secret, code,
  afterStep)`, `user::totp_code_step`, `totp::matching_step`). `send#ExternalAuthcCode` refuses a second code to a factor
  within 30 seconds (by the factor's single use rows), whoever asks. Tests: `user::totp`
  `a_code_is_taken_for_a_step_after_the_last_one`, `screen::tests::authc` `an_authenticator_code_works_once`
  (`rest_login_with_totp...` now forgets the step before its second login), CredentialGuards.spec.js "a code is sent to
  a factor at most once a half minute".
- **Entity:** one new nullable column on `UserAuthcFactor`; the schema check adds a missing column at start, no data change.
- **Map:** Web map, second factor: "a TOTP code works once; a code is sent to a factor at most every 30 s".

## Tests
- Specs (debug build): CredentialGuards (5 features, 0.3 s), RecentAuth, PasswordChangeGate, ChatKeys, ClosedAccounts,
  AdminAccessServices, AdminSessions, XmppServices, ClientFixtures, AdminRecovery (55 features), basic-comms (75): pass.
- `cargo test -p moqui-core --lib` over service::user_keys, user::totp, screen::tests::authc, user::login, user::session,
  service::recent_auth, service::sso, script:: (415 pass); `cargo test -p moqui-git -p moqui-dav` pass;
  `cargo test -p moqui-devkit typegen` (golden updated for totpCodeStep); clippy -D warnings on moqui-core, moqui-git,
  moqui-dav clean. New code rustfmt-clean.
- `./moq test-framework --debug` (after `669a4b4b3`): every step passed (cargo test --workspace, moq-test.sh, framework
  631 features, demo, webroot and dev-aide offline clients, framework client --serve 158). The budget line says
  "framework: 26.7s, over its budget of 21s": a debug build against budgets measured on release (G1 saw 33.7 s in
  debug); CredentialGuards adds 0.3 s. Not re-run on a release build.
- The first test-framework run found three things, fixed in `669a4b4b3`: the registry test, the REST login of a
  factor account (check#AccountAction refused an anonymous call: now anonymous-all), and the client fixture's key.
- Budget: none raised.

## Questions for the lead
- RecentAuth is required for an administrator's actions on their own account but not on another's (permission plus
  heldBeyond only). Require it there too (a stolen ADMIN session issuing codes for others)? The BOSS admin pages (Mantle
  Identity.js reset) would then prompt through the same m-form path.
- Smithy (`mr-mantle SmithyGit.js` createAccessToken, addSshKey) checks the password itself, which notes a recent sign-in;
  for an account without a password it accepts a login in the last 15 minutes, but the framework now asks for 5 minutes
  in the session: such an account may be refused in remote mode or after 5 minutes. G9 may align it.
- Server-static qvt screens (ChatApps.xml `server-static="qvt"`): not checked that their forms are m-forms.

## New (not fixed)
- `update#UserAccount` lets a signed-in user change their own `externalUserId`/`externalAuthFlowId` (the SSO link) and
  `emailAddress` (which `reset#Password` mails) with no recent sign-in: a stolen session can redirect the reset mail.
- mr-marble `MyAccount/User/Account.xml` names `verify#UserAuthcFactorTotp`, which does not exist.
