# Slice 15: the PASS authority

Paths below are relative to `<mr-moqui>`. `MM` stands for `runtime/components/addon/mr-mantle`,
`FW` for `runtime/components/base/framework`.

## Read

Read whole:
- `MM/script/PassApi.js` (373 lines), `MM/script/PassAuthority.js` (564), `MM/MoquiConf.xml` (67),
  `MM/service/mantle/pass/PassAuthorityServices.xml` (35).
- `FW/service/org/moqui/public/AccountServices.xml` (188) and its implementation `FW/service/org/moqui/public/Account.js` (583).
- `crates/moqui-core/src/pass_authority.rs` (709), `crates/moqui-host/src/pass_authority/mod.rs` (523),
  `crates/moqui-host/src/grpc_listen.rs` lines 15-160, `runtime/conf/pass/MoquiAuthorityConf.xml`.
- Map lines 1-28, 175-195 (each cut at 3,500 characters: the ends of 185 and 195 were not read), 391, 412-414, 807, 812, 813, and
  the `delegation` phrases of 51 and 862.

Parsed, not read line by line: `MM/script/PassRoutes.js` and the two schemas (`ForumSchema.js`, `SmithySchema.js`) with a
script: 422 routes (the "416" of the prompt counts one-line entries only), 420 distinct operations, 422 schema entries. Every
route's operation is in a schema; every path parameter is in its operation's fields; no route has a `{siteId}` parameter; no
route is shadowed by an earlier pattern of the same verb and shape; the two schema files share no name; `createSite` and
`findModerationScopes` are in the schema with no route. All 422 schema services were looked up in their XML: each is
`authenticate="anonymous-all" allow-remote="false"`. The three `TOKEN_WRITES` copies were compared: 57 names each, equal.

Sampled (first caller check only, not the whole service) for what identifies the caller, 47 operations:
`findSites`, `findMembers`, `findDeliveries`, `checkReadiness`, `getSiteInfo`, `inspectInvitation`, `redeemInvitation`,
`inspectOptOut`, `applyOptOut`, `getExport`, `getInvoice`, `startInvoicePayment`, `findInvoices`, `getPaymentResult`,
`submitSupplierBill`, `getQuoteInvitation`, `submitQuoteResponse`, `acknowledgePurchaseOrder`, `getSupplierHome`,
`getSalesQuote`, `respondSalesQuote`, `findSalesQuotes`, `getCustomerCase`, `findCustomerCases`, `createCustomerCase`,
`getCaseIntake`, `findCustomerReturns`, `getCart`, `addCartItem`, `updateCartItem`, `removeCartItem`, `applyPromoCode`,
`beginCheckout`, `getCheckout`, `getOrderConfirmation`, `getShopAccount`, `getAddresses`, `findShopOrders`, `getShopOrder`,
`getDownloads`, `getShopDownload`, `getAccountHub`, `getEmailPreferences`, `getShopThemeRelease`, `getShopThemeFiles`,
`getShopThemeAsset`, `resolveTrackingLink`, `recordTrackingEvent`. For Smithy only `SmithyCore.js` `actor()` was read.

Not reached: `crates/moqui-host/src/pass_authority/client.rs` (the sender, the frontend's end), `tests.rs`, the proto file;
the request pool's context reset (`worker.rs` says "fresh context", the pool was not read); how a script servlet gets its
CORS headers and when a body is read; `org.moqui.sso.AuthServices.login#User`; `mantle.public.SiteServices.inspect#Invitation`
beyond its Forum.js body; `ExternalAccess.js`; what an `ALL_USERS`-only account is shown at `/apps` and `/qapps`; the DAV,
XMPP, SSH, Assist and Terminal sign-in rules (other slices). Nothing was run.

## A. Missing from the map

### A1. PASS authority REST servlet  [ANON]
Draft (row for Host routes, beside "PASS authority gRPC"):
| PASS authority REST | `ANY /rest/s1/pass/v1/sites/{siteId}/{route}`: the script servlet `PassApi` (`component://mr-mantle/script/PassApi.js`), pattern `/rest/s1/pass/v1/sites/*` | on whenever mr-mantle is loaded (its `MoquiConf.xml`); no property turns it off | the request's own sign-in (session cookie, Basic, `api_key` or `login_key`, `authUsername`), and beside it: a registered PASS client by `x-pass-client` and `x-pass-client-secret` (a digest comparison, `Account.js` `clientRegistered`, the client's `pass_client_<id>_sites` must list `{siteId}`); a delegation as `Authorization: Bearer`, taken only from a registered client and only from the client and site it was issued to. `GET` and `HEAD` need none of these. Any other method needs one of: the `x-csrf-token` header equal to the session token; an `account/*` path from a registered client; `POST opt-out`; a `TOKEN_WRITES` operation's route from a registered client; a bearer; an `api_key` or `login_key` header | the route table (`PassRoutes.js`, 422 routes, 420 operations) and the two schemas: an unlisted path or operation is 404 and a field the operation's schema does not list is 422. Each operation is one Mantle service, all `authenticate="anonymous-all"`, `allow-remote="false"`, which finds its caller itself (see the paragraph). A request signed in by a login key, Basic or `authUsername` (`headerKey`, or the session's `moquiHeaderLogin`) calls only the 18 `APP_KEY_OPERATIONS`, and only with a device key. `getShopThemeRelease`, `getShopThemeFiles` and `getShopThemeAsset` (`CLIENT_READS`) are 404 without a registered client | The servlet is on the business host: a caller needs no PASS frontend. An anonymous caller with a business-host session and its session token reaches every routed write, and `account/session` signs that session in. Input is the query, form and JSON body merged (a JSON list or unparsable JSON is 422); a path parameter replaces a body field of its name; a body `siteId` other than the path's is 422. `x-pass-client-ip` is read only from a registered client, as the requester key of the rate limits. Body limits are the webapp's (`webapp_max_body`, 10 MiB; a multipart body `webapp_max_upload`); the servlet has no `max-body` and no `<rate-limit>` of its own. Every answer carries `Cache-Control: no-store` and `X-Content-Type-Options: nosniff`; a download is read with authorization off from the location the service answered and sent with the stored content type, `attachment` unless the service marks it inline, and one of two exact `Cache-Control` values. A refusal is `{code, reason, message, fieldErrors, correlationId}` with its status (401, 403, 404, 405, 409, 422, 429 with `Retry-After: 10`, else 503); the message is the refusal's own text (300 characters) only for 422 and 409 and only when it matches none of the internal-text patterns; each refusal is logged at warn with the correlation id and the error's first line. The servlet sets no CORS header. |
Evidence:
- `MM/MoquiConf.xml:51-53` `<servlet name="PassApi" location="component://mr-mantle/script/PassApi.js"> <url-pattern>/rest/s1/pass/v1/sites/*</url-pattern>`
- `MM/script/PassApi.js:206-211` `(/^Bearer (\S+)$/.exec(request.getHeader('authorization') || '') || [])[1] || '', clientId = request.getHeader('x-pass-client') || '', clientSecret = request.getHeader('x-pass-client-secret') || ''`
- `PassApi.js:221-222` `if (bearer && !registeredClient) fail('AuthenticationRequired', 'Registered client required')`
- `PassApi.js:248-257` `if (!['GET', 'HEAD'].includes(method) && !(path[0] === 'account' && registeredClient) && !(path.join('/') === 'opt-out' && method === 'POST') && !tokenWrite && !bearer && !headerKey && request.getHeader('x-csrf-token') !== ec.web.sessionToken) fail('Unauthorized', 'Invalid session token')`
- `PassApi.js:234-247` `const tokenWrite = registeredClient && routes.some(([verb, pattern, op]) => TOKEN_WRITES.includes(op) && verb === method && ...`
- `PassApi.js:258-265` `response.setHeader('Cache-Control', 'no-store')`, `'X-Content-Type-Options', 'nosniff'`, `const raw = { ...request.getParameterMap() }`, `if (raw._requestBodyJsonParseError || raw._requestBodyJsonList) fail('Unprocessable', 'JSON object required')`
- `PassApi.js:271` `visitorAddress: request.getHeader('x-pass-client-ip') || ''`; `PassAuthority.js:398-403` `if (registered && (p.visitorAddress || !ec.web?.request)) ec.user.context.passRequester = 'client:' + clientId + ':' + String(p.visitorAddress || '').slice(0, 64)`
- `PassApi.js:362` `input: { ...raw, ...ids }`; `PassAuthority.js:437-445` `if (input.siteId != null && input.siteId !== '' && input.siteId !== siteId) fail('Unprocessable', 'Unsupported request field: siteId')` ... `const unsupported = Object.keys(full).filter((k) => !def.fields.includes(k))`
- `PassAuthority.js:379-386` `if ((p.headerKey || p.headerLogin) && (keyKind(p.headerKey) !== 'device' || !APP_KEY_OPERATIONS.includes(operation))) fail('Unauthorized', ...)`; `PassApi.js:229-233` `headerKey = request.getHeader('api_key') || request.getHeader('login_key') || '', headerLogin = !!ec.web.sessionAttributes?.moquiHeaderLogin`; `crates/moqui-core/src/user/login.rs:63` "a session whose user came by a request header (Basic, `api_key`, `login_key`, `authUsername`)" (comment)
- `PassAuthority.js:432-433` `if (CLIENT_READS.includes(operation) && !registered) fail('NotFound', 'Resource not found')`
- `PassApi.js:157-181` `const wasDisabled = ec.artifactExecution.disableAuthz()` ... `stream.readAllBytes()` ... `response.setHeader('Cache-Control', file.cacheControl || 'no-store')`
- `PassAuthority.js:318-348` `ec.logger.warn('PASS request ' + correlationId + ' failed (' + kind + '): ' + String(error?.message || 'Request failed').split('\n')[0])` ... `const own = (kind === 'Unprocessable' || kind === 'Conflict') && text && !internal(text)`
- `crates/moqui-core/src/web/mod.rs:1788` "`webapp_max_body`, 10 MiB by default" (comment); `FW/conf/MoquiDefaultConf.xml:79` `<default-property name="webapp_max_upload" value="2147483648"/>`
- `crates/moqui-core/src/user/session.rs:1169-1181` `csrf_token()` always answers a token (it makes one when none is stored), so the header is never compared with an empty value.
Goes in: Host routes (the table that has the gRPC row, old line 391).

### A2. What identifies the caller of a PASS operation  [ANON]
Draft: A PASS operation's service takes one `input` map and never a user or party id that it trusts. The caller is `ec.user`: the account the delegation names (`authenticateDelegation` signs it in for the call), or over REST the business-host session's user, staff included. The site is the path's `{siteId}` (the gRPC message's `site_id`), and an app's organization or store is the site's mount of that app (`apps.mount(siteId, app)`), never an input. The classes: (1) public reads (`getSiteInfo`, the Shop catalog, Marketing's pages, `resolveTrackingLink`) need a published site and name no caller; (2) member and account operations (`findInvoices`, `getShopAccount`, `getAccountHub`, the forum's writes) need a signed-in user and use its party; (3) link operations take a `token`, `orderToken`, `downloadToken` or a reference with its `key` or `returnKey`, looked up by digest for the site's organization, record and scope (`ExternalAccess` `check`); (4) site administration (`findSites`, `findMembers`, `findDeliveries`, `checkReadiness`) needs the site's owner membership or the `ADMIN` group; (5) Smithy takes its actor from `ec.user` and an anonymous caller sees what its rules show nobody in particular. A `customerPartyId` input only narrows the caller's own customers. Operations of class 3 that are `GET` (`getInvoice`, `getPaymentResult`, `getCustomerCase`, `getSalesQuote`, `getMarketingForm`, `getShopDownload`, `inspectOptOut`, 21 with `token`) carry the token in the query string to the authority.
Evidence:
- `MM/service/mantle/forum/ForumCore.js:18-26` `const me = () => ec.user.userAccount?.partyId || (ec.user.userId ? ...UserAccount...partyId : null)`; `:66-89` `const isOperator = () => ec.user.isInGroup('ADMIN')` ... `if (staff && !owner && !isOperator()) fail('Unauthorized', 'Site owner access required')` ... `if (v.state !== 'published' && !owner && !isOperator() && !internalParty(me())) missing()`
- `MM/service/mantle/forum/Forum.js:269-270` `methods.findSites = (p) => { if (p.siteId) site(p.siteId, true)`; `:536-537`, `:1835-1836`, `:2006-2007` `site(p.siteId, true)`
- `Forum.js:2436-2441` `one(F + 'ForumOptOut', { tokenHash: hash(p.token || ''), siteId: p.siteId })`
- `MM/service/mantle/forum/ForumOperations.js:1251` `if (!x || x.partyId !== requireUser() || x.state !== 'complete') missing()`
- `MM/service/mantle/account/Portal.js:127-129` `const organizationPartyId = served(p.siteId, "billing"); return access.check({token: p.token, scope: "InvoicePay", recordType: "Invoice", recordId, organizationPartyId})`; `:210` `if (!ec.user.userId) fail("AuthenticationRequired", ...)`; `:374-376` `row.siteId !== p.siteId || row.returnKeyDigest !== ec.user.singleUseCodeHash(String(p.returnKey))`
- `MM/service/mantle/order/SupplierPortal.js:148-156` `access.check({token: p.token, scope: "QuoteResponse", recordType: "Quote", recordId: p.orderId, organizationPartyId})`
- `MM/service/mantle/order/SalesPortal.js:107-109` `apps().mount(siteId, "sales")`, `:130` `if (!token && !ec.user.userId) signInRequired()`
- `MM/service/mantle/request/SupportPortal.js:149-168` `askers(p, organizationPartyId)` (order link's capability, else `actingFor`), `:552` `const chosen = blank(p.customerPartyId) ? customers : customers.filter(row => row.partyId === p.customerPartyId)`
- `MM/service/mantle/order/ShopCart.js:106-108` `const row = tokenRow(shop, token) || (shop.customerPartyId ? accountRow(shop, shop.customerPartyId) : null)`
- `MM/service/mantle/party/ShopCustomer.js:68-76` `const partyId = ec.user.userId ? ec.user.userAccount?.partyId : null` ... `:81-90` `externalAccess().check({token: text(p.orderToken), scope: "OrderView", ...})`
- `MM/service/mantle/product/ShopFulfillment.js:592-598` `externalAccess().check({token: text(p.downloadToken), scope: "Download", ...})`
- `MM/service/mantle/public/AccountHub.js:35-38` `if (!ec.user.userId || !ec.user.userAccount?.partyId) refuse("AuthenticationRequired", ...)`
- `MM/service/mantle/smithy/SmithyCore.js:246-250` `if (userId === undefined) return {userId: ec.user.userId || null, partyId: me(), pages: true}`
Goes in: the PASS section that holds old lines 175-195, as its first paragraph.

### A3. PASS account actions and the framework's public account services  [ANON]
Draft: `POST account/{session,challenge,registration,verification,recovery,logout,security}` on the servlet (`account.<action>` over gRPC) call `org.moqui.public.AccountServices` `start#Session`, `complete#Session`, `begin#Registration`, `verify#Registration`, `request#Recovery`, `end#Session` and `manage#Account` (all `anonymous-all`, `allow-remote="false"`, bodies in `Account.js`, each with authorization off). The fields are `username`, `password`, `code`, `emailAddress`, `token`, `action`, `oldPassword`, `newPassword`, `newPasswordVerify`, `visitId` and `invitationToken`; another is 422. A public account is a `moqui.security.UserAccount` whose username is its address, with no group but `ALL_USERS` and no party until an application makes one (`deferIdentityLink`). `start#Session` and `complete#Session` are the framework's `login#UserAccount` (password, then the second factor from the session); a wrong one answers "Sign-in failed" and counts as a failed login of the account. When it signs in and the call names a client, `issue#Delegation` answers a 64-character credential for that client and site, kept as its digest in `DelegatedSession`, good for 15 minutes, extended by use in its last 5 minutes up to 12 hours from issue, and refused once revoked (`account/logout`), once the account is disabled or past its `terminateDate`, once its password hash or salt changes, or once the issuing visit ends. `begin#Registration` needs `pass_verification_template`, a published site whose `registrationMode` is `open` (or `invitation` with a token the site's `inspect#Invitation` accepts for the address), and makes a disabled account with a random password and a `RegistrationChallenge` (a 64-character token, its digest kept, one hour, the earlier ones consumed); it answers the same sentence whether or not the address has an account. `verify#Registration` takes the token once, writes `VerifiedAddress`, and for a new account sets the password under the password rules and enables it. `request#Recovery` is `org.moqui.impl.UserServices.reset#Password` for any account by user name or address, with one answer. `manage#Account` changes the signed-in user's password (`update#Password`, the old one required) or ends one of its own other visits. Limits (`record#Attempt`, `AccountAttempt` rows in fixed windows): registration and recovery 10 per requester in 10 minutes and 3 per address an hour, verification 20 per requester in 10 minutes; sign-in has none of its own. The requester is the address a registered client names, else the request's.
Evidence:
- `MM/script/PassAuthority.js:171-192` `ACCOUNT_ACTIONS = { session: 'start', challenge: 'complete', registration: 'begin', verification: 'verify', recovery: 'request', logout: 'end', security: 'manage' }`, `ACCOUNT_FIELDS = [...]`; `:496-497` `fail('Unprocessable', 'Unsupported account field')`
- `PassAuthority.js:499-515` `if (!s || s.state !== 'published') fail('Unauthorized', 'Registration is closed')` ... `callService('mantle.public.SiteServices.inspect#Invitation', {siteId, token: raw.invitationToken, emailAddress: raw.emailAddress})`
- `PassAuthority.js:534-545` `if (result.authenticated && p.clientId) result = { ...result, ...callService('org.moqui.public.AccountServices.issue#Delegation', {siteId, clientId: p.clientId, clientSecret: p.clientSecret || ''}) }`
- `FW/service/org/moqui/public/Account.js:149-159` `.name('org.moqui.impl.UserServices.create#UserAccount').parameters({username: email, emailAddress: email, newPassword: placeholder, newPasswordVerify: placeholder, disabled: 'Y', deferIdentityLink: true})`
- `Account.js:173-181` `const token = ec.user.randomString(64)` ... `tokenHash: digest(token), expiresAt: now() + 3600000`; `:199-202` `'If eligible, verification instructions will be sent to the address.'`
- `Account.js:210-213` `if (!c || c.consumedAt || ec.user.timestampMillis(c.expiresAt) <= now()) fail('NotFound', ...)`; `:251` `c.set('consumedAt', ec.user.nowTimestamp)`
- `Account.js:255-277` `.name('org.moqui.impl.UserServices.login#UserAccount')` ... `fail('AuthenticationRequired', 'Sign-in failed')`
- `Account.js:304-320` `const token = ec.user.randomString(64), expiresAt = now() + 15 * 60000` ... `tokenHash: digest(token)`; `:327-388` `find('DelegatedSession', {tokenHash: digest(token), clientId, siteId})`, `ua.disabled === 'Y'`, `v.accountStamp !== digest(...)`, `if (!visit || visit.thruDate)`, `Math.min(now() + 15 * 60000, cap)`, `ec.user.internalLoginUser(ua.username)`
- `Account.js:73-93` `!attempt(key, action === 'verification' ? 20 : 10, 600000) || (address && !attempt(action + ':address:' + ..., 3, 3600000))`; `:528-540` throttle on `beginRegistration`, `verifyRegistration`, `requestRecovery` only; `:536-537` `if (op === 'startSession' || op === 'completeSession') return startSession(p)`
- `Account.js:55-72` `requesterKey()`; `Account.js:520-522` `const was = ec.artifactExecution.disableAuthz()`
- `crates/moqui-core/src/user/factor.rs:160-166` `random_string`: URL-safe base64 cut to `length` characters (6 bits each); `:124-126` `single_use_hash` is `simple_hash(code, SINGLE_USE_SALT, "", false)`
- `crates/moqui-core/src/user/session.rs:696-727` `end_user_visit`: `"Session {visit_id} is not one of yours"`
Goes in: HTTP authentication and authorization, as a paragraph "Public accounts (PASS)".

### A4. PASS single sign-on through the authority  [ANON]
Draft: A registered client starts a provider sign-in with `POST account/sso-prepare` (`prepare#Sso`): the flow must be in `pass_sso_flows`, enabled, outbound and OIDC or OAuth; the callback is the client's `pass_client_<id>_callback` (an `http` or `https` URL with a path, no `#`), never a value of the request; the client gives a `state` (16 to 80 characters) and a `verifier` (64), kept as its digest in a `SsoHandoff` row good for 10 minutes. The browser then makes two `GET`s on the business host that need no client: `account/sso?handoffId=` (`start#Sso`) stores the handoff id in the business-host session and starts the framework's SSO login with a `returnTo` of the second, `account/sso-complete?handoffId=` (`complete#Sso`), which needs that session attribute and a signed-in user, writes a 64-character code (its digest, one minute) and redirects to the stored callback with `handoffId`, `state` and `code`. `handoffId` is the only parameter either takes; a request signed in by a header is refused; a session waiting for its second factor is sent to `/Login?returnTo=` first. `POST account/sso-exchange` (`exchange#Sso`, registered client) takes the code and the verifier once, for the client that prepared it, and answers a delegation.
Evidence:
- `MM/script/PassApi.js:277-317` `if (method !== 'GET' || headerKey || headerLogin) fail(...)`, `if (Object.keys(raw).some((k) => k !== 'handoffId')) fail('Unprocessable', 'Unsupported sign-in field')`, `response.sendRedirect('/Login?returnTo=' + ...)`, `if (result.redirectUrl) response.sendRedirect(result.redirectUrl)`
- `PassApi.js:318-323` `if (authority.SSO_ACTIONS[path[1]]) { if (method !== 'POST' || !registeredClient) fail('Unauthorized', 'Registered sign-in client required') }`
- `FW/service/org/moqui/public/Account.js:401-445` `registeredClient(p)`, `System.getProperty('pass_client_' + p.clientId + '_callback')`, `!/^https?:\/\/[^/]+\//.test(callback) || /[\r\n#]/.test(callback)`, `String(System.getProperty('pass_sso_flows') || '').split(',').includes(p.authFlowId)`, `!/^[A-Za-z0-9_-]{16,80}$/.test(p.state || '') || !/^[A-Za-z0-9_-]{64}$/.test(p.verifier || '')`, `flow.disabled === 'Y' || flow.inbound === 'Y' || !['AftOidc', 'AftOauth'].includes(flow.authFlowTypeEnumId)`, `verifierHash: digest(p.verifier), expiresAt: now() + 600000`
- `Account.js:446-461` `ec.web.sessionAttributes.passSsoHandoffId = row.handoffId` ... `.name('org.moqui.sso.AuthServices.login#User').parameters({ authFlowId: row.authFlowId, returnTo })`
- `Account.js:462-493` `if (ec.web.sessionAttributes.passSsoHandoffId !== row.handoffId || row.codeHash) fail('NotFound', ...)`, `const code = ec.user.randomString(64)`, `row.set('codeExpiresAt', now() + 60000)`
- `Account.js:494-519` `row.clientId !== p.clientId || !row.codeHash || row.codeHash !== digest(p.code || '') || row.verifierHash !== digest(p.verifier || '') || ...codeExpiresAt <= now()` ... `row.set('consumedAt', ec.user.nowTimestamp)`
Goes in: beside the `/sso` rows (old line 447), or with A3.

### A5. PASS client registration  [PEER]
Draft: A PASS client is three properties on the authority: `pass_client_<id>_secret` (in `runtime/.env` in the example conf, never in the conf file), `pass_client_<id>_sites` (a comma list of site ids, matched exactly) and `pass_client_<id>_callback`; `pass_sso_flows` lists the flows any client may start; `pass_edge_client` (default `edge`) names the client the edge link is. There is no client row in the database and no screen. The id comes from the request (`x-pass-client`) and names the property read. The secret is compared as two digests (`singleUseCodeHash`). A client with no `_secret` property is never registered by a secret. On the gRPC listener 10 wrong secrets from one connection address in 10 minutes refuse that address's calls for the rest of the window; the REST servlet counts nothing.
Evidence:
- `FW/service/org/moqui/public/Account.js:34-51` `const secretMatches = (given, expected) => !!given && !!expected && digest(given) === digest(expected)` ... `System.getProperty('pass_client_' + clientId + '_sites') || '').split(',')` ... `(siteId == null || sites.includes(siteId))`
- `runtime/conf/pass/MoquiAuthorityConf.xml:16-20` "its secret goes in .env, never here, as pass_client_forum_secret=..." (comment), `<default-property name="pass_client_forum_sites" value="FORUM_SITE"/>`, `<default-property name="pass_client_forum_callback" value="https://forum.example.com/account/Sso"/>`
- `crates/moqui-core/src/pass_authority.rs:48-50` `EDGE_CLIENT_PROPERTY: &str = "pass_edge_client"`, `DEFAULT_EDGE_CLIENT: &str = "edge"`
- `crates/moqui-host/src/pass_authority/mod.rs:64-65, 143-155, 194-196` `FAILURE_LIMIT: u32 = 10`, `FAILURE_WINDOW ... 600`, `if throttled(&lock(&self.failures), remote, Instant::now()) { return Err(Status::resource_exhausted(...)) }`
- `MM/script/PassApi.js:215-219` `account.clientRegistered(clientId, clientSecret, siteId)` (no counter around it)
Goes in: with the gRPC row's section, or Cluster-Edge beside old line 813.

### A6. Public accounts on the business host  [USER]
Draft: A public account signs in on the business host with the same user name and password as on a PASS site: no group or flag is asked at sign-in, and `POST /rest/s1/pass/v1/sites/{siteId}/account/session` with the session token signs the business-host session in for any account. It holds `ALL_USERS` only. BOSS grants no app to `ALL_USERS` (`BossSetupData.xml`, comment). What `ALL_USERS` is granted in the seed data: the screens `apps/ScreenTree.xml`, `apps/AppList.xml` and `apps/Terminal.xml` (`SCREEN_TREE`, view); the REST paths `/moqui/git` and `/moqui/hosting` (`ToolsSecurityData.xml`) and `/mantle/my` (`MANTLE_MY_API`: `userOrgInfo`, `noticeCounts`, `tasks`, `payments/{paymentId}/authorizeNet` and `payTrace`); `AT_GIT_REPOSITORY` through `mantle.work.GitServices.check#GitRepositoryAuthz`; the services of `TerminalServices`, `DriveDeviceServices` (always), `ConstitutionServices` (always), `XmppClientServices` (always), `MantleDavServices` (always), `ExpressionServices`, `ResourceOwnerServices`, `OwnedResourceCall`, the `Admin*Services` groups (access, device, audit, configuration, identity provider, connection, protocol, operation, message type, transfer, backup, readiness), Mantle's `mantle.party.IdentityServices.*`, the owned-resource, import-row, readiness and transfer services of Sales, Marketing, People, Maintenance and the payment gateway, and BOSS's `ironstone.admin.LifecycleServices.request#(Provisioning|AccessEnd)`. The seed comments say each of those services checks its own permission or owner. An app password (DAV, SFTP, XMPP) is made only from `BasicComms/Settings/ChatApps.xml` and `Commons/Settings/Sync.xml`. A Smithy access token (`createAccessToken`) is a login key the framework's REST and git take.
Evidence:
- `runtime/components/addon/mr-boss/data/BossSetupData.xml:17-19` "ALL_USERS, which every account holds, PASS and e-commerce public accounts too, grants no app ... A public account holds no BOSS group." (comment)
- `FW/service/org/moqui/impl/UserServices.xml:62` `<set field="loggedIn" from="ec.user.loginUser(username, password)"/>` (called by `Account.js:258`)
- `runtime/components/base/webroot/data/WebrootSecurityData.xml:18-25` `SCREEN_TREE` members and `SCREEN_TREE_1 userGroupId="ALL_USERS" ... AUTHZA_VIEW`
- `runtime/components/base/tools/data/ToolsSecurityData.xml:72, 78` `MOQUI_API_GIT_USERS`, `MOQUI_API_HOSTING_USERS userGroupId="ALL_USERS"`
- `MM/data/MantleSetupData.xml:27-33` `GitRepositoriesProjectMember ... authzServiceName="mantle.work.GitServices.check#GitRepositoryAuthz"`, `MANTLE_MY_API ... artifactName="/mantle/my" inheritAuthz="Y"`, `MANTLE_MY_API_ALL userGroupId="ALL_USERS"`; `:950` `MantleDavServicesALL ... AUTHZT_ALWAYS`
- `MM/service/mantle.rest.xml:34-50` the `my` resource
- `FW/data/SecurityTypeData.xml:60` `DriveDeviceServicesALL ... AUTHZT_ALWAYS`, `:123`, `:145`, `:155`, `:163`, `:220`; `FW/data/TerminalTypeData.xml:28`; `FW/data/AgentTypeData.xml:226` `ConstitutionServicesALL ... AUTHZT_ALWAYS`; `FW/data/XmppSecurityData.xml:26` `XmppClientServicesALL ... AUTHZT_ALWAYS`; `FW/data/AdminConfigurationData.xml:26, 107, 174, 196, 205, 357, 424, 429, 483, 497`; `FW/data/AdminAuditData.xml:24, 31`
- `MM/data/PartyAccessData.xml:34`, `PartyLifecycleData.xml:68`, `SalesWorkspaceData.xml:55`, `SalesCrmSeedData.xml:62`, `MarketingSeedData.xml:34, 92`, `MarketingAudienceTransferData.xml:48`, `PaymentGatewayConnectionData.xml:42`, `MaintenanceSettingsData.xml:54`, `PeopleLifecycleSetupData.xml:51`, `PeopleAttendanceSetupData.xml:84`, `PeoplePayrollExchangeSetupData.xml:54`; `runtime/components/addon/mr-boss/data/BossSetupData.xml:5271-5276`
- `grep -rn 'create#UserAppPassword'` under `runtime/components` (screens): `base/basic-comms/screen/BasicComms/Settings/ChatApps.xml`, `addon/mr-boss/screen/Commons/Settings/Sync.xml`
Goes in: HTTP authentication and authorization, after A3.

### A7. Login keys at the PASS servlet  [USER]
Draft: A request to the PASS servlet whose user came by an `api_key` or `login_key` header, Basic or `authUsername` skips the session-token check and is held to 18 Smithy operations (`APP_KEY_OPERATIONS`: merge requests, fork, agreement, review threads and reviews, pipeline runs and re-runs, issues), and only when `ec.user.loginKeyKind` is `device`. An access token, a session's key and a scoped key call no PASS operation, account actions included. The key's account has its normal rights on any site.
Evidence:
- `MM/script/PassAuthority.js:103-125` the list (18 names); `:310-313` `keyKind`; `:379-386` (quoted in A1)
- `MM/script/PassApi.js:279` `if (method !== 'GET' || headerKey || headerLogin) fail(...)` (SSO front channel)
Goes in: beside the `/sso/appToken` row (old line 447) or with A1.

## B. Stale or wrong in the map

### B1. The intro says application components are out of scope
Map says (old line 5): "Application components (Mantle, Marble, IronStone, and the mr-boss screens beyond the framework's token-route mount) add their own screens and services. Those are out of scope here, except where the framework mounts a route they plug into."
Code says: `MM/MoquiConf.xml:51-53` registers a servlet on the framework's webapp, and old lines 175-195 describe Mantle's PASS services at length.
Corrected text: Application components add their own screens and services. The map covers those reached from outside without a staff sign-in: the PASS authority's routes and operations (mr-mantle) and the PASS frontend (mr-pass).

### B2. "the client's sites" and "serves only the sites"
Map says (old line 391): "only routed operations, each input field checked against the operation's schema, the client's sites, a delegation checked per call". (old line 813): "serves only the sites in `pass_client_<id>_sites`".
Code says: `MM/script/PassAuthority.js:387-394` `const registered = !!clientId && account().clientRegistered(clientId, p.clientSecret || '', siteId, p.clientVerified === true)`; nothing fails when it is false. `:418-427` refuses only a write with no delegation; `:405-408` a delegation; `:432` `CLIENT_READS`. `crates/moqui-core/src/pass_authority.rs:541-553` checks no site.
Corrected text: For a site that is not in the client's `pass_client_<id>_sites` the client counts as unregistered: account actions, token writes, delegations, `CLIENT_READS` and every other write are refused, and a `GET`-routed operation still answers what an anonymous caller of that site gets.

### B3. The visitor's address is not for the account limits only
Map says (old line 391): "The visitor's address is data for the account rate limits only."
Code says: `FW/service/org/moqui/public/Account.js:55-57` `const preset = ec.user.context.passRequester; if (preset) return String(preset)`, read by `MM/service/mantle/request/SupportPortal.js:109`, `order/SalesPortal.js:58`, `order/SupplierPortal.js:172`, `marketing/MarketingPortal.js:122`, `marketing/MarketingTracking.js:620, 656`, `party/ExternalAccess.js:330`, `request/CaseFeedback.js:647`.
Corrected text: The visitor's address is data for rate limits only: the account limits and every Mantle limit keyed by `requesterKey()` (token lookups, subscription, form, registration and tracking limits).

### B4. Anonymous writes are not taken only from a registered deployment
Map says (old lines 179, 181, 185): "an anonymous write (the transport lets it through by name; the authority takes it from a registered deployment as a TOKEN_WRITES operation)".
Code says: `MM/script/PassApi.js:248-257` (quoted in A1): over REST the write also passes with `x-csrf-token` equal to the caller's own session token and no client; a session and its token are had from any page of the business host.
Corrected text: ...the authority takes it with no session from a registered deployment (a `TOKEN_WRITES` operation), and over REST from any caller that sends its own business-host session's token; the limits are then keyed by the caller's address.

### B5. The REST servlet is named but has no row
Map says (old line 391): "checked by the framework's `check#Client` (the REST servlet's check, a digest comparison)", "as the REST servlet", "A refusal is the REST API's error envelope".
Code says: the servlet is `MM/script/PassApi.js`, registered at `MM/MoquiConf.xml:51-53`; `grep -c -F 'rest/s1/pass'` on the map is 0. The servlet calls `clientRegistered` directly (`PassApi.js:215`); `check#Client` wraps the same function for gRPC (`AccountServices.xml:146`).
Corrected text: add row A1 and point these phrases at it.

### B6. A session handle can carry a signed-in user
Map says (old line 391): "Once a delegation is issued the session's user is cleared, so a handle carries only a sign-in in progress (the second factor)".
Code says: `crates/moqui-core/src/pass_authority.rs:621-628` clears the login only `is_ok_and(|result| result.get("credential").is_some())`. `:556-558` binds the session for every `account.*` call but `account.sso-*`; a call with a delegation runs `Account.js:386` `ec.user.internalLoginUser(ua.username)` in that bound session (`account.security`). Whether `end_request` keeps that user in the session row was not traced (see C10).
Corrected text: The session's user is cleared when a call answers a credential. An account action sent with a delegation signs the bound session in as the delegation's user for that call.

Checked and found to agree with the code: old line 391's listener, port, TLS and `pass_authority_grpc_insecure` rule (`grpc_listen.rs:52-88, 146-155`), the metadata names and `client_id` fallback (`mod.rs:160-185`), the check before an upload's file is read (`mod.rs:478-484`), the 10-in-10-minutes rule and its two log lines (`mod.rs:194-212`), 2 MiB, 16 MiB, 64 KiB and 10 MiB (`mod.rs:59-67`, `pass_authority.rs:52`), the handle form and key (`pass_authority.rs:381-417`), the session's client and site binding (`:421-446`), the two `Cache-Control` values (`:205-225`, `PassAuthority.js:162-169`); old line 807's and 812's path prefixes (`edge_link/down.rs:177`); old line 813's `pass_edge_client` default; the `TOKEN_WRITES` membership stated in old lines 175-195 for the Sales and Marketing operations.

## C. Suspected weaknesses

### C1. PASS sign-in has no rate limit on the authority  severity: Medium  confidence: confirmed in code
Where: `FW/service/org/moqui/public/Account.js:536-537`; `FW/conf/MoquiDefaultConf.xml:869`; `runtime/conf/pass/MoquiAuthorityConf.xml:30-37`
Reached by: anonymous, `POST /rest/s1/pass/v1/sites/{any}/account/session` (or `account/challenge`) with a business-host session and its `x-csrf-token`; or through a PASS frontend, whose calls carry no session token.
What happens: Registration, verification and recovery are counted per requester and per address; sign-in is not. The web protection's `login` rule names `/Login`, `/rest/login` and `/SecondFactor` only, and the example authority conf exempts the PASS servers' addresses from web protection, so their visitors' failed sign-ins meet neither the rate limit nor the `auth-failure` ban. What is left is the account's own failed-login count, which does not stop one guess each across many accounts, staff accounts included (one `UserAccount` table).
Evidence: `if (op === 'startSession' || op === 'completeSession') return startSession(p)` (no `throttle`), against `if (op === 'beginRegistration') { throttle('registration', p.emailAddress)`; `<rate-limit name="login" path="/Login/**,/rest/login,/rest/login/**,/SecondFactor/**" methods="POST" requests="10" seconds="60" burst="10"/>`; `<client-rule name="pass-servers" action="exempt" cidr="10.0.2.0/24"/>` with the comment "the PASS servers are exempt, or all their visitors would count as one client".
Not confirmed: the PASS frontend's own limits (slice 14). The `all` rule (50 a second) and the `auth-failure` ban still count a direct caller when web protection is on (`webapp_web_protection` is empty by default; on with `webapp_trusted_proxies`, per the conf comment).
Suggested fix: Call `throttle('session')` in `startSession` (per requester key, and per user name), as the other account actions do, and add the servlet's `account/session` and `account/challenge` paths to the `login` rule.

### C2. Failed logins by someone else end a PASS visitor's delegation  severity: Low  confidence: confirmed in code
Where: `FW/service/org/moqui/public/Account.js:339-344` (also `:473`, `:511`)
Reached by: anonymous who knows an account's user name (its address): `maxFailures`+1 wrong passwords at `account/session` or `/Login`.
What happens: The framework tells a tarpit lock (`disabled` Y with a `disabledDateTime`) from an account disabled for good, and keeps sessions through a tarpit lock (old map line 51: "so failed logins by someone else cannot sign the owner out"). `authenticateDelegation` tests `disabled === 'Y'` alone, so every call with that account's delegation answers 401 while the flag stands.
Evidence: `if (!ua || ua.disabled === 'Y' || (ua.terminateDate && ec.user.timestampMillis(ua.terminateDate) <= now())) fail('AuthenticationRequired', 'Session expired')`; `FW/service/org/moqui/impl/UserServices.xml:158-159` `userAccount.set("disabled", "Y"); userAccount.set("disabledDateTime", ec.user.nowTimestamp)`; `crates/moqui-core/src/user/login.rs:1527-1531` "A tarpit lock (disabled with a `disabledDateTime`) stops new logins only until it expires and does not end a session".
Not confirmed: when the `disabled` flag of a tarpit lock is cleared (at the next good login, `login.rs:1205`, not read in full).
Suggested fix: Test "disabled with no `disabledDateTime`" in the three places, or call the framework's own closed-account test.

### C3. A wrong client secret is not counted on the REST servlet  severity: Low  confidence: confirmed in code
Where: `MM/script/PassApi.js:215-219`; `FW/service/org/moqui/public/Account.js:38-51`
Reached by: anonymous, any request with `x-pass-client` and `x-pass-client-secret`; `GET shop/theme/release` answers 404 without a registered client and something else with one, so it tells a right secret.
What happens: The 10-wrong-secrets limit is in the gRPC service only. On REST a secret can be tried at the webapp's general rate, with no log line and no `auth-failure` event.
Evidence: `const registeredClient = account.clientRegistered(clientId, clientSecret, siteId)`; `clientRegistered` holds no counter; `PassAuthority.js:432` `if (CLIENT_READS.includes(operation) && !registered) fail('NotFound', ...)`.
Not confirmed: the length of secrets operators are told to use (docs not read).
Suggested fix: Count a present and wrong secret per address in `clientRegistered` (the `record#Attempt` buckets) and note an auth failure for the web protection.

### C4. The gRPC wrong-secret limit is per connection address and stops right secrets too  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/pass_authority/mod.rs:135-147, 190-196`; `crates/moqui-host/src/http/serve.rs:376, 436`
Reached by: anonymous that reaches the gRPC port or the HTTPS listener from the address a PASS frontend's calls also come from (a shared proxy, load balancer or NAT; an unknown address is one shared key).
What happens: Ten calls with any client id and a wrong secret make `throttled` true for that address, and `checked` then refuses every call from it before the secret is looked at, for up to 10 minutes; it can be repeated. The address is the TCP peer, not the client address a trusted proxy names.
Evidence: `if throttled(&lock(&self.failures), remote, Instant::now()) { return Err(Status::resource_exhausted("too many wrong PASS client secrets; wait")); }` ahead of `core::check_client(&id, &secret)`; `failures: Mutex<HashMap<Option<IpAddr>, (Instant, u32)>>`; `request.extensions_mut().insert(remote)` where `remote` is the connection's.
Not confirmed: whether the frontend falls back to REST when gRPC is refused (`mr-pass` `Transport.js`, slice 14).
Suggested fix: Count only against calls that fail, and let a call with the right secret through (check the secret first, with the comparison's cost bounded by the count).

### C5. A registered client reads other sites as an anonymous caller  severity: Low  confidence: confirmed in code
Where: `MM/script/PassAuthority.js:387-433`; `crates/moqui-core/src/pass_authority.rs:541-553`
Reached by: a registered PASS client or the edge node, a gRPC `Call` or `Download` naming a `site_id` outside its `pass_client_<id>_sites`.
What happens: The call is not refused; it runs as an unregistered caller, so every `GET`-routed operation of the other site answers its public data. Old map line 813 says the local node "serves only the sites" of the client. Over REST the same reads are open to anyone, so this matters where the authority is reached only by gRPC or the link.
Evidence: see B2; `MM/test/pass/PassAuthority.spec.js:107-129` tests only the delegation case ("the client is registered for its own sites only", 401).
Not confirmed: nothing; the services' own site checks (`site()` needs a published site) still apply.
Suggested fix: In `run()`, when a client id is given (or `clientVerified`) and the site is not the client's, fail with NotFound.

### C6. Registration and recovery tell whether an account exists  severity: Low  confidence: likely
Where: `FW/service/org/moqui/public/Account.js:128-198, 539-549`; `FW/service/org/moqui/impl/UserServices.xml:404-462`
Reached by: anonymous, `account/registration` and `account/recovery` (10 per requester in 10 minutes; a registered client names the requester).
What happens: The answers' text is the same, the work is not. For a new address registration makes an account and sends the verification mail in the call (a synchronous `send#EmailTemplate`); for a claimed address it does nothing. Recovery for a known account locks the row and hashes a reset password (argon2) before answering; for an unknown one it returns at once. An address that is another account's user name but not its `emailAddress` makes `create#UserAccount` fail, answered as 503 "Registration is temporarily unavailable".
Evidence: `if (!old || own || unclaimed) { ... .name('org.moqui.mail.EmailServices.send#EmailTemplate') ... .call()`; `if (ec.message.hasError() || !userId) { ec.message.clearErrors(); fail('Unavailable', 'Registration is temporarily unavailable') }`; `userAccount.set("resetPassword", ec.user.hashPassword(resetPassword))`.
Not confirmed: the time difference was not measured; `create#UserAccount`'s duplicate-name refusal was not read.
Suggested fix: Send the mail on a service worker after commit (as Marketing's subscription request does, old map line 179) and answer the neutral sentence when the account cannot be made.

### C7. A multipart POST to the servlet may be 2 GiB  severity: Low  confidence: to check
Where: `MM/MoquiConf.xml:51-53`; `crates/moqui-core/src/web/mod.rs:1797-1806`; `FW/conf/MoquiDefaultConf.xml:79`
Reached by: anonymous, a `multipart/form-data` POST to any path under the servlet.
What happens: The gRPC upload stops at 10 MiB before the service runs (`pass_authority.rs:52`, whose comment calls it "the REST API's multipart limit"). On REST the only transport limit is the webapp's `max-upload`, 2 GiB by default; the 10 MiB rule is the forum service's own, applied after the file is spooled. A per-servlet `max-body` does not apply to multipart.
Evidence: `if is_multipart(request) { parse_size(&protection_setting(factory, "requests", "max-upload", "webapp_max_upload"))`; `<default-property name="webapp_max_upload" value="2147483648"/>`; `MM/service/mantle/forum/Forum.js:2532` `Math.min(10485760, policy(p.siteId).mediaMaxBytes)`.
Not confirmed: whether the body is read before `PassApi.js:248-257` refuses a request with no session token; where the spool files go and their total cap.
Suggested fix: Give the servlet a multipart limit of 10 MiB (a `max-upload` on the `servlet` element, or a check of `Content-Length` before the body is read).

### C8. A REST download is read whole into the script  severity: Low  confidence: to check
Where: `MM/script/PassApi.js:153-182`
Reached by: anonymous for a public file (`downloadArchive` of a public repository, `getAttachment`, `downloadReleaseAsset`), else its reader.
What happens: Only a ranged Shop download is streamed in windows. Every other download is `stream.readAllBytes()` and one `response.write(bytes)`, where the gRPC transport sends 64 KiB chunks. A script's heap is 64 MiB (`docs/interfaces/Web-Scripts.md:206`), so a large archive fails or holds that much per request.
Evidence: `bytes = stream.readAllBytes()` ... `response.write(bytes)`.
Not confirmed: whether the bytes live in the script heap or on the host side; the size limits of the services that make the files (slices 16, 17).
Suggested fix: Stream every download in windows, as `streamRanged` does.

### C9. `returnKey` is not a secret name for the request log  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/context/identity.rs:3-41`; `crates/moqui-host/src/http.rs:1591-1604`; `MM/script/PassRoutes.js` `['GET', 'billing/payments/{attemptId}', 'getPaymentResult']`
Reached by: whoever reads the authority's request telemetry.
What happens: `getPaymentResult` is a GET whose `returnKey` (40 random characters, kept only as a digest, reads a payment attempt's outcome) travels in the query over the REST transport. The secret-name rule redacts names holding `token`, `secret`, `password` and names ending `_key`, `-key`, `.key` or `loginkey`; `returnkey` matches none, so `url.query` keeps it. The 21 GET operations with `token` and `getShopDownload`'s `downloadToken` are redacted.
Evidence: `SECRET_NAME_PARTS: ["password", "secret", "token", "authorization", "cookie", "credential", "arguments", "locals", "api.key", "api-key", "apikey", "private_key"]`; `|| ["_key", "-key", ".key", "loginkey"].iter().any(|end| lower.ends_with(end))`; `MM/service/mantle/account/Portal.js:294-303` `const returnKey = ec.user.randomString(40)` ... `returnKeyDigest: ec.user.singleUseCodeHash(returnKey)`.
Not confirmed: where `url.query` is stored or exported by default; the frontend's own log of `/InvoicePay/return?...&key=` (slice 14).
Suggested fix: Add `returnkey` (or names ending `key` after a lower-case letter) to the rule, or make `getPaymentResult` a POST as the other capability reads are (F75).

### C10. A gRPC session handle may stay signed in after an account action sent with a delegation  severity: Low  confidence: to check
Where: `crates/moqui-core/src/pass_authority.rs:556-569, 618-639`; `FW/service/org/moqui/public/Account.js:386, 551-572`
Reached by: a registered client (the frontend holding the handle), `account.security` with a delegation, then `account.security` with the handle alone.
What happens: The bound session's login is cleared only when the answer has a `credential`. `account.security` with a delegation signs the bound session in and answers no credential, so the handle then names a signed-in session until it expires or `account.logout`; `manage#Account` reads `ec.user.userAccount` and would run with no delegation (the password change still asks the old password; `endVisit` ends another visit of the user).
Evidence: see B6; `if (op === 'manageAccount') { const ua = ec.user.userAccount; if (!ua) fail('AuthenticationRequired', 'Sign in to continue')`.
Not confirmed: that `internalLoginUser` writes the user into the bound session and `end_request` saves it.
Suggested fix: Clear the session's login after every account action that did not leave a sign-in in progress, not only when a credential is answered.

### C11. Public accounts are ordinary accounts on the business host  severity: Low  confidence: to check
Where: `FW/service/org/moqui/public/Account.js:149-159, 255-264`; the `ALL_USERS` rows listed in A6
Reached by: any registered public account, at `/Login` or `account/session` on the business host, or with a Smithy access token as `api_key`.
What happens: Nothing marks a public account apart from a staff account with no group, so every `ALL_USERS` grant is a grant to the public. Five of them are `AUTHZT_ALWAYS` or reach data by the service's own check alone (`ConstitutionServices`, `DriveDeviceServices`, `XmppClientServices`, `MantleDavServices`, `mantle.party.IdentityServices.*`), `apps/Terminal.xml` with `TerminalServices` opens to every user, and `/mantle/my` answers `setup#UserOrganizationInfo` and the gateway payment paths by a `paymentId` of the request. Each was written with an internal user in mind ("for every signed-in user").
Evidence: A6; `FW/data/AgentTypeData.xml:221-222` "The Constitution services, for every signed-in user: each checks its own permission (reading needs a signed-in user ...)" (comment); `runtime/components/base/webroot/data/WebrootSecurityData.xml:22` "the browser terminal, for every user" (comment).
Not confirmed: which of these a party-less account can call in fact (the screens and transitions that lead to them were not traced); the payment services' payer check (their descriptions say "Only the payer, or a user with treasury authority").
Suggested fix: Give internal users a group of their own for these grants (BOSS already has `BOSS_USERS`), or refuse an account with no group but `ALL_USERS` at the business host's sign-in and header login outside the PASS servlet.

### C12. `handle#Call` trusts `clientVerified` from its caller  severity: Info  confidence: confirmed in code
Where: `MM/service/mantle/pass/PassAuthorityServices.xml:8-33`; `MM/script/PassAuthority.js:387-396`
Reached by: any in-process caller that can name a service and its parameters (Tools' service run, a ServiceJob, an edge `delegate` entry, an agent tool exposure); not remote (`allow-remote="false"`).
What happens: `clientVerified: true` with a `clientId` makes the caller that registered client with no secret: account actions and token writes with no session, `CLIENT_READS`, and the requester key of the rate limits.
Evidence: `<service verb="handle" noun="Call" authenticate="anonymous-all" allow-remote="false" transaction="ignore">` ... `<parameter name="clientVerified" type="Boolean"/>`; `p.clientVerified === true`.
Not confirmed: that no edge `delegate` list or tool exposure names it (not searched beyond the seed data read here).
Suggested fix: Take the verified client from a value the transport sets in the context (as `passVerifiedClient` is read by `Account.js`), not from a parameter.

### C13. Account action names are looked up in plain objects  severity: Info  confidence: confirmed in code
Where: `MM/script/PassApi.js:318-327`; `MM/script/PassAuthority.js:476, 495`
Reached by: a registered client, `POST account/constructor` (or `account.__proto__` over gRPC).
What happens: `SSO_ACTIONS['constructor']` is truthy, so the call passes the action test and asks for a service named from a function's text; it fails as an unknown service (503, logged). No service is reached.
Evidence: `if (SSO_ACTIONS[action]) { ... callService('org.moqui.public.AccountServices.' + SSO_ACTIONS[action] + '#Sso', ...`.
Not confirmed: nothing.
Suggested fix: `Object.hasOwn(SSO_ACTIONS, action)` and the same for `ACCOUNT_ACTIONS`.

## D. Not settled

- Whether a script servlet's request body (multipart included) is read before the script runs: stopped at `crates/moqui-core/src/web/mod.rs:1788-1812`.
- How the webapp's CORS rule treats the servlet and whether an `Origin` the conf does not allow is refused before `POST opt-out` runs: only `docs/interfaces/Web-Scripts.md:128-135` (a doc) was read.
- Whether the request pool hands `serve` a context with no user left from the last call: only the comment at `crates/moqui-host/src/worker.rs:26-28` was read.
- Whether a delegation call over REST with no cookie makes a new signed-in authority session each time (`internalLoginUser` in `Account.js:386`), and how many such sessions and visits a frontend leaves: not traced.
- What an account with no group but `ALL_USERS` sees and can call at `/apps`, `/qapps`, `/apps/Terminal`, `/termws`, Assist and `/dav`: not traced (A6 lists the grants only).
- `org.moqui.sso.AuthServices.login#User` (what `returnTo` it accepts, how it redirects) was not read.
- `getShopThemeAsset`'s own checks (old line 391: "only a path that release pins under `assets/`") were not read; `Themes.js` itself does not test for a registered client, only `PassAuthority.js:432` does.
- The ends of old map lines 185 and 195 (past 3,500 characters) were not checked.
- Whether `inspectOptOut` and `applyOptOut` need a lookup limit (they have none, `Forum.js:2436-2500`) depends on the token's length, which was not read.

## E. For other slices

- Slice 14 (PASS frontend): `x-pass-client-ip` is believed from any registered client; a frontend that sends none over gRPC shares one requester key (`client:<id>:`) for all its visitors, so 10 registrations in 10 minutes for the whole site (`PassAuthority.js:398-403`).
- Slice 14: `mr-pass/service/pass/Transport.js:57` holds the third `TOKEN_WRITES` copy (equal today); only tests keep the three equal.
- Slice 14: the SSO code arrives at `pass_client_<id>_callback?handoffId=&state=&code=`; the frontend must compare `state` with its own session before `sso-exchange`.
- Slices 16 and 17 (Mantle services): all 422 routed services are `anonymous-all` with authorization effectively their own; `getExport`, `getAttachment`, `downloadArchive` answer a `location` that `PassApi.js:157-170` opens with authorization off, so the location must never come from input.
- Slices 16 and 17: `setSiteRole`, `setCategoryMember`, `addSshKey`, `createAccessToken` take `password` and `code` fields (a step-up); `storeMirror`, `storeWebhook`, `storeCiEnvironment` take URLs (`url`, `targetUrl`, `cloneUrl`).
- Slice 17 (Smithy): a public account's `createAccessToken` makes a login key that signs in every servlet request on the business host (`api_key`), not only git.
- Framework user services: `reset#Password` sets `requirePasswordChange` on the account from an anonymous request when `emailRequireChange` is on, and logs the unknown user name as typed (`UserServices.xml:423-424, 446-448`).
- Framework HTTP: `webapp_max_upload` defaults to 2 GiB for any multipart POST, anonymous included (`MoquiDefaultConf.xml:79`).
- Mantle REST: `ALL_USERS` may call `/rest/s1/mantle/my/payments/{paymentId}/authorizeNet` and `payTrace` (`mantle.rest.xml:43-50`); check the payer test in `AuthorizeNetServices` and `PayTraceServices`.
- XMPP, DAV, Terminal, Constitution owners: the `AUTHZT_ALWAYS` grants to `ALL_USERS` include public accounts (A6, C11).
- Edge link: `link_server` has no wrong-secret counter and no site check of its own; the site rule is `clientRegistered(..., verified)` in JavaScript (B2).
