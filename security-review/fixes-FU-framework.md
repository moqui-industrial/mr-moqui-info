# Framework follow-ups to the security review (FU-framework)

**RestClient method for mr-pass (item C), final name and signature:**

```
ec.service.rest()....addPropertyHeader(headerName, propertyName, baseUrlPropertyName)   // returns the client
```

mr-pass `service/pass/Transport.js` `authorityClient` should become:

```js
const backend = System.getProperty('pass_backend_url'),
    clientId = System.getProperty('pass_client_id')
if (!backend || !clientId || !System.isPropertySet('pass_client_secret'))
    fail('Unavailable', 'Remote authority is not configured')
const client = ec.service.rest()
    .uri(String(backend).replace(/\/$/, '') + '/rest/s1/pass/v1/sites/' + encodeURIComponent(siteId) + '/' + path)
    .method(method).timeout(30).followRedirects(false)
    .addHeader('x-pass-client', clientId)
    .addPropertyHeader('x-pass-client-secret', 'pass_client_secret', 'pass_backend_url')
```

Works with `call()` and `send()` (multipart too). Not with `call()` plus `denyInternal()` (refused). A request carrying a
property header never follows a redirect in either (the 3xx comes back). `System.getProperty('pass_client_secret')` is
now null, so Transport.js fails "Remote authority is not configured" until it is switched: merge the two together.

Branch `worktree-agent-a7c5f4a01330544d7`, from master `f7ebcb146`. Commits: see the end.

## A. Recent sign-in for an administrator acting on another account
- **Status:** fixed (framework). Two app callers need an mr-boss change (below).
- **Fix:** An administrator's action on another account needs a sign-in, or a confirmation, in the last five minutes
  (`org.moqui.sso.RecentAuthServices.require#RecentAuth`), as the owner's own: `check#AccountAction` asks it for
  another user's account when `recentAuth` (codes `create#SingleUseAuthcCodes`, factors `create#UserAuthcFactor*`,
  `setup#UserAuthcFactorTotp` without a factorId, `invalidate#UserAuthcFactorEntry`, and `update#UserAccount`'s email or
  provider link), after the permission and heldBeyond checks; `update#Password`'s administrator path (ADMIN_PASSWORD on
  another account) after heldBeyond; `revoke#AccountAccess` (Identity.js `revokeAccountAccess`) for any kind but
  sessions (keys, tokens, app passwords, SSH keys, phones, agents; reasonCode `reauthRequired`); Tools'
  `UserAccountDetail.xml` `loginAs` after heldBeyond. A caller with authorization disabled (jobs, setup, the lifecycle's
  scheduled steps) passes, as before. Tests: `framework/test/CredentialGuards.spec.js` "another account's factors need
  ADMIN_IDENTITY_MANAGE and a recent sign-in, ..." (stale administrator refused codes and password; after
  `reauthenticate#User` both go through; own-account features unchanged) and "... an administrator changes another's
  after one too" (email); `AdminSessions.spec.js` "revoke#AccountAccess ends ..." (stale refused, nothing ended;
  confirmed, all ended).
- **Not changed, on purpose:**
  - `reset#Password` (Tools "Reset Password"): anonymous-all and allow-remote; anyone may ask it for any account without
    signing in, and it only mails a reset password to the account's own address. A recent-sign-in rule on an
    administrator would protect nothing.
  - `revoke#Sessions` and `revoke#AccountAccess` with sessions only: ending sessions signs a user out, takes nothing
    over; an incident response stays one click. Say if the lead wants them under the rule too (one line in each).
  - `user_keys.rs` (SSH keys, access tokens, app passwords): it only ever acts on the caller's own rows (already under
    the rule since G2); no service makes another user's keys. Ending another's is revoke#AccountAccess.
  - `send#AuthcCodeEmail/Sms` for another account (a code to the account's own factor) and `get#UserAuthcFactorInfo`
    (a read): no recent sign-in, as for the owner.
- **Clients:** Tools `UserAccountDetail.xml`'s forms (UpdatePasswordForm, the factor forms, UserAccountForm) are m-forms
  and the Login As link is a hidden-form link (a transition with actions is not read-only, `screen/urls.rs` link type),
  so a refusal answers JSON with errors (status 500 from `web::send_json_response`, the `X-Moqui-Reauth: required`
  header kept, `web::set_header`) and `WebrootVue.qvt.js` `submitGo` asks (`moqui.reauth.confirm()`) and sends again.
  Checked by reading, not in a browser. No screen needed wiring.
- **For the lead (mr-boss, mr-mantle; not editable here):**
  - mr-boss `screen/Admin/Users/UserDetail.xml` `loginAs` calls `ec.user.internalLoginUser` itself after its own
    check#Record: add `<service-call name="org.moqui.sso.RecentAuthServices.require#RecentAuth" out-map="recentAuthOut"/>`
    and `<if condition="!recentAuthOut.recent"><return/></if>` before the login, as Tools' transition now does. Its
    `revokeAccess` and `resetAuthentication` (Mantle `reset#Authentication` -> `invalidate#UserAuthcFactorEntry`) get the
    rule from the framework; Mantle `Identity.js` `callAuthorized` turns the error into a thrown one, but the header is
    on the response already, so the m-form still asks.
  - Mantle `Lifecycle.js` calls revoke#AccountAccess (`ownCall`) for "disable now": run by an administrator in a
    request it now needs a recent sign-in (a scheduled step runs with authorization disabled and passes).
  - App specs that act as an administrator on another account with an internal login (mr-mantle Identity/Lifecycle,
    mr-boss admin specs, if any) will now be refused: they need `reauthenticate#User` (a password on the spec's
    administrator; called with `disableAuthz()`, as AdminSessions.spec.js now does) before the action. Not run here.
- **Map:** Admin map, password/factor/credential/Login-as rows: "another account's password, codes, factors, email or
  provider link, its credentials revoked (any kind but sessions) and Login as need the ADMIN_* permission as before and
  the administrator's own sign-in in the last five minutes (require#RecentAuth); a refused browser form asks and
  resends".
- **Proposed text for docs/security/Recent-Auth.md** (not edited here): in "What the check guards", add "An
  administrator's actions on another account: setting its password (update#Password with ADMIN_PASSWORD), issuing its
  codes, adding or ending its factors, changing its email address or provider link (update#UserAccount), revoking its
  keys, tokens, app passwords, SSH keys and phones (revoke#AccountAccess, any kind but sessions), and Login as (Tools
  UserAccountDetail). Ending another account's sessions alone is not guarded. A caller with authorization disabled
  passes." In the services table, require#RecentAuth's row: "the caller's own credentials and factors, and an
  administrator's actions on another account".

## B. Exporting a git drive needs only the view right
- **Status:** fixed.
- **Fix:** `FileServices.export#Drive` of a git drive needs the view level on the drive (`get#DriveAccess` level 1; a
  records drive still level 3, since its viewers see only the records they may; a folder drive still level 3, since
  its zip is written where the manager names), and calls `export#GitRepository` with authorization disabled and the new
  `underExportDir: true`, which holds `targetPath` under `runtime/git-export` with authorization disabled too
  (`moqui_git::service::export_repository`). So a viewer of a read-only git drive exports it; output locations are
  unchanged (git: `runtime/git-export/<path>`, or the repository's localPath when no targetPath; folder:
  `runtime/drive-export/<path>` or `runtime/tmp/drive-export/...`). Test: `example/test/Files.spec.js` "a git drive's
  viewer exports it under runtime/git-export; one who may not view it is refused".
- **export#GitRepository called directly:** its rule is unchanged (the delete right on the repository,
  `hosting::allowed`; any targetPath only with authorization disabled). It is the same check the drive path used to
  reach, so the drive path now does its own (view on the drive) and skips the repository's; a direct caller (Tools
  GitRepositoryDetail, mr-boss Code settings) still needs delete.
- **Map:** `Attack-Surface-Files.md` export#Drive row: "a git drive: the view right on the drive (manage for a records
  drive); a folder drive: manage; targetPath under runtime/git-export, targetLocation under runtime/drive-export";
  `Attack-Surface-Git.md`: export#GitRepository "delete right, or authorization disabled; underExportDir holds the
  target under runtime/git-export for a caller that checked its own right (export#Drive)".
- **Note:** the written bare repository (`runtime/git-export/files-spec/viewer.git`, git-ignored) is not removed by the
  spec (no recursive delete in `ec.resource`); each run writes it again.

## C. pass_client_secret no longer readable by scripts
- **Status:** fixed (framework); mr-pass's switch is the lead's (top of this file).
- **Fix:** `System.getProperty('pass_client_secret')` is null (`context/identity.rs` `script_refused_property`: the
  `SCRIPT_READABLE_SECRETS` exemption removed); `System.isPropertySet` still answers. New
  `RestClient.addPropertyHeader(headerName, propertyName, baseUrlPropertyName)`: the host reads the property at send
  time (`script/host/web.rs` `property_headers`, for `call()` in `tools.rs` `rest_send` and `send()` in `web.rs`
  `rest_open`) and adds the header only when the URL is under the base URL in the other property
  (`moqui_lib::http::url_under_base`: same scheme, host and port, no user part, the path at or below the base's after
  dot segments), and sends the request without following a redirect (`rest_send_held` over `outbound::open`,
  `follow_redirects` false). Refused with nothing sent: a property or base not set, a URL outside the base, a base
  property that is itself a secret (no oracle on a secret's value), and a property the conf marks `is-secret` (this
  server's own keys: the crypt pass, the session key, cluster and DKIM keys; `identity::conf_secret_here`). Tests:
  `moqui-lib` `http::tests::a_url_is_under_a_base_only_on_its_origin_and_below_its_path`; `moqui-core`
  `service::script_ports_tests::a_property_header_goes_only_under_its_base_and_the_script_never_reads_it` (header sent
  by `call()` and `send()` under the base; a same-host 302 comes back unfollowed; refused for a path prefix, `127.0.0.10`
  against `127.0.0.1`, `pass.test.evil.test`, a user part naming another host, another host, an unset property, a
  secret as base; `System.getProperty('pass_client_secret')` null, `isPropertySet` true);
  `context::identity::tests::scripts_read_no_secret_property` (pass_client_secret now refused).
- **Docs:** JS-Core-API.md (RestClient table, MR-only row), JS-Globals.md (`System.getProperty`), moqui-host.d.ts and the
  typegen golden.
- **Map:** Scripts map: "`System.getProperty` returns no secret property, `pass_client_secret` included; a credential
  at another server is sent by `RestClient.addPropertyHeader`, only to a URL under its base URL property, never on a
  redirect, never returned to the script". SEC-SCR-03's Fix line: drop "`pass_client_secret` stays readable".

## D. SEC-MAIL-66 downgrade half: require TLS for named recipient domains
- **Status:** fixed (a per-domain require-TLS setting); DANE and TLS-RPT stay later work.
- **Fix:** New default property `mail_mx_require_tls` (MoquiDefaultConf.xml, empty): recipient domains, comma-separated,
  `*` for all, whose MX gets mail only over STARTTLS with a certificate valid for the MX host (as an MTA-STS enforce
  policy, whatever the domain publishes): `mx.rs` `tls_required`, `TlsRule` (`MtaSts`, `Required`) on the session's
  `Target`; no STARTTLS, a failed handshake or an invalid certificate is an error for that host, so the try ends
  `Answer::Later` (retried as a 4xx, bounced after `mail_delivery_days`), never a clear-text send. Unlisted domains are
  as before. It applies with `mail_mx_override` too. Documented in MoquiDefaultConf.xml's mail comment,
  docs/Run-Deploy.md (properties table) and docs/interfaces/Mail-Inbound.md (Mail out, "Required TLS"). The setting is a
  `default-property` like the other mail delivery settings (`mail_delivery_days`, `mail_mx_override`); there is no
  conf-xsd element for them. Test: `mx::tests::a_domain_that_requires_tls_gets_no_clear_text_and_another_still_does`
  (a listed domain, written in another case with a trailing dot in the setting, and `*`: no message, "no STARTTLS, and
  mail_mx_require_tls requires it"; an unlisted one delivered in clear text to the same fake MX). The two tests that set
  `mail_mx_override` now hold one lock.
- **Map:** Mail map, MX delivery row: "STARTTLS opportunistic (any certificate, clear text when refused) unless the
  domain has an MTA-STS enforce policy or is in mail_mx_require_tls (`*` for all): then a valid certificate is required
  and the message waits and bounces rather than go in clear text". SEC-MAIL-66: the downgrade half fixed by the setting
  (the default stays opportunistic).

## Commits (oldest first)
- `8f743252d` C: pass_client_secret not readable; RestClient.addPropertyHeader.
- `67c0856f3` A: an administrator's action on another account needs a recent sign-in.
- `283fdf2ec` B: a git drive is exported by whoever may view it.
- `3a4acebf2` D: mail_mx_require_tls.

## Tests
- While working (debug build): `./moq test framework --spec CredentialGuards --spec AdminSessions --spec RecentAuth
  --spec PasswordChangeGate --spec ClosedAccounts --spec AdminAuditChanges`: 19 of 19; `./moq test example --spec Files`:
  6 of 6.
- Failed before: the same specs with HEAD's UserServices.xml, Identity.js and FileServices.xml swapped in (same binary):
  CredentialGuards 2 features failed (`:190` the stale administrator's codes, `:288` the stale administrator's email),
  AdminSessions 1 (`:244`), Files 1 (`:252`); restored after. mx: the new test with `tls_required` short-circuited to
  false failed at `mx_tests.rs:221` (clear-text delivery); restored.
- Rust: `cargo test -p moqui-lib --features http a_url_is_under` 1/1; `cargo test -p moqui-core --lib -- script_ports_tests
  identity::tests recent_auth user_keys` 15/15; `cargo test -p moqui-mail --lib mx::` 12/12; moqui-git `trust_tests` 4/4;
  `cargo test -p moqui-devkit typegen` 8/8 (golden rewritten with UPDATE_GOLDEN=1, diff read: the one new member).
- `./moq test-framework --debug` (after the four commits): exit 0, every step passed: cargo test --workspace,
  scripts/moq-test.sh, moqui test (framework) 642/642 (120 specs), demo 11/11, test-client webroot --offline 475/475,
  dev-aide --offline 49/49, test-client --serve (framework) 158/158. The budget line says "framework: 28.2s, over its
  budget of 21s": a debug build against budgets measured on release (G2 saw 26.7 s in debug); the changed features
  here add about 0.2 s (CredentialGuards 0.2 s, AdminSessions 0.04 s). example 1.7 s of 3. No budget raised.
- `cargo lint` (workspace clippy, -D warnings): clean. New code rustfmt-clean (the remaining rustfmt diffs in the touched
  files are older code, left alone).

## Budget
No budget raised.
