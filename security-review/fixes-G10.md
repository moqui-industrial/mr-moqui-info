# G10 fixes: application follow-ups

(working notes of agent G10; main tree on master and the component repos under runtime/components/addon; no Rust)

## 1. SEC-BAP-02, the rest (BankAccount.accountNumber encrypted)
- **Status:** fixed, mr-mantle 5f0d625b (revert of 42cf7df4, so 6095dc6e's entity, migration and test are back).
- **Fix:** Fixed 2026-11-16: `BankAccount.accountNumber` has `encrypt="true"`; `migrate#BankAccountNumbers` (seed load,
  `AccountingPaymentSeedData.xml`) encrypts a plain value (one not starting with a colon) and masks a description holding
  it, each row on its own. PaymentMethodServices "a bank account number is stored encrypted, labeled by its last four
  digits, and a plain one is migrated".
- **Checked:** no query finds or compares by the number (grep of every addon component: no condition, econdition,
  view-entity alias or search header on it; reconciliation, NACHA, positive pay, check documents read it then compare
  or format). `runtime/save/test-*` deleted before the run.
- **Map:** the Data map: `BankAccount.accountNumber` encrypted.
- **Test:** `./moq test mr-mantle mr-boss --spec PaymentMethodServices --spec AccountingPaymentFiles --nobuild`: 14 of 14.
  The full test-apps run (below) is the check of the 4-worker snapshot restore.

## 2. EmailMessage view of Order, Shipment, Invoice (SEC-MAIL-63's kind, new)
- **Status:** fixed, mr-marble 0679311.
- **Fix:** Fixed 2026-11-16: the `EmailMessage` transitions of `Order/OrderDetail.xml`, `Shipment/ShipmentDetail.xml` and
  `Accounting/Invoice/EditInvoice.xml` require the `OrderEmailMessage`, `ShipmentEmailMessage` or `InvoiceEmailMessage`
  row of the record shown ("Email message N not found for this order/shipment/invoice") and send the body with
  `Content-Security-Policy: sandbox; ...` and `X-Content-Type-Options: nosniff`, as Party › Emails (8e90b31).
  PartyEmailBody "an order's own message comes back sandboxed; another message is not found by its id".
- **Map:** the Mail map's marble line: every EmailMessage view of marble checks the record's message and sandboxes it.
- **Test:** failed before (screens stashed: no CSP header, `PartyEmailBody.spec.js:116`), passes after (3 of 3).

## 3. get#PartyPaymentMethodInfoList answers whole numbers (new; the rest of Low SEC-BAP-04)
- **Status:** fixed, mr-mantle 72624714, mr-marble 4e7e9c9.
- **Fix:** Fixed 2026-11-16: `get#PartyPaymentMethodInfoList` leaves out `cardNumber` and `accountNumber` and answers
  `maskedCardNumber` and a new `maskedAccountNumber` ("•••• 6789"), whoever asks. `get#PartyPaymentMethodInfo` (Marble's
  edit form) answers the whole numbers only to the owner's own user (`userAccount.partyId == partyId`) or a holder of
  `CARD_NUMBER_EDIT` (the form's existing permission to change a stored number; ADMIN holds it) or `PAYMENT_EDIT`
  (`fullNumbers` true); others get the masked ones. Marble's form shows the bank number as an input only for a new method
  or with `fullNumbers`, else masked and not sent; a save without the number keeps it (`update#BankAccount` sets only
  given fields). The list templates show `maskedAccountNumber`. Mantle PaymentMethodServices "payment method lists mask
  the numbers; the edit answer is whole for a payment editor only, and a save without the number keeps it"; Marble
  PaymentMethodForm "the edit form of a bank account has the whole number for a payment editor; the party's list shows
  it masked".
- **Why CARD_NUMBER_EDIT too:** `PAYMENT_EDIT` is granted only to BOSS accounting groups, not to ADMIN; with it alone
  Marble's ADMIN would lose the bank number input. The lead may prefer one permission.
- **Also:** 801400f8 turned the card record into a plain map before reading `CreditCardType#...` from it, so
  `creditCardTypeEnum` was empty; the enum is read first again.
- **Map:** the Accounting/Payment map: payment method lists are masked; the edit answer is whole for the owner or a
  payment editor. The REST `GET` of both services (mantle.rest.xml) follows the same rule.
- **Test:** Mantle feature failed before (service stashed, `PaymentMethodServices.spec.js:147`, the list's accountNumber),
  passes after (9 of 9). Marble PaymentMethodForm passes (1 feature, 0.6 s; marble's server budget 5 s, was 0.3 s used).

## 4. EditScheduledFind updates any field of the user's own scheduled find (new)
- **Status:** fixed, mr-marble 2f97e40.
- **Fix:** Fixed 2026-11-16: My Account › Scheduled Finds' `updateScreenScheduled` passes `screenScheduledId` and the
  form's fields only (`renderMode`, `noResultsAbort`, `cronExpression`, `fromDate`, `thruDate`, `emailTemplateId`,
  `emailSubject`, each when given) to `update#moqui.screen.ScreenScheduled`; a request's `userId`, `screenPath`,
  `formListFindId`, `saveToLocation`, `userGroupId` or delivery fields are not set. Marble ScheduledFindEdit "an edit of
  a scheduled find sets the form's fields only".
- **Map:** the Reports/Scheduled map: the marble edit sets only the schedule's own fields.
- **Test:** failed before (screen stashed: the update with the extra fields ended in an error, `ScheduledFindEdit.spec.js:41`;
  the in-map took them all), passes after.

## 5. SEC-ADM-06, data half (administrative bundles have no delegablePermissionId)
- **Status:** fixed, mr-boss 181a0afa.
- **Fix:** Fixed 2026-11-16 (data half): `BOSS_ADMIN`, every `BOSS_ADMIN_*` bundle and the fifteen app administrator
  bundles (`BOSS_{ACCOUNTING,COMMERCE,COMMONS,COMMS,CUSTOMER_SERVICE,INSIGHTS,MAINTENANCE,MANUFACTURING,MARKETING,PEOPLE,
  PRODUCTS,PROJECTS,PURCHASING,SALES,WAREHOUSE}_ADMIN`) name `delegablePermissionId="ADMIN_ACCESS_MANAGE"`, so
  `Access.js` `delegable`/`proposalBundles` refuse them (NOT_DELEGABLE) to an identity operator; an app's other bundles
  stay proposable by one. mr-boss AdminAccess "an administrative bundle is proposed by an access administrator, never by
  an identity operator".
- **Not changed (a choice for the lead):** the sub-area administrators `BOSS_MAINTENANCE_RESOURCE_ADMIN`,
  `BOSS_WAREHOUSE_FACILITY_ADMIN`, `BOSS_MANUFACTURING_RESOURCE_ADMIN`, `BOSS_MANUFACTURING_QUALITY_ADMIN`,
  `BOSS_CONTACT_ADMIN` (not an app's administrator). `BOSS_ADMIN_READ` and `BOSS_ADMIN_AUDIT` (read only) are included
  as "BOSS_ADMIN_*"; drop them if identity operators should give the reader bundles.
- **Behavior:** a hire (People Lifecycle grants), an invitation or an Admin account's access that names one of these
  bundles now needs ADMIN_ACCESS_MANAGE; on the demo (ADMIN's ADMIN_ACCESS_MANAGE ended) nobody assigns them.
- **Map:** Admin map, grant proposals: Admin's and the apps' administrator bundles need ADMIN_ACCESS_MANAGE.
- **Test:** failed before (data stashed: the operator's proposal allowed, `AdminAccess.spec.js:434`), passes after (9 of 9).
  AdminInvitations, AdminImports, AdminDevices, MarketingAccess, MaintenanceAccess, InsightsWallDisplay,
  PeopleAccessLater, PeopleKiosk, StaffInvitationImport, StaffIdentity, UserProvisioning, StaffInvitation: 65 of 65.

## 6. Access token wording (tokens are git-only since SEC-PFS-61)
- **Status:** fixed, mr-boss b92864d6.
- **Fix:** Commons Settings › Account's box is "Git access" (was "Git and API access"), its empty text says a token is
  the password for git over HTTPS and signs in nowhere else, and a script or app signs in with the desktop or terminal
  client's device key, a calendar/contacts/files app with an app password (Settings, Sync); the token form's hint is "a
  computer, a CI job". Projects › Code › Git access says "for git over HTTPS and for git's REST API (posting checks)"
  (the `/rest/s1/moqui/git` routes take a git-scoped key), and its no-hosting text no longer says tokens serve the REST
  API. mr-boss Code spec follows the new box title.
- **Checked, nothing to change:** mr-marble (`MyAccount/User/GitAccess.xml` already says tokens are for git), BasicComms
  Settings › Devices ("My devices": no token text), mr-pass Smithy (no REST claim). "Outside CI posts them over REST
  with an access token" (MergeRequestDetail Overview, CommitDetail) is still true (git REST).
- **Test:** `./moq test mr-boss --spec Code`: 9 of 9. Text only, no new test.

## 7. mr-marble Account refers to verify#UserAuthcFactorTotp (does not exist)
- **Status:** fixed, mr-marble 1eb8321.
- **Fix:** `MyAccount/User/Account.xml` `verifyUserAuthcFactorTotp` calls `org.moqui.impl.UserServices.validate#UserAuthcFactorCode`
  (`{userId, code}`, the signed-in user from always-actions; the service's `check#AccountAction` holds it to the own
  account) and errors "Authentication code is not valid" for a wrong code. The page's Verify dialog uses the tools
  `VerifyTotp` subscreen (its own transition, same service), so the broken transition had no caller in the page.
  Marble AccountFactors "My Account's authenticator verify checks the code against the user's own factors".
- **Test:** failed before (screen stashed, `AccountFactors.spec.js:61`: the missing service's error), passes after.

## 8. SmithyGit's recent sign-in window (15 minutes) vs require#RecentAuth (5)
- **Status:** fixed, mr-mantle f82c9b83.
- **Fix:** `SmithyGit.js` `reauthenticate`, for an account with no password, takes a successful `UserLoginHistory`
  sign-in within five minutes (`RECENT_SIGN_IN = 5 * 60000`, named as `require#RecentAuth`'s window), was 15. Calling
  `check#RecentAuth` is not used: the authority runs in the PASS backend's session (remote mode), not the browser's, so
  the session's own last sign-in is not the user's; the login history stays the proof. mr-mantle SmithyGitAccess "an
  account with no password to give again signs in again instead" (a sign-in ten minutes ago refused, one now taken).
- **Map:** `Attack-Surface-Apps-PASS-Forum-Smithy.md:43` "within 15 minutes" should say five minutes. (The same line
  says an access token "carries no scope of its own and is the account's key wherever a login key is read": stale since
  SEC-PFS-61, scope git.)
- **Test:** failed before (SmithyGit.js stashed, `SmithyGitAccess.spec.js:167`: the ten-minute sign-in was taken),
  passes after (4 of 4).

## 9. update#UserAccount: own emailAddress and externalUserId with no recent sign-in (new, framework XML)
- **Status:** fixed, mr-moqui 339bdfbc5.
- **Fix:** `UserServices.xml` `update#UserAccount` calls `check#AccountAction` with `recentAuth` when `emailAddress` or
  `externalUserId` is given and differs from the stored value (cleared counts), so a session changing its own account's
  reset address or provider link needs `require#RecentAuth` ("Confirm it is you", reasonCode reauthRequired,
  `X-Moqui-Reauth`); another account keeps the bounded rule (SEC-ADM-05); authz disabled passes. Mantle's
  `update#Account` (BOSS and Marble Account pages) and `Identity.js` go through it. framework CredentialGuards "a session
  changes its own email address or provider link only after a recent sign-in; an administrator changes another's".
- **Map:** Admin/Web maps, account fields: own email address and provider link need a recent sign-in, as credentials do;
  Recent-Auth.md's list of guarded actions should name them.
- **Test:** failed before (UserServices.xml stashed: the own email change was taken, `CredentialGuards.spec.js:269`),
  passes after (6 of 6). mr-boss CommonsSettings and mr-mantle PartyAccounts (update#Account callers) pass, 14 of 14.
- **Not checked in a browser:** the BOSS/Marble Account forms' re-prompt (m-form X-Moqui-Reauth, G2's mechanism).

## 10. Spec interference: SmithyGithubImport leaves its repository archived
- **Status:** fixed, mr-mantle bf14b464.
- **Fix:** `SmithyGithubImport.spec.js` "a run into an archived repository fails at once ..." clears the
  `archivedDate` it sets right after the run's step (try/finally) and asserts it is cleared, so mr-boss Code
  ("Repositories ... archived == 0") no longer sees it in a full run.
- **Test:** SmithyGithubImport 9 of 9; the full test-apps run below.

## 11. Repository export path text (SEC-GIT-07 follow-up)
- **Status:** fixed, mr-boss 568cbcf9.
- **Fix:** Projects › Code › Repository › Settings' export field reads "Export to a bare repository at
  runtime/git-export/ (empty: runtime/git/<id>)" with a tooltip on the rule (relative, letters/digits/'.'/'_'/'-'
  segments; absolute or '..' refused), as `export#GitRepository` now holds it with authorization on.
- **Test:** none (text only; the binary predates G6, so the export itself was not run).

## 12. export#Drive writes a folder drive's zip to any targetLocation (new, G6's finding)
- **Status:** fixed, mr-moqui 1c8255012.
- **Fix:** `FileServices.xml` `export#Drive`: with authorization on, `targetLocation` is a relative path of
  `[A-Za-z0-9._-]` segments (no `.`/`..`, no empty segment, so no scheme or leading '/') and is written at
  `runtime://drive-export/<path>`; anything else is refused ("An export location is a relative path under
  runtime/drive-export ..."). With authorization disabled it is taken as given. The default (no target) is unchanged,
  `runtime://tmp/drive-export/<driveId>-<ms>.zip`, cleaned by `clean#DriveTempFiles`. `targetPath` (git drives) is
  `export#GitRepository`'s rule (G6). The report save-root host check (`WebUtilities.reportSaveLocationProblem`) takes
  only the conf's report roots, so it could not be reused without Rust; the script holds the one root itself.
  `.gitignore` gains `/runtime/drive-export` and `/runtime/git-export`. dev/example Files "a folder drive's named export
  goes under runtime/drive-export; any other location is refused".
- **Map:** `Attack-Surface-Files.md:79` and `:111`: `export#Drive` `targetLocation` is held under runtime/drive-export
  with authorization on; `Attack-Surface-Git.md:41`'s export sentence is G6's.
- **Test:** failed before (FileServices.xml stashed, `Files.spec.js:192`), passes after (5 of 5). The pre-fix run did
  write its refusal cases: `runtime/components/dev/example/files-export.zip`, `/tmp/files-spec-export.zip` and, through
  `spec/../../conf/`, `<moquiwork>/conf/files-export.zip` (outside the repository); all three removed.

## Budgets
- None raised. New regression features: mr-mantle (PaymentMethodServices +1, SmithyGitAccess/SmithyGithubImport
  changed), mr-marble (PartyEmailBody +1, PaymentMethodForm 1 at 0.6 s, ScheduledFindEdit 1, AccountFactors +1), mr-boss
  (AdminAccess +1), framework (CredentialGuards +1), example (Files +1).

## Test results (final, release binary built before the G6 merge, --nobuild)
- `./moq test-apps --nobuild` (`target/sec-runs/g10-test-apps.log`): moqui test 4735 features, 4734 passed, 1 failed;
  feature time mr-mantle 598.8 s of 745, mr-boss 341.5 of 405, mr-marble 0.5 of 5, mr-pass 19.2 of 23; test-client
  --serve 39 of 39. The failure is mr-pass SubmitForm "over the client's limit" (afterLimit 25, expected 28), the
  marketing form throttle's shared bucket that G9 saw too; it passes alone (3 of 3) and touches nothing changed here.
  mr-boss Code (item 10's interference) passed. AccountingPaymentFiles passed with the encrypted bank numbers (item 1:
  the snapshot restore now keeps the crypt pass).
- `./moq test framework --nobuild` (`target/sec-runs/g10-test-framework.log`): 378 of 378, 16.7 s of 21.
- `./moq test example --nobuild`: 33 of 33.
- Not run: cargo, test-framework's Rust part (no Rust changed), acceptance.
