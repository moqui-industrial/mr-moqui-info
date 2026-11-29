# Slice 1: HTTP authentication and the cross-cutting web controls

## Read

Read whole:
- `crates/moqui-core/src/user/login.rs`, `session.rs`, `password.rs`, `policy.rs`, `factor.rs`, `totp.rs`, `system.rs`, `visit.rs`.
- `crates/moqui-core/src/web/origin.rs`, `address.rs`.
- `crates/moqui-core/src/screen/dispatch.rs`.
- `crates/moqui-host/src/http/admission.rs`, `http/test_peer.rs`, `guard_share.rs`, `acme/challenge.rs`.
- `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml` lines 21-1070.
- `runtime/components/base/webroot/screen/webroot/Login.xml` (transitions and actions), `ChangePassword.xml`, `SecondFactor.xml`, `ReAuth.xml`.
- `runtime/conf/MoquiProductionConf.xml`, `runtime/conf/dev-group/MoquiGroupConf.xml`.
- The map, old lines 1-45, 219, 223-376.

Read in part (the parts named):
- `crates/moqui-core/src/web/mod.rs`: lines 60-165, 600-660, 1785-1900, 2076-2496.
- `crates/moqui-core/src/screen/mod.rs`: lines 150-470, 569-760, 880-1200. `screen/render.rs`: 696-715, 1430-1530, 1640-1730, 2040-2140, 2190-2400, 2630-2724. `screen/definition.rs`: 372-400, 827-860. `screen/url.rs`: 79-140, 525-672.
- `crates/moqui-core/src/user/device.rs`: lines 15-720. `user/authz.rs`: 660-905, 1010-1045 (tarpit and the group cache only).
- `crates/moqui-host/src/http.rs`: lines 44-830, 953-1345, 1586-1720. `http/serve.rs`: 15-700. `guard.rs`: 205-500, 826-1145. `tls.rs`: all code, comments skipped, to line ~600. `proxy_header.rs`: 15-120. `notws.rs`: 225-300, 340-380.
- `crates/moqui-core/src/context/factory.rs`: 1005-1040, 1805-1840, 1959-1984 (secret generation).
- `runtime/components/base/framework/conf/MoquiDefaultConf.xml`: lines 20-104, 727-735, 795-925. The other `runtime/conf/**/*.xml` only by grep for `webapp_`, `ssh_`, `tarpit`, `web-protection`.

Not reached:
- `crates/moqui-core/src/web/servlet.rs`, `multipart.rs`, `stream.rs`, `upstream.rs`, `reserved.rs`, `error_info.rs`, `protection_view.rs`.
- `crates/moqui-core/src/screen/gate.rs`, `user/authz.rs` (authorization), `user/filter.rs`, `user/preference.rs`, `user/mod.rs`.
- `crates/moqui-host/src/guard.rs` lines 500-640 and 1145-1429, `http/stream.rs`, `tls_pin.rs`, `acme/mod.rs` (but `accept`), `acme/order.rs`, `acme/check.rs`, `acme/services.rs`, `acme/store.rs` (constants only, by grep).
- `org.moqui.sso.RecentAuthServices`, `org.moqui.sso.AuthServices` (SSO), `service/user_keys.rs`, `/status`, `/termws`, the Assist event stream's origin check.
- Nothing was run. Every "confirmed in code" below is by reading.

## A. Missing from the map

### A1. The session token rule by method, and what a GET may run  [USER]
Draft: The session token is checked only for `POST`, `PUT`, `PATCH` and `DELETE` (`csrf_rejected`, `crates/moqui-core/src/screen/render.rs`). A `GET` or `HEAD` is never checked. A transition with no `method` attribute takes every method. A transition that runs actions and is not `read-only` is refused with 400 when the request has a query parameter other than `lastStandalone` and `renderMode`, or an inline `~name=value` path segment (`insecure_transition`); a `path-parameter` extra path is not counted. So a `GET` with no query string runs such a transition with the session cookie alone. The same transition is refused over plain http only when `webapp_https_enabled` is true. A `read-only` transition runs on `GET` with URL parameters. There is no `Sec-Fetch-Site` check. The `Origin` check (`refused_origin`) applies only to a request that sends an `Origin` header. A script servlet (`Handler::Script`) gets no session token check from the framework. In `runtime/components/base` and `runtime/components/dev` 1,151 of 1,496 `<transition>` elements have no `method` attribute and 272 are `read-only="true"` (counted by a grep of start tags written on one line).
Evidence: `crates/moqui-core/src/screen/render.rs:2668` `if !matches!(job.method.to_ascii_lowercase().as_str(), "post" | "put" | "patch" | "delete") { return Ok(false); }`
Evidence: `crates/moqui-core/src/screen/definition.rs:383` `let method = node.attribute("method")... .unwrap_or_else(|| "any".to_string());`
Evidence: `crates/moqui-core/src/screen/render.rs:2076` `if transition.read_only || !runs_actions(transition) { return None; }`; `:2088` `.any(|(name, _)| !matches!(name.as_str(), "lastStandalone" | "renderMode"))`; `:2069` `/// ... A `path-parameter` extra path is not one of those.`
Evidence: `crates/moqui-core/src/screen/render.rs:2079` `if !job.request.https && factory.webapp_https(WEBAPP).is_some() {`
Evidence: `crates/moqui-core/src/web/mod.rs:2224` `let origin = request.header("origin").filter(|origin| !origin.trim().is_empty())?;`
Evidence: `crates/moqui-core/src/screen/mod.rs:595-602` `Handler::Script(location) => { ... crate::script::invoke_web_handler(location, "servlet", found.servlet.data())` (no token check on that arm; `grep -rni sec-fetch crates/moqui-core crates/moqui-host` finds no server check)
Goes in: Cross-cutting controls, CSRF.

### A2. Which sign-ins change the session id, and what a session keeps  [USER]
Draft: A password login that succeeds, or that passes the password and waits for a second factor, moves the session to a new id and a new session token (`rotate_on_password_login`); the old id is retired and its row deleted. A password login for the user the session already holds keeps the id. An SSO login rotates the id. These do not change the id: `internal_login_user` (the code that finishes a second factor, `Login/changePassword` after a password change, `/rest/verifyOtp`, Login as), a login key or `api_key` header, an app password, an SSH key. A password login that ends in "requires a password change" or "password must be changed" returns before the rotation. Logout (`ec.user.logoutUser()`) clears the user, the session token and the authorization cache, sets `UserAccount.hasLoggedOut` to `Y`, and keeps the session id, the visit and every session attribute. A new id made at the next sign-in is a copy of the old session with its attributes. At each request's bind the account is read: `hasLoggedOut = Y`, `disabled = Y` with no `disabledDateTime`, or a past `terminateDate` clears the login. A sign-in by a person (password, code, key, app password, SSO) sets `hasLoggedOut` back to `N`. A password change ends no session, login key, device key or app password (`change_password`, `update#PasswordInternal`). Group changes apply at the next request: the authorization cache lives in the execution context and is dropped when the authorization generation moves. A session expires only by idleness (`session-config` `timeout`, 60 minutes); there is no absolute lifetime.
Evidence: `crates/moqui-core/src/user/login.rs:55` `if password_login(username, password)? { session::rotate_on_password_login()?; }`
Evidence: `crates/moqui-core/src/user/login.rs:206` `let same_user = session::current_username()?.as_deref() == Some(username);` and `:209` `Ok(Checked::LoggedIn { rotate: !same_user })`
Evidence: `crates/moqui-core/src/user/login.rs:398` `/// Set the in-memory user without checking the password. Does not rotate a bound session.`; `:509` `/// ... Does not rotate the session id.`; `:504` `session::rotate_on_password_login()` (SSO)
Evidence: `crates/moqui-core/src/user/session.rs:1488` `/// Clears the user and the anonymous flag. Visit ids and screen state stay.`; `:2772` `let mut born = old.clone();`
Evidence: `crates/moqui-core/src/user/session.rs:1975` `if logged_out || super::login::account_closed(&account, super::login::now_millis()) { clear_login(); return Ok(()); }`
Evidence: `crates/moqui-core/src/user/login.rs:1394` `if person && logged_out { fields.push(("hasLoggedOut", Value::string("N"))); }`
Evidence: `crates/moqui-core/src/user/session.rs:1754` `timeout.is_some_and(|timeout| now.saturating_sub(last_access) > timeout)`
Goes in: Cross-cutting controls, Session cookie.

### A3. Sessions for requests with no cookie, and copies of the session id  [ANON]
Draft: A request with no valid `moqui.session` cookie gets a new session in memory (`resolve_id`); unless the response is public or the screen declines a session, the session is kept, its cookie is sent, and the scheduled flush writes a `moqui.server.HttpSession` row. Over `session-config` `max` (10000) live sessions the ones used longest ago are written and dropped, down to nine tenths of the cap, in the request that crossed it. The session id is also stored in `moqui.server.Visit.sessionId` and in the request span attribute `session.id`. The `HttpSession` row holds the session token and the session attributes as JSON text. A session id is usable as a cookie only with its MAC under `session_cookie_key`. The first `moqui.session` pair of the `Cookie` header is the one read.
Evidence: `crates/moqui-core/src/user/session.rs:1663-1684` `let id = random_hex(SESSION_ID_BYTES)?; ... dirty_columns: all_columns(), ... lock_sessions(factory).sessions.insert(id.clone(), live);`
Evidence: `crates/moqui-core/src/user/session.rs:1796` `let excess = table.sessions.len() - (max - max / 10);`
Evidence: `crates/moqui-core/src/user/session.rs:2284-2286` `if let Some(session_id) = with_session(|session| session.bound_id.clone()) { visit.set("sessionId", Value::string(session_id)); }`
Evidence: `crates/moqui-host/src/http.rs:1456` `span.set_attribute("session.id", Value::string(session));`
Evidence: `crates/moqui-core/src/web/mod.rs:2093-2101` `for part in header.split(';') { ... if key.trim() == name { return Some(value.trim().to_string()); } }`
Goes in: Cross-cutting controls, Session cookie.

### A4. Header and parameter sign-in on the screen path  [ANON]
Draft: `authenticate` (`crates/moqui-core/src/screen/mod.rs`) runs on every request the screen servlet chain serves, on any path, after the session is bound. `Authorization: Basic` is checked with `login_user` (the account password, never an app password) even when the session is signed in; a different user replaces the session's. `authUsername` and `authPassword` are read from the merged request parameters, which include the query string, and only when nobody is signed in. Each failed check counts as a failed login of the account and as an `auth-failure` event of the client; an unknown user costs one argon2 verification (`burn_verify`). A request that signed in this way skips the session token check, and its response carries the session cookie and token of a signed-in session marked `moquiHeaderLogin`. A shared device's request reads none of these. A login key or app password sign-in does not ask for the second factor.
Evidence: `crates/moqui-core/src/screen/mod.rs:1144-1147` `if let Some(header) = request.header("authorization") { if let Some((username, password)) = web::basic_credentials(header) { ... match login_user(&username, &password) {`
Evidence: `crates/moqui-core/src/screen/mod.rs:1158-1162` `if user::current_username()?.is_none() { let username = text_of(parameters.get("authUsername")); let password = text_of(parameters.get("authPassword")); ... match login_user(&username, &password) {`
Evidence: `crates/moqui-core/src/web/mod.rs:1886-1895` `/// Query, then a form body. ... let mut pairs = request.query.clone();`
Evidence: `crates/moqui-core/src/user/login.rs:136` `password::burn_verify(password);`
Evidence: `crates/moqui-core/src/screen/mod.rs:390-394` `// a device's request reads no key, Basic credentials or login parameters ... Some(_) => (None, false),`
Goes in: HTTP authentication and authorization.

### A5. How a username is looked up at each sign-in  [ANON]
Draft: A password login, an internal login and the SSH key login find the account by `username` equal to the text given, with no trim and no case folding (`find_username`, `find_username_cached`); case sensitivity is the database's. A login key, a device key and a scoped key find the account by the key's `userId`. An app password finds its row by hash, then requires the row's account `username` to equal the given name trimmed and compared without ASCII case. `update#Password` finds by `userId`, else by exact `username`. `reset#Password` finds by `userId`, then exact `username`, then `emailAddress` equal to the `username` given. `create#UserAccount` and `update#UserAccount` refuse a `username` or `emailAddress` that another account has, compared without case. The "same user keeps its session id" test of a password login compares the typed name with the session's username exactly.
Evidence: `crates/moqui-core/src/user/login.rs:1634-1638` `facade.find(USER_ACCOUNT)?.eq("username", Value::string(username)).one()?`
Evidence: `crates/moqui-core/src/user/login.rs:718` `if !account_username.eq_ignore_ascii_case(username.trim()) {`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:190` `<!-- NOTE: not using ignore-case here, for PW update required exact username match -->`; `:419-420` `<field-map field-name="emailAddress" from="username"/>`; `:99` `<econdition field-name="username" ignore-case="true"/>`
Goes in: Cross-cutting controls, Login lockout and passwords.

### A6. Lockout: what restarts it and what counts  [ANON]
Draft: While an account is disabled, every sign-in attempt on it (a password, a login key, an app password, `issue_device_key`, a re-authentication) is refused without checking the credential and is counted as a failed login. Once the count is past `max-failures`, each counted failure writes `disabled = Y` and `disabledDateTime = now`, so the window restarts at every attempt. A wrong `oldPassword` in `update#Password` and a wrong second factor code (`validate#UserAuthcFactorCode` with `countFailure`) count as failed logins too. `update#Password` does not read the account's `disabled` state before it checks `oldPassword`. No more password checks of one user run at once than the failures the account has left (`LoginCheck`). A login history row is written at most once a minute per user.
Evidence: `crates/moqui-core/src/user/login.rs:1305-1309` `if still_disabled(account, now) { if !user_id.is_empty() { increment_failed(facade, &user_id)?; } return Err(Error::new(INVALID_LOGIN)); }`
Evidence: `crates/moqui-core/src/user/login.rs:1736-1746` `let disable = next > policy::max_failures(); ... let when = if disable { now_value() } else { row_value(row, "disabledDateTime") };`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:157` `refresh disabledDateTime even when already disabled so the window restarts`
Evidence: `crates/moqui-core/src/user/login.rs:468` `if let Err(err) = gate_account(&facade, &account, now) {` (in `internal_login`, which key and app password logins reach through `recorded_login`)
Evidence: `crates/moqui-core/src/user/login.rs:148-150` `let left = policy::max_failures() + 1 - field_i64(&account, "successiveFailedLogins").unwrap_or(0); ... LoginCheck::enter(&user_id, left)`
Goes in: Cross-cutting controls, Login lockout and passwords.

### A7. Second factor at the web layer  [ANON]
Draft: A password login asks for a second factor when the user has a `moqui.security.UserAuthcFactor` row in date, or is in a `UserGroup` with `requireAuthcFactor = Y` (`second_factor_required`; the same rule is `get#UserAuthcFactorRequired`). The password stage leaves the user signed out and sets the session attributes `moquiPreAuthcUsername` and `moquiAuthcFactorRequired`. The code is taken by `Login/login`, `SecondFactor/verifyUserAuthcFactor`, `/rest/login` and `/rest/verifyOtp`, each through `validate#ExternalUserAuthcCode` (`anonymous-all`), which reads the user from the session attribute. Codes: TOTP with HMAC-SHA1, six digits, 30 seconds, one step either side, a 160-bit secret; single-use codes of six digits valid 24 hours (sent by email or SMS) and of eight digits valid a year (printed), stored as the conf password hash type (SHA-256) of a fixed salt and the code. A user with no factor row gets a code at `UserAccount.emailAddress` (`UserAccountEmail`). `Login/sendOtp`, `SecondFactor/sendOtp` and `/rest/sendOtp` send a code for the pre-authenticated or signed-in user with no limit of their own; `send_reauth_code` allows one send per 30 seconds per session. A wrong code counts as a failed login. `get#ExternalUserAuthcFactorInfo` (`anonymous-view`) answers the email addresses and phone numbers of the pre-authenticated user's sendable factors. In `update#Password` a valid code stands in for `oldPassword` when the pre-authenticated or signed-in user is the account being changed. The same password change transitions are `Login/changePassword` and `ChangePassword/changePassword`; `Login/changePassword` signs the user in with `internalLoginUser` when the change succeeds.
Evidence: `crates/moqui-core/src/user/factor.rs:43-62` `pub fn second_factor_required(user_id: &str) ... .eq("requireAuthcFactor", Value::string("Y"))`
Evidence: `crates/moqui-core/src/user/login.rs:201-202` `session::set_session_attribute(PRE_AUTHC_USERNAME, Some(&account_username)); session::set_session_attribute(AUTHC_FACTOR_REQUIRED, Some("true"));`
Evidence: `crates/moqui-core/src/user/totp.rs:25-27` `pub(super) const DIGITS: u32 = 6; pub(super) const STEP: u64 = 30; pub(super) const SKEW: u64 = 1;`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:746` `default="Date.now() + 86400000"`, `:766` `ec.user.randomCode(6)`, `:709` `default="Date.now() + 365 * 86400000"`, `:733` `ec.user.randomCode(8)`
Evidence: `crates/moqui-core/src/user/factor.rs:32` `const SINGLE_USE_SALT: &str = "SaltySalt";`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:570` `factorOption: ['UafEmail', 'UafSms'].includes(factor.factorTypeEnumId) ? factor.factorOption : null`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:221-227` `codeUsername ... == username ... validate#UserAuthcFactorCode ... <set field="codeVerified" from="true"/>`
Evidence: `runtime/components/base/webroot/screen/webroot/Login.xml:111` `<set field="loginSuccess" from="ec.user.internalLoginUser(username)"/>`; `runtime/components/base/webroot/screen/webroot/ChangePassword.xml:20` `<service-call name="org.moqui.impl.UserServices.update#Password"/>`
Goes in: Cross-cutting controls, Login lockout and passwords (a new "Second factor" paragraph).

### A8. Secret comparisons in the sign-in code  [ANON]
Draft: The session cookie MAC is compared by `Mac::verify_slice`. The session token, and a legacy password hash, are compared by `moqui_lib::codec::constant_time_eq`, which hides content and not length. An argon2 hash is verified by the `argon2` crate. A TOTP code is compared by an XOR fold over each of three steps. A shared device's secret hash is compared by `same_hash` (XOR fold). A login key, an app password and a device registration code are found by an equality query on their SHA-256 hash. A single-use code is compared in `validate#UserAuthcFactorCode` by the script `==` of two hash strings.
Evidence: `crates/moqui-core/src/user/session.rs:3041` `Ok(mac.verify_slice(tag).is_ok())`
Evidence: `crates/moqui-core/src/screen/render.rs:2700` `Ok(!constant_time_eq(presented.as_bytes(), expected.as_bytes()))`; `crates/moqui-lib/src/codec.rs:38` `left.len() == right.len() && left.iter().zip(right).fold(0_u8, |acc, (a, b)| acc | (a ^ b)) == 0`
Evidence: `crates/moqui-core/src/user/password.rs:91` `Ok(constant_time_eq(hashed.as_bytes(), stored.as_bytes()))`
Evidence: `crates/moqui-core/src/user/totp.rs:96-100` `.fold(0u8, |differ, (left, right)| differ | (left ^ right)); found |= differ == 0;`
Evidence: `crates/moqui-core/src/user/login.rs:602-605` `.find(USER_LOGIN_KEY)?.eq("loginKey", Value::string(&hashed)).one()?`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:679` `<if condition="userAuthcFactor.get('factorOption') == ec.user.singleUseCodeHash(code)">`
Goes in: Cross-cutting controls, Login lockout and passwords.

### A9. First administrator setup: who reaches it  [ANON]
Draft: `Login/createInitialAdminAccount` is a transition of a `require-authentication="false"` screen and calls `create#InitialAdminAccount` for any caller from any address while `get#InitialAdminNeeded` answers `needed`. A request with no session cookie needs no session token. The terminal's login dialog reaches the same two services with no user, over HTTP (`/Login/initialAdminNeeded`, then the post) and in process (`crates/moqui-host/src/tui.rs`). The check and the create are two steps with no lock between them.
Evidence: `runtime/components/base/webroot/screen/webroot/Login.xml:16` `default-menu-include="false" require-authentication="false" history="false"`; `:116-117` `<transition name="createInitialAdminAccount"> <service-call name="org.moqui.impl.UserServices.create#InitialAdminAccount"/>`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:498-503` `<service-call name="...get#InitialAdminNeeded" out-map="adminNeeded"/> <if condition="!adminNeeded.needed"> ... <service-call name="create#moqui.security.UserGroupMember" in-map="{userId: userId, userGroupId: 'ADMIN'}" disable-authz="true"/>`
Evidence: `crates/moqui-core/src/screen/render.rs:1702` `if !job.header_authenticated && !job.new_session && csrf_rejected(job, &transition)? {`
Evidence: `crates/moqui-host/src/tui.rs:605-618` `/// create#InitialAdminAccount with no user ... self.on_pool_anonymous(move || anonymous_service(CREATE_INITIAL_ADMIN, &parameters))?;`
Goes in: Cross-cutting controls, Login lockout and passwords (beside the `create#InitialAdminAccount` sentence).

### A10. TLS settings of the HTTPS listener  [ANON]
Draft: The HTTPS listener's `rustls::ServerConfig` uses the `aws_lc_rs` provider with rustls's default protocol versions and cipher suites, and asks for no client certificate (`server_config`, `crates/moqui-host/src/tls.rs`). The certificate is chosen by server name from `runtime/cert`: the name, then `_wildcard.<parent>`, then the parent, then `default`; a ClientHello with no matching pair is refused. Pairs are `<name>.key` with `<name>.crt|.pem|.cer`, `<name>-key.pem` with `<name>.pem`, or a directory `<name>/` with `fullchain.pem|cert.pem` and `privkey.pem|key.pem`; the directory is read again at most every 5 seconds. With `instance_purpose=dev` and no pair, a self-signed certificate for `localhost`, `127.0.0.1` and `::1` is written as `localhost` and `default`. The TLS handshake has the `header-timeout` (30 seconds).
Evidence: `crates/moqui-host/src/tls.rs:149-153` `server_config`: `rustls::ServerConfig::builder_with_provider(Arc::new(aws_lc_rs::default_provider())).with_safe_default_protocol_versions()... .with_no_client_auth().with_cert_resolver(store);`
Evidence: `crates/moqui-host/src/tls.rs:440-456` `candidates`: `names.push(host); ... names.push(format!("_wildcard.{parent}")); names.push(parent); ... names.push("default".to_string());`
Evidence: `crates/moqui-host/src/tls.rs:63` `const RECHECK: Duration = Duration::from_secs(5);` and `:673` (`ensure_dev_cert`) `for stem in ["localhost", "default"] {`
Evidence: `crates/moqui-host/src/http.rs:742-745` `let secured = match limits.header { Some(limit) => tokio::time::timeout(limit, handshake).await.ok(),`
Goes in: HTTP container.

### A11. Web protection: per-client parts and how a path is matched  [ANON]
Draft: The per-client parts are the client rules, the user-agent rules, the `requests` `methods` list, the path rules, the rate limits, the bans and `connections` `max-per-client` (64 connections per client). All are skipped when per-client rules are off. A client is keyed by its IPv4 address or its IPv6 `/64` (`client-ipv6-prefix`); at most 100,000 clients are tracked (`max-tracked-clients`), and a client past that is not counted. A rate limit and a path rule match the request path as sent, with `%XX` decoded and without regard to ASCII case, leading slashes dropped; `.` and `..` segments and `~` segments are not removed, while the screen path drops them (`cleanup_path_names`). An `auth-failure` event is recorded when a login in the request returned the invalid-login error (`note_auth_failure`): a password, a login key, an app password, a shared device's cookie or code, a re-authentication's code. A wrong `oldPassword` in `update#Password` and a wrong code in the login flow are not such events.
Evidence: `crates/moqui-host/src/guard.rs:971` `if !self.conf().enabled || self.exempt(client, Some(host)) { return Ok(()); }` (before the methods check at `:1000`)
Evidence: `crates/moqui-host/src/guard.rs:917` `if !self.conf().enabled || self.conf().addressing.is_trusted(peer) || self.exempt(peer, None) { return Some(uncounted); }`; `runtime/components/base/framework/conf/MoquiDefaultConf.xml:857-858` `client-ipv6-prefix="64" max-tracked-clients="100000"> <connections max="${webapp_max_connections}" max-per-client="64"`
Evidence: `crates/moqui-host/src/guard.rs:296-297` `let path = path.to_ascii_lowercase(); let parts: Vec<&str> = path.trim_start_matches('/').split('/').collect();`
Evidence: `crates/moqui-core/src/screen/url.rs:651-668` `if path_name.is_empty() || path_name == "." { continue; } if path_name == ".." { clean.pop(); continue; } if let Some(rest) = path_name.strip_prefix('~') { ... continue; }`
Evidence: `crates/moqui-core/src/user/login.rs:116-117` `if result.as_ref().is_err_and(|err| err.message() == INVALID_LOGIN) { crate::web::note_auth_failure(); }`
Goes in: Cross-cutting controls, Web protection.

### A12. The option-set confs under `runtime/conf` that open more than the default  [ANON]
Draft: `runtime/conf/dev-group/MoquiGroupConf.xml` sets `ssh_port=2222`, `ssh_host=0.0.0.0` and `llm_gateway_enabled=true` (with `require-client="true"`), with `instance_purpose=production`. `runtime/conf/MoquiLoadTestConf.xml` turns the tarpit off for screens, transitions and services, sets `login` `history-store="false"` and `ssh_port=2222`. The edge, front, all-in-one and PASS confs set `webapp_web_protection=true`.
Evidence: `runtime/conf/dev-group/MoquiGroupConf.xml:17-18` `<default-property name="ssh_port" value="2222"/> <default-property name="ssh_host" value="0.0.0.0"/>`; `:26` `<default-property name="llm_gateway_enabled" value="true"/>`; `:37` `<gateway enabled="${llm_gateway_enabled}" require-client="true" timeout="300">`
Evidence: `runtime/conf/MoquiLoadTestConf.xml:10-15` `<artifact-execution type="AT_XML_SCREEN" tarpit-enabled="false"/> ... <user-facade><login history-store="false"/></user-facade>`; `:19` `ssh_port` `2222`
Evidence: `runtime/conf/edge/MoquiEdgeConf.xml:20`, `runtime/conf/all-in-one/MoquiAllInOneConf.xml:24`, `runtime/conf/pass/MoquiPassConf.xml:16` `<default-property name="webapp_web_protection" value="true"/>`
Goes in: How to read this (after the `MoquiDevConf.xml` paragraph).

### A13. `reset#Password` details  [ANON]
Draft: `reset#Password` answers the same public message whether or not an account was found. For a found account with an email address it stores the argon2 hash of a 12 character random password in `resetPassword`, at most once per `login` `disable-minutes` (5) per account, and sets `requirePasswordChange` to `Y` or `N` from `password` `email-require-change` (`false`). The reset password is accepted only as `oldPassword` in `update#Password`, for `email-expire-hours`; a login never takes it. It does not read the account's `disabled` state.
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:433-439` `minIntervalMin ... ec.user.loginRules.disableMinutes`; `:443` `ec.user.randomString(12)`; `:448` `userAccount.set("requirePasswordChange", ec.user.loginRules.emailRequireChange ? "Y" : "N")`
Evidence: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:239-249` `<if condition="userAccount.get('resetPassword')"> ... passwordsMatch(oldPassword, userAccount.get('resetPassword'), ...`
Evidence: `crates/moqui-core/src/user/login.rs:1569-1576` `password::passwords_match(password, &text_field(account, "currentPassword"), ...` (the login reads `currentPassword` only)
Goes in: Cross-cutting controls, Login lockout and passwords.

## B. Stale or wrong in the map

### B1. Connection limit default
Map says (old line 341): "| Connections / shutdown | 1024 / 30 s (code defaults) |"
Code says: `crates/moqui-host/src/http.rs:123` `connections: count("connections", "max", "webapp_max_connections", 4096),` (no `default-property` named `webapp_max_connections` in `MoquiDefaultConf.xml`)
Corrected text: "| Connections / shutdown | 4096 / 30 s (code defaults) |"

### B2. The per-client rule list leaves out the methods list and the per-client connection cap
Map says (old line 332): "Per-client rules (rate limit, ban, path rules, user-agent rules) are on when `webapp_trusted_proxies` is set, or when `webapp_web_protection` is `true`." and (old line 336) "| Methods | `GET, HEAD, POST, PUT, PATCH, DELETE, OPTIONS` |" in a table headed Default.
Code says: `crates/moqui-host/src/guard.rs:971` `if !self.conf().enabled || self.exempt(client, Some(host)) { return Ok(()); }` runs before `:1000` `if !self.conf().methods.is_empty() && !self.conf().methods.iter().any(|allowed| allowed == method) {`; `MoquiDefaultConf.xml:851` `The per-client parts (max-per-client, methods, rate-limit, ban and the rules)`
Corrected text: "Per-client rules (client rules, the `methods` list, rate limits, bans, path rules, user-agent rules and `max-per-client`, 64 connections) are on when `webapp_trusted_proxies` is set, or when `webapp_web_protection` is `true`. On a default install the `methods` list is not applied."

### B3. Request deadline exemptions
Map says (old line 371): "Exempt paths are `/notws`, `/termws`, paths starting with `/git/` ..., `/ci/runner/`, `/dav/`, and `/llm/v1`, and multipart uploads"
Code says: `crates/moqui-host/src/http/serve.rs:536` `let exempt = ["/xmpp-upload/", "/git/", "/ci/runner/", "/dav/", "/llm/v1"]` and `:626-629` `let socket = matches!(request.uri().path(), "/notws" | "/termws" | "/xmpp-websocket" | "/callws");`; `:621-625` the upload test is the request's `Content-Type` starting with `multipart/`.
Corrected text: "Exempt paths are `/notws`, `/termws`, `/xmpp-websocket`, `/callws`, paths starting with `/xmpp-upload/`, `/git/`, `/ci/runner/`, `/dav/` and `/llm/v1`, and any request whose `Content-Type` starts with `multipart/`; a multipart request to the screens has the deadline again once its body has arrived."

### B4. What an empty `webapp_http_bind` binds
Map says (old line 356): "`webapp_http_bind` empty binds every address."
Code says: `crates/moqui-host/src/lib.rs:1589-1592` `let ip = if host.trim().is_empty() { std::net::IpAddr::V4(std::net::Ipv4Addr::UNSPECIFIED) } else if host.trim() == "localhost" { std::net::IpAddr::V4(std::net::Ipv4Addr::LOCALHOST) }`
Corrected text: "`webapp_http_bind` empty binds `0.0.0.0`, every IPv4 address; `localhost` binds `127.0.0.1`; any other value must be an IP address."

### B5. Which responses get the conf response headers
Map says (old line 298): "Screen renders send `Content-Security-Policy: ...`, `X-Frame-Options: sameorigin`, `X-XSS-Protection: 1; mode=block`, and `X-Content-Type-Options: nosniff`. `Strict-Transport-Security: max-age=31536000` is on type `screen-secure`."
Code says: `crates/moqui-core/src/web/mod.rs:2237-2242` `apply_conf_headers(Some(factory), "screen-render", &mut response.headers, true); ... if request.https && !is_localhost(request.header("host").unwrap_or("")) { apply_conf_headers(Some(factory), "screen-secure", &mut response.headers, true); }`, called from `screen/mod.rs:228` (early errors, through `early_error`) and `:280` (every response of `serve_at_to`).
Corrected text: "Every response of the screen servlet chain (a screen, a transition, REST, a script servlet, an early error) gets the `screen-render` headers it did not set itself: ... . `Strict-Transport-Security: max-age=31536000` (no `includeSubDomains`) is added only to an https request whose `Host` is not `localhost` or under it. The host routes outside the chain (`/git`, `/dav`, `/health` and the others) were not traced for these headers."

### B6. When `session_cookie_key` is generated
Map says (old line 233): "Startup generates a value into `runtime/.env` when the property still ends in `CHANGEME`."
Code says: `crates/moqui-core/src/context/factory.rs:1812-1816` `let resolved = env::get_prop_or_env(&name); if !resolved.is_empty() { log_property(&name, &resolved, secret, false); continue; }` then `:1823` `if secret && value.ends_with("CHANGEME") && !leave_sentinel(&name) { value = generate_secret()?;`
Corrected text: "Startup generates a value into `runtime/.env` when neither the environment nor `runtime/.env` sets the property and the conf default ends in `CHANGEME`. A value set there is used as it is; `cookie_key` checks only that it is standard base64."

### B7. Tarpit counts with nobody signed in
Map says (old line 274): "Counts are per user."
Code says: `crates/moqui-core/src/user/authz.rs:703-704` `let user_id = current_user_id()?.unwrap_or_default(); let key = format!("{user_id}@{artifact_type}:{name}");` and `:889` `groups.insert("ALL_USERS".to_string());`
Corrected text: "Counts and locks are per user and artifact. Requests with nobody signed in share one count and one lock per artifact (an empty user id), under the `ALL_USERS` rules."

### B8. The fourth failure is not the only thing that starts the window
Map says (old line 260): "The account is disabled when `successiveFailedLogins + 1` is greater than `max-failures`, so the fourth failure starts the five-minute window."
Code says: `crates/moqui-core/src/user/login.rs:1736-1746` (quoted in A6): every counted failure past `max-failures` writes `disabledDateTime = now`, and `gate_account` counts an attempt on a disabled account.
Corrected text: "... so the fourth failure starts the five-minute window, and each later attempt on the account while it is disabled, with any credential, starts it again."

## C. Suspected weaknesses

### C1. An account disabled for good comes back by itself: four failed logins and a wait, or a password change  severity: High  confidence: confirmed in code
Where: `crates/moqui-core/src/user/login.rs:1303-1310`, `:1511-1520`, `:1736-1746`; `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:150-164`, `:166-283`, `:290`, `:382`; `runtime/components/base/webroot/screen/webroot/Login.xml:105-114`
Reached by: anonymous, `POST /Login/login` (or any request with Basic credentials or the account's login key) four times, then a sign-in five minutes later with the account's own password or key; or anonymous `POST /Login/changePassword` or `/ChangePassword/changePassword` with the account's `username`, `oldPassword` and a new password.
What happens: `disable#UserAccount` leaves `disabled = Y` and `disabledDateTime` null, which the login gate, the per-request session refresh and the map (old line 51) treat as closed for good. Route 1: each attempt on the disabled account is counted; the fourth sets `disabledDateTime = now`, which turns the permanent state into the five-minute lock, and after the window `still_disabled` is false, so the right password or key signs in and `finish_login` writes `disabled = N`. Route 2: `update#Password` never reads `disabled`, and `update#PasswordInternal` writes `disabled` from its parameter, whose default is `N`; `Login/changePassword` then signs the user in. `reset#Password` does not read `disabled` either, so the reset password works as `oldPassword` for route 2.
Evidence: `login.rs:1305` `if still_disabled(account, now) { ... increment_failed(facade, &user_id)?;`; `login.rs:1742` `let when = if disable { now_value() } else { row_value(row, "disabledDateTime") };`; `login.rs:1515-1519` `let Some(disabled_at) = field_millis(account, "disabledDateTime") else { return true; }; ... disabled_at.saturating_add(window_ms) > now`; `login.rs:1389-1392` `if failed_or_disabled(account) { ... fields.push(("disabled", Value::string("N")));`
Evidence: `UserServices.xml:290` `<parameter name="disabled" default-value="N"/>`, `:382` `<field-map field-name="disabled" from="disabled"/>`, `:278-279` `update#PasswordInternal ... in-map="{userId: userId, newPassword: newPassword, newPasswordVerify: newPasswordVerify}"`; `login.rs:1258` `("disabled", Value::string("N")),` in `update_password_fields`
Not confirmed: not run. Whether an application service that closes an account also sets `terminateDate` (which neither route undoes) was not traced; `revoke#AccountAccess` "leaves the account enabled" by the map. `Security.eecas.xml` has no rule on `UserAccount`.
Suggested fix: Never write `disabledDateTime` on an account that is disabled with none (in `write_failed_increment` and `increment#UserAccountFailedLogins`), or keep the administrative disable in its own field. Make `update#Password` and `reset#Password` refuse a disabled or terminated account, and stop `update#PasswordInternal` and `update_password_fields` from writing `disabled` unless the caller asked.

### C2. The password change form checks `oldPassword` with no lockout  severity: Medium  confidence: confirmed in code
Where: `runtime/components/base/framework/service/org/moqui/impl/UserServices.xml:166-283`; `Login.xml:105-114`; `ChangePassword.xml:19-23`
Reached by: anonymous, `POST /Login/changePassword` or `/ChangePassword/changePassword` with `username` (or `userId`), `oldPassword`, `newPassword`, `newPasswordVerify`; a request with no session cookie needs no session token.
What happens: The service counts a wrong `oldPassword` as a failed login but never reads `disabled` or `disabledDateTime`, so guessing goes on after the account locks, at the speed of argon2. A right guess changes the password and signs the caller in; for an account with a second factor the answer "Authentication code required for user" confirms the password. An unknown user returns before any hash is computed, so the response time tells whether a username exists (the same holds for `reset#Password`). The paths are also outside the `auth-failure` event (no `note_auth_failure`), and `/ChangePassword/**` is outside the `login` rate limit.
Evidence: `UserServices.xml:237-238` `<if condition="!userAccount.get('currentPassword') || !ec.user.passwordsMatch(oldPassword, userAccount.get('currentPassword'), ...` with no `disabled` test between `:187` and here; `:254-256` `increment#UserAccountFailedLogins ... <return message="${passwordUpdatePublicMsg}" .../>`; `:267` `<return message="Authentication code required for user ${username}" public="true" error="true"/>`; `:198` `<if condition="userAccount == null"><return message="${passwordUpdatePublicMsg}" .../></if>`
Not confirmed: not run; the tarpit has no seed rule for these transitions (`AgentTypeData.xml` rules are `AT_LLM` only), an operator's rule would slow it.
Suggested fix: Put the account gate of `check_password_login` (disabled window, concurrency bound, `burn_verify` for an unknown user, `note_auth_failure`) in front of the `oldPassword` check, in Rust, and call it from `update#Password`.

### C3. A locked account stays locked while anything keeps trying, its own API key included  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-core/src/user/login.rs:1303-1310`, `:449-470`, `:1736-1746`
Reached by: anonymous who knows a username: four wrong passwords (`/Login/login`, `/rest/login`, Basic on any path), then one attempt in every five minutes; or four wrong passwords once, when the account's own integration sends its `api_key` more often than every five minutes.
What happens: An attempt on a locked account is counted without checking the credential and rewrites `disabledDateTime`, so the window never ends while attempts continue. Key and app password logins pass through the same gate, so a valid key is refused during the lock and each of its requests extends the lock. The owner's password login is refused too; live cookie sessions go on. With per-client rules off (the default) nothing else limits it.
Evidence: `login.rs:468` `if let Err(err) = gate_account(&facade, &account, now) { return (None, Err(err)); }` (in `internal_login`); `login.rs:1736-1746` (quoted in A6); `UserServices.xml:157` `refresh disabledDateTime even when already disabled so the window restarts`
Not confirmed: not run.
Suggested fix: Do not restart the window on attempts made while the account is locked, and do not count a valid key or app password presented during a lock as a failed login.

### C4. Transitions with the default method run their actions on a GET with no token  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/render.rs:2667-2672`, `:2070-2098`; `crates/moqui-core/src/screen/definition.rs:383-387`; `crates/moqui-core/src/user/session.rs:3002`
Reached by: another site that makes a signed-in user's browser navigate (a link, a redirect, `window.open`) to a transition URL with no query string; the `SameSite=Lax` cookie is sent on a top-level `GET`.
What happens: The rule is in A1. A writing transition that needs no parameter, takes its parameter as a `path-parameter`, or reads its input from the session runs for the victim. `GET /Login/logout` and `GET /rest/logout` are two: each signs the session out and sets `hasLoggedOut`, which signs out the user's other sessions at their next request. The other affected transitions are another slice's list.
Evidence: `render.rs:2668` (quoted in A1); `Login.xml:77` `<transition name="logout">`; `rest.xml:101` `<transition name="logout" begin-transaction="false">`; `session.rs:3002` `let mut out = String::from("; HttpOnly; SameSite=Lax; Path=/");`
Not confirmed: which writing transitions in the applications take no query parameter was not listed here. A `GET` with a body is not refused by `insecure_transition`, but a browser cannot send one.
Suggested fix: Refuse a transition that runs actions and is not `read-only` unless the method is `POST`, `PUT`, `PATCH` or `DELETE` (or make `post` the default method for such transitions, as the implicit ones already are), and check `Sec-Fetch-Site` or `Origin` on every request with a session cookie.

### C5. Several sign-ins keep the session id; the forced password change flow never changes it  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/login.rs:54-61`, `:403-416`, `:514-516`; `Login.xml:105-114`
Reached by: someone who can put a `moqui.session` cookie they hold into a victim's browser (a sibling host setting a parent-domain cookie, or the network on plain http, where the cookie has no `Secure`), then waits for the victim to sign in through `Login/changePassword`, a login key header, or an administrator's Login as.
What happens: `login_user` rotates only when `password_login` returns `Ok`; an account with `requirePasswordChange` or an expired password returns the error before the rotation, and `Login/changePassword` then signs the user in with `internalLoginUser`, which does not rotate. The id the attacker planted is then a signed-in session. The cookie name has no `__Host-` prefix, and the first `moqui.session` pair of the header wins.
Evidence: `login.rs:55-56` `if password_login(username, password)? { session::rotate_on_password_login()?; }`; `login.rs:1320-1324` `if text_field(account, "requirePasswordChange") == "Y" { pre_authc(account, PASSWORD_CHANGE_REQUIRED); return Err(...)`; `Login.xml:111` `ec.user.internalLoginUser(username)`; `login.rs:398` `Does not rotate a bound session.`
Not confirmed: the Login as transition (`tools/screen/System/Security/UserAccount/UserAccountDetail.xml:36`) was not read past its call.
Suggested fix: Rotate the session id in `finish_login` whenever a bound web session's user changes from none or from another user, whatever the caller.

### C6. Logout keeps the session and its attributes; a password change ends nothing  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/login.rs:1042-1071`, `:1227-1245`; `crates/moqui-core/src/user/session.rs:1490-1506`, `:2763-2781`
Reached by: the next person to sign in on the same browser; a holder of a stolen session, login key or app password after the owner changes the password.
What happens: `logout` clears the user but keeps the session id and every attribute, and the next sign-in's new session is a copy of it, so attributes of the earlier user (the map's one-time values such as `newAccessToken`, `newAppPassword`, `singleUseCodes`, and application state) are in the next user's session. The `hasLoggedOut` flag that ends other sessions is cleared by the next person sign-in, including any request with the user's `api_key`, so a session that made no request in between stays signed in. `change_password` and `update#PasswordInternal` end no session and revoke no key.
Evidence: `session.rs:1498-1504` `session.user_id = None; session.username = None; ... session.csrf_token = None;` (attributes untouched); `session.rs:2772` `let mut born = old.clone();`; `login.rs:1394` `if person && logged_out { fields.push(("hasLoggedOut", Value::string("N"))); }`; `login.rs:484` `let (user_id, result) = internal_login(username, false, true);` (a key login is `person`)
Not confirmed: whether each screen that shows a one-time attribute removes it was not traced; `org.moqui.admin.IdentityServices` (which ends sessions and keys on request) was not read.
Suggested fix: At logout drop the session (retire the id and its attributes) and send a new anonymous one. At a password change end the user's other sessions and offer to end the keys.

### C7. The `login` rate limit covers part of the password checks and is passed by a dot segment  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/guard.rs:295-300`, `:1010-1035`; `crates/moqui-core/src/screen/url.rs:645-672`; `MoquiDefaultConf.xml:869-870`
Reached by: anonymous, when per-client rules are on: `POST /./Login/login`, `POST /x/../Login/login` or `POST /~x/Login/login`; Basic credentials or `authUsername` on any path; `POST /ChangePassword/changePassword`, `/ReAuth/password`, `/rest/verifyOtp`.
What happens: The limit's globs are matched against the path as sent; the screen path drops `.`, `..` and `~` segments, so the same transition is reached on a path the glob does not match. The same holds for any `path-rule` deny and any path-scoped limit a component adds. The listed other paths check a password or code and are not in the limit at all; only `all` (50 a second, burst 500) and the `auth-failure` ban apply to them.
Evidence: `MoquiDefaultConf.xml:869` `<rate-limit name="login" path="/Login/**,/rest/login,/rest/login/**,/SecondFactor/**" methods="POST"`; `guard.rs:297-299` `let parts: Vec<&str> = path.trim_start_matches('/').split('/').collect(); ... segments_match(&segments, &parts)`; `url.rs:651-657` (quoted in A11)
Not confirmed: not run; whether a token route (`/r/<token>/submit`) resolves with a dot segment was not traced.
Suggested fix: Normalize the path in `Guard::check` the way `cleanup_path_names` does before matching, or refuse a request path with `.`, `..` or `~` segments at the listener.

### C8. The first caller creates the administrator  severity: Medium  confidence: confirmed in code
Where: `Login.xml:116-120`; `UserServices.xml:487-505`
Reached by: anonymous, one `POST /Login/createInitialAdminAccount` from any address, from the moment the listener binds until an account exists.
What happens: The service checks only that no account exists but the seed ones. The listener binds `0.0.0.0` by default, so on a new install anyone who reaches the port before the operator does becomes a member of `ADMIN`. Two requests at once can both pass the check and both get an `ADMIN` account.
Evidence: `UserServices.xml:498-503` (quoted in A9); `crates/moqui-host/src/lib.rs:1589-1590` `let ip = if host.trim().is_empty() { std::net::IpAddr::V4(std::net::Ipv4Addr::UNSPECIFIED)`
Not confirmed: whether an install path (a setup command, seed data) creates an administrator before the listener starts was not traced.
Suggested fix: Take the first administrator only from loopback, or with a setup secret printed in the startup log; take a row lock or a unique marker row so only one create passes.

### C9. `reset#Password` rewrites `requirePasswordChange` for any account  severity: Low  confidence: confirmed in code
Where: `UserServices.xml:404-462`
Reached by: anonymous, `POST /Login/resetPassword` with a username or email address (the service is also `allow-remote="true"`), once per five minutes per account.
What happens: With the default `email-require-change="false"` the service sets `requirePasswordChange = N`, which removes an administrator's "must change at first sign-in" from a new account. With `true` it sets `Y`, which makes any user's next sign-in fail until they change their password. The unknown-user branch logs the caller's text and returns before the hash, so timing tells whether the account exists.
Evidence: `UserServices.xml:448` (quoted in A13); `:424` `<log level="warn" message="Password reset requested for unknown username [${username}]"/>`
Not confirmed: how the remote callers reach it (`/rpc`, REST) was not traced.
Suggested fix: Leave `requirePasswordChange` alone at reset; set it when the reset password is used in `update#Password`.

### C10. Dev conf: every origin is allowed with credentials  severity: Low  confidence: confirmed in code
Where: `runtime/conf/MoquiDevConf.xml:9`; `crates/moqui-core/src/web/origin.rs` `origin_allowed_by`; `crates/moqui-core/src/web/mod.rs:2318-2327`
Reached by: a page on another origin of the same site as the dev server (another port on `localhost`, a sibling host), whose requests carry the `SameSite=Lax` cookie.
What happens: With `*` the origin check passes every `Origin`, and the response echoes it with `Access-Control-Allow-Credentials: true` and exposes `X-CSRF-Token`, so that page reads responses and the session token and can post as the signed-in developer. A dev instance with Dev AIDE runs code as the server's user for such a session.
Evidence: `crates/moqui-core/src/web/origin.rs:158` `if allow.iter().any(|entry| entry == "*") { return true; }`; `mod.rs:2324` `headers.push(("Access-Control-Allow-Origin".to_string(), origin.to_string()));`; `MoquiDefaultConf.xml:837-839` `Access-Control-Allow-Credentials" value="true" ... Access-Control-Expose-Headers ... X-CSRF-Token,moquiSessionToken`
Not confirmed: not run in a browser.
Suggested fix: In the dev conf allow `localhost` and `127.0.0.1` origins of the server's own port only, or do not send `Access-Control-Allow-Credentials` when the match was `*`.

### C11. `/health` and `/metrics` trust a loopback TCP peer  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/http.rs:957-963`, `:1679-1684`
Reached by: any client, when a reverse proxy on the same host forwards every path.
What happens: Both routes allow a peer that is loopback or in `status-ips`, by the TCP peer, so every request the local proxy forwards is allowed. `/metrics` answers pool, queue, statement and web protection counts.
Evidence: `http.rs:1680-1683` `configured.split(',')...any(|item| !item.is_empty() && item == ip) || ip.parse::<IpAddr>().is_ok_and(|address| address.to_canonical().is_loopback())`
Not confirmed: nothing.
Suggested fix: When `client-ip-header` is believed for the peer, test the resolved client address as well as the peer.

### C12. Second factor details: a TOTP code works more than once; code sends are not limited in the login flow  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/totp.rs:89-106`; `UserServices.xml:688-694`, `:772-814`
Reached by: someone who has the account password and sees one TOTP code (replay within 90 seconds); someone who has the password and posts `Login/sendOtp` repeatedly.
What happens: Nothing records a TOTP step as used, so a code is accepted again for its step and the one after. Each `sendOtp` creates a new single-use row and sends an email or SMS; only the re-authentication path has the 30 second gap.
Evidence: `totp.rs:94` `for counter in step.saturating_sub(SKEW)..=step + SKEW {`; `UserServices.xml:693` `update#moqui.security.UserAuthcFactor" in-map="{factorId: ..., needsValidation: 'N'}"` (no last-used step); `crates/moqui-core/src/user/factor.rs:369-374` the gap is in `send_reauth_code` only
Not confirmed: whether `send#SmsMessage` has a limit of its own.
Suggested fix: Store the last accepted TOTP step on the factor and refuse a step not after it. Apply the send gap in `send#ExternalAuthcCode`.

### C13. A `session_cookie_key` set by the operator is not checked  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/session.rs:3057-3065`; `crates/moqui-core/src/context/factory.rs:1812-1816`
Reached by: an operator who sets `session_cookie_key=CHANGEME` or a short value in the environment or `.env`.
What happens: A value from the environment is never replaced. `CHANGEME` is valid base64 and decodes to six known bytes, and any length is accepted as the HMAC key. A forged MAC still needs a live session id (160 random bits), which is in `HttpSession`, `Visit.sessionId` and the telemetry attribute `session.id`.
Evidence: `session.rs:3062-3065` `STANDARD.decode(raw.trim().as_bytes()).map_err(|_| Error::new("session_cookie_key is not standard base64"))`
Not confirmed: whether the cluster join check (`cluster/mod.rs:868`) or the startup report refuses such a value.
Suggested fix: Refuse to start with a decoded key under 32 bytes or one ending in `CHANGEME`.

### C14. An anonymous tarpit lock is everyone's  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/authz.rs:703-704`, `:753-758`
Reached by: anonymous, when an `ArtifactTarpit` rule for `ALL_USERS` covers an artifact open to anonymous callers (`WebrootSecurityDemoData.xml` has one for every screen: 120 hits in 60 seconds, 60 second lock).
What happens: The count key and the lock row use an empty user id for every caller with nobody signed in, so one client that passes the limit on `/Login` locks the screen for every signed-out visitor for the lock time, and can repeat it.
Evidence: `authz.rs:704` `let key = format!("{user_id}@{artifact_type}:{name}");`; `authz.rs:755` `row.set("userId", Value::string(&user_id));`; `runtime/components/base/webroot/data/WebrootSecurityDemoData.xml:36-37` `ArtifactTarpit userGroupId="ALL_USERS" artifactGroupId="ALL_SCREENS" maxHitsCount="120" maxHitsDuration="60" tarpitDuration="60"`
Not confirmed: not run; the demo data type is not loaded in production.
Suggested fix: Key the anonymous count by the client address or the visitor.

## D. Not settled

- `/status`: the map (old line 314) says it uses `ec.user.getClientIp()`. The transition was not found under the names searched in `crates/moqui-core/src` and `crates/moqui-host/src`; stopped at `grep` for `status-ips` (only `http.rs` reads it).
- The map (old line 306) says `/notws`, `/termws` and the Assist event stream use the same origin list and answer 403. Only `notws.rs` `RequestSite` was read; `termws.rs` and the Assist stream were not.
- The map (old lines 264-268) on `check#RecentAuth` (five minutes, what counts): `login.rs` `LAST_AUTH` matches, `org.moqui.sso.RecentAuthServices` was not read.
- Whether C1 route 1 was intended to be closed elsewhere: `disable#UserAccount` and `enable#UserAccount` were read; the mr-boss and Mantle account services were not.
- Whether the HTTPS listener binds the same address as `webapp_http_bind`: `tls::plan` takes an `ip` argument; its caller was not read.
- `guard.rs` lines 500-640 (how `rate-limit`, `ban`, `client-rule`, `path-rule` elements are parsed, merged by name and turned off) and 1145-1429 (shared bans, the report) were not read; the map's old line 352 was checked only against `guard_share.rs`.
- The ACME paragraphs (old lines 360-369) were checked only for the constants (10 minutes, 60 seconds, 20 seconds, 60 and 180 seconds, the 15 minute lease) and the `acme-tls/1` accept path; the order, the store and the services' permissions were not read.
- The Cargo feature paragraph (old line 373) and the terminal paragraph (old line 375) were not checked.

## E. For other slices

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
