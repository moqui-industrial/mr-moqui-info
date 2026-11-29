# Slice 17b: Forum and Smithy (continued)

## Read

Tool calls: 54 (reading stopped at 46; the rest wrote and checked the map and this report).

Applied from the first report (`slice-17.md`): A1 to A11 are in `docs/security/Attack-Surface-Apps-PASS.md` under `## Forum` and `## Smithy`, shortened to fit the size limit (the two sections are 17.8 KB, the file 97.5 KB). The plain facts under its C1 (party id and name in the review-thread answer), C2 (no count or total of staged uploads) and C3 (hook services `anonymous-all`, not in `PassRoutes.js`) are stated in the map. B1 is a sentence of `Attack-Surface-Git.md` (line 17), which is not this slice's file: the fact (`agreement/,ci/,deploy/`) is stated in the Smithy section and the correction is listed under E. Gaps were appended as seven bullets at the end of `## Open questions`.

Read in this round:
- `mr-mantle/service/mantle/smithy/SmithyGit.js` 170-440 (webhooks, `reauthenticate`, SSH keys, access tokens); `crates/moqui-core/src/service/user_keys.rs` 205-250; `SecurityEntities.xml` 419-432 (`UserLoginKey`); `mr-mantle/script/PassAuthority.js` 98-112, 300-312, 372-388.
- `SmithyManage.js` 548-630, 682-695 and the guard line of each Owner operation (grep); `SmithyReviews.js` 730-853 (`openRequest`, `createMergeRequest`), 1178-1240 (`forkRepository`), 1482-1530 (`commitFile`, start only).
- `SmithyPipelines.js` 262-345 (the run check's trust and approval), 383-397 (`checkOutbound`), 833-925 (approve, secrets), 1000-1070 (environments), 1167-1240 (deployments).
- `SmithyImport.js` 8-40, 156-198, 200-416 (the token, `startGitHubImport`), 1268-1306 (`fetchHeads`, `cloneOnApiHost`), 1911-2068 (mirrors); `mr-mantle/MoquiConf.xml` 18-42.
- `forum/Forum.js` 4950-4990 (reply address), 5100-5475 (`gatewayAuthenticated`, `forumAccount`, `processInbound` up to the report route), 2786-2794; `ForumCore.js` 497-538 (`receipt`), 656-674 (`staff`), 1263-1278 (`reviewStaff`), 1393-1405 (`renderSource`); `ForumModeration.js` 119-200, 279-300, 444-470, 899-1000 and the first lines of seven more operations; `ForumOperations.js` 86-100, 288-300, 872-905, 1222-1260 (`getExport`).
- `mr-pass/service/pass/Facade.js` 66-92; `mr-pass/screen/Smithy/Smithy.js` 1150-1242 (`siteLocal`, `ownAddress`, `redirectRoute`); `crates/moqui-lib/src/safe_html.rs` whole.

Not reached: `DeliveryWorker.js`, `ForumImport.js`, `ForumIntegration.js`, `Tracking.js`, `SmithyAgreements.js`, `SmithyForum.js`; `processInbound` after line 5475 (the posting path); what an export writes into its zip; `transferRepository`, `deleteRepository`, quotas, branch rules, `getEditContext`, the role `commitFile` asks, releases, `storePipelineSettings`, runner pools, the redirect table's writes; the helper bodies `repositoryFor`, `groupFor`, `maintained`, `mover`, `reviewed`, `sourceValid`; every template and `.qvue` (how cleaned HTML is put into a page); the framework side of webhooks, mirrors, secrets in an untrusted run and an environment's `targetUrl`; the git authorization hook; the specs. `redirectRoute` was read and is not an open redirect as far as read (a path on the site, or an https host that is a `PublicSiteHost` row of the site).

## C. Suspected weaknesses

### C61. A Smithy access token made for git is the account's whole login key, with no scope  severity: Medium  confidence: confirmed in code
Where: `runtime/components/addon/mr-mantle/service/mantle/smithy/SmithyGit.js:385-415`; `crates/moqui-core/src/service/user_keys.rs:216-247`; `runtime/components/base/framework/entity/SecurityEntities.xml:430`
Reached by: whoever obtains a token an account made on `Account/GitAccess` (a CI variable, a git credential file, a remote URL), with a `login_key` header on any request the framework signs in.
What happens: `createAccessToken` calls the framework's `create#UserAccessToken`, which makes an ordinary `UserLoginKey` (a `description`, an empty `scope`) valid 90 days or up to 366. Nothing limits it to git: it is the account's key on the framework's REST of the business host, and in local mode on every PASS page, where the authority's login-key rule does not run. A staff or `ADMIN` account that makes one for git hands out all of its rights.
Evidence: `user_keys.rs:227` `let token = crate::user::get_login_key(Some(days * 24.0))?;` and `:238` `// a description marks the key as an access token`; `SecurityEntities.xml:430` `Empty: the account's key.`; `PassAuthority.js:378` `// ... an access token is for git and the framework's REST (design-smithy §5.5)`
Not confirmed: what else the framework refuses to a key of kind `token` (only the authority's `run()` was read); whether a write on a local-mode PASS page by header key passes the session token check (another slice reports the header login there).
Suggested fix: Give an access token a scope (git over HTTP and the git REST) that every other login path refuses, as `create#UserScopedKey` does for `gateway`; or refuse to make one for an account with a staff group.

### C62. The webhook secret is inside the stored hash of `storeWebhook`'s receipt  severity: Low  confidence: confirmed in code
Where: `runtime/components/addon/mr-mantle/service/mantle/smithy/SmithyGit.js:225`; `runtime/components/addon/mr-mantle/service/mantle/forum/ForumCore.js:510-518`
Reached by: a reader of the database or a backup (`ForumOperationReceipt.payloadHash`), after a Maintainer creates a webhook.
What happens: `receipt(p, ...)` hashes the whole input, and `p` still holds `secret` and the URL. The sibling operations take the secret out first (`storeCiSecret` `{...p, value: null}`, `storeMirror` `mirrorReceipt`, `addSshKey` and `createAccessToken` drop `password` and `code`), and `SmithyImport.js` says of a receipt "no trace of the secret, not even its hash". A short webhook secret can be guessed offline against that hash, since every other field of the input is known from the webhook row.
Evidence: `SmithyGit.js:225` `return receipt(p, "smithy.storeWebhook", () => {`; `ForumCore.js:510` `payload = { ...p }` ... `:512` `const payloadHash = hash(JSON.stringify(...))`; `SmithyImport.js:2017` `// the receipt keeps no trace of the secret, not even its hash`
Not confirmed: what `hash` is (salted or keyed) was not read; an edit of a webhook takes no receipt.
Suggested fix: Call `receipt({...p, secret: undefined}, ...)` as `storeMirror` does.

### C63. For an account with no password, "sign in again" is any sign-in of the account in the last 15 minutes  severity: Low  confidence: confirmed in code
Where: `runtime/components/addon/mr-mantle/service/mantle/smithy/SmithyGit.js:290-306`
Reached by: someone holding a session of an account that signs in only through a provider (a stolen session cookie, an unattended browser), calling `addSshKey` or `createAccessToken`.
What happens: The re-authentication before a key or token is made counts `UserLoginHistory` rows of the account, not of this session. A session taken within 15 minutes of its sign-in, or any old session while the owner signs in elsewhere, passes and gets a credential that outlives the session by up to 366 days.
Evidence: `:293` `if (!account.currentPassword) {` `const recent = find("moqui.security.UserLoginHistory", {userId: account.userId, successfulLogin: "Y"}).condition("fromDate", "greater", stamp(millis(now()) - RECENT_SIGN_IN)).count()` `if (!recent) fail(...)` `return`
Not confirmed: whether `UserLoginHistory` holds a visit or session id that could bind the row to this session; whether an SSO account can have a second factor asked here.
Suggested fix: Ask for this session's own sign-in time (or a fresh provider sign-in with `max_age`), not the account's latest.

### C64. Mail is taken as authenticated on a DKIM pass for any parent of the From domain  severity: Low  confidence: to check
Where: `runtime/components/addon/mr-mantle/service/mantle/forum/Forum.js:5113-5143`
Reached by: a sender who can get mail DKIM-signed with `d=` a parent domain of a member's address domain (a provider that signs for its customers' subdomains, the operator of a registry-like parent), mailing a list address or a reply address's base.
What happens: `aligned` accepts `header.d` equal to the From domain or any suffix of it at a label boundary, not the organizational domain, and DMARC need not pass. Mail with `From: member@team.host.example` signed by `d=host.example` is taken as that member's when the member's account has that verified address, and is posted as the member through `publishPost`.
Evidence: `:5125` `return !!signer && (domain === signer || domain.endsWith('.' + signer))`; `:5139` `return (dkim?.result === 'pass' && aligned(dkim.props['header.d'] || dkim.props['header.i']))`
Not confirmed: `readAuthResults` (which result of several is read) and the listener's writing of `dkim=` results were not read; with a published DMARC policy the listener may already refuse such mail.
Suggested fix: Take DMARC pass alone as the proof, or align DKIM on the organizational domain by the public suffix list.

### C65. `findWebhooks` answers a webhook's whole URL, which may hold a credential  severity: Info  confidence: confirmed in code
Where: `runtime/components/addon/mr-mantle/service/mantle/smithy/SmithyGit.js:185-200, 216`
Reached by: every Maintainer of the repository, with `findWebhooks`.
What happens: A webhook URL is stored and answered whole. The code itself notes that it may carry a credential (a token in the query or user info), and keeps it out of the audit row for that reason, while mirrors and environments refuse a URL with a user or password and answer `hasCredential` only. One Maintainer reads the token another put in a webhook URL.
Evidence: `:192` `url: hook.url,`; `:216` `// the URL may carry a credential of its own, so the row names the hook and not where it goes`
Not confirmed: whether the framework's `store#GitWebhook` refuses a URL with user info (the mirror rule in `Attack-Surface-Git.md` names mirrors only).
Suggested fix: Refuse user info in a webhook URL as `storeMirror` does, and answer the query string masked.

## E. For other slices

- Git (`Attack-Surface-Git.md` line 17): the first report's B1 is not applied there; the sentence "a hosting application sets `agreement/,ci/`" is `agreement/,ci/,deploy/` in `mr-mantle/MoquiConf.xml:35`. Its A4, A5 and A7 also asked for pointers from the Git and Pipelines paragraphs to the Smithy section of `Attack-Surface-Apps-PASS.md`.
- Web (request logins): a Smithy access token is an unscoped `UserLoginKey` (C61); the authority's rule against header keys (`PassAuthority.js:379`) does not run in local mode.
- Mail: the Forum posts mail as an account on the strength of `Authentication-Results` under `smtp_authserv_id` (`Forum.js` `gatewayAuthenticated`); it relies on the listener removing forged fields of that id. `process#Inbound` is `anonymous-all` and takes `headers` and `fields` as parameters, so it must stay unreachable from a request.
- Git pipelines: a job's log and artifacts of a public repository are read with no sign-in (`SmithyPipelines.js` `getJobLog`, `downloadArtifact`); whether the engine masks secrets in a log was not read here.
- Outbound: where a CI environment's `targetUrl` and token go, and under which address rule, was not traced from `storeCiEnvironment`; Smithy's mirror URL pattern allows any host, an address literal included, and leaves the address rule to the framework.
- Git import: Smithy never calls `import#GitRepository`; its import fetches by `fetch#GitRefs` with GitHub's clone address checked as https on the host of `smithy_github_api`.
