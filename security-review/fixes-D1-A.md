# Fixes D1-A: owner decisions, batch 1, applications (2026-11-17)

Main tree, component repos committed in place (mr-mantle, mr-pass, mr-boss); the map line in mr-moqui master. Plan:
`~/.claude/plans/address-the-medium-priority-dynamic-duckling.md` (Agents A). Decisions: `decisions-L.md`. Specs run with
`./moq test <component> --spec ... --nobuild` on the main tree's binary; logs in `target/sec-runs/A-*.log`.

## SEC-ADM-10, application half
- **Status:** fixed, mr-mantle 1ef16f53.
- **Fix:** The five owner services the operation screens call (StoreChannelServices.find#MessageRecoveryTargets,
  recover#StoreMessage, MessageServices.find#MailOutcomeOwners, recover#OwnedMailOutcome,
  forum.DeliveryWorkerServices.find#MailOutcomeOwners) have their own ALL_USERS ALLOW (MantleOperationOwners,
  inheritable, mr-mantle `data/PartyAccessData.xml`) and each checks its own permission: the two find#MailOutcomeOwners,
  which had none, refuse (PERMISSION_DENIED) a caller who does not read the mail queue (ADMIN_OPERATION_VIEW or _MANAGE,
  ADMIN_CONNECTION_VIEW or _MANAGE); test `mr-mantle OperationOwners.spec.js`.
- **Test:** both features failed before (each call refused by artifact authorization, "is not authorized for
  AT_SERVICE"), pass after.
- **Behaviour:** none through the screens (they reached the services by inheritance before). A direct call of a
  find#MailOutcomeOwners from a script by a user who reads no mail queue is refused.
- **Map:** Apps-BOSS / Admin: "an owner service the operation screens call is granted to every user and checks its own
  permission" (with F1's half: called through `call#OwnerService`, not inheritable).
- **Framework:** F1's `call#OwnerService` (no change needed here beyond F1's plan). Merge note: the mail queue's
  relay-only readers (ADMIN_CONNECTION_*) are in the two owners' checks, as `OperationMail.js` `findMailOutcomes` lets
  them list instance messages and asks the owners for those.

## SEC-DAT-11, the data part
- **Status:** fixed, mr-mantle bfaf6945; map line mr-moqui 3f990e0a4 (Attack-Surface-Apps-BOSS.md row of
  `MANTLE_PRIVATE_CONTACT`).
- **Fix:** `MANTLE_PRIVATE_CONTACT` has `allowMissingAlias="N"` (mr-mantle `MantleSetupData.xml`; it is defined only
  there), so a find on a view over Party with no alias of `privateOwnerUserId` is refused rather than read unfiltered; the
  eight views over Party that lacked it alias it (FinancialAccountAndOwner, InvoicePaymentApplicationSummary from and to,
  AcctgTransAndEntrySummary, AssetLocationOriginDetail, AssetLocationOriginProductUomDetail,
  ProductStoreShipOptionDetail, CarrierShipmentMethodDetail, WorkEffortProductionRunDetailFind both owners); test
  `mr-mantle PrivateContactFilter.spec.js`.
- **How the views were found:** every `view-entity` of every component resolved by its members (member-entity and
  member-relationship through the relationship's related entity): 44 views over Party, 36 with the alias, 8 without. No
  dynamic view over Party in any script. The app suite (below) is the check that nothing else fails closed.
- **Test:** failed before (the other user read the personal contact's carrier row; the framework logged "not filtered
  by privateOwnerUserId"), passes after.
- **Behaviour:** none for a view that aliases the field. A view added later over Party without the alias is refused
  under the filter (an error naming the view), so it is found at once.
- **New (not fixed):** with two Party members aliased (InvoiceFinance, PaymentFinance, and now
  InvoicePaymentApplicationSummary and WorkEffortProductionRunDetailFind), `filter.rs` `map_conditions` ANDs the aliases
  inside each `_list` map: `(from is null and to is null) or (from = me and to = me)`. A row with one shared party and
  one of the caller's own personal contacts is hidden from its owner too (fails closed, not open). Per-member
  conditions (`(from is null or from = me) and (to is null or to = me)`) would be the exact rule; framework's.

## SEC-PSS-26, the open bill cap
- **Status:** fixed, mr-mantle 0a589dd5, mr-pass 18c1df9 (spec).
- **Fix:** `Portal.js` `submitSupplierBill` refuses (Conflict) a new bill while five of the supplier's submissions for the
  purchase order are neither approved nor rejected (no invoice yet, or `InvoiceIncoming`/`InvoiceReceived`;
  `openBillCount`, `OPEN_BILL_LIMIT` 5); a repeat of an operation or bill number still answers the first, and a declined
  or accepted bill frees a place; test `mr-pass Billing/Portals.spec.js` "a sixth bill for an order is refused while five
  wait for review, and taken once one of them is declined".
- **Test:** failed before (the sixth was taken), passes after.
- **Behaviour (release note):** a supplier with five bills awaiting review on one purchase order is told to wait until
  one is accepted or declined.
- **Map:** Apps-PASS (Supplier, bill upload): "at most five bills an order wait for review; a sixth is refused".
- Still open from fixes-LA: a minimum gap between gateway lookups per pending attempt (not in the decision).

## SEC-PSS-27, the return key's read scope
- **Status:** fixed, mr-mantle a37472c4, mr-pass aee6ef5.
- **Fix:** `Portal.js` `getPaymentResult` with the gateway return's reference (`returnToken`, or `returnKey`) answers only
  `{attemptId, state}` (paid, declined, pending or failed): no amount, date, payment reference, provider page or
  invoice, which need the pay link or a signed-in contact; PASS `Billing/InvoicePay.xml` reads the attempt with the link
  (the page's or the session's) or the sign-in first and otherwise shows the state alone with "Open the link in your
  invoice email or sign in to see the invoice"; tests `mr-mantle AccountingPortals.spec.js` (the reference reads
  `attemptId,state` and no invoice), `mr-pass Billing/Portals.spec.js` (the return rendered with the reference alone), client
  `PortalHttp` (the return on another device shows no amount).
- **Test:** the two AccountingPortals features and the Portals feature failed before (the reference read the invoice;
  the old screen showed it), pass after.
- **Behaviour:** a payer who returns on another device, or after the session ended, sees the payment's state and a
  sign-in link, not the invoice. A frontend of this version against an older authority still works (it asks with the
  link first).
- **Map:** Apps-PASS (Billing): "the gateway return's reference reads only its attempt's state; the invoice needs the
  pay link or a sign-in".

## SEC-PSS-28, the unverified sender mark
- **Status:** fixed, mr-mantle b267c1cc, mr-boss f19074b5.
- **Fix:** A request a queue's public form files (`create#IntakeRequest`, `Channels.js` `formRequest`; a case or one held
  for review) has `Request.senderVerified` N (a new audited field); `SupportCases.js` `confirmSender` sets Y when a reply
  from the typed address joins it (`Channels.js` mail intake, not an automatic message) or when its filer opens it signed
  in (`SupportPortal.js` `caseFor`, in a transaction of its own; a link's holder or another reader does not), and a
  failure to clear is logged, never failing the reply or the read; Customer Service's CaseDetail shows "Sender not
  verified: the address was typed into a public form" (`Cases.js` `caseDetail` `senderUnverified`); tests `mr-mantle
  SupportChannels.spec.js` "a case a queue's form filed is marked sender not verified until a reply comes from its
  address", `SupportPortal.spec.js` "a form-filed case's typed address is confirmed by its filer opening it signed in,
  not by another reader", `mr-boss CustomerServiceCases.spec.js` (CaseDetail's one render shows the mark).
- **Test:** the three failed before (no mark; no text on the render), pass after.
- **Behaviour:** staff see the mark on form-filed cases; nothing changes for the sender. Upgrade: a new nullable column
  `SENDER_VERIFIED` on `REQUEST` (requests filed before have none, so no mark).
- **Map:** Apps-PASS (Support) and Apps-BOSS (Customer Service): "a queue's form's typed address is marked not verified
  for staff until a reply from it or the filer's sign-in".
- Still open from fixes-LA (not in the decision): a queue's hourly form limit shared by all senders; per-requester
  limits on the form.

## SEC-PSS-44, list link expiry and scope
- **Status:** fixed, mr-mantle 77e79550, mr-pass 5742106.
- **Fix:** `create#UnsubscribeToken` gives every list link a thruDate (the days asked, else the list's new
  `ContactList.linkValidDays`, which `create#`/`update#ContactList` take, 1 to 3650, else 365); a link unsubscribes as
  before and keeps the lists it unsubscribed on its `ContactListToken` row (`unsubscribedListIds`, `unsubscribedDate`;
  `ListLinks.js`), and subscribes the party again only to one of those within a day (the undo): any other subscription
  by a link is skipped (`apply#UnsubscribePreferences` `failedContactListIds`, `signInRequired`; Marketing's topics in
  `AccountHub.js` `storeMarketing`) and needs the preference page's sign-in; `resolve#UnsubscribeToken` (`undoable`) and
  `get#EmailPreferences` (`canSubscribe`) tell the page, and PASS's page shows such a list as "Sign in to subscribe";
  tests `mr-mantle Consent.spec.js` (a year by default, the list's days; a list the link did not unsubscribe is not
  subscribed again; the undo within a day and not after), `MarketingSubscriptions.spec.js` (a topic the link did not
  leave is not turned on; its own undo asks to confirm).
- **Test:** the create#UnsubscribeToken and MarketingSubscriptions features failed before (no expiry; the link turned a
  left topic on); Consent is stepwise, so the later apply/undo features were skipped in the before-run rather than seen
  failing (the old apply subscribed the confirmation list, which the new feature refuses). All pass after.
- **Behaviour (release note):** list links in messages sent from now expire after a year (a list may set its own
  days); links already sent keep no expiry (their rows have none). A link no longer subscribes the person to other
  lists or topics of the organization: only its own unsubscribe can be undone, within a day; anything else asks to sign in.
- **Map:** Apps-PASS (Account email preferences) and Mantle consent: "a list link expires after its list's days (365);
  it unsubscribes and undoes its own unsubscribe within a day; other changes need the sign-in".
- **Not tested here:** PASS's Hub.js token-mode display (its one render in the regression suite is the signed-in mode,
  ShopAccount; a second render of the screen would break the one-render rule). Old links: an existing token row with no
  thruDate stays without expiry; a data fix (thruDate = createdDate + 365 days) is the lead's call.

## Test results (2026-11-17, main tree, `--nobuild`)
- `./moq test-apps --nobuild` (log `target/sec-runs/test-apps-D1-A.log`), with all of this batch's commits except the
  formatting commit mr-mantle 8e63a80d: server 4771 features, 4771 passed, 0 failed (730 specs, 441 s); client 41 of 41.
  No flake to rerun.
- Feature time: mr-mantle 871.2 s of 745, mr-boss 469.8 of 405, mr-pass 28.4 of 23, mr-marble 0.8 of 5; client mr-boss
  99.8 of 94, mr-pass 7.5 of 9, mr-marble 7.3 of 10. Each is under 1.5 times its budget, so the run passes. The rise
  over fixes-LA's runs (mantle 592.8 to 676.6, boss 327.5 to 368.0, wall 290 to 343 s) is mostly load: F1's and F2's
  worktree builds and framework suites ran on the machine at the same time. This batch's new or extended features add
  about 3 s (OperationOwners 0.3, PrivateContactFilter 0.1, Portals +0.3, SupportChannels +0.4, SupportPortal +0.2,
  Consent +0.1, MarketingSubscriptions about +0.1, CustomerServiceCases about +0.05). **No budget raised**; the lead
  should measure again on a quiet machine.
- After the formatting commit: the five mantle specs it touched were run again alone, 35 of 35 passed.
- Prettier could not be run (fetching it with npx was not permitted); the new and changed JavaScript follows
  `.prettierrc.json` by hand, with lines kept to 130.

## Framework changes needed (handed back)
- None for this batch. ADM-10 relies on F1's `call#OwnerService`. DAT-11 "New" above (per-member conditions for a view
  with two Party members) is `filter.rs`'s, if the owner wants it.

## Commits
- mr-mantle: 1ef16f53 (ADM-10), bfaf6945 (DAT-11), 0a589dd5 (PSS-26), a37472c4 (PSS-27), b267c1cc (PSS-28), 77e79550
  (PSS-44), 8e63a80d (formatting).
- mr-pass: 18c1df9 (PSS-26 spec), aee6ef5 (PSS-27), 5742106 (PSS-44).
- mr-boss: f19074b5 (PSS-28).
- mr-moqui master: 3f990e0a4 (DAT-11 map line, Attack-Surface-Apps-BOSS.md only).
