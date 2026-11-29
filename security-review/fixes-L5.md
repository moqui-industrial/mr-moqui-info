# Fixes L5: the framework halves of batch A's application Lows (2026-11-16)

Worktree branch `worktree-agent-ae2c81c1d249bd51a` from master 55dd15d65. The app-side halves are batch A's
(`fixes-LA.md`, "Framework changes needed"); the exact app edits these framework changes allow are at the end.

## SEC-PSF-03 (PASS path tokens recorded whole)
- **Status:** fixed (framework part), 86a8bf84b (test move in 6ecd8fd4a).
- **Fix:** A component declares a path segment that holds a bearer token with a `token-path` of the webroot webapp
  (`/preview/{token}` at the root, `/**/held-mail/{token}` after any segments, such as a mount's); the request log's
  path, query values (a `returnTo`) and Referer, log lines, a Visit's `initialRequest` and `initialReferrer`, and browser
  telemetry then record that segment as `:token`, as for a token route (`token_route::TokenPath`, `Redaction`,
  `redaction`, `redact_path`; components merge their `token-path`s, `conf.rs`; XSD). Tests `token_route_tests.rs`
  `a_token_paths_token_is_redacted_from_a_recorded_path_or_url`, `screen/tests/shell.rs`
  `a_visit_leaves_out_a_token_routes_token` (now with a token path in the Referer), `moqui-host http_tests.rs`
  `a_token_routes_token_stays_out_of_the_request_root` (a token path's path, Referer and `returnTo`).
- **Map:** Attack-Surface-Routes (token routes): "a component's `token-path` patterns (PASS: held mail, held report,
  preview) are redacted where paths are recorded, as token routes are". Apps-PASS: replace "PASS's own path tokens are
  not redacted yet (framework)" by "PASS's path tokens are redacted once mr-pass declares its token-paths".
- **Test:** with `paths_redacted` disabled the two core tests fail (the Visit's Referer kept `HeldMailToken01`); they pass
  with it. The host test was extended with the same token-path cases (passes).
- **App edit needed:** mr-pass `MoquiConf.xml` declares the four paths (below); until then nothing is redacted.

## SEC-PSF-08 (engine-sent run artifact and gRPC download typed by name)
- **Status:** fixed (framework part), 067e58938.
- **Fix:** A user's file the engine sends from its storage (`send#RunArtifact`, `web::send_file_response`) and a download
  the frontend forwards from the authority over gRPC (`script/host/pass.rs` `download_headers`) are answered by their type
  only when inert (images, fonts, audio and video, PDF, plain text and CSV, archives; `web::is_inert_content_type`, the
  same list as mr-pass `Facade.js` and Mantle's `PassAuthority.js`), else `application/octet-stream`, with
  `Content-Security-Policy: default-src 'none'; sandbox` (`web::USER_FILE_SANDBOX`; an inline PDF aside, as before);
  `inlineActive` still shows a vouched-for HTML, SVG or XML page by its own type with `sandbox`, never a script. Tests
  `web/tests.rs` `a_users_download_has_an_inert_type_and_the_sandbox`, `script/host/tests.rs`
  `a_forwarded_pass_download_has_an_inert_type_and_the_sandbox`, `moqui-git server/ci_tests.rs` (a JUnit XML report sent
  as an attachment is now octet-stream with the sandbox).
- **Map:** Apps-PASS-Forum-Smithy: drop "(an engine-sent run artifact excepted, framework)". Attack-Surface-Web (file
  responses): "a service's user file (send#RunArtifact) and a forwarded PASS download: inert type or octet-stream,
  default-src 'none'; sandbox".
- **Test:** the new tests call the new functions; the old behavior (checked by reading `file_headers` before the change:
  `x.js` as `application/javascript`, the XML report as `application/xml`, no CSP on an attachment) fails each assertion.
  The moqui-git CI tests pass (26).
- **Behavior:** an artifact or report with a non-inert type (XML, JSON, HTML not shown with inlineActive) now downloads as
  `application/octet-stream`; it is an attachment either way.

## SEC-PSA-03 (wrong client secret not counted for the web protection)
- **Status:** fixed (framework part), 980c8fb55; the app edit (one line) is below.
- **Fix:** A web script notes a credential it checked itself and found wrong with `ec.web.noteAuthFailure()`; the host
  counts it toward the client address's `auth-failure` ban as a wrong password (`web::note_auth_failure`, taken by the
  host after the request's job; nothing outside a request). Test `script/host/tests.rs`
  `a_script_notes_an_auth_failure_for_the_web_protection`.
- **Map:** Apps-PASS: "REST: a wrong client secret is counted per address (10 in 10 minutes) and toward the web
  protection's auth-failure ban".
- **Test:** fails before (no such member: the call throws), passes after.

## SEC-PSS-25 (rateArticle's nonce is any text)
- **Status:** fixed (framework part), e6c120563 (test fix 0486599f5); the app edit is below.
- **Fix:** `ec.user.serverGrant(purpose, subject, ttlSeconds)` makes `<expiry millis>.<HMAC-SHA256 hex>` keyed by a key
  derived for the purpose from `session_cookie_key` (`user::derived_cookie_key`, label `moqui.script.serverGrant\n` and
  the purpose), which no script reads; `ec.user.checkServerGrant(purpose, subject, token)` accepts it for that purpose and
  subject until it expires (constant-time compare, `files::make_grant`/`check_grant`). Test `script/host/tests.rs`
  `a_server_grant_checks_for_its_purpose_and_subject_until_it_expires` (another subject or purpose, a changed or past
  expiry, a null or junk token, a new server key: refused; no key is an error to sign and false to check by the code, not asserted: under moq the environment holds a key).
- **Map:** Apps-PASS (Support): "rate#Article: ... its nonce is a server grant for the site and article" once the app edit
  is in.
- **Test:** fails before (no such member), passes after.

## SEC-PFS-63 (passwordless "sign in again" is any sign-in of the account)
- **Status:** the framework gap does not hold (no framework code change); regression spec added, 2ba2bbe0e; the app edit is
  below.
- **Why:** In local mode a PASS public sign-in runs in the browser's own session: `start#Session` / `complete#Session`
  (`public/Account.js` `startSession`) call `login#UserAccount`, whose `ec.user.loginUser` notes the sign-in
  (`user/login.rs` `check_password_login`, `note_recent_auth`), and the second factor's code finishes with
  `internalLoginUser` while `moquiAuthcFactorRequired` holds, which notes it too (`internal_login_user`,
  `finishes_factor`). A passwordless account signs in locally through the framework's SSO (mr-pass `Account.js`
  `startSso` → `AuthServices.login#User`), noted with the provider's `auth_time` (`service/sso.rs` `sign_in_time`,
  `login_external_user`). The `internalLoginUser` of `authenticateDelegation` and `exchangeSso` is a remote frontend's,
  in the authority's call session, and rightly is not a sign-in (A's `passSignedInAt` covers that case).
- **Test:** `RecentAuth.spec.js` "a PASS public sign-in (start#Session) is the session's recent sign-in; a delegation's
  internal login is not (SEC-PFS-63)". It passes before and after: it guards the behavior the app edit relies on.
- **Map:** Apps-PASS-Forum-Smithy GitAccess row: "passwordless: the delegation's sign-in within five minutes (remote);
  check#RecentAuth (maxAgeSeconds 300) in local mode" once the app edit is in.

## App-side edits for the owner (not made; component repos)

Line numbers are of the main tree's component checkouts on 2026-11-16 (mr-pass a40fb83-era, mr-mantle after
e9f347bf/8a38e777/bbad4979).

### 1. SEC-PSF-03: mr-pass `MoquiConf.xml`, inside `<webapp name="webroot">`, after `</web-protection>` (line 25)

```xml
            <!-- PASS's bearer path segments (SEC-PSF-03): recorded as :token by the request log, log lines, Visits and
                 telemetry (screen/token_route.rs token-path); the forum's held mail under any mount or Smithy scope, a held
                 report's link, and the theme preview host's page and assets -->
            <token-path pattern="/**/held-mail/{token}"/>
            <token-path pattern="/**/-/held-report/{token}"/>
            <token-path pattern="/preview/{token}"/>
```

(`/**/held-mail/{token}` covers `/forum/held-mail/{token}`, `/held-mail/{token}` for a forum at `/`, and
`.../-/forum/held-mail/{token}`; `/claim` after it is kept.) No spec needed: the framework's tests cover the rule.

### 2. SEC-PSF-08: nothing more app side. (Optional) the comment in mr-pass `service/pass/Facade.js:134` and
mr-mantle `script/PassApi.js:182` / `PassAuthority.js:476` ("the engine sent the file as this response itself") can add
"as an inert type or octet-stream with the sandbox (web::user_download_headers)".

### 3. SEC-PSA-03: mr-mantle `script/PassApi.js` `checkSecret`, after line 123 (`.call()` of `record#Attempt`), before the
`ec.logger.warn(...)` at line 124:

```js
    // the web protection's auth-failure ban counts it too, as a wrong password (the host takes it after this request)
    ec.web.noteAuthFailure()
```

Optional spec line in `mr-mantle test/.../PassAuthority.spec.js` "the servlet counts wrong client secrets by address":
nothing to assert from a spec (the host's guard is outside `moqui test`); the framework test covers the member.

### 4. SEC-PSS-25: mr-mantle `service/mantle/request/SupportPortal.js`

(a) Before `function getCustomerArticle(p) {` (line 453) add:

```js
// A page view's rating nonce (SEC-PSS-25): a random view id and the server's grant for the site, the article and that id,
// good for a day (ec.user.serverGrant, keyed by the server's own secret); rate#Article takes only one the server made.
const NONCE_PURPOSE = "article-rating"
function articleNonce(siteId, wikiPageId) {
    const view = ec.user.randomString(24)
    return view + "." + ec.user.serverGrant(NONCE_PURPOSE, String(siteId || "") + ":" + wikiPageId + ":" + view, 86400)
}
function nonceValid(nonce, siteId, wikiPageId) {
    const at = nonce.indexOf(".")
    const view = at < 0 ? "" : nonce.slice(0, at)
    return (
        /^[A-Za-z0-9_-]{24}$/.test(view) &&
        ec.user.checkServerGrant(NONCE_PURPOSE, String(siteId || "") + ":" + wikiPageId + ":" + view, nonce.slice(at + 1))
    )
}
```

(b) Line 468, in `getCustomerArticle`'s answer:

```js
        nonce: articleNonce(p.siteId, article.wikiPageId),
```

(c) Lines 485-487 of `rateArticle` become:

```js
    const nonce = String(p.token || "")
    if (!nonce || nonce.length > 200) fail("Unprocessable", "Reload the page and try again")
    const {article, source} = articleFor(organizationPartyId, p.wikiPageId)
    if (!nonceValid(nonce, p.siteId, article.wikiPageId)) fail("Unprocessable", "Reload the page and try again")
```

(The nonce is now 24 + 1 + 13 + 1 + 64 = 103 characters with two dots; the old `{24,64}` shape check would refuse it.
The dedupe by `nonceDigest` stays. `SupportPortal.spec.js` "a site's article ratings are bounded per hour" still holds:
its unsigned `"n".repeat(32)` passes the length check and the missing page answers NotFound first. Add a feature: a
nonce from `get#CustomerArticle` rates once (a repeat answers `alreadyApplied`), `"n".repeat(32)` and a nonce for another
article are Unprocessable.) The mr-pass form (`screen/Support/CustomerArticle.html.fancy:4`, hidden `nonce`) needs no
change.

### 5. SEC-PFS-63: mr-mantle `service/mantle/smithy/SmithyGit.js` `reauthenticate`, lines 291-307 become:

```js
    /* Before a credential is made the account proves again who it is: with a password, the password (and the second
       factor's code where it has one), as Forum's setSiteRole asks; with none (it signs in through a provider), a
       sign-in within the last five minutes: through a remote frontend this visitor's own, its delegation's issue
       (PassAuthority.js passSignedInAt, SEC-PFS-63), else this session's own (check#RecentAuth: a password, a second
       factor's code or a provider sign-in with its auth_time; never another session's or a login key). */
    function reauthenticate(p) {
        const account = one("moqui.security.UserAccount", {userId: ec.user.userId})
        if (!account) fail("AuthenticationRequired", "Sign in to continue")
        if (!account.currentPassword) {
            const signedInAt = ec.user.context.passSignedInAt
            const recent =
                signedInAt != null
                    ? millis(now()) - Number(signedInAt) <= RECENT_SIGN_IN
                    : ec.service
                          .sync()
                          .name("org.moqui.sso.RecentAuthServices.check#RecentAuth")
                          .parameters({maxAgeSeconds: RECENT_SIGN_IN / 1000})
                          .call()?.recent === true
            if (!recent) fail("AuthenticationRequired", "recentSignInRequired: Sign in again to change your git access")
            return
        }
```

`mr-mantle test/smithy/SmithyGitAccess.spec.js` "an account with no password to give again signs in again instead"
(lines 146-162) must change with it: `recent` (line 162) passes today on a fresh `UserLoginHistory` row, which no longer
counts. To give the spec's session a sign-in of its own: give SGA_PROVIDER a password, `ec.user.loginUser(<its
username>, <password>)` (a password sign-in notes it), clear `currentPassword` again (`lib.set(..., {currentPassword:
null})`), then `add("sga-provider-2")` without `asProvider`'s `internalLoginUser` first being another user (a login of
the same user keeps the stamp; `asProvider`'s `finally` signing the operator back in drops it, which is right). The
`stale` and `older` cases (no sign-in of this session; a history row ten minutes old) stay refused; add one: a fresh
history row alone is refused now. Optional: mr-pass
`service/pass/Account.js` `startSso` (local path, line 42) could pass `reauth: true` to `login#User` when the page asked
"sign in again", so an OpenID provider is made to sign the user in again (`prompt=login`) and an OAuth provider's
sign-in counts as recent (`service/sso.rs` `sign_in_time`).

## Deferred / questions

- **PSF-08, inline PDF:** the framework keeps an inline PDF unsandboxed (browsers will not show one in a sandbox, and
  its viewer has an origin of its own; `web::user_file_inline`), so the gRPC forwarding does too; A's local-mode
  `Facade.js` `downloadFile` sends `default-src 'none'; sandbox` on every download, an inline PDF included. Keep the two
  apart, or should `Facade.js` follow the framework (no CSP on an inline PDF) so an inline quote PDF shows?
- **PFS-63, OAuth providers:** a sign-in through an OAuth (not OpenID) provider is never a recent sign-in unless it was
  asked as a re-authentication (`sso.rs` `sign_in_time`: the provider may answer from its own session). Once SmithyGit
  uses `check#RecentAuth` in local mode, a passwordless account of an OAuth provider can make a git credential only
  after a "sign in again" that passes `reauth: true` (the optional mr-pass `startSso` edit above). Make that edit, or is
  an OAuth-only passwordless PASS account out of scope?
- **PSS-25, nonce lifetime:** proposed a day (86400 s) for a page view's rating; shorter (an hour) is fine if pages are
  not left open long.
- **Worktree runtime (no action):** this worktree's `runtime/db/embedded/.s.PGSQL.5432` would be 113 bytes, but
  `moqui test` loads its database under /tmp, so nothing needed the workaround. (The memory's `target/` workaround would be
  deeper still in a worktree; a root symlink `r -> runtime` gives 107 bytes.)

## Test results

- Touched tests: moqui-core (token_route, shell Visit, web download headers, host pass/noteAuthFailure/serverGrant,
  the host method-table checks), moqui-host `a_token_routes_token_stays_out_of_the_request_root`, moqui-git `ci_tests`
  (26), moqui-devkit typegen golden (regenerated with `UPDATE_GOLDEN=1` per commit, diff read), `RecentAuth.spec.js`
  (4 features) on the release binary: all pass.
- `cargo lint` and `cargo lint-min`: clean.
- `./moq test-framework` (release, once): every suite passed but `cargo test --workspace`, which failed one test of mine:
  the server grant test's "no key" step, since moq's environment carries runtime/.env's `session_cookie_key` and a
  property clear leaves it. Fixed in 0486599f5 (that step dropped); then `cargo test --workspace --no-fail-fast`: 76
  test binaries, all passed. The other suites of that run: scripts/moq-test.sh, moqui test (framework), moqui test demo,
  test-client webroot and dev-aide offline, test-client --serve (159 features): passed.
- The test database of `moqui test` is under /tmp, so the worktree's long path did not matter for the specs.
