# Slice 18: the BOSS access model and its public edges

## Read
About 52 tool calls. Wrote nine sections into `docs/security/Attack-Surface-Apps-BOSS.md` before `## Sales` (Access model, Row isolation, External and device users, Token-route screens, Admin, Commons, People, Accounting, Agent skills; about 30 KB) and an `## Open questions` section at the end of the file (about 3 KB).

Read in full or in the parts that matter: `mr-boss/MoquiConf.xml`; `crates/moqui-core/src/user/authz.rs` `is_permitted` (lines 452-592); `user/filter.rs` `applicable_filters` (138-158); the five token-route screens (`PublicShare.xml`, `Unsubscribe.xml`, `PublishedCalendar.xml`, `RequestIntake.xml`, `AcceptInvitation.xml`); `mr-mantle/service/mantle/party/PartyServices.xml` `setup#UserOrganizationInfo` and `get#PartyOrganizationInfo`; `Invitations.js` `inviterRefusal` and `acceptInvitation`; `ConsentServices.xml` `unsubscribe#ContactListParty` to line 1112; `AccountingPolicy.js` `access`/`scope`; `mr-boss/service/ironstone/admin/Provisioning.js` lines 1-111.

Sampled by grep and short reads: `BossSetupData.xml` (the Commons, Comms, Projects client, People, Admin, device and Commerce filter rows; perhaps a tenth of its 5,774 lines), `BossAccountingSetupData.xml` (group, grant and permission lines), the three Mantle filter set headers and their entity lists, `PaymentRuns.js` and `InvoiceWorkflow.js` approval, `PayrollRuns.js` scope, `PayrollResults.js` own payslip, `KioskIdentity.js` and `SharedDevices.js` heads, `ContactServices.check#ContactAccess`, the authorization-disabled calls of five Commons service files, the skill front matter and `reset-factor.md`, demo data counts.

Not reached: the `*ReportData.xml` dataset grants and Mantle's own grant rows; the 429 authorization-disabled lines outside Commons (Projects billing, code and time, Comms inbox, client services, record files, palette, bank services); the public-share, published-calendar and request-intake services; invitation issue (`inviteUser`, `revealInvitationLink`) and the factor step; Admin's `Access.js` and `Audit.js`; Commons files, calendars, knowledge and requests; People compensation, cases, identity documents, tax profiles, expenses and imports; Accounting bank imports, positive pay, NACHA generation, vendor bank changes, numbering and period locks; 23 of 24 skills beyond front matter; `aliases.json`; Mantle demo data; the design documents and the access specs under `mr-boss/test/` (what is proven by tests was not compared). Item 7 (`screen-extend`) and item 8 (demo data) got one call each.

## C. Suspected weaknesses
### C1. Organization row filters do not apply below a sub-area ALWAYS grant  severity: Medium  confidence: confirmed in code
Where: crates/moqui-core/src/user/filter.rs:144 and runtime/components/addon/mr-boss/data/BossAccountingSetupData.xml:209
Reached by: a member of a role group (for example `BOSS_ACCOUNTING_AR`, `BOSS_PEOPLE_PAYROLL`, `BOSS_PEOPLE_HR`) on any request under that group's area screen
What happens: Entity filters come only from the record that authorized the top frame. A role group's `AUTHZT_ALWAYS` row on an area screen becomes that record for the area and everything below it, and those rows carry no filter set, so `MANTLE_USER_ORG` and `MANTLE_PRIVATE_CONTACT` stop applying exactly where the money and payroll screens are. Organization isolation there rests on each service's own check alone; the seed comment says role users carry `MANTLE_USER_ORG`.
Evidence: `// The filters come from the record that authorized this find, the frame on top of the stack.` and `<authz artifactAuthzId="BOSS_ACCT_Receivables_AR" userGroupId="BOSS_ACCOUNTING_AR" authzTypeEnumId="AUTHZT_ALWAYS" authzActionEnumId="AUTHZA_ALL"/>` and `<authz artifactAuthzId="BOSS_PPL_PAYROLL_OPERATOR" userGroupId="BOSS_PEOPLE_PAYROLL" authzTypeEnumId="AUTHZT_ALWAYS" authzActionEnumId="AUTHZA_ALL"/>`
Not confirmed: no read that returns another organization's rows was found; the few direct finds sampled under `screen/Accounting` and `screen/People/Payroll` go through services that check the organization. The other apps' sub-area rows and the multi-line Accounting rows were not read.
Suggested fix: Put the organization and private-contact filter sets on every sub-area ALWAYS row (or make them ALLOW rows that keep the root's record), and add a test that a role user's direct find under an area is filtered.

### C2. App administrators and ACCOUNTING_ADMIN are not bound to an organization  severity: Medium  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/ledger/AccountingPolicy.js:83 and runtime/components/addon/mr-mantle/service/mantle/party/PartyServices.xml:626
Reached by: a holder of `ACCOUNTING_ADMIN` (group `BOSS_ACCOUNTING_ADMIN`), and at the entity level any `BOSS_<APP>_ADMIN` or `ADMIN` member, on any Accounting or app request
What happens: An Accounting administrator's scope is every party with the role `OrgInternal`, and they may select any internal organization as active, whatever organization they work for. The `ADMIN` and app-administrator ALWAYS rows carry only `MANTLE_ACTIVE_ORG`, which does not apply when no active organization is selected, so their finds are unfiltered by organization. One organization's Accounting administrator therefore reads and posts in every organization of the instance.
Evidence: `if (c.admin) { ids = Array.from(find("mantle.party.PartyRole", {roleTypeId: "OrgInternal"})...` and `<if condition="activeOrgId &amp;&amp; partyId == ec.user.userAccount?.partyId &amp;&amp; (ec.user.isInGroup('ADMIN') || ec.user.hasPermission('ACCOUNTING_ADMIN'))">`
Not confirmed: a code comment says this is intended ("Finance administrators may select another internal organization"); whether an organization-scoped access administrator can grant `BOSS_ACCOUNTING_ADMIN` (its delegable permission) was not read. People and Sales have separate `*_ALL_ORGANIZATIONS` permissions; Accounting has none.
Suggested fix: Add an `ACCOUNTING_ALL_ORGANIZATIONS` permission as People and Sales have, and bind `ACCOUNTING_ADMIN` without it to the caller's own organizations; state the instance-wide reach of the administrator bundles where they are granted.

### C3. An invitation is accepted by a bare GET for a signed-in user  severity: Medium  confidence: likely
Where: runtime/components/addon/mr-boss/screen/AcceptInvitation.xml:35
Reached by: an identity operator (`ADMIN_IDENTITY_MANAGE`) who issued the invitation and knows its link, through a signed-in victim's click or page load of `/i/<token>/acceptExisting`
What happens: `acceptExisting` has no `method`, so a GET with no query string runs `accept#Invitation`. A signed-in user whose address is the invited one gets an organization relationship and group memberships without pressing Accept, and becomes an identity of the inviter's organization.
Evidence: `<transition name="acceptExisting"><actions><service-call name="mantle.party.IdentityServices.accept#Invitation" in-map="{token:(token || '')}" out-map="accepted"/>`
Not confirmed: that the token-route dispatch applies the same GET rule as an ordinary screen was taken from the brief's confirmed facts, not re-read; what the inviter can then do to that account (`Identity.js` scope rules) was not traced. `identityRefusal` blocks an account that already works for an organization outside the inviter's scope.
Suggested fix: Set `method="post"` on `acceptExisting`, `createAccount` and `confirmFactor`.

### C4. Unsubscribe and public-share changes run on a bare GET  severity: Low  confidence: confirmed in code
Where: runtime/components/addon/mr-boss/screen/Unsubscribe.xml:53
Reached by: anonymous, anything that fetches `/u/<token>/unsubscribe`, `/u/<token>/preferences`, `/s/<token>/open` or `/s/<token>/upload` with no query string
What happens: The four transitions have `require-session-token="false"` and no `method`. A GET of `/u/<token>/unsubscribe` calls `unsubscribe#ContactListParty` for the token's list, which unsubscribes the party or starts the confirmation mail. The screen comment's claim that a scanner changes nothing holds for the mailed URL `/u/<token>` only.
Evidence: `<transition name="unsubscribe" require-session-token="false">` and `allMarketing: choice === 'all', reasonText: reasonText || null, verifyCode: verifyCode || null`
Not confirmed: a scanner must derive the sub-path from the page's script; the mailed link itself is safe. Whether `open#PublicShare` counts an opening against a limit was not read.
Suggested fix: Add `method="post"` to `unsubscribe`, `preferences`, `open` and `upload`.

### C5. A published calendar's password travels in the query string  severity: Low  confidence: confirmed in code
Where: runtime/components/addon/mr-boss/screen/PublishedCalendar.xml:27 and PublishedCalendar.qvue:120
Reached by: anonymous visitor of `/cal/<token>` for a link that has a password
What happens: The `events` transition is `method="get"` and takes `password`; the page sends it as a request parameter of that GET on every load of a month. The password lands in access logs, proxy logs and browser history beside the token.
Evidence: `<transition name="events" method="get" read-only="true">` and `const params = Object.assign({ password: this.password || '' }, this.range()); moqui.request(this.base + '/events', { params: params })`
Not confirmed: whether the access log or the audit of this instance records query strings; `get#PublishedCalendar` (attempt limits) was not read.
Suggested fix: Exchange the password once by POST for a grant, as `PublicShare`'s `open` does, and pass the grant.

### C6. Accounting separation of duties is a preference, and two bundles hold both sides  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/account/PaymentRuns.js:354 and InvoiceWorkflow.js:142
Reached by: a member of `BOSS_ACCOUNTING_ADMIN` or `BOSS_ACCOUNTING_PAYROLL`
What happens: The services refuse an approver who drafted the bill or created the payment run, unless the organization's `allowAccountingSelfApproval` is `Y`. `BOSS_ACCOUNTING_ADMIN` and `BOSS_ACCOUNTING_PAYROLL` each hold `PAYABLE_EDIT`, `PAYMENT_EDIT`, `INVOICE_APPROVE` and `PAYMENT_RUN_APPROVE`, so with the preference on one person enters a bill, approves it, builds the run, approves it and takes the bank file.
Evidence: `if (selfApproved && lib.policy.preference(run.organizationPartyId).allowAccountingSelfApproval !== "Y") denied("SELF_APPROVAL_DENIED", ...)`
Not confirmed: which permission edits the preference and whether the change is audited; whether a second check stops the same user executing a run they approved.
Suggested fix: Require `ACCOUNTING_ADMIN` plus a recorded reason to turn the preference on, audit it, and split the payroll-finance bundle so that entry and approval are not held together by default.

### C7. The reset-factor skill is declared reversible  severity: Low  confidence: confirmed in code
Where: runtime/components/addon/mr-boss/skill/reset-factor.md:8
Reached by: an identity operator using the assistant
What happens: The skill's actions include a factor reset and "Revoke all access" (sessions, keys, app passwords, SSH keys and phones), which cannot be undone, yet its front matter says `risk: reversible`. Whatever the agent relaxes for a reversible skill is relaxed for these.
Evidence: `risk: reversible` and `Revoke all access (sessions, keys, app passwords, SSH keys and phones; the account stays enabled)`
Not confirmed: what the `risk` value changes in `crates/moqui-llm` (confirmation prompts) was not read; the skill text tells the administrator to confirm on the screen.
Suggested fix: Declare `risk: confirm` (as `offboard-user` and `invite-staff` do).

### C8. request#Provisioning is authorized for ALL_USERS and checks no permission itself  severity: Low  confidence: to check
Where: runtime/components/addon/mr-boss/data/BossSetupData.xml:5274 and runtime/components/addon/mr-boss/service/ironstone/admin/Provisioning.js:85
Reached by: any signed-in user who can reach a transition or rule that calls the service with a hire's `employmentChangeId`
What happens: The only checks in the service are that the change is a hire that asked for an account and that each extra bundle is registered, not privileged and delegable by the caller; a bundle with no `delegablePermissionId` passes for any caller. The request then goes to Mantle as the caller, where an operator's approval is said to decide.
Evidence: `<authz artifactAuthzId="BOSS_PPL_ACCESS_REQUEST_ALL" userGroupId="ALL_USERS" authzTypeEnumId="AUTHZT_ALLOW"` and `if (privileged || (bundle.delegablePermissionId && !ec.user.hasPermission(bundle.delegablePermissionId)))`
Not confirmed: `mantle.party.IdentityServices.request#Provisioning` (its permission check and whether the operator sees and re-checks the proposed bundles) was not read; no path for a user without People HR to call the service was found.
Suggested fix: Check `PEOPLE_HR_EDIT` on the change's employer in the service, and refuse a bundle with no delegable permission unless the caller holds `ADMIN_ACCESS_MANAGE`.

### C9. Demo accounts share one password hash and 47 demo loaders are anonymous-all  severity: Info  confidence: to check
Where: runtime/components/addon/mr-boss/data/BossUsersDemoData.xml:47
Reached by: anyone who can sign in, on an instance where the `demo` data type was loaded
What happens: 155 demo account rows (144 in `BossUsersDemoData.xml`, 11 in `BossAccountingUsersDemoData.xml`, accounting roles among them) carry the same SHA hash. The loaders are reached only from `type="demo"` data files, not from a screen or REST path.
Evidence: `currentPassword="16ac58bbfa332c1c55bd98b53e60720bfa90d394" passwordHashType="SHA"`
Not confirmed: what keeps the `demo` type out of a production load, and whether sign-in forces a change of these passwords, was not traced.
Suggested fix: Refuse the `demo` data type when the instance is not in a development mode, or mark the demo accounts `requirePasswordChange`.

## E. For other slices
- Data: `filter.rs` takes filter sets from the one record that authorized the top frame; `Attack-Surface-Data.md#entity-authorization-and-row-filters` should say so (C1 depends on it).
- Slice 19 (business apps): check every app's sub-area ALWAYS rows for missing filter sets, as C1; Commerce's `BOSS_COM_WEBSITE_*` rows get `COMMERCE_STORE` by `ArtifactAuthzFilter` and their other sets were not read.
- Slice 19: `projects/BillingServices.xml` (56), `projects/CodeServices.xml` (38), `comms/InboxServices.xml` (31), `projects/TimeServices.xml` (27) and `client/ClientServices.xml` (21) hold most of mr-boss's authorization-disabled reads and were not read here.
- Files: `/s/<token>/open` and `/s/<token>/upload` call `FileServices.open#PublicShare` and `upload#PublicShare` with no session token and no `method`; the services' counting and limits were not read here.
- Routes: confirm that a token route's transitions follow the same bare-GET rule as other screens (C3 and C4 rest on it).
- AI: what `risk: reversible` relaxes for a skill, and that 16 of mr-boss's 24 skills declare it (C7).
- Comms: `shared/ChatterServices.xml` 119-136 reads People record titles (person, employer, review cycle) with authorization disabled after `get#RecordLinkInfo`; that check was not traced.
- Admin: `Provisioning.js` passes any bundle without a `delegablePermissionId`; `Access.js` delegation rules were not read (C8).
- Stale: the scope text for this slice says a project client "opens Commons and Comms"; the seed denies both to `BOSS_PROJECT_CLIENT` (`BossSetupData.xml:508-511`).
- Stale: the `## Sales` paragraphs of the map cite `allow-remote="false"` as a property of services; nothing reads that attribute.
- Stale: `Unsubscribe.xml`'s header comment says a mail scanner that fetches the link unsubscribes no one; true for `/u/<token>`, not for `/u/<token>/unsubscribe` (C4).
- Mantle: `mr-mantle/service/mantle.rest.xml` exposes `setup#UserOrganizationInfo`; the rest of that REST file and its grants were not read.
