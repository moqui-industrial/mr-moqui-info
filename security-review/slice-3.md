# Slice 3: administration, identity and sign-in services

Paths are relative to the repository root. `base/` stands for `runtime/components/base/`, `admin/` for
`base/framework/service/org/moqui/admin/`, `UserServices.xml` for `base/framework/service/org/moqui/impl/UserServices.xml`.
Nothing was run; every statement is from reading the code.

## Read

Read whole (or every line that decides something):
- Map lines 1-31, 45-141, 258-271, 447, 452-454 of the frozen copy; `docs/security/Recent-Auth.md`.
- `base/framework/entity/Security.eecas.xml`; `crates/moqui-core/src/service/security_checks.rs` (all but the tail helpers).
- `crates/moqui-core/src/user/authz.rs` `is_permitted` (448-590); `user/preference.rs` `user_group_ids`, `has_permission`, `user_granted`.
- `base/framework/data/SecurityTypeData.xml` 20-230; the `ArtifactGroupMember` rows of `AdminConfigurationData.xml` and `AdminAuditData.xml` (names and `inheritAuthz` only).
- `UserServices.xml` 21-510 (preference, visit, login, create/update account, password, reset, initial admin) and 511-1070 (factor services); the key service definitions 1095-1190.
- `crates/moqui-core/src/service/sso.rs` 126-154, 167-410, 513-582, 583-672, 689-1105; `crates/moqui-host/src/sso.rs` 355-668.
- `crates/moqui-core/src/user/login.rs` 54-217, 395-512, 595-740, 1152-1213, 1303-1428, 1499-1545, 1620-1665.
- `crates/moqui-core/src/user/device.rs` 251-290, 398-466, 496-560, 676-834.
- `admin/Access.js` 60-140, 404-626, 1028-1166; `admin/Identity.js` 165-178, 218-370, 376-412, 510-600; `admin/AdminCalls.js`; `admin/OperationLib.js` 44-72.
- `base/webroot/screen/webroot/Login.xml` 20-135, `ChangePassword.xml`, `ReAuth.xml`; transitions of `sso.xml`, `Device.xml`, `SecondFactor.xml`.
- `base/tools/screen/System/Security/UserAccount/UserAccountDetail.xml` 17-100.

Sampled (function index, the permission check of each exported operation, not the bodies):
- `admin/Devices.js`, `ConfigurationSettings.js`, `ConfigurationLocalization.js`, `ConfigurationProviders.js`, `ConfigurationConnections.js`, `ConfigurationProtocols.js`, `ConfigurationMessageTypes.js`, `OperationJobs.js`, `OperationMail.js`, `OperationMessages.js`, `OperationRecovery.js`, `OperationTopics.js`, `DataTransfer*.js`, `Backups.js`, `Readiness.js`, `Audit.js`, `AccessCapabilities.js`, `AccessMatrix.js`. Pattern found: every exported operation starts with `lib.signedIn()` plus a `requireView`/`requireManage`/`hasPermission` check, or (DataTransfer) `lib.signedIn()` and then the target's own `importPermission`/`exportPermission`. No exported verb without a check was found by this scan; the scan reads the first 14 to 45 lines of each function only.
- `crates/moqui-core/src/service/user_keys.rs` (index: every service takes the current user, none takes a `userId`), `sso_app.rs` (constants and index), `recent_auth.rs` (constants), `protocol_admin.rs` and `sign_in_policy.rs` (permission constants), `crates/moqui-llm/src/constitution/services.rs` (permission checks of `store`, `store#ReferenceOrigins`).
- `docs/security/Shared-Devices.md`: its numbers (code 15 minutes by default, 5 to 60; idle 5 minutes to 30 days, a week by default; daily rotation, ten-minute grace) against `Devices.js` 273-275 and `device.rs` 63-68. They agree.
- The service names called by `base/tools/screen/System/{Access,Security,Settings,Audit}`.

Not reached: the bodies of `ConfigurationConnections.js` and `ConfigurationProviders.js` (secret handling, endpoint-change rule, `HELD_BEYOND`), `Access.js` grants (626-1027), `AccessCapabilities.js`, all of `Operation*.js`, `DataTransfer*.js`, `Backups.js`, `Readiness.js`, `Audit.js` beyond the scan; `sso_app.rs` bodies; `user/factor.rs`, `user/totp.rs`, `user/policy.rs`; `crates/moqui-host/src/sso.rs` 1-354 and the grant library behind `AuthorizationCodeGrant` (state, nonce, PKCE, ID token validation); `CertificateServices` (Rust in `moqui_host::acme`); `IdentityNewDevice.js`; the System screens' transitions under `Integrations`, `Protocols`, `Operations`, `Users`; map lines 72-137 were read but only spot-checked against code (grants and call paths), not statement by statement.

## A. Missing from the map

### A1. Browser SSO routes `/sso/login`, `/sso/callback`, `/sso/logout`  [ANON]
Draft: | SSO sign-in | `/sso/login`, `/sso/callback`, `/sso/logout` (GET) | compiled with the `sso` feature; a flow must be enabled | none; `login#User`, `handle#Callback` and `logout#User` are `authenticate="anonymous-all"` | none | The three transitions are `read-only="true"` and `require-session-token="false"`. `login` takes `authFlowId`, `returnTo` and `reauth`; `returnTo` is kept in the session only when `is_same_origin_redirect` accepts it. The flow's state is kept in the session attribute `moquiAuthFlowPending` and is removed when the callback starts, so one callback is taken per login. The callback reads only `code`, `state`, `iss`, `error`, `error_description` and `error_uri` from the request. The redirect URI is `<base>/sso/callback`, where the base is the configured base URL or, when that has no scheme, the scheme and host of the request URL. `logout` ends the local login of whatever session calls it, then redirects to the provider's end-session URL or to a same-origin `returnTo` or `/Login`. An `AftSaml` flow is refused ("SAML, which is not available in this port"). |
Evidence: `base/webroot/screen/webroot/sso.xml:19` `<transition name="login" read-only="true" require-session-token="false">`; `:28` `<transition name="callback" read-only="true" require-session-token="false">`; `:40` `<transition name="logout" read-only="true" require-session-token="false">`
Evidence: `base/framework/service/org/moqui/sso/AuthServices.xml:20` `<service verb="login" noun="User" type="rust" ... authenticate="anonymous-all">`
Evidence: `crates/moqui-core/src/service/sso.rs:324-327` `let stored = session_attribute(PENDING)...; set_session_attribute(PENDING, None);`; `:340-349` the filter on `"code" | "state" | "iss" | "error" | "error_description" | "error_uri"`; `:126-136` `base()`; `:226` `"AftSaml" => { return Err(... "is SAML, which is not available in this port")`; `:551-580` `logout`
Goes in: the routes table beside the `/sso/app*` row (old line 447).

### A2. Sign-in by key, app password, SSH key or provider asks no second factor  [USER]
Draft: `second_factor_required` is asked only by the password login (`authenticate` in `crates/moqui-core/src/user/login.rs`). A login by `UserLoginKey` (`api_key`, `login_key`, an access token), by app password, by SSH key, by an identity provider (`login_external_user`) and `ec.user.internalLoginUser` go through `internal_login`, which checks the account gate (disabled, `terminateDate`), `displayAccount`, `requirePasswordChange`, password expiry and `ipAllowed`, and no factor. A group's `requireAuthcFactor` therefore binds password sign-ins only.
Evidence: `crates/moqui-core/src/user/login.rs:198` `if !user_id.is_empty() && super::factor::second_factor_required(&user_id)? {` (the only caller in `login.rs`); `:449-479` `internal_login` (`gate_account`, `is_display_account`, `post_password`, `finish_login`); `:497-498` `pub fn login_external_user(...) { recorded_login(username)?;`
Goes in: Login lockout and passwords.

### A3. Second factor services  [USER]
Draft: The factor services of `org.moqui.impl.UserServices` (`get#UserAuthcFactorInfo`, `validate#UserAuthcFactorCode`, `create#SingleUseAuthcCodes`, `create#SingleUseAuthcFactor`, `send#AuthcCodeEmail`, `send#AuthcCodeSms`, `create#UserAuthcFactorEmail`, `create#UserAuthcFactorSms`, `create#UserAuthcFactorTotp`, `setup#UserAuthcFactorTotp`, `invalidate#UserAuthcFactorEntry`) take a `userId` or `factorId` parameter, need a signed-in user, are not remote, and check neither that the id is the caller's nor a permission. What authorizes a call is the artifact authorization of the service or of the screen above it. `create#SingleUseAuthcCodes` returns up to 21 eight-digit codes, stored as hashes, good for a year by default. `setup#UserAuthcFactorTotp` returns the stored secret (`qrSecret`, `qrUri`) of the factor named. `send#AuthcCodeEmail` has `code` among its out-parameters. A second factor is required for a user who has any `UserAuthcFactor` in date (single-use codes count) or is in a group with `requireAuthcFactor` Y. The anonymous variants (`get#ExternalUserAuthcFactorInfo`, `send#ExternalAuthcCode`, `validate#ExternalUserAuthcCode`) act only on the session's `moquiPreAuthcUsername` or the signed-in user. Callers in this repository: `System/Security/UserAccount/UserAccountDetail.xml` and its `Verify*` subscreens (`ADMIN`), mr-boss `Commons/Settings/Account.xml` (passes `userId:ec.user.userId`), mr-marble `MyAccount/User/Account.xml` (no `in-map`), Mantle's `Invitations.js` and `Identity.js`.
Evidence: `UserServices.xml:704-711` `<service verb="create" noun="SingleUseAuthcCodes">` ... `<parameter name="userId" required="true"/>`; `:1035-1045` `<entity-find-one entity-name="moqui.security.UserAuthcFactor" value-field="userFactor">` ... `<set field="qrSecret" from="factorOption"/>`; `:824` `<parameter name="code"/>` (out of `send#AuthcCodeEmail`); `:603-611` `uafCount` / `requireAuthcFactor`; `:1052-1068` `invalidate#UserAuthcFactorEntry`
Goes in: Login lockout and passwords (a new paragraph "Second factors").

### A4. The password change route and what stands in for the old password  [ANON]
Draft: `/ChangePassword/changePassword` and `/Login/changePassword` call `update#Password` for the account a posted `userId` or `username` names. Without `ADMIN_PASSWORD` the caller gives the current password, or the unexpired reset password (`email-expire-hours`), or, when the account needs a second factor and the session's pre-authenticated or signed-in username is that account, a valid factor code alone. A holder of `ADMIN_PASSWORD` sets any account's password with no old password and no code. A wrong old password counts as a failed login; the service does not read `disabled` before it checks. A successful change writes `disabled` N and `requirePasswordChange` N. `/Login/changePassword` then signs the account in (`ec.user.internalLoginUser`). The `login` rate limit covers `POST /Login/**` and not `/ChangePassword/**`.
Evidence: `base/webroot/screen/webroot/ChangePassword.xml:19-20` `<transition name="changePassword"><service-call name="org.moqui.impl.UserServices.update#Password"/>`; `base/webroot/screen/webroot/Login.xml:105-111`
Evidence: `UserServices.xml:183` `hasPwAdminPermission`; `:221-227` `codeUsername ... == username` → `codeVerified`; `:237-256` old and reset password compare with `increment#UserAccountFailedLogins`; `:290` `<parameter name="disabled" default-value="N"/>`; `:382` `<field-map field-name="disabled" from="disabled"/>`
Evidence: `base/framework/conf/MoquiDefaultConf.xml:869` `<rate-limit name="login" path="/Login/**,/rest/login,/rest/login/**,/SecondFactor/**" methods="POST"`
Goes in: Login lockout and passwords.

### A5. Account services with no check of their own  [ADMIN]
Draft: `UserServices.update#UserAccount`, `enable#UserAccount` and `disable#UserAccount` take any `userId` and check no permission; `update#UserAccount` takes every non-key field of `UserAccount` but the password, lockout and logout fields (so `username`, `emailAddress`, `ipAllowed`, `externalUserId`, `externalAuthFlowId`, `displayAccount`, `terminateDate`). Their artifact authorization decides. `create#UserAccount` is `authenticate="anonymous-all"`, not remote, with the same field list. The SSO account sync calls `update#UserAccount` and entity-auto `create#moqui.security.UserAccount` with authorization off.
Evidence: `UserServices.xml:121-126` `<service verb="update" noun="UserAccount">` ... `<auto-parameters entity-name="moqui.security.UserAccount" include="nonpk">`; `:388-403`; `:80`
Evidence: `crates/moqui-core/src/service/sso.rs:771` `call("org.moqui.impl.UserServices.update#UserAccount", parameters)?;`; `:776`
Goes in: Login lockout and passwords, or the Admin block after the identity paragraph (old line 51).

### A6. Access tokens, app passwords and SSH keys of the current user  [USER]
Draft: `UserServices.create#UserAccessToken`, `find#UserAccessTokens`, `revoke#UserAccessToken`, `create#UserAppPassword`, `get#UserAppPasswords`, `revoke#UserAppPassword`, `create#UserSshKey`, `find#UserSshKeys`, `delete#UserSshKey` (Rust, `service/user_keys.rs`) act on the signed-in user only; none takes a `userId`. They write with authorization off. A token or app password is returned once and stored as a hash. `create#UserAccessToken` takes `expireDays` (90 by default, any positive number). None asks for a recent sign-in.
Evidence: `crates/moqui-core/src/service/user_keys.rs:93-94` `fn current_user()`; `:216-229` `create_access_token` (`.filter(|days| *days > 0.0).unwrap_or(DEFAULT_TOKEN_DAYS)`, `disable_authz`); `:382-401`
Goes in: beside the `/qapps/clientDevices` and `gatewayKey` rows (old lines 444-446), or Login lockout and passwords.

### A7. `ALWAYS` grants to `ALL_USERS` that inherit  [USER]
Draft: Three artifact groups are granted to `ALL_USERS` as `AUTHZT_ALWAYS` with inheritable members: `DriveDeviceServices` (nine `FileServices` verbs), `XmppClientServices` (`ChatServices` and `XmppServices` verbs) and `ConstitutionServices`. An `ALWAYS` record is returned before a deny is applied, and below a frame that holds an inheritable `ALWAYS` every service, entity and other artifact is permitted before its own records are read, a deny included. So a deny cannot close these services for a group, and everything they call runs with no artifact check; the services' own checks are the only wall. `EDGE_DELEGATE` (to the `EDGE_DELEGATE` group) is the same shape. Every other `ALL_USERS` grant under `runtime/components/base` is `AUTHZT_ALLOW`.
Evidence: `base/framework/data/SecurityTypeData.xml:57-61`; `base/framework/data/XmppSecurityData.xml:21-27`; `base/framework/data/AgentTypeData.xml:223-227`
Evidence: `crates/moqui-core/src/user/authz.rs:493-500` `if last.inheritable && last.authz_type.as_deref() == Some(AUTHZT_ALWAYS) && ... { return Ok((true, last.clone())); }`; `:553` `AUTHZT_ALWAYS => return Ok((true, AuthInfo::from_check(check, &user_id, true))),`
Goes in: HTTP authentication and authorization (after old line 27).

### A8. A permission granted to `ALL_USERS` needs a membership row  [USER]
Draft: `ec.user.hasPermission` and the sealed-permission checks read the user's own `UserGroupMember` rows and then `UserGroupPermission`; `ALL_USERS` is added to a user's groups for artifact authorization and preferences only. A `UserGroupPermission` on `ALL_USERS` therefore counts only for a user with a `UserGroupMember` row in `ALL_USERS`. The shared-device check is stricter: `display_account_refusal` counts `ALL_USERS`.
Evidence: `crates/moqui-core/src/user/preference.rs:270-291` `user_granted` (`facade.find(GROUP_MEMBER)?.eq("userId", ...)`); `crates/moqui-core/src/service/security_checks.rs:284-285` (comment and `user_has_permission`); `crates/moqui-core/src/user/device.rs:417` `for group in super::preference::user_group_ids(Some(user_id))?`
Goes in: HTTP authentication and authorization (the privileged groups paragraph, old line 45).

### A9. Translation row services in the configuration grant  [USER]
Draft: `ConfigurationServices.validate#MessageTranslationRow`, `apply#MessageTranslationRow` and `export#MessageTranslationRows` are members of `AdminConfigurationServices` (ALL_USERS, inheritable ALLOW). They are the row services of the `messageTranslations` import and export targets; validate and apply check `ADMIN_SETTINGS_MANAGE` (apply through `store#LocalizedMessage`), export `ADMIN_SETTINGS_VIEW`.
Evidence: `base/framework/data/AdminConfigurationData.xml:435`, `:466`; `admin/ConfigurationLocalization.js:397-398` `function validateMessageTranslationRow(p) { lib.requireManage(MANAGE)`; `:437-438` `lib.requireView(VIEW, MANAGE)`
Goes in: Delegated configuration (old line 55).

## B. Stale or wrong in the map

### B1. Who may change a privileged group's membership
Map says (old line 45): "Creating, updating, or deleting membership in those groups is allowed only when the caller is already a member."
Code says: `crates/moqui-core/src/service/security_checks.rs:75-79` `if !privileged_groups().contains(user_group_id) { return Ok(()); } if without_authz(|| user_in_group(facade, user_group_id))? { return Ok(()); }`
Corrected text: Creating, updating, or deleting a membership in one of those groups is allowed only when the caller is a member of that same group. A member of `ADMIN` who is not in `ADMIN_ADV` or `SYSMSG_RECEIVE` cannot add a member to either; a first member of `SYSMSG_RECEIVE` comes only from a data load or a call with authorization disabled.

### B2. Credentials "metadata only"
Map says (old line 51): "credentials are metadata only (no secret, hash, verifier, factor option or recovery code)"
Code says: `admin/Identity.js:405-409` `for (const row of rows(LOGIN_KEY, {userId}).filter(live)) { ... credentials.push({ kind, credentialId: row.loginKey,`
Corrected text: Credentials are metadata only (no secret, verifier, factor option or recovery code); a login key, access token or device key is named by its stored hash (`credentialId` is `UserLoginKey.loginKey`), which no login takes as a key.

### B3. Root screens that do not require a user
Map says (old line 452): "Other root screens that do not require a user: `Login` (`false`), `ChangePassword` (`false`), `SecondFactor` (`anonymous-all`), `echopath` ..., the `error` screens, `emailOAuth`, `sso`, `PublicShell`, `assist`, and `rest`. `apps` is `false`"
Code says: `grep -l 'require-authentication="(false|anonymous-all|anonymous-view)"' base/webroot/screen/webroot/*.xml` also lists `Device.xml`, `ReAuth.xml`, `ChatKeys.xml`, `find.xml`, `qapps.xml`, `rum.xml`, `WebPush.xml`; e.g. `base/webroot/screen/webroot/ReAuth.xml:10` `require-authentication="false" ... standalone="true"`, `Device.xml:20` `require-authentication="false"`
Corrected text: add `Device` (`false`), `ReAuth` (`false`; each transition answers 401 without a user), `ChatKeys`, `find`, `qapps`, `rum` and `WebPush` to the list, each with its own mode. `/find` is named nowhere in the map (not read here: routes slice).

### B4. An operation's owner service is authorized by inheritance
Map says (old line 90): "`get#JobRunItems` calls the service the job's owner registered (`itemsService`) as the caller, so the owner's permission and scope decide"; (old line 81) "or the owner's own service, which checks the owner's permission and scope".
Code says: `base/framework/data/AdminConfigurationData.xml:204`, `:353`, `:367`, `:371` `AdminOperationServices` members with `inheritAuthz="Y"`; `admin/OperationLib.js:65` `out = ec.service.sync().name(serviceName).parameters(parameters).requireNewTransaction(true).call() || {}` (used by `OperationMail.js:154,438`, `OperationRecovery.js:105,295`, `OperationJobs.js:1133`)
Corrected text: An owner's service registered for recovery, the mail queue or a job's items is called directly below an `OperationServices` frame, whose `ALL_USERS` ALLOW is inheritable, so its artifact authorization is inherited and only the check inside the owner's service decides. `DataTransferServices.call#TargetService`, `AuditServices.call#ChangeSource` and `ReadinessServices` cut that inheritance (`inheritAuthz` N); `OperationServices` has no such step.

### B5. Login-as "a different username"
Map says (old line 477): "`System/Security/UserAccount/UserAccountDetail.xml` | `ADMIN_LOGIN_AS` for login-as, and a different username"
Code says: `base/tools/screen/System/Security/UserAccount/UserAccountDetail.xml:31-37` `<transition name="loginAs"> <parameter name="loginAsUsername"/> ... <if condition="ec.user.hasPermission('ADMIN_LOGIN_AS')"><then><script>ec.user.internalLoginUser(loginAsUsername)</script>`; `:85` `<set field="canLoginAs" from="ec.user.hasPermission('ADMIN_LOGIN_AS') && userAccount && ec.user.username != userAccount.username"/>`
Corrected text: The `loginAs` transition checks `ADMIN_LOGIN_AS` and calls `ec.user.internalLoginUser` with the posted `loginAsUsername`; the different-username test is on the button only. The login writes no `UserLoginHistory` row, keeps the session id, and does not compare the target's groups with the caller's.

### B6. What a sign-in is verified by
Map says (old line 57): "A change of what a sign-in is verified by (the token signature, the nonce) disables the provider the same way"
Code says: `crates/moqui-core/src/service/sso.rs:207-208` `preferred_jws_algorithm, use_nonce: field(&row, "useNonce") == "Y",`; the only reader outside `Debug` is `crates/moqui-host/src/sso.rs:403` `if !config.preferred_jws_algorithm.is_empty() && config.preferred_jws_algorithm == "ES512" { return Err(` ; no code reads `use_nonce`.
Corrected text: `OidcFlow.useNonce` and `preferredJwsAlgorithmEnumId` are stored and a change of either disables the provider, but the sign-in reads the algorithm only to refuse `ES512` and never reads `useNonce`. Whether the grant library always checks the nonce and the signature was not traced.

### B7. SAML
Map says (old line 57): "administer `moqui.security.sso.AuthFlow` with its OpenID Connect, OAuth and SAML row"
Code says: `crates/moqui-core/src/service/sso.rs:226` `"AftSaml" => { return Err(LibError::new(format!("AuthFlow {auth_flow_id} is SAML, which is not available in this port")))`; `admin/ConfigurationProviders.js:610-611` `if (flow.authFlowTypeEnumId === "AftSaml") return refused("UNSUPPORTED_TYPE", "SAML sign-in is not available in this build"`
Corrected text: add "A SAML row is kept and listed; no SAML sign-in exists, and `login#User`, `check#Flow` and the enabling of a SAML provider are refused."

Checked and found to agree with the code: old line 45 (the default lists, the three EECAs, `ends_sooner`), old line 47 (`AdminAccessServices` an inheritable ALLOW; `requireView`/`requireManage`; refusal codes sampled), old line 51 (own sessions without permission, the current visit skipped in `end_sessions_using`, `heldBeyond`, `revoke#AccountAccess` refuses the caller's own account), old line 53 (code checks in `redeem`, `check_route`, display account rules), old line 59 (`link_allowed`, `sso_may_give`, `linked_account`, `unscoped_link_allowed`, `note_verified_address`, plain-claim field maps), old lines 98, 123, 134 (`AdminTransferCall`, `AdminReadinessServices`, `AdminAuditSource` not inheritable), old line 260 and 262 (conf values at `MoquiDefaultConf.xml:909-912`), old line 270 (attributes of the password and initial-admin services).

## C. Suspected weaknesses

### C1. A disabled account re-enables itself with a password change  severity: High  confidence: confirmed in code
Where: `UserServices.xml:166-282` (`update#Password`), `:284-385` (`update#PasswordInternal`)
Reached by: anonymous, `POST /ChangePassword/changePassword` or `/Login/changePassword` with the account's `username`, its current (or unexpired reset) password and a new password; a second factor code too when the account needs one.
What happens: `update#Password` never reads `disabled` or `terminateDate`. It calls `update#PasswordInternal` with three parameters, whose `disabled` parameter defaults to `N` and is written to the account. An account disabled for good (`disable#UserAccount`: `disabled` Y, no `disabledDateTime`, the state the map says ends sessions and refuses logins) becomes enabled, and `/Login/changePassword` then signs it in. `reset#Password` does not read `disabled` either, so the reset mail is sent for a disabled account and its reset password works as the old one. `terminateDate` still refuses the login.
Evidence: `UserServices.xml:278-279` `<service-call name="org.moqui.impl.UserServices.update#PasswordInternal" out-map="context" in-map="{userId: userId, newPassword: newPassword, newPasswordVerify: newPasswordVerify}"/>`; `:290` `<parameter name="disabled" default-value="N"/>`; `:382` `<field-map field-name="disabled" from="disabled"/>`; `:396-402` `disable#UserAccount` writes `{userId: userId, disabled: 'Y', disabledDateTime: null}`; `base/webroot/screen/webroot/Login.xml:110-111` `<if condition="updateSuccessful"><set field="loginSuccess" from="ec.user.internalLoginUser(username)"/></if>`
Not confirmed: not run. Whether Mantle's offboarding sets `terminateDate` as well as `disabled` was not read (it would still stop the login).
Suggested fix: In `update#Password` refuse an account that is disabled for good or past `terminateDate` unless the caller has `ADMIN_PASSWORD`; do not pass or default `disabled` from the password path (write it only in `create#UserAccount`).

### C2. `update#Password` tests passwords with no lockout and tells right from wrong  severity: Medium  confidence: confirmed in code
Where: `UserServices.xml:233-271`
Reached by: anonymous, `POST /ChangePassword/changePassword` (or `/Login/changePassword`) with any `username`.
What happens: The old password is compared whatever `disabled` and `successiveFailedLogins` say; a wrong one only increments the counter (and keeps the owner locked out). The answers differ: wrong is "Password could not be updated with the information provided."; right with a deliberately invalid new password is a policy message ("Password shorter than 8 characters") and nothing changes; right on an account with a second factor is "Authentication code required for user X". So the three-failure lockout of the login form does not bound guesses made here. `/ChangePassword/**` is not in the `login` rate limit, which is off anyway until per-client rules are on (old line 260).
Evidence: `UserServices.xml:237` `<if condition="!userAccount.get('currentPassword') || !ec.user.passwordsMatch(oldPassword, ...">`; `:254-256` `increment#UserAccountFailedLogins ... <return message="${passwordUpdatePublicMsg}"`; `:267` `<return message="Authentication code required for user ${username}" public="true" error="true"/>`; `:313`; `base/framework/conf/MoquiDefaultConf.xml:869`
Not confirmed: the `all` rate limit (50 a second) and any tarpit on the transition were not traced; argon2 cost per guess not measured.
Suggested fix: Apply the login gate (`gate_account`, and the one-at-a-time `LoginCheck`) before the old password is compared, answer one message for every failure, and add `/ChangePassword/**` to the `login` limit.

### C3. A signed-in session changes the password without the old one  severity: Medium  confidence: confirmed in code
Where: `UserServices.xml:210-229` with `:704-738` (`create#SingleUseAuthcCodes`); mr-boss `screen/Commons/Settings/Account.xml:110-124`
Reached by: whoever holds a signed-in session (a stolen cookie, an unlocked browser): post `createUserAuthcFactorSingleUse`, read the codes, post `changePassword` with one code and any text as `oldPassword`.
What happens: Issuing single-use codes needs no password and no recent sign-in. Having any factor in date makes `secondFactorRequired` true, and for the signed-in user (`codeUsername == username`) a valid code sets `codeVerified`, which skips the old password. The same session can also end the user's factors (`invalidate#UserAuthcFactorEntry`) and mint an access token (C7). The recent sign-in check (`check#RecentAuth`) guards none of these.
Evidence: `UserServices.xml:221-227` `<set field="codeUsername" from="ec.web?.sessionAttributes?.moquiPreAuthcUsername || ec.user.username"/> <if condition="codeUsername && codeUsername == username"> ... <set field="codeVerified" from="true"/>`; `:233` `<if condition="!codeVerified">`; `:603-611`; mr-boss `Account.xml:119-121` `create#SingleUseAuthcCodes" in-map="{userId:ec.user.userId, thruDate:thruDate, numberOfCodes:numberOfCodes}"`
Not confirmed: not run; how the codes kept in the session are shown was not read.
Suggested fix: Let a code replace the old password only for a pre-authenticated session (password already checked), never for a signed-in one; require `check#RecentAuth` for issuing codes, adding or ending a factor and creating keys.

### C4. Factor services act on any `userId`  severity: Medium  confidence: to check
Where: `UserServices.xml:532, 637, 704, 741, 815, 932, 963, 990, 1008, 1052`
Reached by: a user of any screen whose transition passes request parameters to these services; mr-marble `screen/MyAccount/User/Account.xml:29-42` calls them with no `in-map` (the screen's always-actions set `userId` from `ec.user.userId`; which wins over a posted `userId` was not traced) and mounts the tools `Verify*` subscreens, whose `sendAuthcCodeEmail` takes a posted `factorId`.
What happens: None of the services compares `userId` or the factor's owner with the caller, so the wall is each screen's parameter handling. With another user's id a caller would issue recovery codes for them, end their factors, or read a TOTP secret (`setup#UserAuthcFactorTotp` with `factorId`).
Evidence: `UserServices.xml:1052-1057` `<service verb="invalidate" noun="UserAuthcFactorEntry"> ... <parameter name="factorId" required="true"/> <parameter name="userId" required="true"/>` (no check follows); `:1035-1045`
Not confirmed: the order of always-actions and request parameters in a transition's implicit `in-map`; whether `MY_ACCOUNT` users reach these transitions.
Suggested fix: In each service refuse a `userId` that is not the caller's unless the caller holds `ADMIN_IDENTITY_MANAGE` (with `heldBeyond`), and never return a stored TOTP secret once the factor is verified.

### C5. `ADMIN` reaches the sealed permissions of `ADMIN_ADV` through another account  severity: Medium  confidence: confirmed in code
Where: `UserServices.xml:183-202`; `base/tools/screen/System/Security/UserAccount/UserAccountDetail.xml:23, 54-64`
Reached by: a member of `ADMIN` (holds `ADMIN_PASSWORD`, not `SSH_SHELL`, `SQL_RUNNER_WEB`, `TERMINAL_HOST`, `COMPONENT_DEPLOY`, `CONF_EDIT`, `ADMIN_LOGIN_AS`), on System › Security › User Accounts.
What happens: With `ADMIN_PASSWORD` `update#Password` sets any account's password with no further check, and the same screen issues single-use codes for, or ends the factors of, any account. So an `ADMIN` member sets the password of an `ADMIN_ADV` member, issues a code and signs in as them. The `heldBeyond` rule that `IdentityServices` applies to sessions and credentials is not applied here. The seal on those permissions holds against a grant, not against taking over a holder.
Evidence: `UserServices.xml:202` `<if condition="!hasPwAdminPermission">` (every check is inside it); `base/framework/data/SecurityTypeData.xml:71` `UserGroupPermission userGroupId="ADMIN" userPermissionId="ADMIN_PASSWORD"`; `:172-176` `ADMIN_ADV` grants; `UserAccountDetail.xml:56-57`
Not confirmed: other `ADMIN` routes to the same end (an entity edit of `UserAccount.currentPassword` or a `UserLoginKey` row in Tools) were not traced; if they exist this adds little.
Suggested fix: Apply `heldBeyond` in `update#Password` (admin path), `update#UserAccount` and the factor services when the target is another account.

### C6. `ADMIN_IDENTITY_MANAGE` assigns bundles though it is not sealed  severity: Medium  confidence: likely
Where: `admin/Access.js:1093-1120` (`applyGrantProposal`)
Reached by: a holder of `ADMIN_IDENTITY_MANAGE` without `ADMIN_ACCESS_MANAGE` (mr-boss `BOSS_ADMIN_IDENTITY`), through whatever screen or service calls `AccessServices.apply#GrantProposal` (Mantle's `Identity.js:631`, `SharedDevices.js:102`, `Lifecycle.js:454`).
What happens: `ADMIN_ACCESS_MANAGE` is sealed because it widens access, yet `apply#GrantProposal` writes the same memberships for a holder of the unsealed `ADMIN_IDENTITY_MANAGE`, for any `userId`, the caller's own included. The only bounds are `proposalBundles` (registered, not privileged for a non-member, no sealed permission carried, the bundle's `delegablePermissionId`), and none of the 150 `CapabilityBundle` rows under `runtime/components/addon` names a `delegablePermissionId`. An identity operator could so join `BOSS_ADMIN_CONFIGURE`, `BOSS_ADMIN_INTEGRATIONS`, `BOSS_ADMIN_OPERATIONS`, `BOSS_ADMIN_DATA` or any application's administrator bundle.
Evidence: `admin/Access.js:1095-1096` `if (!ec.user.hasPermission(MANAGE) && !ec.user.hasPermission("ADMIN_IDENTITY_MANAGE")) throw new Error(...)`; `:1098` `const account = text(p.userId) ? one("moqui.security.UserAccount", {userId: text(p.userId)}) : null`; `:106-108` `delegable`; `grep -c delegablePermissionId` over the addon bundle rows: 0
Not confirmed: whether Mantle's callers let the operator name their own account or an account outside their organization (not read: Mantle slice); which of those bundles carry a sealed permission.
Suggested fix: Refuse the caller's own account in `apply#GrantProposal` for a caller without `ADMIN_ACCESS_MANAGE`, and give administrative bundles a `delegablePermissionId`.

### C7. Long-lived credentials are minted from a session with no recent sign-in  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/service/user_keys.rs:216-229, 382-401, 137-176`
Reached by: any signed-in session, through a screen or REST path that calls `create#UserAccessToken`, `create#UserAppPassword` or `create#UserSshKey`.
What happens: A session holder gets an API key (no second factor at use, A2), an app password or an SSH key for the account without the password. `expireDays` has no upper bound.
Evidence: `user_keys.rs:222-226` `let days = text(parameters, "expireDays").and_then(|days| days.parse::<f64>().ok()).filter(|days| *days > 0.0).unwrap_or(DEFAULT_TOKEN_DAYS);`
Not confirmed: which routes call these (other slices).
Suggested fix: Ask `check#RecentAuth` in the three create services and cap `expireDays`.

### C8. Login-as leaves no evidence and has no bound  severity: Low  confidence: confirmed in code
Where: `base/tools/screen/System/Security/UserAccount/UserAccountDetail.xml:31-43`; `crates/moqui-core/src/user/login.rs:403-415`
Reached by: a holder of `ADMIN_LOGIN_AS` (`ADMIN_ADV`).
What happens: `internal_login_user` calls `internal_login` and not `recorded_login`, so no `UserLoginHistory` row is written, no audit row is written by the transition, and the session id is kept. The target is not compared with the caller (`heldBeyond`), and may be the caller's own or any account that is not a display account.
Evidence: `login.rs:409` `internal_login(username, false, finishes_factor).1?;` against `:484-487` `recorded_login` (`save_history`)
Not confirmed: whether an artifact hit or a log line records the transition with its parameter.
Suggested fix: Write an audit row (actor, target, visit) and apply `heldBeyond`.

### C9. `/sso/logout` signs the browser out on a GET  severity: Low  confidence: confirmed in code
Where: `base/webroot/screen/webroot/sso.xml:40-45`; `crates/moqui-core/src/service/sso.rs:551-580`
Reached by: any page the signed-in user opens that requests `/sso/logout` (an image or a link), on a build with the `sso` feature.
What happens: The transition is `read-only` with no session token and `logout#User` is `anonymous-all`; it calls `crate::user::logout()` for any session, SSO or not.
Evidence: `sso.xml:40` `<transition name="logout" read-only="true" require-session-token="false">`; `sso.rs:577` `crate::user::logout().map_err(...)`
Not confirmed: `SameSite` of the session cookie (a `Lax` cookie is still sent on a top-level navigation).
Suggested fix: Take the logout by POST with the session token, as `/Login/logout`.

### C10. Owner services run below `OperationServices` with inherited authorization  severity: Low  confidence: confirmed in code
Where: `admin/OperationLib.js:59-72`; `base/framework/data/AdminConfigurationData.xml:204, 353, 367`
Reached by: a holder of an `ADMIN_OPERATION_*` permission using recovery, the mail queue or a job's items.
What happens: See B4. An owner's registered service that relies on its artifact authorization, as the map warns for import targets below an app screen, is open to every holder of the operation permission. The transfer, audit and readiness families have a non-inheritable call step; this one does not.
Evidence: as B4.
Not confirmed: whether every registered owner service checks its own permission (registrations are other components' seed data).
Suggested fix: Call owners through a non-inheritable `call#OwnerService`, as `call#TargetService`.

### C11. The SSO sync writes an unverified `email` claim to `UserAccount.emailAddress`  severity: Low  confidence: likely
Where: `crates/moqui-core/src/service/sso.rs:601-650, 762-777`
Reached by: a user of an enabled provider whose profile `email` they control, with a field map of `email` onto `emailAddress`.
What happens: `map_fields` copies the claim whatever `email_verified` says, and the account is created or updated with it, authorization off. Anything that treats `UserAccount.emailAddress` as proof of a mailbox (`reset#Password` finds an account by it, `UserServices.xml:420`) reads an address its owner never confirmed. For an existing account `update#UserAccount` refuses a duplicate with "Email X is already in use. Login with username Y", which names another account and fails the sign-in.
Evidence: `sso.rs:649` `out.insert(destination, value);`; `:771`; `UserServices.xml:143` `message="Email ${emailAddress} is already in use. Login with username ${existingUaList[0].username}"`
Not confirmed: whether the callback's error text reaches the browser; which applications gate on `emailAddress` (Mantle invitations: not read).
Suggested fix: Map `email` only when `email_verified` is true, and give one generic refusal.

### C12. An anonymous reset can force a password change  severity: Low  confidence: confirmed in code
Where: `UserServices.xml:404-462`
Reached by: anonymous, `reset#Password` (`allow-remote="true"`, `/Login/resetPassword`), once per account per `disable-minutes`, when the conf sets `password` `email-require-change="true"` (default false).
What happens: The reset sets `requirePasswordChange` Y on the account named. Every login of it, by password, key, app password or provider, then fails in `post_password` until the password is changed.
Evidence: `UserServices.xml:448` `userAccount.set("requirePasswordChange", ec.user.loginRules.emailRequireChange ? "Y" : "N")`; `crates/moqui-core/src/user/login.rs:1320-1325`
Not confirmed: nothing.
Suggested fix: Require the change only when the reset password is used, not when it is requested.

### C13. `create#InitialAdminAccount` on a fresh instance  severity: Info  confidence: confirmed in code
Where: `UserServices.xml:464-505`
Reached by: anonymous, `/Login/createInitialAdminAccount`, while no `UserAccount` exists but `_NA_`, `_EDGE_` and agents' chat users.
What happens: The first caller becomes `ADMIN`. The check and the create are not under one lock, so two requests at once can both pass. An account made first by a provider sign-in or a registration turns the path off.
Evidence: `UserServices.xml:497-503`
Not confirmed: transaction isolation of the count.
Suggested fix: None needed beyond the documented rule; a unique marker row would close the race.

## D. Not settled

- Whether the grant library behind `AuthorizationCodeGrant` (`crates/moqui-host/src/sso.rs:412-421, 455-464`) always checks `state`, the nonce, PKCE and the ID token signature and audience: stopped at the builder calls; the library was not read.
- Whether a transition's implicit `in-map` takes a posted `userId` over one set in always-actions (decides C4 for mr-marble `MyAccount`): stopped at the screen XML.
- Whether REST honors `allow-remote="false"`: `base/tools/service/moqui.rest.xml:235, 243` map `POST /rest/s1/moqui/users` to `create#UserAccount` and `.../password/update` to `update#Password`, both not remote (`ADMIN` only by `MOQUI_API`).
- Whether a bulk `update_all`/`delete_all` on `UserGroupMember` or `UserGroupPermission` runs the security EECAs: not traced.
- `ConfigurationConnections.js` and `ConfigurationProviders.js`: that no read returns a secret, the endpoint-change rule and `HELD_BEYOND` were not read beyond the permission checks.
- `get#InstancePreference` has no permission check (`admin/ConfigurationSettings.js:301-308`); the map says so. Which preferences are registered as nonsecret was not read.
- `IdentityServices.call#OwnedResourceService` calls any service whose parameters match a contract by name (`userId` in, `resourceList` out, and so on) for any signed-in caller (`admin/IdentityServices.xml:162-184`); it is not remote. Which transitions pass a caller-chosen `serviceName` was not traced.
- `CertificateServices` and `IdentityNewDevice.js` were not read.
- Whether the seed data has a `SYSMSG_RECEIVE` member was not checked.

## E. For other slices

- Script sandbox: `UserSecurityChecks.endUserSessions`, `redeemDeviceCode`, `newDeviceCode` and `ec.user.internalLoginUser(username)` are host calls open to every script and decide no authority (`crates/moqui-core/src/script/host/globals.rs:309-312`, `user.rs:37`); any place that evaluates caller text as script reaches them.
- mr-marble: `screen/MyAccount/User/Account.xml:26-42` calls `update#Password` and the factor services with no `in-map`, and mounts the tools `Verify*` subscreens (`sendAuthcCodeEmail` takes a posted `factorId`); see C4.
- mr-mantle: `Identity.js:631`, `SharedDevices.js:102`, `Lifecycle.js:454` call `apply#GrantProposal`; check that an identity operator cannot name their own account (C6). `PartyServices.xml:756, 798, 908, 952` pass `context` to `create#UserAccount`/`update#UserAccount`, which accept `externalUserId`, `externalAuthFlowId`, `displayAccount`, `ipAllowed`, `terminateDate`.
- mr-boss: none of the 150 `CapabilityBundle` rows names a `delegablePermissionId`; `BOSS_ADMIN_IDENTITY` holds `ADMIN_IDENTITY_MANAGE`.
- Files / chat / AI: `DriveDeviceServices`, `XmppClientServices` and `ConstitutionServices` are `ALWAYS` and inheritable for `ALL_USERS` (A7): each listed verb must check the caller itself, and nothing it calls is checked.
- Web protection: `/ChangePassword/**` is outside the `login` rate limit (`MoquiDefaultConf.xml:869`).
- Database tools: whether an `ADMIN` data import runs with authorization off (the security EECAs skip then) decides whether `ADMIN` can grant itself a sealed permission.
- Routes: `find.xml`, `rum.xml`, `WebPush.xml`, `ChatKeys.xml` are root screens with `require-authentication` not `true` (B3).
- REST: `base/tools/service/moqui.rest.xml:233-246` (`users` resource: entity `PATCH` of `UserAccount`, `password/update`, `password/reset`).
- SSH: `ssh-server` `git-any-account` exists (`crates/moqui-host/src/ssh/server.rs:122`); not read here.
