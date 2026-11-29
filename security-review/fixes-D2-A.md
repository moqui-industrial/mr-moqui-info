# Owner decisions batch 2, agent A (applications, main tree): PSS-05, PSS-23

## SEC-PSS-05 (guest cart cap a store setting; no guest party until checkout)
- **Status:** fixed, mr-mantle 8ee8d279.
- **Fix:** A guest's cart makes no Party, Person or PartyRole (`ShopCart.js` `createCart`: `create#Order` with no customer,
  `StoreCartAccess.guestPartyId` empty); `begin#Checkout` makes the guest party under the order's lock, sets the order part's
  customer and `guestPartyId` and applies the promotions again (`ShopCheckout.js` `guestParty`), and a store's new guest carts
  an hour are its `PsstGuestCartsHourly` setting (default 1000, `StoreCheckout.js` `settingAt`, key `cart-store:<store>`); tests
  `mr-mantle ShopCart.spec.js` "a guest's cart has no party until its checkout begins ..." and "a store's new guest carts an hour
  are its setting ...".
- **Checked first (impl-commerce F40, impl-shop F36):** nothing needs the party between the first add and the checkout.
  - Commercial revision: `increment#OrderRevision` reads the customer only for content, note, status and reference kinds;
    a cart before checkout has none of those, and its line and code changes count through `handle#OrderMajorChange`
    (no revisionKind) with or without a customer. From `begin#Checkout` on the part has its guest party, so the frozen
    checkout keeps F40's behaviour.
  - Promotions (`PromotionServices.xml`): with no customer, per-customer limits read as unused (a fresh guest party has none
    either), a requireParty code is refused (as for a fresh guest party), the new-customer discount is skipped (with a party
    it was skipped too on ScWeb with requireAccountForWeb); the re-apply at begin covers a promotion that differs.
  - Prices: Shop sets each line's price from the shop (signed-in account or anonymous), never from the part's customer.
    Tax and delivery need the checkout's address; `MarketingAttribution.js` already skips no customer; cart recovery is for
    signed-in carts only; `ShopCustomer.js` `anonymousGuest` runs after the checkout.
- **Guards:** `ShopOperations.js` `retireGuest` already returns for an empty party (no change); the cost snapshot
  (`OrderServices.xml` `update#OrderItem` script, `Costs.js` `orderSnapshot`) now reads a part with no customer as a sales part
  without looking up a null party's role (same result as before).
- **Test:** failed before (stash of service/ and entity/, `./moq test mr-mantle --spec ShopCart,ShopOperations --nobuild`, log
  `target/sec-runs/D2A-pss05-before.log`: 4 failed: the first add's part had a party, begin's "no party before" had one, the
  setting's enum was missing (FK) and the old code's site key ignored the store's bucket, the never-begun cart had a guest
  party), passes after (`D2A-pss05-after.log`, 10 of 10); the Shop and Store specs of mr-mantle and mr-pass (25 specs, 111
  features) pass (`D2A-pss05-shop.log`).
- **Behaviour:** a guest's order part has no customer until begin#Checkout (Commerce's open orders show a guest cart with no
  customer before then); the hourly cap is now per store (all its sites together), not per site, and staff may set it
  (StoreAdmin settingTypes kind "number"; 0 stops new guest carts; a fraction is floored); the guest party made at begin
  is one more revision of the cart (the customer change re-applies promotions), so a cart page left open in another window
  gets STALE_REVISION after the checkout began.
- **Map:** Apps-PASS-Commerce: "cart creation: 30 a requester in 10 minutes, and a store's guest carts its
  PsstGuestCartsHourly setting (1,000) an hour; a guest's cart has no party until its checkout begins".

## SEC-PSS-23 (guest order link reads; cancel, return and case need an emailed one-time code)
- **Status:** fixed, mr-mantle 9790641e, mr-pass 0652e10; map mr-moqui aad74ce25 (with PSS-05's lines).
- **Fix:** A guest's order link (`OrderView`) still reads, but its cancel, return and case (`SupportPortal.js` `askers` with
  `{write: true}`: `request#CustomerCancel`, `request#CustomerReturn`, `create#CustomerCase` by order link) need a `changeCode`
  that the new `send#OrderChangeCode {siteId, orderToken}` mails to the order's address through `queue#Delivery`; the build
  step makes the code (`SupportNotices.js` `buildOrderChangeCode`), so only its digest is kept, on a `SalesOrder` capability of
  the new `OrderChange` scope bound to the link (never on a mailed link), 15 minutes, used once, the fifth wrong try ending it
  (`ExternalAccess.js` `openChangeCode`, `mintChangeCode`, `useChangeCode`); test `mr-mantle SupportPortal.spec.js` "an order
  link's cancel, return and case need the code emailed to the order ...".
- **Design details:**
  - `ExternalAccess.js`: `SalesOrder.scopes` gains `OrderChange`, marked `unissued` (`create` refuses it, `check` never
    answers it), so no mailed link carries it. New fields `ExternalAccessCapability.boundCapabilityId` (the order link) and
    `failedTries`. The digest is `singleUseCodeHash("order-change:" + linkCapabilityId + ":" + code)`; a new code ends the
    link's earlier ones. The code row is made in its own transaction (the ledger's attempt runs in another); the build
    re-mints at each attempt, so an earlier attempt's code stops working.
  - A valid code is revoked in the write's transaction (a write that fails, e.g. a quantity refused, leaves it usable until it
    expires); a wrong try is counted in a transaction of its own, so it survives the refusal's rollback.
  - `send#OrderChangeCode`: 5 a requester in ten minutes (`order-change-code:<requester>`) and 5 an order an hour
    (`order-change-code:<orderId>`); the address is the order's completed Shop checkout's `contactEmail`, else the customer's
    email (a storeless order's link); none: "We have no email address for this order ...". The answer names no address.
    The sender is the organization's email, else its first EmailAccount (SupportNotices `senderOf`); none fails the delivery.
  - Seeds (SupportPortalEntities.xml): `MdsrcOrderChangeCode` (enumCode `build#OrderChangeCodeMessage`) and the
    `MANTLE_ORDER_CHANGE_CODE` EmailTemplate (subject, sender and body from the build).
  - PASS: `sendOrderChangeCode` in both schema copies, both route copies (`POST support/order-code`) and the three
    TOKEN_WRITES lists; `changeCode` added to the three writes' fields. NewCustomerCase and RequestReturn: "Email me a
    code" (a `sendCode` transition) and a "Code from the email" field (8 digits) on each order-link write form.
- **Test:** failed before (stash of mr-mantle service/, entity/, script/; `./moq test mr-mantle --spec SupportPortal --nobuild`,
  log `target/sec-runs/D2A-pss23-before.log`: the new feature failed, there being no send#OrderChangeCode and no code; the
  writes without a code went through), passes after (`D2A-pss23-after.log`, 14 of 14). The specs near it (SupportPortal,
  SalesPortal, ShopCustomer, StoreFulfillment, ShopCheckout, AccountingPortals, SupplierPortal, CaseFeedback, SupportChannels;
  mr-pass Forum, ShopAccount, SupportAccess: 15 specs, 119 features) pass (`D2A-pss23-near2.log`). A first run of that set
  failed five features with RATE_LIMITED from the shared link-lookup bucket (`access-token:service`, 100 in ten minutes, one
  requester for the whole run) because the new feature adds lookups; SupportPortal.spec.js now clears this window's bucket
  before and after its own (as ShopOperations does for cart creations); the throttle is unchanged. No regression spec renders
  NewCustomerCase or RequestReturn; a throwaway render of both (not committed) showed both templates parse, and
  `moqui lint --screens` reports 166 sites as before, none in them.
- **Behaviour:** a guest who bought without an account must ask for a code and enter it within 15 minutes to cancel, return
  or file a case from the order link (an immediate cancel under `customerImmediateCancel` included); a signed-in account is
  unchanged. Links already mailed keep reading. Each code request is one email.
- **Deferred / for the lead:** the acceptance `mr-pass test/acceptance/ShopOrderScenarios.spec.js` files a case
  (`createCustomerCase`) and a cancel (`requestOrderCancel`) by order link without a code, and its return through
  `CustomerReturns.js` `requestCustomerReturn` likewise: it will now be refused there and needs a code (send, then the
  build's code, as `SupportPortal.spec.js` `changeCode` does). Not changed or run here (no acceptance runs). The other acceptance
  specs with order links (SalesPhonePages, RemoteHttp's supplier link, PurchasingAccessWalk) only read; SupportPagesHttp and
  SupportImmediateCancelWalk use no order link. mr-pass plan/docs (impl-shop, design-shop, Deployment)
  still describe the link as a write credential in places; not edited.
- **Map:** Apps-PASS-Commerce (done in aad74ce25): "Orders and the guest order link": the link reads; its cancel, return and
  case need `sendOrderChangeCode`'s code (eight digits, digest only, `OrderChange` capability bound to the link, 15 minutes,
  once, fifth wrong try ends it, 5 a requester in ten minutes and 5 an order an hour); createCustomerCase's and the return
  and cancel requests' order-link callers name `changeCode`.

## Test results (2026-11-17, main tree, release binary of 2026-11-17 00:29, `--nobuild`)
- `./moq test-apps --nobuild` (log `target/sec-runs/test-apps-D2A-1.log`): server 4774 features, 4774 passed, 0 failed (730
  specs); client 41 of 41 features passed, but the step failed on time alone: `mr-marble BrowserSmoke` 27.8 s (over 15 s; mr-marble
  27.6 s of 10). Run alone it passes its checks and is still over time (16.9 s, `D2A-browsersmoke-alone.log`). It is not this
  batch's (mr-marble untouched): the machine's load average was 37 (the framework agents' builds), and every component's
  feature time is inflated alike: mr-mantle 927.5 s of 745, mr-boss 501.1 of 405 (no change of mine), mr-pass 28.7 of 23; client
  mr-boss 100.3 of 94, mr-pass 9.0 of 9. The LA run on a quiet machine had mr-mantle 676.6, mr-boss 368.0, mr-pass 19.7.
- This batch's changed specs (ShopCart, ShopOperations, SupportPortal) took 11.6 s together in that run (about 7 s alone on
  the same loaded machine: 1.6 + 5.5 and ShopOperations' share of 4.2). No budget raised; the lead should measure the budgets
  again on a quiet machine.
- `./moq run --nobuild lint --screens`: 166 sites in 2384 files, as before; none in the screens changed here.

## Follow-up (the coordinator's requests after review)
- **Acceptance ShopOrderScenarios:** mr-pass fb5acae asks for the code with `sendOrderChangeCode` and reads it
  from the captured email (`changeCode` helper: MailCapture, the "Your code for order" message's eight digits) for the return,
  the case and the other order's cancel. `./moq accept mr-pass --spec ShopOrderScenarios --nobuild`: 7 of 7 passed with
  ShopFixtures (`target/sec-runs/D2A-accept-ShopOrderScenarios-1.log`); so the code really goes out through the ledger's
  attempt and its email.
- **mr-pass acceptance suite** (`./moq accept mr-pass --nobuild`, `D2A-accept-mr-pass.log`): server 66 passed, 3 ignored, 0
  failed (32 specs); client 64 of 69 passed, 5 failed in SalesPhonePages (1) and RemoteHttp (4), all a sign-in refused with
  429 at `/account/Login/save` (the run's shared sign-in limit) and what follows from it; each alone passes (SalesPhonePages 2
  of 2, RemoteHttp 9 of 9: `D2A-accept-SalesPhonePages-alone.log`, `D2A-accept-RemoteHttp-alone.log`). Neither touches the
  Support pages or order links. Load average was about 37 during the runs.
- **Docs:** mr-pass f12c729 (impl-shop P4 cart creation and P6 Support from Shop with its owner contract, design-shop's
  customer services and guest purchase identity, Deployment's Cart and Orders sections, which also say the organization needs
  a sending address for the code); mr-boss 785b065a (design-customer-service §8 Access, the owner contract's statement of the
  order link). mr-mantle's docs/ name neither. Historical spec records in impl-shop (P4's ShopCart feature list) are left as
  they were recorded.

## SEC-PSF-04, PASS half (blocked on a framework naming mismatch)
- **Status:** done as listed in fixes-D2-P.md "PASS-side edits", but held on the mr-pass branch `psf04-pass-half`
  (5cc2762), not merged to master; the map line is not committed (its edit is kept as
  `plans/security-review-evidence/D2A-psf04-map.patch`). Built the release binary first (master 414e77de4, 3 m 48 s,
  CARGO_BUILD_JOBS=4).
- **Edits (on the branch):** ShopCart.js, SmithyIssues.js (both qvt blocks), Shared/Compose.html.fancy and
  TopicEnhance.html.fancy load `/libs/vue/vue.runtime.global.prod.js` with `qvt: {build: 'runtime', handles:
  ['static-template', 'bundled-qvue']}`; Shared/Headers.js `script-src 'self'` and the comment; ShopAccess.spec.js's
  policy text; ShopCheckoutWalk also checks `/shop/Purchase.qvue?_qvt=bundle` answers 200, `X-Moqui-Qvt: bundled-qvue`,
  JavaScript.
- **Server specs with the edits:** the island page specs (ShopCart, ShopAccess, ShopCheckout, SmithyReview, Smithy,
  SmithyAccess, Forum, ForumAccess: 89 of 89, `D2A-psf04-specs-1.log`) and every mr-pass Shop, Smithy and Forum spec (29
  specs, 201 of 201, `D2A-psf04-specs-2.log`) pass; they read the config and the script list, not a browser mount.
- **The blocker (ShopCheckoutWalk, `D2A-psf04-walk.log`):** the browser shows the product without its purchase form ("no
  element matches" for Add to cart) and logs "The bundled .qvue of /shop/Purchase did not register or did not make"
  (WebrootVue.qvt.js `loadBundledQvue`). The bundle answer is right in kind (200, bundled-qvue) but registers
  `qvtBundled["/Shop/Purchase"]`: `qvue_bundle.rs` `bundle_name(&request.path)` takes the path the framework renders after
  PASS's route resolves the public `/shop/Purchase.qvue` to the screen `Shop/Purchase.qvue`, while the client looks it up
  by the route's `basePath` (`/shop/Purchase`, ShopCart.js `base(context) + '/' + screen`), the public path, which varies
  with the site's mount. So fixes-D2-P's "the bundle's name is the request path, which is the route's basePath plus .qvue,
  under every site mount" does not hold under a PASS mount. Smithy's and the Forum's islands (`template="false"` texts,
  the screen answer) are routed the same way and likely miss too (not walked).
- **Framework fix needed (crates/ or webroot; not mine to change):** name the bundle as the client asks for it. Options:
  (a) `bundle_name` of the original public request path (the URL before the PASS route's rewrite) instead of
  `request.path`; (b) the client passes the name it will look up (`?_qvt=bundle&_qvtName=<path>`, the server checking it
  is a plain path and registering under it); (c) the bundle script registers under its own `document.currentScript.src`
  path less `.qvue`, or reports the key it registered and `loadBundledQvue` uses that. (b) or (c) hold for any mount and a
  remote frontend; a test: a `.qvue` bundle fetched through a PASS site mount (`/shop/Purchase.qvue?_qvt=bundle`) registers
  under `/shop/Purchase`, and ShopCheckoutWalk passes on the branch.
- **Once fixed:** merge mr-pass `psf04-pass-half` (rebase on master), apply `D2A-psf04-map.patch` to
  `docs/security/Attack-Surface-Apps-PASS.md`, run ShopCheckoutWalk and the island specs again.
- **`./moq test-apps --nobuild` on the new binary (master 414e77de4), app masters without the PASS half**
  (`target/sec-runs/test-apps-D2A-2.log`, load average about 5-10): server 4774 features, 4773 passed, 1 failed (730
  specs; mr-mantle 665.8 s of 745, mr-boss 373.5 of 405, mr-marble 0.5 of 5, mr-pass 20.8 of 23: all within budget);
  client 41 of 41 (mr-boss 89.2 of 94, mr-marble 7.1 of 10, mr-pass 5.7 of 9). The failure, `mr-boss CommsHome` "Home's
  Chat list shows a room's last message ...", fails alone too (`D2A-commshome-alone.log`): its cleanup deletes the spec's
  ChatRoom rows while `moqui.chat.ChatPushJob` rows (new in ce99f253c, Comms-Messaging phase 2, merged from github in
  503dab1bc) still name them (FK chatpushjobchatroom). Not this batch's: the spec's cleanup list needs ChatPushJob before
  ChatRoom (mr-boss, the Comms-Messaging work's).
- **After the bundle-name fix (mr-moqui 12e967f46): fixed, merged.** Rebuilt the release binary (3 m 37 s); the branch was
  already on mr-pass master (no rebase change). Island page specs (ShopCart, ShopAccess, ShopCheckout, SmithyReview, Smithy,
  SmithyAccess, Forum, ForumAccess) 89 of 89 (`D2A-psf04-specs-3.log`); ShopCheckoutWalk passes (`D2A-psf04-walk-2.log`),
  its browser mounting the purchase island from `/shop/Purchase.qvue?_qvt=bundle` (it failed before the fix as above).
  Forum: no regression client spec opens a Forum island page; a throwaway browser spec (not committed) on the regression
  client fixtures (PASS_HTTP, signed in) opened `/forum/Compose`: the composer's editor mounted, `vue.runtime.global.prod.js`
  loaded, `moqui.qvtBundled` held `/forum/Compose`, no console problem (`D2A-psf04-forum-tmp.log`; its one failure is the
  deliberate assertion that printed the bundle names). Smithy: no regression client spec, and the regression client
  fixtures mount no Smithy app, so no browser check here; the acceptance SmithyWalk covers its pages (not run).
- **Commits:** mr-pass 75ae298 (fast-forward of master; branch `psf04-pass-half` deleted); map mr-moqui 6aa9930cd
  (Attack-Surface-Apps-PASS.md only, from `D2A-psf04-map.patch`).
- **Fix:** PASS's islands (ShopCart.js, SmithyIssues.js, Shared/Compose and TopicEnhance) load the runtime build of Vue
  with `qvt: {build: 'runtime', handles: ['static-template', 'bundled-qvue']}`, each `.qvue` the server's compiled bundle, and
  `Shared/Headers.js` sends `script-src 'self'` with no `'unsafe-eval'`; tests `ShopAccess.spec.js` (the policy text),
  client `ShopCheckoutWalk` (the bundle answer and the purchase island mounted from it).
