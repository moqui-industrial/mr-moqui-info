# FU-apps: application follow-ups to the security review (the owner's decisions of 2026-11-16)

(working notes; main tree on master and the component repos under runtime/components/addon; no Rust)

## 4. SEC-DEV-06 demo: ADMIN's owner changes ended
- **Status:** fixed, mr-moqui 8de766db0.
- **Fix:** Fixed 2026-11-16 (the owner's decision): `DemoSecurityData.xml` also ends ADMIN's `DRIVE_OWNER_CHANGE`,
  `EMAIL_ACCOUNT_OWNER_CHANGE` and `REPORT_OWNER_CHANGE` (every visitor is john.doe, so a hand-over moves another
  visitor's things); Demo.spec.js lists them as ended, not allowed. `REPORT_DATASETS_ADMIN` and `REPORT_DELIVERY_ADMIN`
  stay allowed.
- **Map:** `Attack-Surface-Dev.md:146`: drop `DRIVE_OWNER_CHANGE`, `EMAIL_ACCOUNT_OWNER_CHANGE`, `REPORT_OWNER_CHANGE`
  from "The permissions it keeps"; the demo README's "ADMIN loses" list names the hand-overs (done).
- **Test:** `./moq test demo -D demo_disabled=false --nobuild`: 11 of 11. With the new spec and the old data, "the
  security rows are the demo's" and "john.doe has none of the ended permissions" failed (checked by restoring the data file).

## 3. Whole payment numbers: PAYMENT_NUMBER_VIEW (SEC-BAP-04 follow-up)
- **Status:** fixed, mr-mantle 037b4863, mr-boss 824d344f, mr-marble b567541.
- **Fix:** Fixed 2026-11-16 (the owner's decision): `get#PartyPaymentMethodInfo` (Marble's edit form, the REST GET
  `parties/{partyId}/paymentMethods/info`, which calls it) answers the whole card and bank numbers (`fullNumbers`) only to
  the owner's own user or a holder of the new `PAYMENT_NUMBER_VIEW` (mr-mantle `AccountingAccessData.xml`, seed, granted to
  ADMIN; mr-boss grants it to `BOSS_ACCOUNTING_ADMIN`, `BOSS_ACCOUNTING_TREASURY` and `BOSS_ACCOUNTING_PAYROLL`, the
  `PAYMENT_EDIT` groups, and lists it in their bundles as sensitive); `CARD_NUMBER_EDIT` and `PAYMENT_EDIT` no longer show
  a number. `CARD_NUMBER_EDIT` keeps the Marble form's card number input (empty without `fullNumbers`; an empty save keeps
  the card's number). Mantle PaymentMethodServices "payment method lists mask the numbers; the edit answer is whole for
  PAYMENT_NUMBER_VIEW only, and a save without the number keeps it" (a holder, a CARD_NUMBER_EDIT-only, a PAYMENT_EDIT-only
  and an unrelated user); Marble PaymentMethodForm "the edit form of a bank account has the whole number for a holder of
  PAYMENT_NUMBER_VIEW; the party's list shows it masked".
- **Map:** the Accounting/Payment map: "the edit answer is whole for the owner's own user or a holder of
  `PAYMENT_NUMBER_VIEW` (ADMIN, BOSS Accounting administration, treasury and payroll finance)" in place of "the owner or a
  payment editor (`CARD_NUMBER_EDIT`/`PAYMENT_EDIT`)"; the REST GET follows the same rule.
- **Test:** Mantle feature failed before (service stashed: the PAYMENT_NUMBER_VIEW-only user got `fullNumbers` false,
  `PaymentMethodServices.spec.js:170`), passes after (9 of 9). Marble PaymentMethodForm passes (the rule's holder and
  non-holder cases are Mantle's; the screen is rendered once, as the rendering rule asks).
- **Behavior change:** Marble's `MarbleErpAdmin` group (holds `CARD_NUMBER_EDIT`, not granted the new permission) and BOSS
  users with `PAYMENT_EDIT` outside the three groups no longer see whole numbers on the edit form. The decision named ADMIN
  and the BOSS `PAYMENT_EDIT` groups only; grant `PAYMENT_NUMBER_VIEW` to `MarbleErpAdmin` (mr-marble
  `ZmeMarbleErpSetupData.xml`) if Marble administrators should keep them.
- **Budget:** none raised.

## 2. SEC-BAP-08: generate#NachaFile needs payment run approval authority
- **Status:** fixed, mr-mantle d01ddb11.
- **Fix:** Fixed 2026-11-16 (the owner's decision): with authorization on, `generate#NachaFile` calls `check#BankAccess`
  with the new need `runApprove` (`BankReconciliation.js` `bank`: `PAYMENT_RUN_APPROVE`, the authority `PaymentRuns.js`
  `approve` checks, in the bank account's internal organization of the caller's Accounting scope) in place of `read`. A
  payment run's file (`writeFile`, a `PAYMENT_EDIT` holder after the run's approval, through EntityLib `call`, which disables
  authorization), the NACHA job and a system message's consume run with authorization off as before. BankOutputFiles "a
  NACHA file needs payment run approval authority: a finance reader is refused, an approver is answered".
- **Correction to the G9 note:** PaymentRuns.js does not call it as the run's approver: `writeFile` runs as the executor
  (`PAYMENT_EDIT`, e.g. treasury, which has no `PAYMENT_RUN_APPROVE`) with authorization off; the run's approval
  (`PAYMENT_RUN_APPROVE`) came before. That path is unchanged.
- **Map:** the Accounting/Payment (bank files) map: NACHA generation by a direct caller (Marble's PaymentMethodFiles
  `generateNachaFile`, the REST `POST` of `parties/paymentMethods/{id}/nacha`, a GET before 6a3f41b1) needs `PAYMENT_RUN_APPROVE` in the bank account's organization;
  OFX/BAI imports need `BANK_RECONCILE` (unchanged).
- **Test:** failed before (NachaServices.xml stashed: the finance reader got a file, `BankOutputFiles.spec.js:151`),
  passes after (15 of 15); AccountingPaymentRuns, AccountingPaymentRunControls, AccountingBankReconciliation and
  OrderProcureToPayBasicFlow pass (53 of 53).
- **Behavior change:** a Marble or REST user with Accounting read but not `PAYMENT_RUN_APPROVE` can no longer generate a
  NACHA file directly (ADMIN still can).

## 1. SEC-PSS-61: a typed address attaches nothing to the directory party that has it
- **Status:** fixed (no attachment before confirmation), mr-mantle 87102aed; mr-pass 6b45a26 (the SEC-PSS-41 feature's
  assertion of the old attachment). Linking on confirmation: deferred, see below.
- **Fix:** Fixed 2026-11-16 (the owner's decision): `MarketingPortal.js` `reserveRegistration` names the buyer by `buyerOf`
  in place of `subscriberOf`: a new person with the name and address typed (`newPersonOf`), or, for a signed-in visitor
  whose account's verified address (ConfirmedAddress) is the one typed and who reaches its own records (`ExternalAccess`
  `selfOf`), the account's own party. `completeRegistration` passes `typedAddresses`, so each attendee's typed address is a new
  person too (`EventRegistrationPlaces.js` `personOf`); the buyer stays the first attendee when the reservation's own address
  is typed again. The reservation, its ticket order and its capability are the new person's. Staff entries
  (`reserve#Registration`, `complete#Registration`, `correct#Registration` under MARKETING_EVENT_MANAGE) still name the
  directory party of an address. mr-mantle EventRegistrations "a typed address attaches no reservation or attendee to the
  directory party that has it; a verified account's own does".
- **How the flow confirms an address today:** (a) a signed-in PASS account whose current address is verified
  (`moqui.security.public.VerifiedAddress`, ExternalAccess `selfOf`): used directly, as above; (b) the emailed "Your
  registration" link (EventRegistrationNotices `registrationLink`) is a capability like the page's own token, with nothing
  that tells the two apart, so opening it confirms nothing today; (c) PASS Marketing subscriptions confirm by their own
  verification mail (`verifySubscription`), unrelated to a reservation.
- **Deferred, what linking would need:** Mantle's duplicate pattern is Shop's `claimGuestPurchases` (ShopCustomer.js:
  `merge#Parties` of an anonymous guest party into a verified account's party, as the system). For a reservation it does not
  work as is: (1) `MarketingPartyMerge.js` refuses to merge a party with a live registration on an occurrence not ended
  (`REGISTRATION_ACTIVE`), so the merge could run only after the event, or that rule needs an exception for a person made only
  by a public reservation (no account, no other roles or relationships, as Shop's `anonymousGuest` checks); (2) the
  reservation's capabilities bind its buyer party (`ExternalAccess.check`: `record.partyId !== row.partyId` is unavailable),
  so moving the buyer to the matched party breaks the page's and the mail's links unless the capabilities move too
  (`MarketingPartyMerge` leaves ExternalAccess capabilities with their owners); (3) a trigger: a verified account's visit to
  its registrations (as Shop's account overview claims), or a distinct "confirm address" scope on the emailed link. Question
  for the owner: claim after the event by a verified account (smallest), or allow the merge of a reservation-only person while
  live and move its capabilities.
- **Map:** the Marketing/PASS map: a public reservation's buyer and attendees are new people with the names and addresses
  typed (a signed-in verified account's own address: its own party); a directory party with the address is not attached.
  Replaces "the reservation is still attached to the directory party of a known address (no verification)".
- **Test:** failed before (MarketingPortal.js and EventRegistrationPlaces.js stashed: the buyer was the known party,
  `EventRegistrations.spec.js:1454`), passes after (18 of 18); mr-pass MarketingRegistration, MarketingEvents, MarketingAccess,
  SubmitForm (14 of 14); mr-mantle EventRegistrationSetup, MarketingSubscriptions, LeadCapture, MarketingForms, EventCheckIn
  (20 of 20).
- **Behavior change:** a returning customer who reserves without signing in (or with an unverified account) is a new person
  in the directory each time; staff see the reservation under that person, not the existing contact, and merge them by hand
  (after the event) where wanted. A signed-in verified account's reservation is its own, and its account reaches it.
- **Not changed (same mechanism, outside the decision):** `subscriberOf` still names the directory party for PASS
  subscription requests (confirmed by their own mail before they take effect) and SubmitForm's subscription choice
  (`applySubmissionEffects`).

## New (found while fixing, not fixed)
- mr-mantle `mantle.rest.xml`: `paymentMethods/{id}/nacha` and `.../positivePay` are `GET` methods of services that write a
  `PaymentMethodFile` and mark payments sent (`generate#NachaFile`, `generate#PositivePayFile`): a data-changing GET. With
  this fix the NACHA one needs `PAYMENT_RUN_APPROVE`; the method should be POST.
- `generate#PositivePayFile` (PositivePayServices.xml) checks no permission or organization itself (G9's SEC-BAP-08 fix covered
  NACHA, OFX and BAI only); a direct caller with a screen or REST grant writes a check file. The same `runApprove` check would fit.

## Budgets
- None raised. New features: mr-mantle PaymentMethodServices (rewritten, 0.2 s), BankOutputFiles (+0.13 s), EventRegistrations
  (+0.14 s); demo unchanged in count.

## Test results (final)
- `./moq test-apps --nobuild` (after all commits): server "4737 features: 4737 passed, 0 failed, 0 ignored, 0 skipped; 728 specs
  in 316.46s" (mr-mantle 603.8 s of 745, mr-boss 342.3 of 405, mr-marble 0.6 of 5, mr-pass 19.6 of 23); client "39 features: 39
  passed, 0 failed; 21 specs" (mr-boss 85.0 of 94, mr-marble 7.5 of 10, mr-pass 5.4 of 9). Exit 0.
- `./moq test demo -D demo_disabled=false --nobuild`: 11 of 11.

## 5. Follow-up of the New items: Positive Pay authority and POST-only bank file REST (coordinator's request)
- **Status:** fixed, mr-mantle 6a3f41b1.
- **Fix:** Fixed 2026-11-16: with authorization on, `generate#PositivePayFile` calls `check#BankAccess` with need `runApprove`
  (`PAYMENT_RUN_APPROVE` in the bank account's organization), as `generate#NachaFile` does; it checked nothing before. A payment
  run's file (`PaymentRuns.js` `writeFile`, through EntityLib `call`, which disables authorization) and the ServiceJob
  `send#PositivePayJob` (the job runner calls a job's service with authorization off, `jobs.rs` `disable_authz: true`; its
  `authenticate="anonymous-all"` only grants the frame, it does not turn authorization off) are unchanged; a direct call of
  `send#PositivePayJob` with authorization on now needs the same authority. `mantle.rest.xml`
  `parties/paymentMethods/{id}/nacha` and `.../positivePay` are POST, not GET (each writes a `PaymentMethodFile` and marks its
  payments sent). No caller used the GETs (grep of screens, specs, docs and clients in every addon component and docs/; Marble's
  PaymentMethodFiles transitions call the services, not REST). BankOutputFiles "a NACHA or Positive Pay file needs payment
  run approval authority: a finance reader is refused, an approver is answered" (and a GET of either resource answers 405
  and writes no file).
- **Map:** the Accounting/Payment (bank files) map: Positive Pay generation needs `PAYMENT_RUN_APPROVE` in the bank account's
  organization, as NACHA; the bank file REST resources are POST only.
- **Test:** each half failed before: PositivePayServices.xml stashed, the reader's Positive Pay call was answered
  (`BankOutputFiles.spec.js:167`); mantle.rest.xml stashed, the GETs were served (`gets.every(out => out.status == 405)`).
  Passes after (15 of 15). mr-mantle AccountingPaymentRuns, AccountingPaymentRunControls, AccountingBankReconciliation,
  OrderProcureToPayBasicFlow, RestApiTests (107 of 107, 10 specs with dependencies); mr-boss AccountingPaymentFiles (6 of 6),
  AccountingPaymentRuns and AccountingBanking (10 of 10). The spec's ALLOW group pattern now names PositivePayServices too.
- **Behavior change:** a REST client must POST to generate a NACHA or Positive Pay file; a Marble or REST user without
  `PAYMENT_RUN_APPROVE` (ADMIN aside) can no longer generate a Positive Pay file.

## 6. SEC-PSS-61 linking: a verified account claims its reservation (the owner's decision A)
- **Status:** fixed, mr-mantle 755b7116 (replaces the "Deferred, what linking would need" of item 1).
- **Fix:** Fixed 2026-11-16: `EventRegistrationClaims.js` `claim`, run by `MarketingPortal.js` `reach` before every registration
  page operation (get, complete, pay, cancel) for a signed-in account, by the page's or a mailed token or by the reservation's
  reference: when the account's verified address (ExternalAccess `selfOf`: current email verified, own party outside the
  organization) is the reservation's typed buyer address or a live place's typed attendee address, that person is merged into
  the account's party by `merge#Parties` as the system with the new `claimRegistration`, which `PartyMerge.js` passes to
  `MarketingPartyMerge.js` `refusals` only for a system merge, so live registrations move instead of being refused
  (`REGISTRATION_ACTIVE`); the merge moves the reservation, places, order, payment, invoices and answers and marks the person
  merged (`mergedToPartyId`, disabled). A claimed buyer's `ExternalAccessCapability` rows are re-pointed to the account's party
  in the same new transaction. Nothing is claimed for an unverified account, another address, a reservation already an account's,
  one with no live place (cancelled, expired), or a person with anything besides the reservation (an account, relationship,
  contact grant, a role but a customer's, another reservation, place or order), as Shop's `anonymousGuest`. A failed claim is
  logged and the page goes on. EventRegistrations "a verified account claims a live reservation typed with its address, and the
  mailed links still work; others claim nothing".
- **Why the capabilities move (not bound to the registration):** `ExternalAccess.check` binds every record type's capability to
  the record's outside party (`record.partyId !== row.partyId` is unavailable), which also guards the other kinds (invoices,
  orders, quotes); re-pointing the claimed reservation's rows keeps that rule and touches one record, where binding to the
  registration would change ExternalAccess for one kind. `MarketingPartyMerge` still leaves capabilities with their owners in an
  ordinary merge.
- **Where it is offered:** automatically, as Shop's `claimGuestPurchases` at the account's pages: opening the registration page
  (the mailed link or the page's own token) or naming the reservation's reference while signed in with the verified address. No
  PASS page change: the page shows the same registration; after the claim the account also reaches it by its reference (the
  self relationship). An attendee's account claims its place but does not read the buyer's reservation (the reservation is the
  buyer's, as the ticket's link is).
- **Map:** the Marketing/PASS map: a public reservation's people stay new persons until a signed-in account with the same
  verified address opens it (by a link it holds or its reference); then they are merged into the account's party and the
  reservation's links are re-pointed. merge#Parties' `claimRegistration` relaxes REGISTRATION_ACTIVE for system merges only.
- **Test:** failed before each half (MarketingPartyMerge.js stashed: "REGISTRATION_ACTIVE ... not claimed" logged and the buyer
  unchanged; MarketingPortal.js stashed: nothing claimed), passes after; EventRegistrations 19 of 19. Consent, ContactBooks,
  Contacts, CrmMiscServices, SalesAccounts, ShopCustomer, ShopCart, EventRegistrationSetup, MarketingSubscriptions, LeadCapture,
  MarketingForms, EventCheckIn (mr-mantle), MarketingRegistration, MarketingEvents, MarketingAccess (mr-pass): 183 of 183,
  21 specs.
- **Behavior change:** a signed-in visitor with a verified address who opens a registration typed with that address finds it,
  its order and its places on their own party from then on (staff see the claimed person as merged); there is no prompt.

## 7. MarbleErpAdmin gets PAYMENT_NUMBER_VIEW (the owner's decision B)
- **Status:** fixed, mr-marble 5c59492.
- **Fix:** Fixed 2026-11-16: `ZmeMarbleErpSetupPermissionData.xml` (type seed, sorted after the seed-initial file that makes the
  group) grants `MarbleErpAdmin` `PAYMENT_NUMBER_VIEW`, so a database made before gets it on its next seed load; Marble ERP
  administrators see whole numbers on the payment method edit form again.
- **Test:** PaymentMethodForm passes unchanged (1 of 1); the grant's row was checked present in the test database by a
  temporary feature (removed).
