# Findings: Web (from slice-1)

Nothing was run; every verdict is by reading the cited code.

### A permanently disabled account comes back: four failed attempts and a wait, or one password change
- Source: slice-1 C1
- Severity: High (unchanged)
- Verdict: confirmed
- Where: `crates/moqui-core/src/user/login.rs` `gate_account`, `still_disabled`, `write_failed_increment`, `finish_login`, `update_password_fields`; `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml` `increment#UserAccountFailedLogins`, `update#Password`, `update#PasswordInternal`, `disable#UserAccount`; `runtime/components/base/webroot/screen/webroot/Login.xml` `changePassword`
- Reached by: anonymous. Route 1: four sign-in attempts on the account (`POST /Login/login`, Basic on any path, any credential), then the account's own password or key five minutes later. Route 2: one `POST /Login/changePassword` or `/ChangePassword/changePassword` with the account's `username`, `oldPassword` and a new password (no session cookie, so no token).
- What happens: `disable#UserAccount` leaves `disabled = Y`, `disabledDateTime` null, which `still_disabled` and `account_closed` treat as closed for good. Route 1: `gate_account` counts each attempt; the fourth has `next > max_failures`, so `write_failed_increment` writes `disabledDateTime = now`; the state is then a five-minute lock, and after it the right credential passes the gate and `finish_login` writes `disabled = N`. Route 2: `update#Password` never reads `disabled`; `update#PasswordInternal` writes `disabled` from its parameter (default `N`); `Login/changePassword` then calls `internalLoginUser`, whose gate now passes.
- Evidence: `if still_disabled(account, now) { ... increment_failed(facade, &user_id)?; }`; `let disable = next > policy::max_failures(); ... let when = if disable { now_value() } else { row_value(row, "disabledDateTime") };`; `let Some(disabled_at) = field_millis(account, "disabledDateTime") else { return true; };`; `if failed_or_disabled(account) { ... fields.push(("disabled", Value::string("N")));`; `<parameter name="disabled" default-value="N"/>` and `<field-map field-name="disabled" from="disabled"/>`; `update#PasswordInternal ... in-map="{userId: userId, newPassword: newPassword, newPasswordVerify: newPasswordVerify}"`.
- Re-check: looked for a guard on the permanent state in `gate_account`, `increment_failed`, `update#Password`, `update#PasswordInternal`, `reset#Password` and `internal_login`; none. `terminateDate` is the one state neither route undoes (`terminated` in `gate_account`). `reset#Password` does not read `disabled` either, so a mailed reset password works as `oldPassword` for route 2. Not read: which application services set `terminateDate` when they close an account.
- Suggested fix: never write `disabledDateTime` on an account that is disabled with none; make `update#Password` and `reset#Password` refuse a disabled or terminated account; stop `update#PasswordInternal` and `update_password_fields` writing `disabled` unless the caller asked.

### The password change form checks `oldPassword` with no lockout gate
- Source: slice-1 C2
- Severity: Medium (unchanged)
- Verdict: confirmed
- Where: `UserServices.xml` `update#Password` (the `oldPassword` check and the lines before it); `Login.xml` `changePassword`; `ChangePassword.xml` `changePassword`
- Reached by: anonymous, `POST /Login/changePassword` or `/ChangePassword/changePassword` with `username` or `userId`, `oldPassword`, `newPassword`, `newPasswordVerify`; a request with no session cookie needs no session token.
- What happens: a wrong `oldPassword` is counted (`increment#UserAccountFailedLogins`) but the service never reads `disabled` or `disabledDateTime`, has no `LoginCheck` bound and no `burn_verify`, so guessing goes on after the account locks, in parallel, at the speed of argon2. A right guess changes the password and signs the caller in; for a second factor account the answer `Authentication code required for user` confirms the password. An unknown user returns before any hash, so timing tells whether a username exists. No `note_auth_failure`, and `/ChangePassword/**` is outside the `login` rate limit.
- Evidence: `<if condition="!userAccount.get('currentPassword') || !ec.user.passwordsMatch(oldPassword, userAccount.get('currentPassword'), ...` with no `disabled` test before it; `<if condition="userAccount == null"><return message="${passwordUpdatePublicMsg}" .../></if>`; `<return message="Authentication code required for user ${username}" public="true" error="true"/>`.
- Re-check: read the service from its first action to the internal call; the only gate is "another signed-in user without `ADMIN_PASSWORD`". The tarpit is on for services and transitions but no seed rule covers these (`ArtifactTarpit` seed rows are `AT_LLM` groups only, plus the demo `ALL_SCREENS` rule). Each wrong guess also restarts the lock for the owner (C3).
- Suggested fix: put the gate of `check_password_login` (disabled window, concurrency bound, `burn_verify` for an unknown user, `note_auth_failure`) in front of the `oldPassword` check, in Rust, and call it from `update#Password`.

### The first caller creates the administrator
- Source: slice-1 C8
- Severity: Medium (unchanged)
- Verdict: confirmed
- Where: `Login.xml` `createInitialAdminAccount`; `UserServices.xml` `create#InitialAdminAccount`, `get#InitialAdminNeeded`; `crates/moqui-host/src/lib.rs` `listen_address`
- Reached by: anonymous, one `POST /Login/createInitialAdminAccount` from any address, from the moment the listener binds until a person's account exists.
- What happens: the only guard is that no `UserAccount` exists but the seed ones. The listener binds `0.0.0.0` when `webapp_http_bind` is empty, so on a new install whoever reaches the port first becomes a member of `ADMIN`. The check and the create have no lock, so two requests at once with different usernames can both pass.
- Evidence: `<service-call name="...get#InitialAdminNeeded" out-map="adminNeeded"/> <if condition="!adminNeeded.needed"> ... <service-call name="create#moqui.security.UserGroupMember" in-map="{userId: userId, userGroupId: 'ADMIN'}" disable-authz="true"/>`; `if host.trim().is_empty() { std::net::IpAddr::V4(std::net::Ipv4Addr::UNSPECIFIED)`.
- Re-check: looked for another creator of the first account: `grep InitialAdmin crates/` finds only the terminal dialog's two calls; `docs/Run-Deploy.md` tells the operator to open `/Login` and use the form. No loopback test, no setup secret.
- Suggested fix: take the first administrator only from loopback, or with a setup secret printed in the startup log; take a row lock or a unique marker row so one create passes.

### A locked account stays locked while anything keeps trying, its own key included
- Source: slice-1 C3
- Severity: Medium (unchanged)
- Verdict: confirmed
- Where: `login.rs` `gate_account`, `internal_login`, `write_failed_increment`; `UserServices.xml` `increment#UserAccountFailedLogins`
- Reached by: anonymous who knows a username: four wrong passwords (`/Login/login`, `/rest/login`, Basic on any path), then one attempt in every five minutes; or four once, when the account's own integration sends its `api_key` more often than that.
- What happens: an attempt on a locked account is counted without checking the credential and rewrites `disabledDateTime`, so the window never ends while attempts continue. Key, app password and queued-work logins pass the same gate, so a valid key is refused during the lock and each of its requests extends it. Live cookie sessions go on. Per-client rules are off by default, so nothing else limits it.
- Evidence: `if let Err(err) = gate_account(&facade, &account, now) { return (None, Err(err)); }` in `internal_login`; `let disable = next > policy::max_failures(); ... if disable { now_value() }`; `refresh disabledDateTime even when already disabled so the window restarts`.
- Re-check: `check_login_key` and `check_app_password` reach `recorded_login` only for a valid, unexpired credential, and `recorded_login` calls `internal_login`, so the count is of valid credentials. No exemption found.
- Suggested fix: do not restart the window on attempts made during the lock, and do not count a valid key or app password presented during a lock.

### Transitions with the default method run their actions on a GET with no token
- Source: slice-1 C4
- Severity: Medium (unchanged)
- Verdict: confirmed
- Where: `crates/moqui-core/src/screen/render.rs` `csrf_rejected`, `insecure_transition`, `run_transition`; `screen/definition.rs` (`method` default `any`); `user/session.rs` `cookie_flags`
- Reached by: another site that makes a signed-in user's browser navigate to a transition URL with no query string; `SameSite=Lax` sends the cookie on a top-level `GET`.
- What happens: `csrf_rejected` returns false for any method but POST, PUT, PATCH, DELETE; `insecure_transition` refuses only URL parameters (and plain http when https is on). A writing transition that needs no parameter, takes a `path-parameter`, or reads the session runs for the victim. `GET /Login/logout` and `GET /rest/logout` sign the session out and set `hasLoggedOut`, which ends the user's other sessions at their next request.
- Evidence: `if !matches!(job.method.to_ascii_lowercase().as_str(), "post" | "put" | "patch" | "delete") { return Ok(false); }`; `.unwrap_or_else(|| "any".to_string())`; `<transition name="logout">` in `Login.xml` and `rest.xml`; `"; HttpOnly; SameSite=Lax; Path=/"`.
- Re-check: looked for a method test elsewhere on the path (`run_transition`, `screen/mod.rs`, a `Sec-Fetch-Site` grep over `moqui-core` and `moqui-host`); none. The `Origin` check passes a request with no `Origin`, which a top-level navigation is. Which application transitions are affected was not listed.
- Suggested fix: refuse a transition that runs actions and is not `read-only` unless the method is POST, PUT, PATCH or DELETE, and check `Sec-Fetch-Site` or `Origin` on requests with a session cookie.

## Low and Info, checked briefly (short form; a later pass may expand)

- slice-1 C5, Low, confirmed for `Login/changePassword`, key headers and app passwords (`internal_login_user` does not rotate; `post_password` returns before the rotation); Login as was not read. Fix: rotate in `finish_login` when a bound session's user changes.
- slice-1 C6, Low, confirmed: `clear_login` keeps the id and attributes; `stage_rotated` clones the old session; `change_password` and `update#PasswordInternal` end nothing. Fix: drop the session at logout; end other sessions at a password change.
- slice-1 C7, Low, likely: `Glob::matches` (`guard.rs`) matches the decoded path as sent, `cleanup_path_names` drops `.`, `..`, `~`; the router's path to the screen servlet for such a request was not traced and nothing was run. Fix: normalize in `Guard::check` or refuse such paths at the listener.
- slice-1 C9, Low, confirmed: `reset#Password` writes `requirePasswordChange` `Y` or `N` from the conf for any found account with an email address, once per `disable-minutes`.
- slice-1 C10, Low, confirmed: `origin_allowed_by` passes every origin for `*`; `apply_cors` echoes it with credentials; dev conf only.
- slice-1 C11, Low, confirmed: `status_allowed` tests the TCP peer; a same-host proxy's requests are loopback.
- slice-1 C12, Low, confirmed: `totp::matches` records no used step; only `send_reauth_code` has the 30 second gap.
- slice-1 C13, Low, confirmed: a `session_cookie_key` from the environment is used as it is; only cluster formation (`require_configured`) refuses `CHANGEME`.
- slice-1 C14, Info (was Low: the only `ALL_USERS` screen rule is demo data, and the dev conf turns the screen tarpit off), confirmed: `check_tarpit` keys the count and the lock by an empty user id for every signed-out caller.

## Not written into the map in this pass (wind-down)

- slice-1 A5 (how a username is looked up at each sign-in) and A8 (secret comparisons): read and found to hold, not written. A7, A10, A11 and A13 were written in a shorter form than the drafts.
- slice-1 D, the Cargo feature paragraph and the terminal paragraph (old lines 373, 375): not in Web; for Process and SSH.

## For other map files

### Process (and SSH for the `ssh_host` line)

### A12. The option-set confs under `runtime/conf` that open more than the default  [ANON]
Draft: `runtime/conf/dev-group/MoquiGroupConf.xml` sets `ssh_port=2222`, `ssh_host=0.0.0.0` and `llm_gateway_enabled=true` (with `require-client="true"`), with `instance_purpose=production`. `runtime/conf/MoquiLoadTestConf.xml` turns the tarpit off for screens, transitions and services, sets `login` `history-store="false"` and `ssh_port=2222`. The edge, front, all-in-one and PASS confs set `webapp_web_protection=true`.
Evidence: `runtime/conf/dev-group/MoquiGroupConf.xml:17-18` `<default-property name="ssh_port" value="2222"/> <default-property name="ssh_host" value="0.0.0.0"/>`; `:26` `<default-property name="llm_gateway_enabled" value="true"/>`; `:37` `<gateway enabled="${llm_gateway_enabled}" require-client="true" timeout="300">`
Evidence: `runtime/conf/MoquiLoadTestConf.xml:10-15` `<artifact-execution type="AT_XML_SCREEN" tarpit-enabled="false"/> ... <user-facade><login history-store="false"/></user-facade>`; `:19` `ssh_port` `2222`
Evidence: `runtime/conf/edge/MoquiEdgeConf.xml:20`, `runtime/conf/all-in-one/MoquiAllInOneConf.xml:24`, `runtime/conf/pass/MoquiPassConf.xml:16` `<default-property name="webapp_web_protection" value="true"/>`
Goes in: How to read this (after the `MoquiDevConf.xml` paragraph).


## For other slices

- Screens and transitions: list the writing transitions that take no query parameter or a `path-parameter` and have the default method (rule in A1, C4); `webroot.xml:277` `email` is one with a `path-parameter`.
- REST: `rest.xml:101` `logout` has the default method, so `GET /rest/logout` signs out; `e1`, `m1`, `v1`, `s1` are `read-only="true"`, so they take URL parameters and their writes are held only by the session token rule for non-GET methods.
- Host routes and servlets: a script servlet (`Handler::Script`, `screen/mod.rs:595`) gets no session token check and no authentication from the framework; each script decides.
- DAV, git, LLM gateway: each answers `WWW-Authenticate: Basic` (`dav/mod.rs:267`, `git/server/mod.rs:756`, `llm/gateway.rs:713`), so a browser that visits them caches the account password for that path; their handlers take `login_user` with the account password (`dav/mod.rs:296`, `git/server/mod.rs:544`), which counts toward lockout (C3).
- SSH and TUI: the terminal login dialog calls `create#InitialAdminAccount` with no user in process (`moqui-host/src/tui.rs:605`); check whether an SSH client with no account reaches that dialog.
- Services: `ec.user.internalLoginUser` callers to check for request-chosen users and for leaving the web session signed in: `org/moqui/public/Account.js:386`, `:515`, `org/moqui/impl/ScreenServices.xml:105`, `org/moqui/call/CallTransfers.js:436`, `org/moqui/call/SipDevices.js:467`, `org/moqui/chat/ChatBridgeServices.xml:833`, `tools/.../UserAccountDetail.xml:36`.
- Services: `Account.js` `ssoHandoff` compares `row.codeHash !== digest(p.code)` with the script operator, not in constant time.
- Admin identity services: `revoke#AccountAccess` "leaves the account enabled" and `disable#UserAccount` is undone by C1; an account close that must hold needs `terminateDate`.
- Secrets: `newAccessToken`, `newAppPassword`, `newXmppPassword`, `singleUseCodes`, `newEdgePairingCode` are kept as session attributes, so they are written in clear to `moqui.server.HttpSession.attributes` until the page removes them, and survive logout (C6).
- Telemetry: the request span carries the raw session id as `session.id` (`moqui-host/src/http.rs:1456`); a `SYSTEM_APP` holder reads it.
- Demo data: `Login.xml` renders a "Test Login" form with `john.doe` / `moqui` while `EX_JOHN_DOE` has that password, and runs one password verification of it at every render of `/Login`.
- mr-pass and other components' rate limits by path (`POST /r/*/submit`, a `shop-checkout` rule) are passed by a `.` or `~` path segment (C7).
- Conf and deployment: `runtime/conf/dev-group/MoquiGroupConf.xml` binds SSH on `0.0.0.0:2222` and turns the LLM gateway on (A12).
