# Slice 17: Forum and Smithy, the application layer

Paths below are under `runtime/components/addon/` unless they start with `crates/`. The slice was cut short by the
review's budget: it covers the Smithy read paths of private repositories and confidential issues, Forum category
visibility, the opt-out and held mail. The rest is listed under Read and D as not reached.

## Read

Read whole or nearly whole:
- `mr-mantle/script/PassAuthority.js` (the operation lists and `run()`), `PassRoutes.js` lines 1-140.
- `mr-mantle/service/mantle/smithy/SmithyCore.js` lines 1-140, 225-560, 600-765, 776-1054 (the evaluator, `issueAccess`,
  `mergeRequestAccess`, `resolvePath`).
- `mr-mantle/service/mantle/smithy/Smithy.js` lines 375-470, 526-838 (group and repository reads, tree, blob, raw,
  blame, archive, commits, commit, compare) and `execute()` (1257-1316).
- `mr-mantle/service/mantle/smithy/SmithyScope.js` lines 1-200 (record access of an issue's conversation).
- `mr-mantle/service/mantle/smithy/SmithyIssues.js` lines 300-660 (`getIssue`, `listCondition`, `findIssues`, `fileIssue`).
- `mr-mantle/service/mantle/smithy/SmithyPipelines.js` lines 150-1000 (the run check, run and job reads, log, artifact,
  run control, secrets, `findCiEnvironments`).
- `mr-mantle/service/mantle/smithy/SmithySite.js` lines 185-236, 475-560, 1124-1150, 1331-1470 (docs cache, docs page,
  release asset, site search).
- `mr-mantle/service/mantle/smithy/SmithyImport.js` lines 1690-1935 (`ssoLinked`, `claimGithub`, `claimOne`),
  `SmithyImportServices.xml` lines 90-223, `SmithyHosting.js` whole.
- `mr-mantle/service/mantle/work/GitServices.xml` lines 1092-1241 (`get#ReviewThreads`, `handle#GitReviewThread`);
  `crates/moqui-git/src/service/rest.rs` lines 883-1010.
- `mr-mantle/service/mantle/forum/ForumCore.js` lines 17-88, 199-430, 656-690, 940-1060, 1140-1290, 1393-1410.
- `mr-mantle/service/mantle/forum/Forum.js` lines 264-340, 2436-2682, 3324-3470, 4367-4460, 5745-5937 (`execute`,
  opt-out, attachments, search, post history, sites).
- `mr-mantle/service/mantle/forum/ForumLists.js` lines 1100-1262 (held mail), `DeliveryServices.xml` lines 231-264,
  `mr-mantle/service/mantle/public/ConfirmedAddress.js` lines 23-31, `mr-pass/screen/Forum/HeldMail.xml` whole.
- `mr-pass/screen/Smithy/Smithy.js` lines 60-110, 825-912, 1159-1213; `SmithySite.js` 385-425;
  `mr-pass/service/pass/Facade.js` lines 25-120; `mr-pass/screen/Smithy.xml`; `Smithy/Do.xml` lines 552-611.
- `mr-mantle/MoquiConf.xml` (the hook lines), `crates/moqui-lib/src/safe_html.rs` whole.
- The frozen map lines 40-41, 57-59, 391, 399-400, 686-719.

Sampled by a scan only (the first lines of each operation for its guard, not the bodies): every `methods.*` of
`Forum.js` (110 operations); the names of the operations of `SmithyManage.js`, `SmithyIssues.js`, `SmithyReviews.js`,
`SmithyPipelines.js`, `SmithySite.js`, `SmithyImport.js`, `SmithyAgreements.js`, `SmithyGit.js`, `SmithyForum.js`.

Not reached (nothing below speaks for these): `SmithyManage.js`, `SmithyReviews.js` beyond `heldRequest`,
`SmithyGit.js` (branch rules, webhooks, access tokens, SSH keys), `SmithyAgreements.js`, `SmithyForum.js` (Report,
Hide, mail reports), `SmithyImport.js` lines 1-1690 (the import itself, its token) and the push mirrors,
`SmithyPipelines.js` lines 1000-1480 (environments' writes, deployments, pipeline settings), releases other than the
asset download, the components feed, the redirect table, the page editor (`getEditContext`, `commitFile`), forks;
`ForumModeration.js`, `ForumOperations.js` (`getExport`), `ForumImport.js`, `ForumIntegration.js`, `DeliveryWorker.js`,
`Tracking.js`, `Bootstrap.js`, the inbound mail path (`Forum.js` 4834-5745), conversations, drafts, bookmarks, polls,
tags, profiles, invitations; every `mr-pass/screen/Forum/Settings/*`, `Moderation/*`, `Reports/*` page; the
`*.html.fancy` templates and `.qvue` islands (no XSS review was done here; slice 14 swept the pages); the plans
`design-forum.md` and `design-smithy.md`; the specs (only the header comment of `SmithyForumScope.spec.js` was read, so
what the specs prove is not listed).

## A. Missing from the map

### A1. Smithy and Forum operations: the shared pattern  [ANON]
Draft: Every Forum and Smithy operation is a Mantle service that is `authenticate="anonymous-all"` and `allow-remote="false"`, takes one `input` map and calls `Forum.js` or `Smithy.js` `execute(operation, input)`. `execute` refuses a field that the operation's entry in `ForumSchema.js` or `SmithySchema.js` does not list, checks each value's type (Smithy: a string of at most 4,096 characters, 200,000 for a text field, 8 MiB for a file's text, lists of at most 100 strings; Forum: a string unless the field is a listed number, flag, list or object), and runs the operation with authorization disabled. The caller is the request's user (`ec.user.userId`, its party); no field of the input names the caller. Each operation decides access itself from that user. A user in the `ADMIN` group is an operator of every site (`ForumCore.js` `isOperator`): on a page an operator counts as the site's owner in the Forum and as an Owner of every Smithy group and repository, confidential issues included.
Evidence: `mr-mantle/service/mantle/smithy/SmithyServices.xml:8` `<service verb="resolve" noun="Path" authenticate="anonymous-all" allow-remote="false">`
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:1262` `if (!schema.fields.includes(field)) invalid("Unsupported field: " + field)`; `:1313` `const out = privileged(() => core.withMemo(() => fn(p || {})))`
Evidence: `mr-mantle/service/mantle/forum/Forum.js:5931` `const was = ec.artifactExecution.disableAuthz()`
Evidence: `mr-mantle/service/mantle/forum/ForumCore.js:66` `const isOperator = () => ec.user.isInGroup('ADMIN')`
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:247` `if (userId === undefined) return {userId: ec.user.userId || null, partyId: me(), pages: true}`; `:276` `const operator = a.pages && isOperator()`
Goes in: a new section "Mantle public applications: Forum and Smithy" after the PASS authority rows.

### A2. Smithy: who views a group or a repository  [ANON]
Draft: A Smithy read starts with `SmithyCore.js` `repository(repositoryId, siteId)` or `group(groupId, siteId)`. Each answers Not Found when the site is not open to the caller or has no enabled Smithy mount, when the row is of another site, or when the caller may not view it; a private repository and one that is not there answer alike. The effective visibility is the narrowest of the repository's, its groups' and, for a fork, its parents'. Public is anyone's. Members-only is an active member of the site who is not suspended. Private needs a role of Guest or higher from a repository row, a group row, the personal namespace or a project role. A hidden repository or group is viewed by its Owners and the site's owners and moderators only. A fork of a parent that is not public also needs view of the parent. A write then calls `requireRole` with the role it needs. `resolveSmithyPath` (the page resolver's lookup) answers a redirect from an old path only when the caller views the target. The same evaluator answers the git server's authorization check (`rights`, `get#RepositoryRights`); that service was not read.
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:294` `if (!access.open || !mounted(siteId)) missing()`
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:534-536` `if (!row || row.siteId !== siteId) missing()` / `if (!r.canView) missing()`
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:366` `if (hidden && rank < RANK.SmrOwner && !access.staff) return false`; `:369` `if (visibility === 2) return access.joined`; `:370` `return rank >= RANK.SmrGuest`
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:439` `return rights.visibility === 1 || rights.canView`
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:929` `if (!repositoryRights(repo, a).canView) missing()`; `:950` `if (target && target.siteId === siteId && repositoryRights(target, a).canView)`
Goes in: the same new section.

### A3. Smithy: issues, confidential issues and their conversations  [USER]
Draft: An issue is read by a viewer of a repository whose issues are on, when its task is public or the caller is a Reporter. A confidential issue is read by the repository's Owners and by its reporter only. `findIssues` builds the same rule into its query, so its page and its open and closed counts hold only what the caller reads; its Confidential filter is refused to a caller who is no Owner. The site search (`searchSite`) asks `issueAccess` for each issue row and leaves out merge requests with a `hiddenDate`. `getRepository` counts open merge requests without the hidden ones and answers 0 open issues. An issue's or a merge request's conversation is a `ForumTopic` of kind `record` whose posts have no category; `ForumCore.js` `topic()` asks Smithy's scope module (`SmithyScope.js` `recordAccess`) for it and refuses the Forum's own operations on it unless the operation passes `records`. A post marked `staff` is read by the record's Owners only.
Evidence: `mr-mantle/service/mantle/smithy/SmithyCore.js:689` `(confidential ? owner || reporter : task.visibilityEnumId === "WevGeneral" || r.rank >= RANK.SmrReporter)`
Evidence: `mr-mantle/service/mantle/smithy/SmithyIssues.js:378` `if (r.rank >= RANK.SmrOwner) return ofRepository`; `:415` `if (p.confidential === "only" && !trackers.some(r => r.rank >= RANK.SmrOwner)) denied(...)`; `:474` `open: base().condition("statusId", "not-in", CLOSED).count(),`
Evidence: `mr-mantle/service/mantle/smithy/SmithySite.js:1446` `if (!access.canRead || seen++ < place.offset) continue`
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:555` `.condition("hiddenDate", null)`
Evidence: `mr-mantle/service/mantle/forum/ForumCore.js:389` `if (!records) notForRecord()`; `:1239` `if (!event || !a || !a.canRead) missing()`; `:420` `if (state.visibility === 'staff') return !!a.canReadStaff`
Evidence: `mr-mantle/service/mantle/smithy/SmithyScope.js:82` `canReadStaff: access.canRead && access.owner,`; `:93` `if (state.visibility === "staff") return h.access.owner`
Goes in: the same new section.

### A4. Smithy: code reads, raw files and archives  [ANON]
Draft: `getTree`, `getBlob`, `getBlame`, `findCommits`, `getCommit`, `getCompare` and `findRefs` call `repository()` first and then the framework's `get#Git*` services with authorization disabled. A compare against another repository needs view of that repository too. Raw (`<repository>/-/raw/<refPath>`, `downloadBlob`) answers text as `text/plain`, a PNG, JPEG, GIF or WebP by its extension, and any other binary file as `application/octet-stream`; the page sends `X-Content-Type-Options: nosniff`, `Content-Security-Policy: default-src 'none'; sandbox`, and `Content-Disposition: attachment` for anything but plain text and those images. An SVG or HTML file is text and is sent as `text/plain`. An archive (`downloadArchive`, zip or tar.gz) of a branch or tag of a public repository that is not hidden needs no sign-in; any other archive, and one by commit id, needs a signed-in user. No rate limit of archive builds by client was found in Smithy. A README or a docs page is Markdown rendered by `ec.resource.markdownHtml` and cleaned by `StringUtilities.cleanHtml` (`moqui_lib::safe_html`, ammonia's default list). The docs rendering cache `smithy.docs.rendered` is keyed by blob id and is read after the repository's view check.
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:783` `if (!other || other.siteId !== p.siteId || !core.repositoryRights(other, core.actor()).canView) missing()`
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:356` `const RAW_IMAGES = {png: "image/png", jpg: "image/jpeg", jpeg: "image/jpeg", gif: "image/gif", webp: "image/webp"}`; `:639` `mimeType: blob.binary ? image || "application/octet-stream" : "text/plain; charset=utf-8",`
Evidence: `mr-pass/screen/Smithy/Smithy.js:886` `const inline = declared === "text/plain" || /^image\/(?:png|jpeg|gif|webp)$/.test(declared)`; `:892` `response.setHeader("Content-Security-Policy", "default-src 'none'; sandbox")`
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:698` `if (r.visibility !== 1 || r.hidden || ref.kind === "commit") requireUser()`
Evidence: `mr-mantle/service/mantle/smithy/Smithy.js:354` `const markdown = source => StringUtilities.cleanHtml(ec.resource.markdownHtml(source))`
Evidence: `mr-mantle/service/mantle/smithy/SmithySite.js:476` `const r = docsRepository(p)`; `:201` `const key = entry.objectId ? String(entry.objectId) : null`
Goes in: the same new section, with a pointer from [Git](#git) ("Neither service is capped by client").

### A5. Smithy: pipelines at the application level  [ANON]
Draft: A pipeline run, its jobs, a job's log (`getJobLog`) and its artifacts and reports (`downloadArtifact`) are read by whoever views the repository, a visitor of a public repository included. A merge request's run is read by who reads that merge request; a hidden run of no merge request by the repository's Owners and the site's owners and moderators. A job named in a request must be of the run in the path, and an artifact of the repository, its run and its job. An artifact is never sent inline. Run, re-run and retry need Developer; cancel needs Developer or the account that caused the run; approve needs Maintainer; each needs a confirmed address and a repository that is not archived. `findCiSecrets` (Maintainer) answers names, scopes and dates and no value. `findCiEnvironments` needs Developer and answers `hasToken`, never the token. The run check (`check#Run`, `git-ci` `run-check-service`) lowers trust and never raises it: a run is untrusted when its commits come from a fork, a push for review or a detached merge request, or when the account that caused it, the merge request's author or the head's pusher is below Developer. An untrusted run waits for a Maintainer by the group's or site's `outsideRunApproval` (`first`, `always`, `never`) and is refused above `outsideRunMaxJobs` jobs. The check refuses when it fails.
Evidence: `mr-mantle/service/mantle/smithy/SmithyPipelines.js:413` `return !flag(run.hidden) || r.rank >= RANK.SmrOwner || r.access.staff`
Evidence: `mr-mantle/service/mantle/smithy/SmithyPipelines.js:498` `if (problem != null || !out.run || !visible(r, out.run, a)) missing()`; `:506` `out.run?.pipelineRunId !== run.pipelineRunId) missing()`; `:715` `if (artifact.repositoryId !== r.repo.repositoryId) missing()`; `:727` `inline: false`
Evidence: `mr-mantle/service/mantle/smithy/SmithyPipelines.js:861` `requireRoleRead(r, "SmrMaintainer")`; `:974` `requireRoleRead(r, "SmrDeveloper")`; `:991` `hasToken: flag(env.hasToken),`
Evidence: `mr-mantle/service/mantle/smithy/SmithyPipelines.js:282` `if (elsewhere) trusted = false`; `:284` `if (coders.some(a => a.userId && rankOf(a) < RANK.SmrDeveloper)) trusted = false`
Evidence: `mr-mantle/MoquiConf.xml:39` `<git-ci run-check-service="mantle.smithy.SmithyPipelineServices.check#Run"`
Goes in: the same new section, with a pointer from [Pipelines](#pipelines) "Untrusted code".

### A6. Smithy: the GitHub identity claim at SSO sign-in  [USER]
Draft: Mantle sets `user-facade` `login` `sso-linked-service` to `mantle.smithy.SmithyImportServices.handle#SsoLinked` (`authenticate="false"`, `allow-remote="false"`). It reads `userId`, `authFlowId`, `providerHost`, `externalUserId` and `urlsOverridden`, and ignores the login name and the email. It claims nothing unless the flow is an `OauthFlow` of type `OctGitHub` whose three endpoints are empty or exactly github.com's (or exactly one Enterprise Server host's), `providerHost` is `api.github.com` (or that host), and the account holds that `externalUserId` and `externalAuthFlowId` now. It then records a `SmithyGithubLink` and, in each site where the account is an active member that is not suspended, moves the records of the import's placeholder with the same numeric GitHub id and host to the account: posts, issues, merge requests, assignments, reactions. No role or repository ownership is moved. `claim#GithubAccount` (called when a membership becomes active) claims only for a link the sign-in recorded.
Evidence: `mr-mantle/MoquiConf.xml:43` `<user-facade><login sso-linked-service="mantle.smithy.SmithyImportServices.handle#SsoLinked"/></user-facade>`
Evidence: `mr-mantle/service/mantle/smithy/SmithyImport.js:1765` `if (oauth?.clientTypeEnumId !== "OctGitHub") return {claimed: 0}`; `:1769` `if (lower(p.providerHost).replace(/\.$/, "") !== (host === "github.com" ? "api.github.com" : host)) return {claimed: 0}`; `:1771` `if (!account || text(account.externalUserId) !== text(p.externalUserId) || account.externalAuthFlowId !== text(p.authFlowId))`
Evidence: `mr-mantle/service/mantle/smithy/SmithyImport.js:1798` `find(M + "SmithyAccount", {githubUserId: text(account.externalUserId)})`; `:1804` `if (!core.siteAccess(found.siteId, core.actorOfParty(account.partyId)).joined) continue`
Goes in: after the sso-linked sentence of the sign-in paragraph (old line 59), or the new section.

### A7. Smithy and the framework's git REST  [USER]
Draft: For a repository Smithy keeps, `check#RestWrite` (`git-server` `rest-write-check-service`) refuses every write of the framework's git REST and names Smithy's operation; it allows `read` and `commitStatus.create`. Mantle reserves the status contexts `agreement/`, `ci/` and `deploy/` and sets `review-start-hidden="true"`. The review threads of the framework's REST are answered by `mantle.work.GitServices.handle#GitReviewThread`: the caller must be signed in and view the repository, a hidden merge request is its author's alone, and of a Smithy conversation only approved posts are given.
Evidence: `mr-mantle/service/mantle/smithy/SmithyHosting.js:47` `if (p.operation === "read" || p.operation === "commitStatus.create")`
Evidence: `mr-mantle/MoquiConf.xml:35` `reserved-status-contexts="agreement/,ci/,deploy/" review-start-hidden="true"`
Evidence: `mr-mantle/service/mantle/work/GitServices.xml:1189` `if (ec.message.hasError() || !access?.canView) { ec.message.clearErrors(); notFound(); return }`
Goes in: [Git](#git), after the REST sentences, or the new section.

### A8. Forum: sites, categories and topics  [ANON]
Draft: `ForumCore.js` `site(id)` answers Not Found for a site that is not published unless the caller is its owner, an operator or internal staff; `site(id, true)` also needs the site's owner (active, not suspended) or an operator, and is the guard of the settings operations (`updateSite`, `setMembership`, `setSiteRole`, `findMembers`, `storeCategory`, `setCategoryAccess`, `findDeliveries`, `resolveDelivery`, `storeMailSettings`, `storeRoute`, `findRoutes`, `findInboundReceipts`, `testRoute`, `retryInbound`, `publishSitePage`, `createInvitation`, `revokeInvitation`, `updateMembershipPolicy`, `checkReadiness`). `createSite` needs an operator. A category is read when the caller moderates it, or when site and category are published and the category is `public`, or the caller is an active member and the category is `members` or the caller is on its list or holds a grant. A `help` category is read by its list members and moderators; another member reads only the topics they wrote in. A category bound to a Smithy group or repository is read by no more than view of that scope. A child category is read only when its parent is. `topic()` applies the category's rule, a discussion's source gate and the first post's state; a private conversation is read through an active participant row and current membership only, with no staff access. `searchForum` selects approved posts of the categories the caller reads (or, with `scope` `private`, of the caller's own conversations) and checks each result's topic again. Post history is read by who reads the post; revisions not marked public are the author's and the moderators'.
Evidence: `mr-mantle/service/mantle/forum/ForumCore.js:77` `fail('Unauthorized', 'Site owner access required')`
Evidence: `mr-mantle/service/mantle/forum/Forum.js:309` `if (!isOperator()) fail('Unauthorized', 'Operator access required')`
Evidence: `mr-mantle/service/mantle/forum/ForumCore.js:273-274` `(c.visibility === 'public' ||` / `(joined && (c.visibility === 'members' || !!lm || granted))))`; `:282` `if (bound && !bound.canView) read = own = moderate = false`; `:290` `read = read && parent.canRead`
Evidence: `mr-mantle/service/mantle/forum/ForumCore.js:386` `if (t.kind === 'private') return privateTopic(t)`; `:955` `participant = !!(joined && part && !part.endedAt),`
Evidence: `mr-mantle/service/mantle/forum/Forum.js:3424` `out = topic(candidate.rootCommEventId, p.siteId)`; `:4376` `const permitted = (r) => all || r.publicHistoryAllowed === 'Y'`
Goes in: the same new section.

### A9. Forum: attachments  [USER]
Draft: `stageAttachment` needs a signed-in user who may upload in the topic or category (an avatar: an active member; a repository file: Smithy's rule). A file is 1 byte to `mediaMaxBytes` (at most 10 MiB). The type is the upload's declared content type and must be PNG, JPEG, WebP, GIF, PDF or plain text. The upload is refused unless `pass_scanner_service` and `pass_media_root` are set; the file is written to `<pass_media_root>/<attachmentId>`, scanned by that service, and marked `clean` or `quarantined`. A staged file that no post takes expires after 7 days. `getAttachment` serves only a clean file of the site that is attached to a post the caller reads (through `topic()` and the post's state), or an avatar of a profile the caller is shown. The frontend sends the stored type with `nosniff` and `Content-Disposition: attachment`; only a server-made PNG thumbnail is inline.
Evidence: `mr-mantle/service/mantle/forum/Forum.js:2532` `? Math.min(10485760, policy(p.siteId).mediaMaxBytes)`; `:2536` `const type = String(file.contentType || 'application/octet-stream')`
Evidence: `mr-mantle/service/mantle/forum/Forum.js:2626` `if (!v || v.scanState !== 'clean') missing()`; `:2635` `if (!v.communicationEventId) missing()`; `:2640` `const { a } = topic(st.rootCommEventId, p.siteId, false, true)`
Evidence: `mr-pass/service/pass/Facade.js:43` `ec.web.response.setContentType(result.attachment.mimeType)`; `:48` `(result.attachment.variant === 'thumbnail'`
Goes in: the same new section.

### A10. Forum: the delivery opt-out  [ANON]
Draft: `inspectOptOut` and `applyOptOut` (`mantle.forum.DeliveryServices`) need no sign-in and no session; the authority lets `applyOptOut` through as a write with no delegation. The token is looked up by its hash and the site, and is refused after `expiresAt`. The `ForumOptOut` row names one party and one scope (a category, a topic or the site). Applying it writes that party's `ForumDeliveryPreference` for that scope, or for the whole site when asked, and nothing else. `inspectOptOut` names the category only while that party still reads it.
Evidence: `mr-mantle/script/PassAuthority.js:423` `operation !== 'applyOptOut' &&`
Evidence: `mr-mantle/service/mantle/forum/Forum.js:2438` `tokenHash: hash(p.token || ''),`; `:2441` `if (!v || millis(v.expiresAt) <= millis(now())) missing()`; `:2481` `: pick(v, 'siteId partyId scopeType scopeId'),`
Goes in: the same new section; a row `Forum opt-out | <forum>/opt-out, PASS operation applyOptOut | on with the Forum mount | the link's token | the token's party and scope`.

### A11. Forum: held list mail  [ANON]
Draft: A message to a mailing list from an address that is no account's is not posted; it is kept as a `ForumHeldMail` row for 30 days and its sender is mailed a link `<forum>/held-mail/<token>` at most once a day per address. The token is stored as a hash. The page reads and writes nothing for a visitor. `claimHeldMail` (`POST .../held-mail/<token>/claim`) needs a signed-in user whose account has a `VerifiedAddress` row for its current email address and whose address equals the held message's sender; the message is then posted as that account through `publishPost` and its text is cleared. `release#HeldMail` (`anonymous-all`, `allow-remote="false"`, not a routed operation) applies the same sender rule to the signed-in account.
Evidence: `mr-mantle/service/mantle/forum/ForumLists.js:1054` `const HELD_DAYS = 30`; `:1144` `const held = typeof token === "string" && token ? one(HELD, {tokenHash: hash(token)}, lock) : null`
Evidence: `mr-mantle/service/mantle/forum/ForumLists.js:1151` `if (!account || !confirmed().verified(account.userId) || lower(account.emailAddress) !== held.senderAddress)`
Evidence: `mr-mantle/service/mantle/public/ConfirmedAddress.js:28` `).some(row => !!row.verifiedAt && address(row.emailAddress) === email)`
Evidence: `mr-mantle/service/mantle/forum/DeliveryServices.xml:242` `<service verb="release" noun="HeldMail" authenticate="anonymous-all" allow-remote="false">`
Goes in: the same new section, and a sentence in the map's Mail section that the Forum takes inbound list mail (the inbound path itself was not read, see D).

## B. Stale or wrong in the map

### B1. The status contexts a hosting application reserves
Map says (old line 698): "none by default; a hosting application sets `agreement/,ci/`"
Code says: `mr-mantle/MoquiConf.xml:35` `reserved-status-contexts="agreement/,ci/,deploy/" review-start-hidden="true"`
Corrected text: none by default; Mantle sets `agreement/,ci/,deploy/`.

No other statement of the lines given (40-41, 57-59, 391, 399-400, 686-719) was found to differ from the code read.
Only the sentences that touch the code listed under Read were compared: the sso-linked rule (old line 59) matches
`SmithyImport.js:1763-1774`, and the write rule of old line 391 matches `PassAuthority.js:417-426`.

## C. Suspected weaknesses

### C1. The framework's review-thread REST gives party ids and party names of a Smithy repository's commenters  severity: Low  confidence: confirmed in code
Where: `mr-mantle/service/mantle/work/GitServices.xml:1119, 1128, 1189`; `crates/moqui-git/src/service/rest.rs:943-947`
Reached by: any signed-in account that views the repository (for a public repository, every account), with the framework's git REST read of a merge request's review threads (`find#ReviewThreads`).
What happens: Smithy's own pages name an author by the site profile's handle and only when `profileShown` allows it, and its reads return no party id. The framework REST's thread read goes to `handle#GitReviewThread`, then `get#ReviewThreads`, which answers each comment's `fromPartyId` and an `authorName` built from `PartyDetail` (organization name, or first and last name, or the party id). The REST passes the list through unchanged. An internal user's legal name and every commenter's party id reach any account that views the repository.
Evidence: `GitServices.xml:1128` `fromPartyId: event.fromPartyId, authorName: nameOf(event.fromPartyId), entryDate: event.entryDate, body: event.body || '', ...`; `:1119` `names[partyId] = party ? (party.organizationName || [party.firstName, party.lastName].filter((part) => part).join(' ') || partyId) : partyId`; `rest.rs:946` `answer.get("threadList").cloned().unwrap_or(Value::List(Vec::new())),`
Not confirmed: the REST path and its route definition were not read (only the service function). A public account's party is made with first name `Community member` (`Forum.js:179-199`), so for those accounts the name is not personal; the party id still is given.
Suggested fix: For a repository Smithy keeps, answer the site profile's handle and display name (as `profileShown` allows) and leave `fromPartyId` out of the REST answer.

### C2. Staged forum uploads have no count or total size limit per member  severity: Low  confidence: likely
Where: `mr-mantle/service/mantle/forum/Forum.js:2494-2599`; `mr-mantle/service/mantle/forum/MediaWorkerServices.xml:32`
Reached by: any signed-in member who may post in one public category (or any active member, with `purpose` `avatar`), with repeated `stageAttachment` uploads.
What happens: Each call writes up to 10 MiB under `pass_media_root` and a `ForumAttachment` row, and calls the scanner. Nothing in the operation counts the caller's staged files or bytes, and no daily counter is taken (`takeDaily` is used only for invitations). Files not attached to a post stay 7 days.
Evidence: `Forum.js:2532` `? Math.min(10485760, policy(p.siteId).mediaMaxBytes)`; `ForumCore.js:830` `mediaFilesPerPost: [10, 0, 10],` (a per-post limit only); the only caller of `takeDaily` outside `ForumCore.js` is `ForumLists.js:1007`.
Not confirmed: a web-protection rate limit on the upload route or on the authority (slices 14, 15) was not traced; the PASS upload limit of 10 MiB per file is the map's.
Suggested fix: Cap the staged files and bytes of one party (count the rows with no `communicationEventId`), and count uploads against the trust level's daily limits.

### C3. Hook and worker services are `anonymous-all` with the user named in a parameter  severity: Info  confidence: to check
Where: `mr-mantle/service/mantle/smithy/SmithyGitServices.xml:9, 39, 53, 72, 89, 102, 117`; `SmithyPipelineServices.xml:176, 212`; `mr-mantle/service/mantle/forum/DeliveryServices.xml:242`
Reached by: only in-process callers as far as found (the framework's git and CI hooks, a job).
What happens: `check#Push`, `check#LfsUpload`, `check#Outbound`, `check#RestWrite`, `add#HostingOffer`, `check#AuthorSigned`, `read#Component`, `check#Run` and `get#RunUrl` take `repositoryId`, `userId` or `triggeredByUserId` as plain parameters and need no authentication or authorization. `check#Run` also counts a day's pipeline run for the user it is given (`SmithyPipelines.js:323-326`). They rely on never being reachable from a request.
Evidence: `SmithyGitServices.xml:9` `<service verb="check" noun="Push" authenticate="anonymous-all" allow-remote="false">` with `:24` `<parameter name="userId"/>`
Not confirmed: no `*.rest.xml` in the add-on components names a Smithy or Forum service (grep), and they are not in `PassRoutes.js` (their inputs are not an `input` map); a screen transition or another component calling a service by a name from the request was not searched for.
Suggested fix: Declare them `authenticate="false"` with a check that authorization is disabled by the caller, as the framework's `queue#PushRuns` does, or leave a note in the map that they must stay unrouted.

## D. Not settled

- Inbound list mail (`Forum.js` `processInbound` at 5173, `gatewayAuthenticated` at 5113, `trustedAuthservIds`, routes and reply tokens `ForumReplyToken` at 5363): how a sender is verified, what binds a reply token, loops and limits. Not read. The map's Mail section says nothing of it (the seed stands as a gap).
- `getExport` and the Forum's operations, moderation scoping (whether every `reviewId`, `sanctionId`, `targetPartyId` is tied to the site and the moderator's scope), import, integrations, notifications and mail delivery of record posts (`DeliveryWorker.js:98-139` names `recordAccess` and `postAccess`; the body was not read). Not read.
- Smithy access tokens and SSH keys (`SmithyGit.js:349-420`), webhooks and their delivery log, push mirrors, branch rules, members and roles, create, rename, transfer, delete and visibility changes, forks, merge requests and reviews beyond `heldRequest`, the page editor, the GitHub import's token and source address rules, releases beyond the asset download (`assetOf` and whether a draft release's file is given), deployments, pipeline settings and runner pools, the components feed, the redirect table, Report and Hide. Not read.
- The git authorization hook that carries `SmithyCore.rights` to the framework (`get#RepositoryRights` or `check#GitRepositoryAuthz`): where it is registered and what it answers for no user was not read.
- `getCommit` and `splitRefPath` read a commit by id with authorization disabled. The map says the framework still limits such a read to commits a readable ref reaches when `review-start-hidden` is set (old line 696); the framework side was not traced here (slice 6).
- A job's log and artifacts of a public repository are a visitor's to read (A5). Whether `design-smithy.md` §10 intends that was not checked; a log can carry what a step printed.
- User content keeps `<img>` with a remote `src` (ammonia's defaults, `crates/moqui-lib/src/safe_html.rs`). On pages the PASS `img-src` policy applies (slice 14). Whether a notification mail carries the post's HTML with such an image was not read.
- The redirect transition of `mr-pass/screen/Smithy.xml` takes a `location` parameter; `redirectRoute` sends 301 to it when `siteLocal(location)` is false and `ownAddress(siteId, location)` is true (`Smithy/Smithy.js:1206-1213`). `siteLocal` and `ownAddress` were not read, so an open redirect is not excluded.
- What the security specs prove was not listed: only the header of `mr-mantle/test/smithy/SmithyForumScope.spec.js` was read.
- The seeds: the held-mail token is hashed at rest, bound to the site, 30 days, and a claim needs the sender's verified address (A11; confirmed). `apply#OptOut` binds a party and a scope (A10; confirmed). The Smithy and Forum anonymous service counts were not re-counted beyond `grep -c` (Smithy 59, 27, 25, 19, 19, 12, 9, 7; Forum 54, 23, 18, 14, 13).

## E. For other slices

- Slice 6 (framework git): `find#ReviewThreads` in `crates/moqui-git/src/service/rest.rs:943-947` passes the application's `threadList` through unfiltered (C1).
- Slice 15 (authority): `PassAuthority.js:423` lets `applyOptOut` through with no client registration and no delegation; its token check is in A10.
- Slice 14 (PASS frontend): `Facade.js:43` serves a forum attachment with the type the uploader declared; it is an attachment with `nosniff`, and only the server-made thumbnail is inline.
- Slice 16 (Mantle): `mantle.work.GitServices.get#ReviewThreads` reads `PartyDetail` names with authorization disabled for any viewer of the repository.
- Whoever owns `ec.user.isInGroup('ADMIN')`: every `ADMIN` is an operator of every public site, an Owner of every Smithy repository and a reader of confidential issues on a page (A1).
