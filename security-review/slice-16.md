# Slice 16: the Mantle services behind the PASS public applications (not Forum, not Smithy)

Paths below: `M/` is `runtime/components/addon/mr-mantle/service/mantle/`, `S/` is `runtime/components/addon/mr-mantle/script/`,
`P/` is `runtime/components/addon/mr-pass/`.

The slice was cut short by the coordinator (budget). The main body (lists A to E below) is the main reviewer's own
reading: Shop (cart, checkout, payment, order links, downloads, reviews, cart recovery, subscriptions, theme reads)
and the payment REST and webhook consumers. Billing, Supplier and Support are in Appendix 1 and Sites, the Account
hub and the Sales and Marketing sample check are in Appendix 2. Both appendices were written by forks of this
reviewer under the same brief, were stopped early, and were appended as written: the main reviewer did not re-check
their items against the code. Their item ids carry the prefix `BSS-` or `SITES-`.

Counts. Main body: A 10, B 0, C 8, D 10. Appendix 1: A 5, B 0, C 8, D 8. Appendix 2: A 6, B 3, C 6, D 7.

## Read

Read whole:
- `S/PassAuthority.js` (564 lines), `M/public/PublicApps.js`, `M/party/ExternalAccess.js` (the shared capability check).
- `M/order/ShopCart.js`, `M/order/ShopCheckout.js`, `M/party/ShopCustomer.js`, `M/product/ShopContext.js`,
  `M/account/PaymentAttempts.js` lines 76-150.
- `M/product/ShopFulfillment.js` lines 86-124, 264-304, 380-741 (the downloads and refunds; the fulfillment steps at
  125-380 were not read).
- `M/order/CartRecovery.js` `recoverCart` (424-460) only.
- `P/service/pass/Facade.js` lines 95-224 (the two download functions).
- The map's old lines 175-187, 193-199, 391, and 69, 412, 620, 632, 634.

Sampled:
- `M/product/ShopCatalog.js`: `shopOf`, `findProducts`, `searchShop`, `imagesOf`, `getProductImage`, `selectionOf`,
  `offersOf`, `publishedIds`. Not read: `getProduct`, `quoteSelection`, `getPage`, `getSitemap`, `priceOf`, `stockOf`.
- `M/product/StoreReviews.js`: `buyerOf`, `keepImage`, `stageImage`, `submitReview`, `getReviewImage`. The staff side
  and `media().stage` (the upload's size and content check) were not read.
- `M/product/ShopSubscriptions.js`: `reach`, `contractReached`, `beginSubscriptionPurchase`, `changeSubscriptionMethod`,
  `resumeRenewal`, `cancelSubscription`. The renewal engine (540-1110) was not read.
- `M/public/Themes.js` lines 60-84, 130-152, 250-276, 719-806; `M/public/ThemeView.js` lines 1-60, 150-221, 296-388;
  `M/public/ThemeServices.xml` lines 872-935. Of `crates/moqui-core/src/script/theme/` only the module docs, the
  limits (`mod.rs` 1-120) and the deny lists (`markup.rs` 120-200, `expr.rs` 30-60, `package.rs` 30-80).
- `M/ext/account/gateway/GatewayLib.js` 185-300, `AuthorizeNet.js` 795-880, the service declarations of
  `AuthorizeNetServices.xml`, `PayTraceServices.xml`, `M/ext/shipment/ShippoServices.xml` (descriptions only), and the
  `SystemMessageRemote` rows of `data/AuthorizeNetDemoData.xml` and `data/ShippoDemoData.xml`.
- The service declarations (`authenticate`, `allow-remote`) of the eleven Shop, theme and hub service files.

Not read by the main reviewer (the main body's lists A to E do not speak for these; the appendices do, unchecked):
- Billing (`M/account/Portal.js`, `startInvoicePayment`, `passPayToken`), Supplier (`M/order/SupplierPortal.js`,
  `submitSupplierBill`), Support (`M/request/SupportCases.js`, `CaseFeedback.js`, `Knowledge.js`, the customer return
  and cancel operations, `getCaseFile`, `getReturnLabel`): Appendix 1.
- Sites and Members (`M/public/SiteServices.xml`, invitations), the Account hub and email preferences
  (`M/public/AccountHub.js`), one-click unsubscribe, and the sample check of old lines 175-195 against
  `SalesPortal.js` and `MarketingPortal.js`: Appendix 2.
- Two forks were started for those areas before the coordinator's instruction to stop and spawn nothing. They could
  not be stopped (`TaskStop` refused: the tasks are not this agent's to stop), so each was told by message to write
  what it had and end. Both did. Their part files were appended here mechanically (headings prefixed, nothing else
  changed); the originals are in
  `<scratchpad>/slice16-parts/`
  (`part-bss.md`, `part-sites.md`). Each appendix has its own Read and D lists saying what its fork did not reach.
- `BSS-C7` (the invoice return key in an unredacted `key` parameter) is the Billing form of the main body's C2.

`TOKEN_WRITES` has 57 entries (the seed said 56), in three copies: `S/PassAuthority.js:15`, `S/PassApi.js:6`,
`P/service/pass/Transport.js:57`. By app: Billing 1, Supplier 5, Support 10 (with the order-link ones), Shop cart 6,
Shop checkout 13, Shop account and downloads 5, email preferences 3, cart recovery 1, Sales 1, Marketing 12. The 25
Shop ones were checked for their credential by the main reviewer (A2 to A6). Appendix 1 has a "TOKEN_WRITES check"
section for 18 more (Billing, Supplier, Support). The Marketing 12, Sales 1 and the email preference 3 have no
per-operation check in this report.

`DOWNLOADS` checked: `getShopProductImage`, `getShopDownload`, `getShopReviewImage`, `getShopThemeAsset`. In each the
`location` is a stored column of a row the service has already matched to the store (or the active release). No request
value is put into a location. Not checked: `getCaseFile`, `getReturnLabel`, `getSalesQuoteDocument`,
`getSalesOrderDocument`.

## A. Missing from the map

### A1. The capability check every bearer link uses  [ANON]
Draft: PASS bearer links are `mantle.party.ExternalAccessCapability` rows, checked by `check()` of
`M/party/ExternalAccess.js`. A token is 48 random characters (`ec.user.randomString(48)`). Only its digest
(`ec.user.singleUseCodeHash`) is stored. A lookup accepts a token of 32 to 128 characters and finds the row by digest.
Each lookup first counts against the requester's limit, 100 in ten minutes (`record#Attempt`, key
`access-token:<requester>`), and a requester over it is refused (`RATE_LIMITED`, 429) whether the token is good or not.
A row must be unrevoked and in its date range, of the record type asked, of the record id when one is given, hold the
scope asked, and belong to the organization the page serves. The record is resolved again and must still have the
row's organization and party. Every failure is the same NotFound ("This link is not available"). With no token the
caller must be signed in: the account's own party (`selfOf`: the same party, not internal, not disabled, no employee,
agent, member or representative relationship to an internal organization, the account's current email verified), or a
contact grant (`ExternalAccessContact`) for the app, organization and outside party. A link lasts `validDays` (60 by
default) or to `thruDate`, at most 366 days.
Evidence: `M/party/ExternalAccess.js:291` `const token = ec.user.randomString(48)`
Evidence: `M/party/ExternalAccess.js:298` `tokenDigest: ec.user.singleUseCodeHash(token),`
Evidence: `M/party/ExternalAccess.js:319` `const TOKEN_LOOKUPS = 100`; `:340` `throttle("access-token", TOKEN_LOOKUPS)`
Evidence: `M/party/ExternalAccess.js:342` `const row = text.length >= 32 && text.length <= 128 ? one(C, {tokenDigest: tokenDigest(text)}) : null`
Evidence: `M/party/ExternalAccess.js:384` `(p.recordId && row.recordId !== p.recordId) ||` (inside `check`, line 376)
Evidence: `M/party/ExternalAccess.js:360` `function selfOf(partyId) {`
Goes in: the PASS applications section, before the per-app paragraphs.

### A2. Shop's cart  [ANON]
Draft: PASS Shop's cart (`mantle.order.ShopCartServices`, nine services, all `allow-remote="false"`,
`authenticate="anonymous-all"`, reached only as the PASS operations `getCart`, `addCartItem`, `updateCartItem`,
`removeCartItem`, `applyPromoCode`, `removePromoCode`, `attachCart`, `releaseCart` and `recoverCart`). The store comes
from the site's enabled `shop` mount (`ShopContext.js shopOf`: a published site, a store of an internal organization),
never from the request. A cart is an open `OrderHeader` with a `StoreCartAccess` row. The caller is the holder of the
cart capability (`input.token`, 48 random characters, only its digest stored, kept by the frontend in its server
session) or the signed-in account, whose own cart is found by its party. No operation takes an order id. A capability
reaches a cart only on the same site, store and currency, while the row is unrevoked, unexpired and the order open; a
cart attached to an account is reached only by that account. Each capability lookup counts against the requester
(600 in ten minutes). The first `addCartItem` with no cart makes one: a guest `Party`, `Person` and `PartyRole`, an
order and the access row, limited to 30 carts a requester in ten minutes. The request gives a product, an option, a
quantity (1 to 999), a line id, a code, the revision seen and an operation id. The unit price is the authority's
(`offersOf`) at each add and change. A cart holds 50 lines. A promo code is tried at most 20 times a requester in ten
minutes and every refusal reads the same. `attachCart` needs a sign-in, attaches or merges the session's guest cart and
rotates the capability. `releaseCart` rotates the capability of every open cart of the account on the site.
`recoverCart` takes a one-time token (48 characters, digest on the access row) and needs the signed-in account whose
cart it is; a visitor is answered 401 and the token is kept; lookups are limited to 120 a requester in ten minutes. A
cart with a payment in progress or a submitted checkout is not changed.
Evidence: `M/order/ShopCartServices.xml:20` `<service verb="get" noun="Cart" authenticate="anonymous-all" allow-remote="false">`
Evidence: `M/order/ShopCart.js:38` `const limits = {lineQuantity: 999, lines: 50, guestDays: 30, accountDays: 90, creates: 30, codeTries: 20, lookups: 600}`
Evidence: `M/order/ShopCart.js:56` `const newToken = () => ec.user.randomString(48)`
Evidence: `M/order/ShopCart.js:98` `externalAccess().throttle("cart-token", limits.lookups, ...)`; `:100` `const row = one(A, {capabilityDigest: digest(presented)})`
Evidence: `M/order/ShopCart.js:102` `if (row.customerPartyId && row.customerPartyId !== shop.customerPartyId) return null`
Evidence: `M/order/ShopCart.js:156` `externalAccess().throttle("cart-create", limits.creates, ...)`; `:159` `guestPartyId = lib.call("create#mantle.party.Party", ...)`
Evidence: `M/order/ShopCart.js:235` `unitAmount: offer.unit`
Evidence: `M/order/ShopCart.js:532` `externalAccess().throttle("cart-code", limits.codeTries, ...)`
Evidence: `M/order/ShopCart.js:625` `if (!shop.customerPartyId) refuse("AuthenticationRequired", "SIGN_IN_REQUIRED", "Sign in to continue")`
Evidence: `M/order/CartRecovery.js:434` `externalAccess().throttle("cart-recovery", limits.lookups, ...)`; `:442` `row.customerPartyId !== shop.customerPartyId`
Goes in: the PASS applications section, a new Shop paragraph.

### A3. Shop's checkout and payment  [ANON]
Draft: PASS Shop's checkout (`mantle.order.ShopCheckoutServices`, thirteen PASS operations `beginCheckout` to
`getOrderConfirmation`, all `allow-remote="false"`, `authenticate="anonymous-all"`, all in `TOKEN_WRITES`). One
`StoreCheckout` row coordinates a cart to one placement. Every write needs the cart's holder (A2): a call reached any
other way is NotFound. After submission the checkout is also read by its reference (the `checkoutId`) with a return
key (40 random characters, made at each submit, only its digest kept, valid while the checkout is open and for a day
after it completes), by the capability of a cart placed less than a day ago, or by the signed-in customer with the
reference. The reference and key read a minimal view (the state, the amount due, the attempt's state and provider
address) and the order's id, date and status; they are given no contact, address, line or order link. The request
gives contact fields, address fields or one of the account's own addresses, a delivery option of the current quote, a
payment option, the revision and terms version seen, opt-ins and an operation id. No price, total, tax, delivery
charge, customer or status is read from the request. `submitCheckout` re-quotes delivery, then under the order's lock
checks every line's price and availability, the promotion limits, the quote, the tax and the terms; a change answers
`REVIEW_REQUIRED` and nothing is charged. The payment's amount is the order's total (`grandTotal`). A total of zero
or less skips the gateway. The gateway is called through `authorize#SinglePayment` with the canonical return address
(the site's canonical host and Shop mount, never a caller's origin). The payment's state is read from the `Payment`
row's status, which only the gateway lookup (`get#SinglePaymentGatewayDetails`), the provider's webhook and the
reconciliation job change; the browser's return carries only the reference and key and nothing it brings back is read.
A result read asks the provider at most once a second. `place#Order` runs once the payment is approved, only when the
order's revision and total are still the frozen ones. `getCheckoutPaymentForm` (fields `siteId`, `reference`, `key`)
answers a fresh Authorize.Net Accept Hosted form address and token for a pending attempt whose amount equals the
frozen amount; the token is not stored. A guest's order link (`orderToken`, the `SalesOrder` kind's `OrderView`, with
`Download` for a digital order, 366 days) is issued once, only to a call that came by the cart's own capability.
Stored operation results leave out the return key, the order token and the cart token. Shop has no gift card code
(`grep -i giftcard` over the Shop services and `P/screen/Shop` finds none).
Evidence: `M/order/ShopCheckoutServices.xml:119` `<service verb="submit" noun="Checkout" transaction="cache" authenticate="anonymous-all" allow-remote="false">`
Evidence: `M/order/ShopCheckout.js:245` `if (reached.via !== "cart" || !reached.cart) notAvailable()`
Evidence: `M/order/ShopCheckout.js:641` `call("update#" + C, {checkoutId: created.checkoutId, returnReference: created.checkoutId})`
Evidence: `M/order/ShopCheckout.js:993` `const returnKey = ec.user.randomString(40)`
Evidence: `M/order/ShopCheckout.js:196` `if (!row || row.siteId !== shop.siteId || !row.returnKeyDigest || row.returnKeyDigest !== digest(text(key))) return null`
Evidence: `M/order/ShopCheckout.js:470` `if (reached.via === "reference") return Object.assign(referenceView(checkout), extra || {})`
Evidence: `M/order/ShopCheckout.js:1174` `if (due.compare(0) <= 0) {`; `:1184` `amount: due,`
Evidence: `M/order/ShopCheckout.js:1212` `"/Checkout/return?ref=" + encodeURIComponent(checkout.returnReference) + "&key=" + encodeURIComponent(returnKey)`
Evidence: `M/account/PaymentAttempts.js:29` `const approvedStatuses = ["PmntAuthorized", "PmntDelivered", "PmntConfirmed"]`; `:95` `if (approvedStatuses.includes(payment.statusId)) return "approved"`
Evidence: `M/account/PaymentAttempts.js:130` `lib.probe("mantle.account.PaymentServices.get#SinglePaymentGatewayDetails", {paymentId})`
Evidence: `M/order/ShopCheckout.js:1274` `!grandTotal(order.orderId).eq(dec(checkout.dueAmount))` (then `throw new Error("ORDER_CHANGED: ...")`)
Evidence: `M/order/ShopCheckout.js:1484` `if (!dec(payment.amount).eq(dec(checkout.dueAmount)))`; `:1505` `return {formUrl: out.formUrl, fields: {token: out.token}}`
Evidence: `M/order/ShopCheckout.js:1551` `const issues = via === "cart" || via === "placedCart"`; `:1561` `validDays: limits.orderLinkDays,`
Evidence: `M/order/ShopCheckout.js:278` `const {returnKey, orderToken, token, ...kept} = result`
Evidence: `M/forum/ForumSchema.js` `getCheckoutPaymentForm: {... fields: ['siteId', 'reference', 'key']}`
Goes in: the PASS applications section, the Shop paragraph.

### A4. Shop's customer account and the guest order link  [ANON]
Draft: PASS Shop's account (`mantle.party.ShopCustomerServices`, fourteen services, `allow-remote="false"`,
`authenticate="anonymous-all"`). An order is reached by a guest's order link (`input.orderToken`, the `SalesOrder`
`OrderView` capability, its one order, which must be of the site's store; an `orderId` beside it must be its own) or
by the signed-in account's self relationship (A1), for an order of the store whose every part has the account's party
as customer and the store's organization as vendor. Another's order and an unknown one are the same NotFound.
`findShopOrders`, `getShopOrder` and `getShopOrderDocument` are the link's reads; `previewReorder` and `reorder` drop
the link and need the account. Addresses and payment methods are the signed-in verified account's own party's:
`storeAddress` and `endAddress` change only a contact mechanism of that party, `endPaymentMethod` only a method whose
`ownerPartyId` is that party. A card is added on the gateway's hosted page; the list shows the brand, last four digits
and expiry. A verified account's first read merges into its party each guest party of a completed guest checkout of
the store whose typed contact email equals the account's email (`merge#Parties`), when that party is still only the
guest of that one cart.
Evidence: `M/party/ShopCustomerServices.xml:33` `<service verb="get" noun="Order" authenticate="anonymous-all" allow-remote="false">`
Evidence: `M/party/ShopCustomer.js:88` `if (text(p.orderId) && text(p.orderId) !== checked.recordId) notAvailable()`
Evidence: `M/party/ShopCustomer.js:95` `if (!order || !ownOrder(shop, order, partyId)) notAvailable()`
Evidence: `M/party/ShopCustomer.js:487` `const reached = orderReached(shop, Object.assign({}, p, {orderToken: null}))`
Evidence: `M/party/ShopCustomer.js:613` `if (!ownAddress(partyId, p.contactMechId)) notAvailable()`
Evidence: `M/party/ShopCustomer.js:806` `if (!method || method.ownerPartyId !== partyId || method.thruDate) notAvailable()`
Evidence: `M/party/ShopCustomer.js:124` `contactEmail: email`; `:135` `.name("mantle.party.DuplicateServices.merge#Parties")`
Goes in: the PASS applications section, the Shop paragraph.

### A5. Shop's digital downloads  [ANON]
Draft: PASS Shop's downloads (`mantle.product.ShopFulfillmentServices` `get#Downloads`, `issue#Download`,
`get#DownloadFile`, `allow-remote="false"`, `authenticate="anonymous-all"`; PASS operations `getDownloads`,
`issueDownload`, `getShopDownload`). A grant (`StoreDownloadGrant`) is reached by an order link with the `Download`
scope (its one order, with a completed checkout on this site) or by the signed-in verified account (its own grants in
the store). `issueDownload` is limited to 60 a requester in ten minutes and makes a `SalesOrder` capability of scope
`Download` for the grant's order lasting ten minutes. `getShopDownload` takes the grant id and that token, checks the
capability against the grant's order and the store's organization, checks the grant again (unrevoked, in its dates,
its fulfillment completed), counts the download and answers the file's location, which is the `contentLocation` of
the grant's `ProductContent` row (type `PcntDownload`). The frontend streams it with authorization off, as an
attachment with `X-Content-Type-Options: nosniff` and `Cache-Control: no-store`, a 1 MiB window at a time, honouring
one `bytes=start-end` range (206, or 416 outside the file). The bundled frontend issues the token and streams in one
request, so the token is not sent to the browser.
Evidence: `M/product/ShopFulfillment.js:495` `scope: "Download",` (in `reachDownloads`, line 490)
Evidence: `M/product/ShopFulfillment.js:574` `externalAccess().throttle("shop-download", 60, ...)`; `:42` `const limits = {downloadMinutes: 10, linkDays: 90, ...}`
Evidence: `M/product/ShopFulfillment.js:598` `recordId: grantRow.orderId,`
Evidence: `M/product/ShopFulfillment.js:566` `if (!row || !grantsReached(reached).some(grant => grant.downloadGrantId === row.downloadGrantId)) notAvailable()`
Evidence: `M/product/ShopFulfillment.js:612` `location: content.contentLocation,`
Evidence: `P/service/pass/Facade.js:197` `.getLocationReference(result.location)` (inside `disableAuthz`)
Evidence: `P/screen/Shop/ShopAccount.js:600` `downloadToken: issued.result.downloadToken,` (passed straight to `downloadRanged`)
Goes in: the PASS applications section, the Shop paragraph; the download row of the PASS authority.

### A6. Shop's public images and reviews  [ANON]
Draft: `getShopProductImage` answers a `ProductContent` image of a product public in the store now, only when its
`contentLocation` starts `dbresource://` or `component://`, has no `..`, backslash or encoded dot or slash, and ends
in png, jpg, jpeg, gif or webp; the content type is the extension's. It may be cached `public, max-age=60` only when
the request names the site's current generation. `getShopReviewImage` answers a review image by a digest (16 to 128
characters) only while its review is approved, of the site's store, and its product public. `submitProductReview`
needs a signed-in account with a verified email and, for a first review, a delivered order line of the product; it is
limited to 30 a requester in ten minutes; the body is at most 5,000 characters; a photo must be declared
`image/png` or `image/jpeg`, at most three a review, and is stored under the content root at
`productReview/{store}/{review}/{seq}.{png|jpg}` (a path made from ids, not from the file's name). A new or edited
review is `PrvwPending` until staff approve it.
Evidence: `M/product/ShopCatalog.js:341` `/^(?:dbresource|component):\/\//.test(String(row.contentLocation)) &&`
Evidence: `M/product/ShopCatalog.js:1069` `cacheControl: current ? "public, max-age=60" : "no-store"`; `:1071` `location: image.contentLocation`
Evidence: `M/product/StoreReviews.js:758` `if (!review || review.statusId !== "PrvwApproved" || review.productStoreId !== shop.productStoreId) notAvailable("This image")`
Evidence: `M/product/StoreReviews.js:542` `externalAccess().throttle("shop-review", 30, ...)`; `:362` `VERIFY_REQUIRED`; `:571` `PURCHASE_REQUIRED`
Evidence: `M/product/StoreReviews.js:59` `const imageTypes = {"image/png": "png", "image/jpeg": "jpg"}`; `:530` `if (!imageTypes[String(file.contentType || "")]) return {refused: ...}`
Goes in: the PASS applications section, the Shop paragraph.

### A7. Shop's subscriptions  [USER]
Draft: `mantle.product.ShopSubscriptionServices` `get#Subscriptions`, `get#Subscription`,
`begin#SubscriptionPurchase`, `change#SubscriptionMethod`, `cancel#Subscription` and `resume#Renewal`
(`authenticate="anonymous-all"`, `allow-remote="false"`) each need a signed-in account in the self relationship and a
contract whose store is the site's and whose `customerPartyId` is the account's party; anything else is NotFound. A
write names the contract's revision. A new card for renewals must be one of the account's own.
Evidence: `M/product/ShopSubscriptions.js:279` `if (!partyId || !externalAccess().selfOf(partyId))`
Evidence: `M/product/ShopSubscriptions.js:289` `if (!row || row.productStoreId !== reached.shop.productStoreId || row.customerPartyId !== reached.partyId) notAvailable()`
Goes in: the PASS applications section, the Shop paragraph.

### A8. Shop's theme reads and previews  [PEER, ANON]
Draft: `mantle.public.ThemeServices` `get#ShopThemeRelease`, `get#ShopThemeFiles` and `get#ShopThemeAsset` answer only
the release that is the site's Shop mount's active one (`RELEASE_NOT_ACTIVE` NotFound for another id). `getShopThemeFiles`
takes 1 to 50 paths and answers only files the release pins, each checked against its pinned digest. A package holds
at most 300 files, 512 KiB a file and 8 MiB in all; binary files are png, jpg, jpeg, gif, webp and woff2. A theme is
written by a Commerce user with `COMMERCE_THEME_EDIT` and published with `COMMERCE_THEME_PUBLISH`, in the stores of
the user's scope. `get#ShopPage` answers the theme only an allow-listed view (`contract()`: the fields `shapes` names,
dropping any name that is or ends in secret, token, password, partyid or userid). The live page kinds are home,
not-found, category, product, search, page, cart and checkout; the cart's and checkout's views carry the store's data
only. The renderer (`crates/moqui-core/src/script/theme/`) takes the package as text, checks each template's
expressions (no `ec`, `sri`, `context`, `raw`, `globalThis`, `eval`, `Function`, `constructor`, `fetch`, `import`...)
and markup before it runs and each render's output after, refuses `script`, `iframe`, `object`, `embed`, `form`,
`base`, `math` and the other listed elements and `srcdoc`, `formaction`, `action`, `ping`, `http-equiv`, and bounds a
page to 100 sections, 100 blocks, depth 8, 2 MiB of output, one second a render and the locked renderer's page time and
memory. A draft preview (`create#ThemePreview`) lasts twenty minutes; its token is 40 characters and only its digest
is stored; `get#ThemePreviewPage` (`anonymous-all`) answers it only for its site.
Evidence: `M/public/Themes.js:740` `if (!active || active.releaseId !== text(p.releaseId))`
Evidence: `M/public/Themes.js:83` `const filesPerRead = 50`; `:67` `const packageLimits = {maxFiles: 300, maxFileBytes: 512 * 1024, maxPackageBytes: 8 * 1024 * 1024}`
Evidence: `M/public/Themes.js:778` `if (!file || !text(p.digest) || file.digest !== text(p.digest)) notFound()`; `:781` `if (asSystem(() => bytesDigest(location)) !== file.digest) notFound()`
Evidence: `M/public/Themes.js:578` `const s = scopeWith(["COMMERCE_THEME_PUBLISH"])`
Evidence: `crates/moqui-core/src/script/theme/markup.rs:124` `const DENIED_ELEMENTS: &[&str] = &[ "script", "iframe", ...`; `:175` `const DENIED_ATTRIBUTES`
Evidence: `crates/moqui-core/src/script/theme/mod.rs` `max_sections: 100, max_blocks: 100, max_depth: 8, ... max_output_bytes: 2 * 1024 * 1024, render_time: Duration::from_secs(1).min(time)`
Evidence: `M/public/ThemeAuthoring.js:1072` `const token = ec.user.randomString(40).replace(/[^A-Za-z0-9]/g, "x")`; `:1122` `const preview = one(PREVIEW, {tokenDigest: digestOf(token)})`
Goes in: beside the `getShopThemeAsset` text of the PASS authority row (old line 391), and a new theme paragraph.

### A9. Browser card tokens over REST  [USER]
Draft: `GET` and `POST /rest/s1/mantle/my/payments/{paymentId}/authorizeNet` and `.../payTrace`
(`service/mantle.rest.xml` lines 43-51) call `get#BrowserPaymentConfig` and `submit#BrowserPaymentToken` of
`mantle.ext.account.gateway.AuthorizeNetServices` and `PayTraceServices`. Both services use the default
authentication (a signed-in user). The caller must be the payment's payer (the user's party equals
`Payment.fromPartyId`) or pass `check#PaymentGatewayAccess` for the organization paid. The payment must be
`PmntPromised` or `PmntDeclined`, of that gateway, and its payment method (if any) of the same gateway. The payment
decides the organization, gateway, amount and currency; the browser gives the single-use token, the save consent and
an operation id (8 to 40 characters).
Evidence: `runtime/components/addon/mr-mantle/service/mantle.rest.xml:43` `<resource name="payments"><id name="paymentId"><resource name="authorizeNet">`
Evidence: `M/ext/account/gateway/GatewayLib.js:204` `const payer = !!partyId && partyId === payment.fromPartyId`
Evidence: `M/ext/account/gateway/GatewayLib.js:205` `if (!payer) call("mantle.account.PaymentServices.check#PaymentGatewayAccess", {organizationPartyId: payment.toPartyId})`
Evidence: `M/ext/account/gateway/GatewayLib.js:211` `if (!["PmntPromised", "PmntDeclined"].includes(payment.statusId))`
Goes in: the REST API section (Mantle's `my` resources).

### A10. What a payment or shipping webhook changes  [ANON with the remote's secret]
Draft: The receive services of `AuthorizeNetWebhook` and `ShippoWebhook` (`mantle.ext.account.gateway.AuthorizeNetServices.receive#Webhook`,
`mantle.ext.shipment.ShippoServices.receive#Webhook`, `allow-remote="false"`) run after `/rest/sm/{type}/{remote}` has
checked the remote's signature. Authorize.Net's keeps an event once per remote and `notificationId`. Its consume
service reads only the transaction id and `merchantReferenceId` of the payload, finds the payments of the gateways on
that remote, and calls `get#SinglePaymentGatewayDetails` for each; the payload's status and amount are not applied.
The demo data rows (`AuthorizeNetSandbox`, `SmatHmacSha512`, header `X-ANET-Signature`; `ShippoSandbox`,
`SmatHmacSha256Timestamp`, header `Shippo-Auth-Signature`) carry no `sharedSecret`.
Evidence: `M/ext/account/gateway/AuthorizeNet.js:814` `messageId: clip(event.notificationId, 60),`
Evidence: `M/ext/account/gateway/AuthorizeNet.js:874` `lib.probe("mantle.account.PaymentServices.get#SinglePaymentGatewayDetails", {paymentId})`
Evidence: `runtime/components/addon/mr-mantle/data/AuthorizeNetDemoData.xml:23` `<moqui.service.message.SystemMessageRemote systemMessageRemoteId="AuthorizeNetSandbox" ... messageAuthEnumId="SmatHmacSha512" authHeaderName="X-ANET-Signature"/>`
Evidence: Shippo's consume is stated from the service description (`M/ext/shipment/ShippoServices.xml:129`), the function was not read.
Goes in: beside the `/rest/sm/{type}/{remote}` row (old line 620).

## B. Stale or wrong in the map

None found in what the main reviewer checked. Appendix 2 has three (`SITES-B1` old line 195, `SITES-B2` old line 181,
`SITES-B3` old line 183), not re-checked here. Checked and confirmed by the main reviewer:
- Old line 391, "only a path that release pins under `assets/` as an image or font, named with the digest it pins,
  never a location; the bytes at the pinned version are checked against that digest": `M/public/Themes.js:778`, `:781`.
- Old line 391, the two cache values: `S/PassAuthority.js:162-165` `DOWNLOAD_CACHE`.
- Old line 195, "in the three TOKEN_WRITES lists": three copies exist (`S/PassAuthority.js:15`, `S/PassApi.js:6`,
  `P/service/pass/Transport.js:57`); `getRegistrationPaymentForm` is at `S/PassAuthority.js:93`.
- Old lines 175-185, 193-199 were read and no statement in them was checked against `SalesPortal.js` or
  `MarketingPortal.js`.

## C. Suspected weaknesses

### C1. A download product's file location is not restricted  severity: Medium  confidence: likely
Where: `M/product/ShopFulfillment.js:118`, `:525`, `:612`; `M/product/ProductServices.xml:937`, `:958`
Reached by: a staff user who may call `mantle.product.ProductServices.create#ProductContent` (or update the row),
then any buyer of that product through `getShopDownload`.
What happens: The file a granted download streams is `ProductContent.contentLocation` of a `PcntDownload` row.
`create#ProductContent` takes `contentLocation` as an input and stores it as given. The download path applies no
scheme or path rule, and the frontend opens the location with authorization off, so a row naming `file:///...` or a
`component://` path would stream a server file to the buyer. The product image path has exactly this guard and the
download path does not.
Evidence: `M/product/ShopFulfillment.js:118` `rows("mantle.product.ProductContent", {productId, productContentTypeEnumId: "PcntDownload"})` then `.filter(row => lib.active(row) && row.contentLocation)`
Evidence: `M/product/ShopFulfillment.js:612` `location: content.contentLocation,`
Evidence: `M/product/ProductServices.xml:937` `<parameter name="contentLocation"/>`; `:958` `<service-call name="update#mantle.product.ProductContent" in-map="{productContentId:productContentId, contentLocation:contentLocation}"/>`
Evidence: `M/product/ShopCatalog.js:341` `/^(?:dbresource|component):\/\//.test(String(row.contentLocation)) &&` (the image path's rule)
Evidence: `crates/moqui-core/src/context/locate.rs:88` `/// A local path for a classpath://, component://, file:, or plain location.`
Not confirmed: whether the reference a script opens refuses `file:` or absolute paths (the read path in
`crates/moqui-core/src/script/host/tools.rs` was not traced); which permission `create#ProductContent` needs; whether
the same staff user can already read such a location through a BOSS content download.
Suggested fix: Apply the image rule to `PcntDownload` rows in `downloadContents` and `getDownloadFile` (a
`dbresource://` location under the content root, no `..`), and refuse a caller-given `contentLocation` in
`create#ProductContent`.

### C2. The checkout return key and the cart recovery token are query parameters the request log keeps  severity: Low  confidence: confirmed in code
Where: `M/order/ShopCheckout.js:1212`; `M/order/CartRecovery.js:235`; `crates/moqui-core/src/context/identity.rs:24-41`; `crates/moqui-host/src/http.rs:1597`
Reached by: anyone who reads the HTTP log or the telemetry span (`url.query`) of the frontend or a proxy.
What happens: The provider returns the browser to `/Checkout/return?ref=<checkoutId>&key=<return key>` and a recovery
mail links `/Recover?r=<token>`. The log's one redaction rule hides a name that contains `token`, `secret`,
`password`... or ends in `_key`, `-key`, `.key`; `key` and `r` match none, so both values are logged. The return key
reads the checkout's state for a day and can ask for a hosted payment form; the recovery token still needs the cart
owner's sign-in.
Evidence: `M/order/ShopCheckout.js:1212` `"/Checkout/return?ref=" + encodeURIComponent(checkout.returnReference) + "&key=" + encodeURIComponent(returnKey)`
Evidence: `M/order/CartRecovery.js:235` `publicApps().pageUrl(siteId, "shop", "/Recover?r=" + encodeURIComponent(token))`
Evidence: `crates/moqui-core/src/context/identity.rs:38` `|| ["_key", "-key", ".key", "loginkey"]` (with `.any(|end| lower.ends_with(end))`)
Evidence: `crates/moqui-host/src/http.rs:1597` `let value = if moqui_core::telemetry::sensitive_key(&name) {`
Not confirmed: whether mr-pass declares these routes as token routes or replaces the address before logging
(`P/MoquiConf.xml:12` names only the tracking link's `?token=`); the frontend's handling of the two pages.
Suggested fix: Name the parameters `returnToken` and `recoveryToken` (the rule then hides them), or register both
routes for redaction.

### C3. A ten-minute download capability is accepted as an order link and can issue its successor  severity: Low  confidence: confirmed in code
Where: `M/product/ShopFulfillment.js:490-506`, `:573-588`
Reached by: a holder of a `downloadToken` who calls the authority's `issueDownload` (a registered frontend passes
`orderToken` from its session; another frontend may show the token to the browser).
What happens: `issueDownload` makes a `SalesOrder` capability of scope `Download` for the grant's order.
`reachDownloads` accepts any `SalesOrder` capability with the `Download` scope as `orderToken`, so the ten-minute
token passes it and `issueDownload` then makes a new ten-minute token. The limit of ten minutes holds only if the
holder does not renew. The capability also covers every grant of the order, not the one grant asked.
Evidence: `M/product/ShopFulfillment.js:581` `scopes: "Download",` with `recordId: grant.orderId`
Evidence: `M/product/ShopFulfillment.js:495` `scope: "Download",` (the check of `p.orderToken` in `reachDownloads`)
Not confirmed: none in the service; the bundled frontend never sends the token to the browser (`P/screen/Shop/ShopAccount.js:600`).
Suggested fix: Give the short capability a scope of its own (`DownloadFile`) that `reachDownloads` does not accept,
and bind it to the grant id.

### C4. A guest order with a typed email is merged into the account that verifies that email  severity: Low  confidence: to check
Where: `M/party/ShopCustomer.js:114-160`; `M/order/ShopCheckout.js:677`
Reached by: an anonymous guest who types another person's email address at checkout; the merge runs when that person,
signed in with the address verified, opens Shop's account, orders or review pages.
What happens: The guest's contact email is taken as typed and never verified. `claimGuestPurchases` merges the guest
party into the account's party for every completed guest checkout of the store with that email. The account then owns
an order it did not place, and whatever `merge#Parties` moves with the guest party (its postal addresses would then
be offered as the account's saved addresses at a later checkout).
Evidence: `M/order/ShopCheckout.js:677` `const email = account ? ... : text(p.emailAddress).toLowerCase()`
Evidence: `M/party/ShopCustomer.js:124` `contactEmail: email` (the lookup of guest checkouts); `:135` `.name("mantle.party.DuplicateServices.merge#Parties")`
Not confirmed: what `merge#Parties` moves (contact mechanisms, payment methods) was not read. The guard found:
`anonymousGuest` (line 170) merges only a party that is the guest of exactly one cart with no account, relationship
or other role.
Suggested fix: Claim a guest order only when its email was confirmed from the order's own receipt link, or attach the
order to the account without merging the guest party's contact data.

### C5. Anonymous cart creation is limited per requester only  severity: Low  confidence: confirmed in code
Where: `M/order/ShopCart.js:155-190`
Reached by: anyone, `addCartItem` with no token on any site with a Shop mount.
What happens: Each call with no cart makes a `Party`, a `Person`, a `PartyRole`, an `OrderHeader` with its part and
item, and a `StoreCartAccess` row. The only limit is 30 a requester in ten minutes; there is no limit per site, as
Marketing's anonymous writes have (1,000 an hour). A caller with many addresses fills the party and order tables
until the cart expiry job (30 days for a guest) removes them.
Evidence: `M/order/ShopCart.js:156` `externalAccess().throttle("cart-create", limits.creates, ...)`; `:38` `creates: 30`
Evidence: `M/order/ShopCart.js:159` `guestPartyId = lib.call("create#mantle.party.Party", {partyTypeEnumId: "PtyPerson", disabled: "N"}).partyId`
Not confirmed: how the requester key treats an IPv6 prefix (`Account.js requesterKey`, slice 15); any edge or
`<rate-limit>` on the frontend route.
Suggested fix: Add a per-site hourly cap on cart creation, and make the guest party at checkout contact, not at the
first add.

### C6. A zero-total guest checkout mails any typed address  severity: Low  confidence: to check
Where: `M/order/ShopCheckout.js:677`, `:1174`
Reached by: anyone, on a store that offers a product at price zero or a code that discounts a cart to zero.
What happens: A total of zero or less skips the gateway and goes straight to placement. The order's receipt goes to
the typed, unverified contact email. The cost of each mail is then one cart (30 a requester in ten minutes).
Evidence: `M/order/ShopCheckout.js:1174` `if (due.compare(0) <= 0) {` then `statusId: "ScoPlacementPending", paymentId: null`
Not confirmed: whether a zero-price product is `available` in `offersOf`; which mails `place#Order` sends for a Shop
order and their own limits; no submit limit was seen in `submitCheckout`.
Suggested fix: Limit zero-total guest placements per site and address, or require a verified account when nothing is due.

### C7. Internal step and job services are `anonymous-all`  severity: Info  confidence: confirmed in code
Where: `M/order/ShopCheckoutServices.xml:167` (`run#Step`), `:181`, `:201`, `:216`; `M/order/ShopOperationsServices.xml:8-67`;
`M/product/ShopSubscriptionServices.xml:83`, `:98`; `M/product/StoreMerchandisingServices.xml:507`, `:548`;
`M/public/AccountHubServices.xml:84`, `:105`
Reached by: nothing in the PASS route table (none is in `ForumSchema.js`); only a caller inside the server.
What happens: These services check no caller. `ShopCheckoutServices.run#Step` with step `freeze` takes a checkout id
and a `returnKeyDigest` from its input; `remove#ReviewImageFile` deletes a file at a given location (only under the
reviews root, with no `..`, and only when no image row names it). They depend on `allow-remote="false"` and on there
being no route that calls a service by a name from the request.
Evidence: `M/order/ShopCheckoutServices.xml:167` `<service verb="run" noun="Step" transaction="cache" authenticate="anonymous-all" allow-remote="false" operation="shop.checkout.step">`
Evidence: `M/product/StoreMerchandisingServices.xml:548` `<service verb="remove" noun="ReviewImageFile" authenticate="anonymous-all" allow-remote="false">`
Not confirmed: every framework route that can call a service by name (the slice for service dispatch).
Suggested fix: Declare the steps `authenticate="false"` only where a job needs it and have each step refuse a call
that did not come from its own service (a marker in the context), as `PaymentAttempts.asAttempt` does for postings.

### C8. Shop search and catalog reads have no limit at the authority  severity: Low  confidence: to check
Where: `M/product/ShopCatalog.js:560-600`
Reached by: anyone, `searchShop` or `findProducts` with a `query`.
What happens: Each search reads every published product row of the store (up to 2,000 candidates), runs an index
query of 200 hits and matches names in memory. No `throttle` call exists in `ShopCatalog.js`. The query is at most
100 characters and its index syntax is escaped.
Evidence: `M/product/ShopCatalog.js:51` `queryLength: 100,`; `grep -n throttle M/product/ShopCatalog.js` finds nothing.
Not confirmed: a `<rate-limit>` or cache on the frontend's Search route (slice 14).
Suggested fix: Count searches against the requester, as cart and review writes are.

## D. Not settled

- Billing, Supplier, Support, Sites and Members, the Account hub, email preferences and one-click unsubscribe were not
  read by the main reviewer. Their `TOKEN_WRITES` operations and the downloads `getCaseFile`, `getReturnLabel`,
  `getSalesQuoteDocument` and `getSalesOrderDocument` are covered only by the appendices, whose items were not
  re-checked. A second pass starts by checking the three Medium items there (`BSS-C1`, `SITES-C1`, `SITES-C2`).
- The Sales and Marketing map text was checked only by the fork of Appendix 2 (about 22 statements of old lines
  175-195); old lines 187, 197 and 199 were checked by nobody.
- What `ec.user.singleUseCodeHash` is (algorithm, salt) was not read; every capability digest depends on it.
- `media().stage(file, "photo", "reviews")`: the review photo's size limit and whether its bytes are checked against
  the declared type were not read. The stored type is the declared one (`StoreReviews.js:530`).
- The theme renderer was read only in its module docs, limits and deny lists. The tokenizer checks in `markup.rs`,
  the CSS and URL origin rules, `svg.rs` and `compose.rs` were not read, nor the CSP of a Shop page in mr-pass.
- The Accept Hosted relay pages (`PaymentRelay`, `MethodRelay`, `PaymentResult` in mr-pass) and their CSP were not read.
  The authority side is settled: the return reads state only (A3).
- `get#SinglePaymentGatewayDetails` and the Authorize.Net adapter's reading of the provider's answer were not read.
- `finishPaymentMethodSetup` passes `input.setupReference` to the gateway's sync service with the account's party;
  whether the sync can attach another customer's profile was not traced (`M/party/ShopCustomer.js`, the sync service
  `AuthorizeNetServices.sync#CustomerProfile` not read).
- Shippo's `consumeWebhook` and what an HMAC remote with an empty `sharedSecret` does were not read.
- `checkoutOfReference` (`M/order/ShopCheckout.js:192`) does not count a lookup against the requester, unlike the cart
  and link lookups. The key is 40 random characters, so this is noted, not listed in C.

## E. For other slices

- Slice 14 (PASS frontend): the request log keeps `?key=` of `/Checkout/return` and `?r=` of `/Recover` (C2); check
  whether those pages replace the address and whether Search has a rate limit (C8).
- Slice 15 (front door): `ExternalAccess.throttle` and every Shop limit key on `Account.js requesterKey()`; a
  registered frontend supplies `visitorAddress`, so check how an IPv6 prefix and a forged address are treated.
- Framework resource slice: whether `ec.resource.getLocationReference` under a script restricts `file:` and absolute
  locations; `P/service/pass/Facade.js:125` and `:197` open a stored location with authorization off (C1).
- Framework service dispatch slice: confirm no route calls a service by a request-given name; the `anonymous-all`
  internal services of C7 rely on it.
- System message slice: the demo remotes `AuthorizeNetSandbox` and `ShippoSandbox` have an HMAC auth type and no
  `sharedSecret`; confirm an empty secret refuses every request for the HMAC types as it does for `SmatUrlToken`.
- Commerce/BOSS slice: who may write `ProductContent.contentLocation` and theme drafts (`COMMERCE_THEME_EDIT`).


# Appendix 1: Billing, Supplier and Support (fork part, item ids prefixed BSS-)

Written by a fork of this reviewer under the same brief, stopped early. Not re-checked by the main reviewer.

## Part: Slice 16 part: Billing, Supplier, Support (services behind PASS)

Paths below are under `runtime/components/addon/mr-mantle/service/mantle/` unless they start with `crates/`, `runtime/` or `mr-pass/`.

## BSS Read

Read whole: `account/PortalServices.xml`, `account/Portal.js`, `party/PortalMedia.js`, `order/SupplierPortal.js`,
`request/SupportPortal.js` (the PASS Support operations live here, not in `SupportCases.js`), `order/CustomerReturns.js`,
`order/CustomerOrders.js`, `party/ExternalAccess.js` (with the parent), the `create#IntakeRequest` body in
`request/RequestServices.xml:799-966`, the `ForumSchema.js` field lists and `PassRoutes.js` routes of the 35 operations.

Read in part: `account/Payables.js:186-290` (`attachStaged`, `portalBill`, `billCore`), `request/CaseFeedback.js:636-765,905-938`
(the two PASS operations and `execute`), `request/Knowledge.js:279-414` (`suggestions`, `publishedArticle`),
`request/Channels.js:266-312,660-765` (`senderOf`, `formTarget`, `formRequest`), `order/ReturnPolicies.js:50-122,810-905` (the
Support claim, `submit`), `order/OrderChanges.js:150-206,599-640,755-800` (claim, `save` start, `withdraw`),
`ledger/EntityLib.js:196-211` (`operation`), `mr-pass/screen/Billing/InvoicePay.xml:14-80`,
`crates/moqui-core/src/context/identity.rs:1-41`, `crates/moqui-host/src/http.rs:1591-1606`,
`runtime/components/base/framework/service/org/moqui/public/Account.js:55-71`.

Not reached: `request/SupportCases.js` (only its helpers as called), `request/SupportNotices.js` beyond `caseLink`,
`request/CaseTemplates.js` (`checkValues`), `mantle.account.PaymentServices` (`authorize#SinglePayment`,
`get#SinglePaymentGatewayDetails`, `capture#SinglePayment`), `PurchaseOrders.js asSupplier`, `OrderServices.record#Acknowledgement`,
`SourcingServices.store#SupplierQuote*`, `ReturnPolicies.js cancelReturn`, the mr-pass Supplier and Support screens, the BOSS
screens that serve the stored files (only `mr-boss/screen/Purchasing/Sourcing/QuoteDetail.xml:90-98` and
`mr-boss/service/ironstone/shared/RecordFilesServices.xml:474` were looked at), the scanner service, and the other
`anonymous-all` services of these files that PASS does not route (see D1).

## BSS A. Missing from the map

### BSS-A1. PASS external access capabilities (the bearer links of Billing, Supplier and Support)  [ANON]
Draft: Billing, Supplier and Support share one access check, `party/ExternalAccess.js` `check()`. A caller is a bearer token or a signed-in public account. A token is 48 random characters; only its digest (`ec.user.singleUseCodeHash`) is stored in `mantle.party.ExternalAccessCapability.tokenDigest`, and a lookup is by that digest for a text of 32 to 128 characters. A capability names one record type, one record ID, its scopes, the organization and the outside party; it lasts `validDays` (60 by default) or to `thruDate`, at most 366 days, and ends when revoked. `check()` refuses a token whose record type, record ID (when the request names one), scope or organization (the app mount's target) differs, and resolves the record again so a record that left its reachable statuses is refused. Record types and scopes: `Invoice` (`InvoicePay`), `Order` (`BillUpload`, `OrderAcknowledgement`), `Quote` (`QuoteResponse`), `RequestCategory` (`CaseIntake`, token only), `Request` (`CaseView`), `ReturnHeader` (`ReturnRma`), `FormInvitation` (`CaseFeedback`, `MarketingSurvey`), `SalesOrder` (`OrderView` and others). With no token the caller is a signed-in account: its own party when that party is the record's outside party, is not internal, works for no internal organization and has its current email address verified (`selfOf`, only for kinds marked `self`), or a contact grant (`ExternalAccessContact`) for the app, the organization and the record's outside party; a `Request` is further limited to a case the contact filed or reports unless the grant is an administrator's. Every token lookup first counts against the requester's limit, 100 in ten minutes under the key `access-token:` plus the requester key (`org.moqui.public.AccountServices.record#Attempt`); over it the answer is `Tarpit` (429). Every refusal is `NotFound`, and the envelope answers the fixed text for 404.
Evidence: `party/ExternalAccess.js:291` `const token = ec.user.randomString(48)`
Evidence: `party/ExternalAccess.js:298` `tokenDigest: ec.user.singleUseCodeHash(token),`
Evidence: `party/ExternalAccess.js:342` `const row = text.length >= 32 && text.length <= 128 ? one(C, {tokenDigest: tokenDigest(text)}) : null`
Evidence: `party/ExternalAccess.js:287` `const days = Math.min(Math.max(Number(p.validDays || 60), 1), 366)`
Evidence: `party/ExternalAccess.js:383-386` `row.recordType !== p.recordType || (p.recordId && row.recordId !== p.recordId) || !scopeList(row.scopes).includes(p.scope) || (p.organizationPartyId && row.organizationPartyId !== p.organizationPartyId)`
Evidence: `party/ExternalAccess.js:319,340` `const TOKEN_LOOKUPS = 100` / `throttle("access-token", TOKEN_LOOKUPS)`
Evidence: `party/ExternalAccess.js:330` `.parameters({input: {key: scope + ":" + account().requesterKey(), limit, windowMillis: 600000}})`
Evidence: `party/ExternalAccess.js:407,410` `if (kind.self && selfOf(record.partyId))` / `if (!held.length || (kind.contactAllows && !kind.contactAllows(p.recordId, held))) unavailable()`
Evidence: `party/ExternalAccess.js:372` `return ec.resource.script(".../public/ConfirmedAddress.js").verified(account.userId)`
Evidence: `party/ExternalAccess.js:28,43,56,69,71,88,116,136` the `scopes:` lists and `partyless: true`
Goes in: PASS applications, before the per-app paragraphs (beside old lines 175-199).

### BSS-A2. PASS Billing: invoices and their payment  [ANON]
Draft: PASS Billing (`mantle.account.PortalServices` `find#Invoices`, `get#Invoice`, `issue#InvoiceAccess`, `start#InvoicePayment`, `get#PaymentResult`, all `allow-remote="false"`, `authenticate="anonymous-all"`, reached as the PASS operations `findInvoices`, `getInvoice`, `issueInvoiceAccess`, `startInvoicePayment` and `getPaymentResult`; `account/Portal.js`). Each finds the organization from the published site's `billing` mount. `getInvoice` and `startInvoicePayment` take an `InvoicePay` token of an issued invoice of that organization, or a signed-in account that is the invoice's customer (self) or a Billing contact of it; an invoice ID beside a token must be the token's. `findInvoices` needs a sign-in and lists at most 50 issued invoices from that organization to the account's contact parties and its own verified party. `issueInvoiceAccess` from a page answers only a Billing contact (never a token or the self relationship): it revokes the contact-issued links of the invoice and makes a new `InvoicePay` link for 120 days, whose token is answered once. `startInvoicePayment` is a bearer write (`TOKEN_WRITES`): it needs `confirm` and an `operationId` of 8 to 40 characters, takes the amount from the invoice's stored unpaid total and the gateway from `PartyAcctgPreference.invoicePayGatewayConfigId` (enabled for the organization), never from the request; a repeat of the operation answers the first attempt and a pending attempt is resumed. It makes a `Payment` and a `PortalPaymentAttempt` (purpose `PapInvoice`) with a 40-character return key whose digest alone is kept, and gives the gateway the return address `/InvoicePay/return?attemptId=…&key=…` on the site's canonical host. `getPaymentResult` answers the attempt's state and the invoice for the invoice's token or contact, or for the return key: the key reads only its attempt, on the site it was started from, while the invoice is still issued, and until a day after the attempt settled. The outcome is read from the gateway (`get#SinglePaymentGatewayDetails`) under the payment's lock and an authorized payment is captured there; nothing the browser returns is read. `getInvoice` and `getPaymentResult` (both GET) make that gateway lookup and capture for a pending attempt. A pending attempt with no gateway reference and no hosted page after five minutes, or older than seven days, is cancelled. The job `resolve#PortalPayments` does the same for unsettled invoice attempts. Answers are projections: the invoice's number, party names, dates, line descriptions, quantities and amounts, totals, and the attempt's state, amount and a redirect address only when it starts with `https://` or one `/`. The mr-pass page keeps the link's token for the return in the session attribute `passPayToken.<attemptId>`.
Evidence: `account/PortalServices.xml:65` `<service verb="start" noun="InvoicePayment" authenticate="anonymous-all" allow-remote="false">`
Evidence: `account/Portal.js:32-37` `if (!site || site.state !== "published") unavailable()` / `if (!mount?.targetId) unavailable()`
Evidence: `account/Portal.js:129` `return access.check({token: p.token, scope: "InvoicePay", recordType: "Invoice", recordId, organizationPartyId})`
Evidence: `account/Portal.js:210` `if (!ec.user.userId) fail("AuthenticationRequired", "Sign in to see your invoices")`
Evidence: `account/Portal.js:249` `if (checkInvoice(p).via !== "contact") unavailable()`
Evidence: `account/Portal.js:258` `access.create({recordType: "Invoice", recordId: p.invoiceId, scopes: "InvoicePay", validDays: 120, issuerKind})`
Evidence: `account/Portal.js:279,288` `const due = lib.totals(invoice).unpaidTotal` / `amount: money(due, invoice.currencyUomId),`
Evidence: `account/Portal.js:294,303` `const returnKey = ec.user.randomString(40)` / `returnKeyDigest: ec.user.singleUseCodeHash(returnKey),`
Evidence: `account/Portal.js:339` `"/InvoicePay/return?attemptId=" + encodeURIComponent(paymentId) + "&key=" + encodeURIComponent(begun.returnKey)`
Evidence: `account/Portal.js:375-378` `row.siteId !== p.siteId || row.returnKeyDigest !== ec.user.singleUseCodeHash(String(p.returnKey)) || record?.organizationPartyId !== organizationPartyId || settledLongAgo`
Evidence: `account/Portal.js:177,182-183` `call("mantle.account.PaymentServices.get#SinglePaymentGatewayDetails", {paymentId})` / `if (one(P, {paymentId}).statusId === "PmntAuthorized") call("mantle.account.PaymentServices.capture#SinglePayment", …)`
Evidence: `account/Portal.js:147-148` `const STARTING_MS = 5 * 60000, ABANDONED_MS = 7 * 86400000`
Evidence: `account/Portal.js:123` `redirectUrl: redirectUrl && /^(https:\/\/|\/(?!\/))/.test(redirectUrl) ? redirectUrl : null,`
Evidence: `mr-pass/screen/Billing/InvoicePay.xml:26,40` `if(token)ec.web.sessionAttributes['passPayToken.'+attemptId]=token` / `const token=attemptId ? ec.web.sessionAttributes['passPayToken.'+attemptId] || null : null`
Evidence: `script/PassRoutes.js` `['GET', 'billing/invoice', 'getInvoice']`, `['GET', 'billing/payments/{attemptId}', 'getPaymentResult']`
Goes in: PASS applications, a new "PASS Billing" paragraph.

### BSS-A3. PASS Supplier: quotes, purchase orders, delivery reports and bills  [ANON]
Draft: PASS Supplier (`mantle.order.SupplierPortalServices` `get#SupplierHome`, `get#QuoteInvitation`, `save#QuoteResponse`, `submit#QuoteResponse`, `get#PublishedPurchaseOrder`, `acknowledge#PurchaseOrder`, `report#DropShipDelivery`, and `mantle.account.PortalServices` `get#Submission`, `submit#SupplierBill`; all `allow-remote="false"`, `authenticate="anonymous-all"`; `order/SupplierPortal.js`, `account/Portal.js`). Each finds the organization from the published site's `supplier` mount. The caller is a link's token or a signed-in Supplier contact of the order's supplier: a `Quote` token with `QuoteResponse` for a purchase order in `OrderRequested` or `OrderProposed`; an `Order` token with `OrderAcknowledgement` or `BillUpload` for a purchase order past those statuses and not rejected or cancelled. `send#QuoteRequest` mails the quote's link (60 days) and `send#PurchaseOrder` the order's link with both order scopes, bound to the order's revision (366 days); a status leaving the quote statuses, a cancel or a rejection revokes them (`revoke#OrderCapabilities`, `authenticate="false"`, an EECA's service that checks the order's own status). A signed-in contact does not see a requested quote before its RFQ was sent or a link was made. The five writes are bearer writes (`TOKEN_WRITES`). The four of `SupplierPortal.js` count against a per-requester limit of 60 posts in ten minutes (`supplier-post:`); `submitSupplierBill` has only the token lookup's limit. `submitQuoteResponse`, `acknowledgePurchaseOrder`, `reportDropShipDelivery` and `submitSupplierBill` need an `operationId`; a repeat answers the first receipt. A quote response takes only each line's price, promised date and item code (for lines of the supplier's part), the supplier's reference, validity, delivery date and a note of 1,000 characters, and is written through `store#SupplierQuoteItem` and `store#SupplierQuote` on the supplier's claim of that one order. An acknowledgement is refused for a link of an earlier revision (`SupersededRevision`) and changes no quantity or price. A delivery report is kept as `OrderContent` for the buyer to confirm and each quantity is at most the line's open remainder. `get#PublishedPurchaseOrder` answers a superseded link only that the order was revised, and while a revision waits for approval it answers the order as last sent. `submitSupplierBill` takes a bill number (60 characters), an optional date and amount and one file, and makes an incoming draft invoice through `Payables.js portalBill` with the organization and supplier taken from the capability; it approves nothing; a repeat of the bill number answers the first submission. Files (a bill, a quote, an acknowledgement) go through `party/PortalMedia.js stage`: at most 10,485,760 bytes, a declared type of `application/pdf`, `image/png` or `image/jpeg` that the leading bytes confirm, staged under `pass_media_root/bills` or `/supplier` with a random name, scanned by `pass_scanner_service` and refused unless it answers clean; with no scanner or media root the upload is `Unavailable`. A kept file's name is the upload's base name reduced to `[A-Za-z0-9_ -]` (90 characters) plus the sniffed type's extension, under `mantle.content.large.root` or `dbresource://mantle/content` at `/invoice/{invoiceId}/content_{id}/` or `/order/{orderId}/content_{id}/`. No PASS operation serves these files back; BOSS readers reach them as `InvoiceContent` and `OrderContent`. Each response notifies the organization's buyers on the topic `PurchaseSupplierResponse`.
Evidence: `order/SupplierPortalServices.xml:58` `<service verb="submit" noun="QuoteResponse" authenticate="anonymous-all" allow-remote="false">`; `:125` `<service verb="revoke" noun="OrderCapabilities" authenticate="false" allow-remote="false">`
Evidence: `order/SupplierPortal.js:150-156` `access.check({token: p.token, scope: "QuoteResponse", recordType: "Quote", recordId: p.orderId, organizationPartyId})`
Evidence: `order/SupplierPortal.js:162-168` `access.check({token: p.token, scope: "OrderAcknowledgement", recordType: "Order", recordId: p.orderId, organizationPartyId})`
Evidence: `account/Portal.js:428` `return access.check({token: p.token, scope: "BillUpload", recordType: "Order", recordId: p.orderId, organizationPartyId})`
Evidence: `party/ExternalAccess.js:10,12` `const closedOrder = ["OrderOpen", "OrderRequested", "OrderProposed", "OrderRejected", "OrderCancelled"]` / `const quoteStatuses = ["OrderRequested", "OrderProposed"]`
Evidence: `order/SupplierPortal.js:44-47` `const QUOTE_LINK_DAYS = 60, ORDER_LINK_DAYS = 366` / `const POST_LIMIT = 60`
Evidence: `order/SupplierPortal.js:322-327` `scopes: "OrderAcknowledgement,BillUpload", recordRevision: revision, validDays: ORDER_LINK_DAYS`
Evidence: `order/SupplierPortal.js:157` `if (checked.via === "contact" && !quoteSent(one(ORDER, {orderId: checked.recordId}))) unavailable()`
Evidence: `order/SupplierPortal.js:185` `if (checked.recordRevision != null && Number(checked.recordRevision) < revision)`
Evidence: `order/SupplierPortal.js:659,687` `if (!seq || !items[seq]) fail("Unprocessable", …)` / `note: text(p.note)?.slice(0, 1000) || null,`
Evidence: `order/SupplierPortal.js:1091` `if (quantity.compare(open) > 0)`
Evidence: `order/SupplierPortal.js:364-365` `const statusId = one(ORDER, {orderId: p.orderId})?.statusId` / `if (!statusId || statusId !== p.statusId) return {revokedCount: 0}`
Evidence: `account/Portal.js:490,516` `const scope = {organizationPartyId: checked.organizationPartyId, supplierPartyId: checked.partyId}` / `.execute("portalBill", {...scope, …`
Evidence: `party/PortalMedia.js:12,18` `const types = ["application/pdf", "image/png", "image/jpeg"]` / `const maxBytes = 10485760`
Evidence: `party/PortalMedia.js:39-40` `if (!scanner || !root) fail("Unavailable", "Files cannot be received now")` / `const location = String(root).replace(/\/$/, "") + "/" + folder + "/" + ec.user.randomString(32)`
Evidence: `party/PortalMedia.js:48,56` `if (!kind || kind.type !== type) refuse(…)` / `if (!clean) refuse("The file could not be accepted; send another copy")`
Evidence: `party/PortalMedia.js:58-62` `.replace(/[^a-zA-Z0-9_ -]/g, "_").slice(0, 90)` / `filename: base + "." + kind.extension`
Evidence: `account/Payables.js:210` `const contentLocation = root + "/invoice/" + invoiceId + "/content_" + out.invoiceContentId + "/" + filename`
Evidence: `order/SupplierPortal.js:280` `const location = root + "/order/" + orderId + "/content_" + id + "/" + staged.filename`
Goes in: PASS applications, a new "PASS Supplier" paragraph.

### BSS-A4. PASS Support: help, cases and their files  [ANON]
Draft: PASS Support's cases (`mantle.request.SupportCaseServices` `get#SupportHome`, `find#CustomerCases`, `get#CaseIntake`, `create#CustomerCase`, `get#CustomerCase`, `reply#CustomerCase`, `request#CaseReopen`, `cancel#CustomerCase`, `get#CaseFile`; `mantle.request.KnowledgeServices` `get#CustomerArticle`, `rate#Article`; all `allow-remote="false"`, `authenticate="anonymous-all"`; `request/SupportPortal.js`). Each finds the organization from the published site's `support` mount, an internal organization with a service policy. `getSupportHome` and `getCustomerArticle` need no caller: an anonymous reader gets published, unrestricted wiki pages of the mount's knowledge sources with the public audience (`SkaPublic`), a signed-in customer also the customer audience; a `query` (200 characters) searches page paths. An article's body is the published version through `StringUtilities.cleanHtml`. `rateArticle` is an anonymous write (`TOKEN_WRITES`): helpful or not and a comment of 2,000 characters, kept once per `token` value and page (the digest of the two), limited to 30 in ten minutes a requester; the service does not check that it issued the value. A case is reached by a `CaseView` token of a `Request` with a `CaseProfile`, or by a signed-in account that is the case's customer (self) or its contact (its own cases, or all with an administrator grant); with neither the answer is `AuthenticationRequired`. The `CaseView` link authorizes `replyCustomerCase`, `requestCaseReopen`, `cancelCustomerCase` (all `TOKEN_WRITES`) and `getCaseFile`. The case view is a projection: the customer label of the status, outward messages only (no note, internal message, status update, internal-purpose event, or unsent staff mail; HTML bodies cleaned and stripped to text), files of the type `RqCntCustomerShared`, customer-audience template values, and links to the customer's own orders and returns. A reply is text of at most 20,000 characters with tags stripped and one optional file while the case is open. `cancelCustomerCase` needs the revision the page showed. `createCustomerCase` (`TOKEN_WRITES`) has three callers: a queue's `CaseIntake` token (the public form: name, email, subject, description, a honeypot `website`; filed through `mantle.request.RequestServices.create#IntakeRequest` with the queue's hourly limit, 30 by default, and 5 an hour an address; the typed address is not verified, a case is made only when it is a served customer's or its contact's, any other sender is held for review or ignored by the unknown-sender rule, and the answer is the same receipt naming no case); a guest's order link (`orderToken`, the `SalesOrder` kind's `OrderView`), for that order only; or a signed-in account for a customer it acts for, in a queue and type the mount offers. Every post first counts against a per-requester limit of 30 in ten minutes (`support-case:`, `support-reply:`). Files go through `PortalMedia.js` (PDF, PNG or JPEG by leading bytes, 10 MiB, scanned, staged under `pass_media_root/support`) and are kept under the content root at `/request/{requestId}/content_{id}/`. `getCaseFile` (in `DOWNLOADS`) answers the stored `contentLocation` of a `RequestContent` row whose `requestId` is the checked case and whose type is `RqCntCustomerShared`; the request's `fileId` only selects the row. Its content type is by file name (`application/pdf`, `image/png`, `image/jpeg`, `text/plain`, else `application/octet-stream`) and the authority marks it an attachment.
Evidence: `request/SupportCaseServices.xml:1177` `<service verb="create" noun="CustomerCase" authenticate="anonymous-all" allow-remote="false">`
Evidence: `request/SupportPortal.js:134` `if (!mount?.targetId || !cases.isInternal(mount.targetId) || !cases.policyOf(mount.targetId)) unavailable()`
Evidence: `request/SupportPortal.js:376` `const audiences = customer ? knowledge().customerAudiences : ["SkaPublic"]`
Evidence: `request/Knowledge.js:408` `body: StringUtilities.cleanHtml(out.pageText || ""),`
Evidence: `request/SupportPortal.js:473,475-479` `throttle("article-rating", RATE_LIMIT)` / `const nonce = String(p.token || "")` … `const nonceDigest = ec.user.singleUseCodeHash(nonce + ":" + article.wikiPageId)`
Evidence: `request/SupportPortal.js:226-232` `if (!p.token && !ec.user.userId) signInRequired()` / `scope: "CaseView", recordType: "Request", recordId: p.requestId || null,`
Evidence: `request/SupportPortal.js:46,257-270` `const internalTypes = ["Comment", "Message", "StatusUpdate"]` … `if (mail && mail.statusId !== "ES_SENT") continue`
Evidence: `request/SupportPortal.js:280` `body: html ? plain(StringUtilities.cleanHtml(event.body || "")) : String(event.body || "")`
Evidence: `request/SupportPortal.js:949-951` `const body = text(plain(p.body))` / `if (body.length > 20000) fail("Unprocessable", "Your message is too long")`
Evidence: `request/SupportPortal.js:1021` `requireRevision(p, cases.revisionOf(theCase.requestId), "request")`
Evidence: `request/SupportPortal.js:760-761` `if (!blank(p.token)) return intakeCase(p, organizationPartyId, key, staged)` / `return contactCase(p, organizationPartyId, key, staged)`
Evidence: `request/SupportPortal.js:151-157` `access().check({token: String(p.orderToken), scope: "OrderView", recordType: "SalesOrder", organizationPartyId})` / `if (!blank(p.orderId) && String(p.orderId) !== checked.recordId) unavailable()`
Evidence: `request/SupportPortal.js:167` `if (!ec.user.userId) signInRequired()`
Evidence: `request/Channels.js:43-44,694` `const formHourlyLimit = 30` / `const addressHourlyLimit = 5` / `checked = externalAccess().check({recordType: "RequestCategory", scope: intakeScope, token})`
Evidence: `request/RequestServices.xml:848-852` `if (website != null && String(website).trim() !== '') { … received = true; return }`
Evidence: `request/Channels.js:755` `customerPartyId: isCase ? sender.customerPartyId : null,`
Evidence: `request/SupportPortal.js:47,108-117` `const POST_LIMIT = 30, RATE_LIMIT = 30` / `key: kind + ":" + key, limit, windowMillis: 600000`
Evidence: `request/SupportPortal.js:740` `media().contentRoot() + "/request/" + requestId + "/content_" + content.requestContentId + "/" + staged.filename`
Evidence: `request/SupportPortal.js:1037-1040` `const row = blank(p.fileId) ? null : one(CONTENT, {requestContentId: p.fileId})` / `if (!row || row.requestId !== theCase.requestId || row.contentTypeEnumId !== SHARED || !row.contentLocation) unavailable()` / `return {file: {mimeType: media().typeOf(filename), filename}, location: row.contentLocation}`
Evidence: `party/PortalMedia.js:88-95` `typeOf` (`.pdf`, `.png`, `.jpg`/`.jpeg`, `.txt`, else `application/octet-stream`)
Evidence: `script/PassAuthority.js:461-464` `disposition: file.variant === 'thumbnail' || file.inline === true ? 'inline' : 'attachment',`
Goes in: PASS applications, a new "PASS Support" paragraph.

### BSS-A5. PASS Support: returns, order cancellation and case feedback  [ANON]
Draft: PASS Support's returns (`mantle.order.ReturnPolicyServices` `find#CustomerReturns`, `get#ReturnableOrder`, `request#CustomerReturn`, `get#CustomerReturn`, `add#ReturnEvidence`, `withdraw#CustomerReturn`, `get#ReturnLabel`; `order/CustomerReturns.js`), order cancellation (`mantle.order.OrderChangeServices` `request#CustomerCancel`, `get#CustomerCancel`, `withdraw#CustomerCancel`; `order/CustomerOrders.js`) and case feedback (`mantle.request.CaseFeedbackServices` `get#Invitation`, `submit#CaseFeedback`; `request/CaseFeedback.js`), all `allow-remote="false"`, `authenticate="anonymous-all"`, each under the published site's `support` mount. A return is reached by its RMA link (a `ReturnHeader` token with `ReturnRma`, for a customer return of the organization that is not cancelled) or by a signed-in account acting for its customer; an agent's draft (`ReturnCreated`) is never shown. The RMA link authorizes `addReturnEvidence` and `withdrawCustomerReturn` (`TOKEN_WRITES`) and `getReturnLabel`. `getReturnableOrder`, `requestCustomerReturn` and `requestOrderCancel` (`TOKEN_WRITES`) take a guest's order link (`orderToken`, `OrderView`) for its one order, or a signed-in account for an order whose every part is sold by the organization to a customer it acts for. A return request takes only order lines the policy marks returnable now (self-service, within the window, at most the eligible quantity), a customer-visible reason and one of the policy's remedies, and is filed through `ReturnPolicies.js submit` on a claim for that customer; the facility, policy and window are the server's. A cancel request takes lines up to their open remainder and `consent`, is filed as an `OckCancel` order change, and applies at once only when the organization's service policy has `customerImmediateCancel` and the order is unapproved with nothing reserved, picked, shipped or invoiced. `getOrderCancelRequest` and `withdrawOrderCancel` need a sign-in; only the filer withdraws. A withdrawal of a return needs the revision shown and no physical or financial effect. Writes count against per-requester limits of 30 in ten minutes (`support-return:`, `support-cancel:`). Evidence files go through `PortalMedia.js` and are kept at `/return/{returnId}/content_{id}/`; no operation serves them back. `getReturnLabel` (a GET in `DOWNLOADS`) answers, for a return in `ReturnApproved` or `ReturnShipped`, a `ReturnContent` row of the label type on that return, which it makes on first use from the route segment's label image; the location is the row's, the type `application/pdf`, the name `return-label-{returnId}.pdf`. Case feedback is reached only by a `FormInvitation` token with `CaseFeedback`; `submitCaseFeedback` (`TOKEN_WRITES`, 30 posts in ten minutes a requester) checks the values against the form's customer fields, keeps one `FormResponse` under the invitation's lock, and a repeat answers the first receipt; the page reads the form, the organization's and the customer's names, never the case.
Evidence: `order/ReturnPolicyServices.xml:533` `<service verb="request" noun="CustomerReturn" authenticate="anonymous-all" allow-remote="false">`; `order/OrderChangeServices.xml:311` `<service verb="request" noun="CustomerCancel" authenticate="anonymous-all" allow-remote="false">`
Evidence: `order/CustomerReturns.js:62-72` `if (!p.token && !ec.user.userId) s.signInRequired()` / `scope: "ReturnRma", recordType: "ReturnHeader",` / `if (!header || header.statusId === "ReturnCreated") s.unavailable()`
Evidence: `order/CustomerReturns.js:232,287` `const asked = s.askers(p, organizationPartyId)`
Evidence: `order/CustomerOrders.js:56-61` `!parts.every(part => part.vendorPartyId === organizationPartyId && part.customerPartyId === customer.partyId)` → `portal().unavailable()`
Evidence: `order/CustomerReturns.js:312-321` `if (!row || !row.returnable) s.fail(…)` / `if (quantity > row.eligible)` / `if (!row.remedies.some(r => r.returnResponseEnumId === remedy))`
Evidence: `order/CustomerOrders.js:146` `if (!row || !(quantity > 0) || quantity > row.open)`
Evidence: `order/OrderChanges.js:765-766` `if (policy?.customerImmediateCancel !== "Y") return false` / `if (ch.kind !== "OckCancel" || !["OrderOpen", "OrderPlaced"].includes(ch.so.order.statusId)) return false`
Evidence: `order/CustomerOrders.js:174,186` `if (!ec.user.userId) s.signInRequired()`; `order/OrderChanges.js:787` `if (!ch.own && !has(approvePermission(ch.kind)))`
Evidence: `order/CustomerReturns.js:448-449` `s.requireRevision(p, policies.revisionOf(header.returnId), "return")` / `|| policies.effectsOf(header.returnId).length)`
Evidence: `order/CustomerReturns.js:472,476-477,500-503` `if (!["ReturnApproved", "ReturnShipped"].includes(theReturn.header.statusId)) s.unavailable()` / `row.contentTypeEnumId === LABEL && String(row.description || "") === key && row.contentLocation` / `file: {mimeType: "application/pdf", filename: "return-label-" + theReturn.returnId + ".pdf"}, location: kept.contentLocation`
Evidence: `request/CaseFeedback.js:661-662` `if (blank(p.token)) unavailable()` / `externalAccess().check({token: p.token, scope: SCOPE, recordType: RECORD_TYPE, organizationPartyId})`
Evidence: `request/CaseFeedback.js:737-739` (file lines) `const invitation = find(INVITATION, {invitationId: found.invitationId}).forUpdate(true).one()` / `if (invitation.formResponseId) return {receipt: receiptOf(invitation), alreadyApplied: true}`
Goes in: PASS applications, after "PASS Support".

## BSS B. Stale or wrong in the map

None in this part: the old map has no text on Billing, Supplier or Support (`grep -c -F` is 0 for `SupportCase`, `SupplierPortal`, `startInvoicePayment`, `getCaseFile`, `PortalServices.start`).

## BSS C. Suspected weaknesses

### BSS-C1. `createCustomerCase` leaves the staged upload on disk when the operation is a repeat  severity: Medium  confidence: confirmed in code
Where: `request/SupportPortal.js:758-765`, `:775`, `:833`
Reached by: anonymous, through a registered PASS frontend, with a queue's public form token (`CaseIntake`, the public NewCustomerCase link); also any signed-in customer account. Request: `createCustomerCase` (POST `support/cases`) with a `file`, repeating one `operationId` with the same name and email.
What happens: the file is staged and scanned before the operation key is looked up. When the key was used before with the same request hash (the hash does not include the file), `intakeCase` and `contactCase` return the first result and nothing removes the staged file; the `catch` in `createCustomerCase` unstages only on an error. Each repeat leaves up to 10 MiB under `pass_media_root/support`, 30 times in ten minutes per requester address, with no further limit (the form's hourly and address limits are in `create#IntakeRequest`, which a repeat never reaches).
Evidence: `:758` `const staged = media().stageGiven(p.file, "file", "support")`; `:759-765` `try { if (!blank(p.token)) return intakeCase(…); return contactCase(…) } catch (error) { media().unstage(staged); throw error }`; `:770-775` `const operation = lib.operation({operationKey: key}, "SupportCaseIntake", organizationPartyId, {token: …, name: p.requestName, email: p.emailAddress})` / `if (operation.old) return lib.previous(operation)`; `:833` `if (operation.old) return lib.previous(operation)`
Not confirmed: a job that sweeps `pass_media_root/support` (none found by `grep -rn pass_media_root` in mr-mantle and `crates/`); the scanner must pass the file (a valid image passes the sniff).
Suggested fix: look the operation up before staging, or unstage in a `finally` whenever the file was not kept.

### BSS-C2. `createCustomerCase` stages and scans the upload before it checks who asks  severity: Low  confidence: confirmed in code
Where: `request/SupportPortal.js:751-761`
Reached by: anonymous through a registered PASS frontend, no token and no sign-in; `createCustomerCase` with a subject, a description and a `file`.
What happens: after the per-requester throttle and the site check, the service writes the file (up to 10 MiB) under `pass_media_root/support`, reads it whole to sniff it and calls `pass_scanner_service`, and only then checks the token or the sign-in (`intakeCase` / `askers`). A caller with no credential costs the server a write and a scan per request, 30 in ten minutes per address. The other upload operations check first (`replyCustomerCase` `:947` then `:959`; `addReturnEvidence` `CustomerReturns.js:416` then `:427`; `submitSupplierBill` `Portal.js:486` then `:511`).
Evidence: `:751-752` `throttle("support-case")` / `const organizationPartyId = served(p.siteId)`; `:758` `const staged = media().stageGiven(p.file, "file", "support")`; `:760-761` the credential check is inside `intakeCase` (`:768-769`) and `contactCase` (`:806`); `party/PortalMedia.js:24` `head = Array.from(stream.readAllBytes().slice(0, 8))`
Not confirmed: whether the frontend (slice 14) refuses the post earlier for a visitor with no token.
Suggested fix: resolve the form token or the asker before `stageGiven`.

### BSS-C3. A guest's order link (`OrderView`, a read scope) authorizes cancel, return and case writes  severity: Low  confidence: confirmed in code
Where: `request/SupportPortal.js:149-166` (`askers`), `order/CustomerOrders.js:133-162`, `order/CustomerReturns.js:287-341`, `request/SupportPortal.js:806-809`
Reached by: anyone holding an order's `OrderView` link token (in the order confirmation mail; a storeless Sales confirmation's link lasts a year, old map line 177), with no sign-in: `requestOrderCancel`, `requestCustomerReturn`, `createCustomerCase` with `orderToken`.
What happens: the only scope checked is `OrderView`. The holder can file a cancellation of the order's open lines, which applies at once when the organization's service policy sets `customerImmediateCancel` (off by default, per the comment at `OrderChanges.js:761`), request a return with a chosen remedy, and open cases in the customer's name. The comments record this as intended (Shop P6, F27); it is listed because the link is mailed, long-lived and described elsewhere as a view link.
Evidence: `SupportPortal.js:151-155` `access().check({token: String(p.orderToken), scope: "OrderView", recordType: "SalesOrder", organizationPartyId})`; `CustomerOrders.js:151-161` `asCustomer({organizationPartyId, customerPartyId: customer.partyId}, () => changes().execute("save", {orderId: order.orderId, orderChangeKindEnumId: "OckCancel", …`; `CustomerOrders.js:165-166` `stateText: L(saved.immediate ? "Cancelled" : "Cancellation requested"), immediate: !!saved.immediate`
Not confirmed: how `save` decides `immediate` between `OrderChanges.js:640-755` (not read); the capability's issue and lifetime for a store order (slice 16 Shop part).
Suggested fix: give the cancel and return writes a scope of their own (or require a sign-in when `customerImmediateCancel` is on), and state in the map that an order link is a write credential.

### BSS-C4. The BillUpload page shows the purchase order's current total to a superseded or not-yet-sent revision's link  severity: Low  confidence: confirmed in code
Where: `account/Portal.js:426-438`, `:467-475`
Reached by: a supplier holding a purchase order link (scopes `OrderAcknowledgement,BillUpload`) of an earlier revision, or any link while a revision waits for approval; `getSubmission` (GET `supplier/order`).
What happens: `SupplierPortal.js` answers a superseded link nothing of the new revision and, while a revision waits for approval, the order as last sent. `Portal.js` `checkOrder` checks only the `BillUpload` scope, with no revision test, and `orderView` answers the live `orderName` and `grandTotal`. The supplier reads the total of a revision the buyer has not sent.
Evidence: `Portal.js:428` `return access.check({token: p.token, scope: "BillUpload", recordType: "Order", recordId: p.orderId, organizationPartyId})`; `Portal.js:436` `totalText: order.grandTotal == null ? null : moneyText(order.grandTotal, order.currencyUomId),`; contrast `SupplierPortal.js:956-969` (`superseded` answer) and `:915` `totalText: moneyText(sent ? sentTotal : order.grandTotal, currency),`
Not confirmed: whether the mr-pass BillUpload page shows `totalText` (the operation answers it either way).
Suggested fix: build the bill page's order summary from `SupplierPortal.js` `sentStateOf`, or drop the total for a link below the supplier's revision.

### BSS-C5. `rateArticle`'s "nonce" is any text the client sends  severity: Low  confidence: confirmed in code
Where: `request/SupportPortal.js:466`, `:472-503`
Reached by: anonymous through a registered PASS frontend; `rateArticle` (POST `support/article/rating`) for a public article.
What happens: `getCustomerArticle` answers a random `nonce` but stores nothing. `rateArticle` accepts any `token` of 24 to 64 characters and dedupes only on the digest of that value and the page, so one visitor records as many ratings and 2,000-character comments as the per-requester limit allows (30 in ten minutes per address), with no limit per site or per article. The ratings feed the knowledge review (`ArticleFeedback`, source `AfsCustomer`).
Evidence: `:466` `nonce: ec.user.randomString(32),`; `:475-479` `const nonce = String(p.token || "")` / `if (!/^[A-Za-z0-9_-]{24,64}$/.test(nonce)) fail(…)` / `const nonceDigest = ec.user.singleUseCodeHash(nonce + ":" + article.wikiPageId)` / `const earlier = one(FEEDBACK, {nonceDigest})`
Not confirmed: how the review weighs anonymous ratings (`Knowledge.js reviewFeedback` not read).
Suggested fix: sign the nonce (MAC over page, site and an expiry) or keep issued nonces, and add a per-site hourly limit as Marketing's anonymous writes have.

### BSS-C6. Billing's and the bill upload's writes have no post limit; a signed-in contact has none at all  severity: Low  confidence: confirmed in code
Where: `account/Portal.js:309-360` (`startInvoicePayment`), `:485-554` (`submitSupplierBill`), `:195-206` (`getInvoice`)
Reached by: a signed-in Supplier or Billing contact (no token, so no `access-token` lookup is counted), or a link holder within 100 lookups in ten minutes.
What happens: `SupplierPortal.js` and `SupportPortal.js` count every post against a per-requester limit; `Portal.js` has no such call. A contact can submit any number of bills, each a new bill number with a 10 MiB file, each making an incoming draft invoice and stored content for AP to review. Each `getInvoice` and `getPaymentResult` with a pending attempt calls the payment gateway.
Evidence: `Portal.js:485-487` `function submitSupplierBill(p) { const checked = checkOrder(p); const key = operationId(p)` (no throttle follows); `party/ExternalAccess.js:377-379` the throttle is reached only `if (p.token)` through `tokenCapability`; contrast `SupplierPortal.js:978` `throttle()` and `SupportPortal.js:945` `throttle("support-reply")`
Not confirmed: a frontend or edge rate limit on these routes (slices 14, 15).
Suggested fix: call the shared post throttle in `startInvoicePayment`, `submitSupplierBill` and `issueInvoiceAccess`, and cap open submissions per order.

### BSS-C7. The invoice payment's return key rides in URL parameters the request log does not redact  severity: Low  confidence: confirmed in code
Where: `account/Portal.js:336-340`, `:364-382`; `mr-pass/screen/Billing/InvoicePay.xml:39-43`; `crates/moqui-core/src/context/identity.rs:24-41`
Reached by: a reader of the frontend's or the authority's request log or traces, or of the gateway's records; then `getPaymentResult` with `attemptId` and `returnKey`.
What happens: the return address is `/InvoicePay/return?attemptId=…&key=…` and the page redirects to `?attemptId=…&key=…`; the authority's operation field is `returnKey` on a GET route. The log's secret-name rule redacts names containing `token` or ending `_key`, `-key`, `.key`; `key` and `returnKey` match neither, so `url.query` keeps the value. The key reads the attempt and the invoice (party names, lines, totals) while the attempt is pending (up to seven days) and for a day after it settles. The key lookup is not counted against any limit and compares digests with `!==`; at 40 random characters that is not a practical guess.
Evidence: `Portal.js:339` `"/InvoicePay/return?attemptId=" + encodeURIComponent(paymentId) + "&key=" + encodeURIComponent(begun.returnKey)`; `InvoicePay.xml:42-43` `ec.web.response.sendRedirect(base+'?attemptId='+encodeURIComponent(attemptId)+(key?'&key='+encodeURIComponent(key):'')+…`; `identity.rs:37-40` `SECRET_NAME_PARTS.iter().any(|part| lower.contains(part)) || ["_key", "-key", ".key", "loginkey"].iter().any(|end| lower.ends_with(end))`; `crates/moqui-host/src/http.rs:1398` `span.set_attribute("url.query", Value::string(redacted_query(&query, &token_routes)));`; `Portal.js:363,382` `const RETURN_READ_MS = 86400000` / `return {attempt: attemptView(refresh(row.paymentId)), invoice: invoiceView(row.invoiceId)}`
Not confirmed: whether the REST transport sends a GET operation's fields in the query (slice 15); whether the access log line (not the span) also carries the query.
Suggested fix: name the parameters so the rule redacts them (`returnToken`), or add `key` and `returnkey` to the secret names; answer the return key only the attempt's state, not the invoice.

### BSS-C8. The public case form takes the typed email as the sender  severity: Low  confidence: confirmed in code
Where: `request/SupportPortal.js:767-804`, `request/Channels.js:720-763`, `request/RequestServices.xml:887-921`
Reached by: anonymous with a queue's public form token; `createCustomerCase` with `token`, a name and `emailAddress`.
What happens: the address is matched to a party and, when it is a served customer's or its contact's, a case is made for that customer with no verification of the sender, and the route's acknowledgement is mailed to that address (up to 5 an hour per address and queue). Staff then see a case filed by the customer. Under the unknown-sender rule `SusIgnore` nothing is kept for an unknown address, so the sixth post within an hour answers "You sent several requests just now" only for an address already known, which tells a customer's address from an unknown one. A queue's hourly limit (30 by default) is shared by all senders, so one sender can close the form for the hour.
Evidence: `Channels.js:722-723` `const sender = senderOf(p.emailAddress, target.organizationPartyId)` / `const isCase = sender.kind === "customer"`; `Channels.js:727` `if (policy === "SusIgnore") return {requestId: null, ignored: true}`; `RequestServices.xml:896-900` `if (addressIds.length && addressFind.count() >= 5) { fail('You sent several requests just now; try again in an hour'); return }`; `RequestServices.xml:919-921` `if (made.isCase && route?.acknowledge === 'Y' && route.emailAccountId) … send#IntakeConfirmation`; `SupportPortal.js:790-793` `fail("Unprocessable", message || "Your request could not be sent")`; `SupportPortal.js:797` `// the sender is not verified: the answer reads no case`
Not confirmed: what the acknowledgement mail contains (`send#IntakeConfirmation` and whether it carries a `CaseView` link were not read); how BOSS marks an unverified web sender on the case.
Suggested fix: mark a form-filed case's sender unverified for staff, send no case link in its acknowledgement, and answer the neutral receipt when the address limit is reached.

## BSS TOKEN_WRITES check

With no signed-in user each service requires:
- `startInvoicePayment`: an `Invoice` token with `InvoicePay` for the site's Billing organization; `account/Portal.js:310` `const checked = checkInvoice(p)` → `:129`.
- `submitSupplierBill`: an `Order` token with `BillUpload`; `account/Portal.js:486` `const checked = checkOrder(p)` → `:428`.
- `saveQuoteResponse`: a `Quote` token with `QuoteResponse`; `order/SupplierPortal.js:694` `const checked = checkQuote(p)` → `:150-156`.
- `submitQuoteResponse`: the same; `order/SupplierPortal.js:728`.
- `acknowledgePurchaseOrder`: an `Order` token with `OrderAcknowledgement`, of the order's current revision; `order/SupplierPortal.js:977,981` `checkOrder(p)` / `requireCurrent(checked, order)`.
- `reportDropShipDelivery`: the same; `order/SupplierPortal.js:1065,1069`.
- `submitCaseFeedback`: a `FormInvitation` token with `CaseFeedback` (a token is mandatory, no account path); `request/CaseFeedback.js:661-662`.
- `createCustomerCase`: a `RequestCategory` token with `CaseIntake` (`request/SupportPortal.js:768-769` → `request/Channels.js:694`), or a `SalesOrder` token with `OrderView` as `orderToken` (`:151-155`); with neither `AuthenticationRequired` (`:167`). The file is staged before this check (C2).
- `getCaseIntake`: the same two tokens; `request/SupportPortal.js:676-678`, `:699`.
- `replyCustomerCase`, `requestCaseReopen`, `cancelCustomerCase`: a `Request` token with `CaseView`; `request/SupportPortal.js:947`, `:986`, `:1016` `caseFor(p, organizationPartyId)` → `:226-232`.
- `rateArticle`: none. `token` is a client-chosen text of 24 to 64 characters used only to dedupe; `request/SupportPortal.js:475-479` (C5).
- `addReturnEvidence`, `withdrawCustomerReturn`: a `ReturnHeader` token with `ReturnRma`; `order/CustomerReturns.js:416`, `:444` `returnFor(p, organizationPartyId)` → `:62-69`.
- `getReturnableOrder`, `requestCustomerReturn`: a `SalesOrder` token with `OrderView` as `orderToken`; `order/CustomerReturns.js:232`, `:287` `s.askers(p, organizationPartyId)`.
- `requestOrderCancel`: the same; `order/CustomerOrders.js:133`.

## BSS D. Not settled

- D1. The same service files hold `anonymous-all`, `allow-remote="false"` services PASS does not route and whose scripts run with authorization disabled: `PortalServices.begin#InvoicePayment`, `refresh#PortalPayment`, `resolve#PortalPayments` (`account/PortalServices.xml:123-161`; `Portal.js:605`); `CaseFeedbackServices.queue#Invitation`, `create#Invitation`, `send#Invitations`, `send#Invitation`, `expire#Invitation` (`request/CaseFeedbackServices.xml:163-234`; `CaseFeedback.js:922`); `SupportCaseServices.queue#CaseProfile`, `ensure#CaseProfile`, `notify#CaseCustomerReply`, `assign#Case`, `sync#ServiceTeamGroup`, `make#FollowUpCase`, `close#ResolvedCases`, `close#ResolvedCase`; `ReturnPolicyServices.send#ReturnDecisionNotice`; `RequestServices.create#IntakeRequest` and `create#RequestFromEmail`. `begin#InvoicePayment` trusts `invoiceId`, `organizationPartyId` and `gatewayId` from its input. Their callers (SECAs, jobs, screens) and what `allow-remote="false"` stops were not traced.
- D2. `mantle.account.PaymentServices.authorize#SinglePayment`, `get#SinglePaymentGatewayDetails` and `capture#SinglePayment` were not read, so "the outcome is the gateway's" rests on `Portal.js` alone; the `PostingGuard.PORTAL_PAYMENT` bypass (`Portal.js:133-144`, a shared-map flag naming one payment) was not traced into `ledger/PostingGuard.js`.
- D3. `PurchaseOrders.js asSupplier`, `ReturnPolicies.js asCustomer` and `CustomerOrders.js asCustomer` set a claim in `ec.context.sharedMap` (`SupportCustomerClaim`) that stands in for `SUPPORT_CASE_EDIT` and the organization check (`ReturnPolicies.js:81-91`). Whether any request path can set that shared-map key, or a nested call outlives the `finally`, was not traced.
- D4. `templates().checkValues` (`CaseTemplates.js`) and `OrderServices.record#Acknowledgement`'s handling of unvalidated `lineAcknowledgements` (`SupplierPortal.js:995-1002` passes any `orderItemSeqId` and `promisedQuantity` text) were not read.
- D5. How BOSS serves a supplier's or customer's stored file: `QuoteDetail.xml:98` sends an `OrderContent` inline; `RecordFilesServices.xml:474` allows inline only for `png|jpe?g|gif|webp|pdf`. Because `PortalMedia.js` keeps only PDF, PNG and JPEG under the sniffed extension, no HTML or SVG was found on this path; the other BOSS readers were not traced.
- D6. `file.size` and the write in `PortalMedia.js:33,41` rely on the transport's `FileItem`; the servlet's multipart limit for the REST transport was not read (gRPC: 10 MiB per the map, old line 391).
- D7. `SupportPortal.js listPage` signs its cursor with `lib.hash([scopeKey, payload])` (`:517-520`); whether `lib.hash` is keyed was not read. A forged cursor changes only the page position; rows are filtered after it.
- D8. `partyOfAddress` (`Channels.js:270-289`) prefers a `UserAccount.emailAddress` match; whether a PASS public account can hold an unverified address that then matches as a customer's contact for the public form was not traced.

## BSS E. For other slices

- Slice 14 (PASS frontend): `mr-pass/screen/Billing/InvoicePay.xml:21,27,42-43` puts the invoice link's `token` and the return `key` in redirect URLs; the Supplier and Support pages take `?token=` the same way (page paths in `ExternalAccess.js:29,44,57,70,89,117,137`).
- Slice 15 (front door): the per-requester limits here all key on `Account.js requesterKey()` (`Account.js:55-71`): `client:<id>:<x-pass-client-ip>` when the frontend forwards one, else the request's address, so a frontend that forwards no visitor address puts every visitor in one bucket of 100 token lookups in ten minutes.
- Slice 15: the request log's secret-name rule (`crates/moqui-core/src/context/identity.rs:24-41`) does not match the names `key` and `returnKey` (C7).
- Slice 16 Shop part: the `SalesOrder` `OrderView` capability is a write credential for Support's cancel, return and case operations (C3); its issue and lifetime for a store order belong there.
- BOSS slices: `mantle.request.RequestServices.create#IntakeRequest` also serves a project's public form `/r/<token>` (`request/RequestServices.xml:799-966`: extension allow-list, 30 an hour a project, 5 an address, optional reCAPTCHA); only its queue path was read here.
- BOSS slices: supplier- and customer-uploaded files reach staff as `InvoiceContent`, `OrderContent` (`OctSupplierQuote`, `OctSupplierAcknowledgement`), `RequestContent` (`RqCntCustomerShared`) and `ReturnContent` (`RtcntCustomerEvidence`); some BOSS transitions send content inline (`mr-boss/screen/Purchasing/Sourcing/QuoteDetail.xml:98`).


# Appendix 2: Sites, Account hub, Sales and Marketing sample check (fork part, item ids prefixed SITES-)

Written by a fork of this reviewer under the same brief, stopped early. Not re-checked by the main reviewer.

## Part: Slice 16 part: Sites and Members, Account hub and email preferences, Sales and Marketing portals (sample)

Paths are under `runtime/components/addon/mr-mantle/` unless they start with `crates/` or `runtime/`. Stopped early on the
parent's instruction (token budget); what was not reached is in Read and D. Where a line number is "starts N" the method
was read from that line without numbered output; the quoted code is exact.

## SITES Read

Read whole:
- `service/mantle/public/SiteServices.xml` service list (29 services, all `authenticate="anonymous-all" allow-remote="false"`), and the bodies of get#SitePage and publish#SitePage.
- `service/mantle/forum/Forum.js`: `execute` (5745 to end), and methods findSites, createSite, updateSite, getMembership, joinSite, leaveSite, setMembership, setSiteRole, findMembers, storeProfile, getProfile (269-700), getSitePage (1976), checkReadiness (2006), storeMounts (2119), updateMembershipPolicy, createInvitation, `invitation()`, inspectInvitation, redeemInvitation, revokeInvitation (2264-2367), getSiteInfo (2787), publishSitePage (3275).
- `service/mantle/forum/ForumCore.js`: `me`, `member`, `isOperator`, `site`, `revision`, `bump`, `page`, `protectOwner`, `staff`.
- `service/mantle/forum/ForumIntegration.js` 20-300: setAccessGrant, endAccessGrant, findAccessGrants, storeSubscriptionBinding, findSubscriptionBindings.
- `service/mantle/public/AccountHub.js` (all 407 lines); `service/mantle/public/StoreTopics.js` 373-460 (confirm code).
- `service/mantle/party/ConsentServices.xml`: unsubscribe#ContactListParty (1012 to about 1140), create#UnsubscribeToken (token part), resolve#UnsubscribeToken, apply#UnsubscribePreferences (1428-1600).
- `service/mantle/public/SitePages.js`: scope functions 191-267, getSitePage 914, checkDestination 1003, liveContext, getSiteNavigation, resolveSiteRedirect 1662-1710.
- `runtime/components/base/framework/service/org/moqui/resource/WikiServices.xml` get#WikiPageAccess (1737-1813), get#PublishedWikiPageText (40-108).

Sampled (Sales, Marketing): `service/mantle/order/SalesPortal.js` 55-172, 269-400, 417-520, 632-640, 720-740, 801-847; `service/mantle/marketing/MarketingPortal.js` 59-131, 193-232, 260-300, 321-568, 582-724, 803-872, 887-1218; `service/mantle/work/EventRegistrationPlaces.js` 70-84, 270-300, 384-400, 422-480; greps of `MarketingTracking.js`, `TrackingServices.xml`, `MarketingForms.js`, `FormPublication.js`, `SalesOrders.js`, `SalesQuoteIssues.js`.

Map statements checked and confirmed (old line: statement: evidence):
- 175, 177, 179-183, 193, 195: all services of `SalesPortalServices.xml` (10 of 10) and `MarketingPortalServices.xml` (18 of 18) carry `allow-remote="false"` (grep count).
- 175: `respondSalesQuote` is the only Sales operation in `TOKEN_WRITES`: `script/PassAuthority.js:76`.
- 175: every token lookup and every response is counted: `party/ExternalAccess.js` `tokenCapability` `throttle("access-token", TOKEN_LOOKUPS)` (100 in ten minutes); `SalesPortal.js:338` `throttle("sales-quote-respond")`, `POST_LIMIT = 30` (line 39), `windowMillis: 600000`.
- 175: a changed order id beside a token gives nothing: `SalesPortal.js` quoteFor `if (token && orderId && orderId !== checked.recordId) unavailable()`.
- 175: a link is revoked on revise and withdraw: `SalesQuoteIssues.js:305` `revokeActive("SalesOrder", orderId, scope, null)`.
- 175: above the threshold a link alone cannot accept: `SalesPortal.js` signInToAccept `... .compare(threshold) > 0 && !q.signedIn`, checked after the order row is locked (`find(ORDER...).forUpdate(true)`).
- 175: the quote PDF location is never from the request: `SalesPortal.js:321-326` `location: q.issue.contentLocation`; set only at `SalesQuoteIssues.js:514` and `:530` (`contentLocation: location`). The schema's fields for the operation were not listed; the service reads only `token`, `orderId`, `siteId`.
- 177: OrderView lasts a year: `SalesOrders.js:931` `const orderLinkDays = 366`.
- 177: the order PDF is the stored confirmation: `SalesPortal.js:635-638` first `OrderContent` of `OctOrderConfirmation` by `contentDate`; `:806-815` `location: document.contentLocation`. No request value enters the location.
- 177: only a storeless placed order whose every part is the seller's to that customer: `SalesPortal.js:480-492` customerOrderPart.
- 177: tracking link only when https: `SalesPortal.js:478` httpsUrl, used at `:544`.
- 179: limits 30 a client in ten minutes, 1,000 a site an hour, 5 an address an hour, 3 mails a day, ten topics, seven days, 100 lookups in ten minutes: `MarketingPortal.js:59-73` and their uses in requestSubscription, fileGroup (`allowed("mkt-mail:"..., limits.addressMails, DAY)`) and throttleLookup.
- 179: 40-character token, digest only, ends with the request: `MarketingPortal.js` buildVerification `ec.user.randomString(40)`, `tokenDigest: ec.user.singleUseCodeHash(token)`, `thruDate: first.expireDate`.
- 179: getSubscriptionRequest is read only and masks the address: requestView `maskedAddress: masked(...)`.
- 181: 48-character token: `party/ExternalAccess.js` create `ec.user.randomString(48)`; limits 30 and 1,000: `MarketingPortal.js` `formClient: 30, formSite: 1000`; 4,000 characters: `party/FormPublication.js:113` `valueChars: 4000`. The size limit is 65,536 characters of the JSON text, not bytes (`formPayloadChars: 65536`, `JSON.stringify(values).length`).
- 183: five embeds: `MarketingPortal.js:808` `const embedLimit = 5`; body through `StringUtilities.cleanHtml(ec.resource.markdownHtml(...))` (`SitePages.js` getSitePage).
- 185: 60 and 120 a minute: `runtime/components/addon/mr-pass/MoquiConf.xml:23-24`; 30 in ten minutes per client and code, 20,000 a site an hour, 90 days: `marketing/MarketingTracking.js:44-55`, `:656-657`, `:767`; token 40 characters, digest kept: `:757-760`.
- 193: `getMarketingEvent` is a GET and in no TOKEN_WRITES list: `script/PassRoutes.js:321`, `PassAuthority.js:15-96`.
- 195: all six registration operations are POSTs and in the three lists: `script/PassRoutes.js:324-330`; the three lists (`script/PassAuthority.js:15`, `script/PassApi.js:6`, `mr-pass/service/pass/Transport.js:57`) hold the same 57 names (extracted and diffed; the brief's seed said 56).
- 195: limits ten a client in ten minutes, 500 a site an hour, five an address an hour: `MarketingPortal.js:887` `regLimits = {client: 10, site: 500, address: 5, ...}`.
- 195: the return key reads the state alone: `MarketingPortal.js` reach `via = "return"`; completeRegistration, startRegistrationPayment, getRegistrationPaymentForm and cancelRegistrationPublic each `if (via === "return") unavailable()`; registrationView returns `{limited: true}` for it.

Not reached: `public/Themes.js` (getSiteGeneration), the account card services of Shop, Billing and Support, `MarketingPortal.js` getEvent, preferencesContext and changeTopics bodies, `work/EventRegistrationPayments.js`, `SalesQuoteIssues.js` respondTo, `forum/ForumLists.js` subscribeLists, `smithy/SmithyCore.js` nameFree, the remaining map statements of lines 175-199 not listed above.

## SITES A. Missing from the map

### SITES-A1. PASS Sites: site configuration  [USER]
Draft: PASS Sites' configuration (`mantle.public.SiteServices` find#Sites, update#Site, store#Mounts, check#Readiness, update#MembershipPolicy, each `allow-remote="false"`, `authenticate="anonymous-all"`, reached as the PASS operations `findSites`, `updateSite`, `storeMounts`, `checkReadiness` and `updateMembershipPolicy`; `create#Site` has a schema entry and no route, so no PASS request reaches it). Every one runs `Forum.js` `execute`, which checks the fields against the operation's schema and runs the method with authorization disabled. The caller is the delegation's or session's user; no input names it. A write or an admin read needs the site's owner (an active `PublicSiteParty` row of the user's party with role `owner`, not suspended) or an operator, which is the framework's `ADMIN` group (`ec.user.isInGroup('ADMIN')`). `create#Site` needs an operator and takes the owner's party from the input. A site's hosts and the mount of an app with a target (Billing, Supplier, Support, Sales, Marketing: an internal organization; Shop: a store of one) are written by an operator only; an owner's save of the other mounts keeps them. A mount path is checked against the reserved paths, the site's group paths and handles, and the other mounts. `update#Site` takes a name, locale, time zone, state (`disabled` or `published`), a subscription page (an https address or a local path) and a publishing wiki space that exists. Each write is made at the revision read (`expectedRevision`).
Evidence: `service/mantle/forum/ForumCore.js:66` `const isOperator = () => ec.user.isInGroup('ADMIN')`
Evidence: `service/mantle/forum/ForumCore.js:67-88` `if (staff && !owner && !isOperator()) fail('Unauthorized', 'Site owner access required')`
Evidence: `service/mantle/forum/Forum.js` createSite (starts 308) `if (!isOperator()) fail('Unauthorized', 'Operator access required')`; `script/PassRoutes.js` has no `createSite` (grep count 0)
Evidence: `service/mantle/forum/Forum.js` storeMounts (starts 2119) `if (!isOperator()) fail('Unauthorized', 'Host bindings require an operator')` and `if (app.target) { if (!isOperator()) fail('Unauthorized', 'App targets require an operator')`
Evidence: `service/mantle/public/PublicApps.js:103-119` targets `organization` (a `PartyRole` `OrgInternal`) and `productStore`
Evidence: `service/mantle/forum/Forum.js` updateSite (starts 338) `!/^(https:\/\/[^\s<>"]+|\/(?!\/)[^\s<>"]*)$/.test(p.subscriptionUrl)`
Evidence: `service/mantle/forum/Forum.js` execute (5745) `const was = ec.artifactExecution.disableAuthz()`
Goes in: PASS authority operations, Sites

### SITES-A2. PASS Sites: membership, roles and profiles  [USER]
Draft: Membership (`mantle.public.SiteServices` get#Membership, join#Site, leave#Site, find#Members, set#Membership, set#SiteRole, store#Profile, get#Profile). Joining needs a signed-in account with a verified address, and an open registration mode or a current access grant; an account with no party gets a new person party. A member suspended or ended by staff cannot join again. `find#Members`, `set#Membership` and `set#SiteRole` need the site's owner or an operator; a moderator cannot call them. `set#SiteRole` signs the caller in again with the password and code of the input (`org.moqui.impl.UserServices.login#UserAccount`) before it changes a role, and the last active owner cannot be demoted, suspended or leave. Each staff decision needs a reason and writes an audit row. A profile is the caller's own: a handle of 3 to 32 lower-case characters unique on the site, a display name of at most 100 characters and a bio through `cleanHtml`. `get#Profile` answers a profile of an active member by handle: to anyone when its discoverability is `public`, to active members when `members`, else to its owner only; any other case is NotFound.
Evidence: `service/mantle/forum/Forum.js` joinSite (starts 389) `if (s.registrationMode !== 'open' && !integration.hasSiteGrant(p.siteId, partyId)) fail('Unauthorized', 'An invitation is required')`
Evidence: `service/mantle/forum/Forum.js` setSiteRole (starts 497) `site(p.siteId, true)` then `.name('org.moqui.impl.UserServices.login#UserAccount')` and `if (!auth.loggedIn) fail('AuthenticationRequired', ...)`
Evidence: `service/mantle/forum/ForumCore.js:539` protectOwner `if (!replacements) invalid('Assign another active owner first')`
Evidence: `service/mantle/forum/Forum.js` storeProfile (starts 561) `bio: StringUtilities.cleanHtml(p.bio || '')`; getProfile (starts 662) `v.discoverability !== 'public' && !(v.discoverability === 'members' && member(p.siteId)?.state === 'active')`
Goes in: PASS authority operations, Sites and Members

### SITES-A3. PASS invitations and contact grants  [ANON for inspect, USER for redeem]
Draft: Invitations (`mantle.public.SiteServices` create#Invitation, inspect#Invitation, redeem#Invitation, revoke#Invitation). A site owner or an operator makes one for an email address through PASS; its scopes are always empty. An invitation with scopes (an app, an organization and an outside party) is made only by `ExternalAccess.js` `invite` for an internal user holding the app's permission (`RECEIVABLE_EDIT`, `PAYABLE_EDIT` or `PURCHASE_ORDER_EDIT`, `SUPPORT_CONTACT_INVITE`, `SALES_CUSTOMER_INVITE`) in that organization. The token is 64 random URL-safe characters; the row keeps `singleUseCodeHash` of the token and of the lower-cased address, never either value. It lasts seven days from PASS (fourteen from `invite`). `inspectInvitation` is a GET with the token in the query, needs no sign-in, and answers the site id and the expiry; a wrong, revoked, redeemed or expired token, another site's token and a wrong address beside a good token answer the same NotFound. It has no lookup limit of its own. `redeemInvitation` is a POST for a signed-in account whose current address is verified and has the invitation's digest; it makes the account's party an active member, marks the invitation redeemed under its row lock, gives the party a contact grant (`ExternalAccessContact`) for each scope and subscribes the lists the scopes name. The authority's `account.registration` calls inspect#Invitation with the address when the site's registration mode is `invitation`.
Evidence: `service/mantle/forum/Forum.js` createInvitation (starts 2276) `site(p.siteId, true)`, `const token = id() + id()`, `tokenHash: hash(token)`, `emailHash: hash(p.emailAddress.trim().toLowerCase())`, `scopes: '[]'`
Evidence: `service/mantle/forum/ForumSchema.js` createInvitation `fields: ['siteId', 'emailAddress', 'expiresAt', 'operationId']`
Evidence: `service/mantle/forum/Forum.js:2298` invitation `{ siteId: p.siteId, tokenHash: hash(p.token || '') }` and `if (!v || v.revokedAt || v.redeemedAt || millis(v.expiresAt) <= millis(now())) missing()`
Evidence: `service/mantle/forum/Forum.js` redeemInvitation (starts 2323) `if (!verifiedAddress(ua.userId) || hash(String(ua.emailAddress || '').toLowerCase()) !== v.emailHash) fail('Unauthorized', ...)` and `.bindContact(partyId, json(v.scopes, []))`
Evidence: `service/mantle/party/ExternalAccess.js` invite `requirePermissions(app, p.organizationPartyId)`, `const token = ec.user.randomString(32) + ec.user.randomString(32)`, `expiresAt = new Date(Date.now() + 14 * 86400000)`
Evidence: `script/PassRoutes.js:18-19` `['GET', 'invitations/inspect', 'inspectInvitation']`, `['POST', 'invitations/redeem', 'redeemInvitation']`; `script/PassAuthority.js:509` `callService('mantle.public.SiteServices.inspect#Invitation', {...})`
Evidence: `crates/moqui-core/src/user/factor.rs:160-167` random_string is URL-safe base64 of random bytes cut to the length
Goes in: PASS authority operations, Sites; cross-reference from External access (contact grants)

### SITES-A4. PASS site pages, navigation, redirects and site info  [ANON]
Draft: Site reads (`mantle.public.SiteServices` get#SiteInfo, get#SitePage, get#SiteNavigation, resolve#SiteRedirect, get#SiteGeneration; anonymous GETs). `getSiteInfo` answers a published site's name, state, locale, registration mode, enabled mounts (app and path), brand colors and logo (each matched against a pattern), the SSO flows of `pass_sso_flows`, and for a signed-in caller its membership state, handle and two capability flags; a site not published is NotFound except to its owner, an operator or an internal party. `getSitePage` through PASS takes only a page role: `guidelines` and `about` are Forum's (the binding's exact published wiki version, the text through `cleanHtml`), `delivery`, `returns`, `privacy` and `terms` are the site page services' (Markdown to HTML, then `cleanHtml`). `publishSitePage` through PASS reaches only Forum's role pages (the schema has no `sitePageId`): it needs the site's owner or an operator and the wiki's `canUpdate` for the page (`get#WikiPageAccess`), and binds the page's currently published version. `getSiteNavigation` and `resolveSiteRedirect` answer only a published site with a Shop mount: the active menu version's items and a live redirect's destination, each destination a stored typed value checked again at the read (a product public in the store, a published page, a mount, a plain site path, or for a menu an https address); no request value is a destination, and a redirect is saved only to a destination on the site.
Evidence: `service/mantle/forum/Forum.js` getSiteInfo (starts 2787) `site: pick(s, 'siteId name state locale timeZone registrationMode generation policyRevision')`, `recoveryKey: ec.user.userId ? hash(p.siteId + ':' + ec.user.userId) : null`
Evidence: `service/mantle/public/SiteServices.xml:137-141` `const commerce = !!(i.sitePageId || i.routePath || ['delivery', 'returns', 'privacy', 'terms'].includes(i.pageRole))`
Evidence: `service/mantle/forum/ForumSchema.js` getSitePage `fields: ['siteId', 'pageRole']`; publishSitePage `fields: ['siteId', 'pageRole', 'wikiPageId', 'versionName', 'expectedRevision']`
Evidence: `service/mantle/forum/Forum.js` publishSitePage (starts 3275) `site(p.siteId, true)` and `if (!access.canUpdate) fail('Unauthorized', 'Wiki publication access required')`
Evidence: `service/mantle/public/SitePages.js:1698-1706` resolveSiteRedirect `const url = row ? liveUrl(ctx, row.destinationTypeEnumId, row.destinationValue) : null`; `:1003` checkDestination `if (forRedirect) refuse("REDIRECT_OFF_SITE", ...)`
Evidence: `service/mantle/public/SitePages.js:914` getSitePage `const body = StringUtilities.cleanHtml(ec.resource.markdownHtml(out.pageText || ""))`
Goes in: PASS authority operations, Sites. `get#SiteGeneration` (`public/Themes.js`) was not read.

### SITES-A5. PASS access grants and subscription bindings  [USER]
Draft: Access grants (`mantle.public.SiteServices` set#AccessGrant, end#AccessGrant, find#AccessGrants, store#SubscriptionBinding, find#SubscriptionBindings). A grant of the whole site needs the site's owner or moderator (or an operator); a category's needs a moderator of that category. The target party is named by its handle on the site and is never the caller. A grant's target is the site, one of its categories, or an article, which is any existing wiki page id. Only a manual grant is ended here. Binding a subscription resource sets the resource's five lifecycle service names to Forum's and needs both the site's owner and an operator; a bound resource keeps its scope.
Evidence: `service/mantle/forum/ForumIntegration.js:90` setAccessGrant `staff(p.siteId, scopeList(target))`, `if (partyId === me()) invalid('Staff cannot grant themselves access')`
Evidence: `service/mantle/forum/ForumIntegration.js:51-66` grantTarget `if (!wikiPageId || !one('moqui.resource.wiki.WikiPage', { wikiPageId })) missing()`
Evidence: `service/mantle/forum/ForumIntegration.js:208` storeSubscriptionBinding `site(p.siteId, true)` and `if (!isOperator()) fail('Unauthorized', 'An operator binds subscription resources')`
Goes in: PASS authority operations, Sites

### SITES-A6. PASS Account hub and email preferences  [ANON with a link token, USER]
Draft: The Account hub (`mantle.public.AccountHubServices` get#AccountHub, get#EmailPreferences, store#EmailPreferences, apply#OneClickUnsubscribe, each `allow-remote="false"`, `authenticate="anonymous-all"`, run with authorization disabled after their own checks; the PASS operations `getAccountHub` (GET), `getEmailPreferences`, `storeEmailPreferences` and `applyOneClickUnsubscribe` (POSTs, in `TOKEN_WRITES`)). The site must be published. `getAccountHub` needs a signed-in account with a party and calls each mounted app's card service with the site id only, each in its own transaction. Email preferences take one of three callers. A list link's token (`ContactListToken`: 32 random characters, only its digest kept, no expiry unless its maker gives one, not ended by use) reads the organization's name, the address masked and the token party's lists of the token list's organization, and changes only that party on those lists: it can unsubscribe and subscribe again, or withdraw all marketing email for that organization. A receipt's confirmation code (`{checkoutId}.{32 random characters}`, its digest on the `StoreCheckout`, 60 days, bound to the site) reads the pending checkout choices and confirms them by the page's POST. A signed-in account changes only its own party's lists and the site's store topics; turning a topic on needs a verified address. The one-click operation unsubscribes the token's list. The token and code lookups have no limit of their own. `apply#CheckoutOptIn` and `make#OptInConfirmLink` in the same file are `anonymous-all` with plain parameters (a party id, an order id) and `allow-remote="false"`; no PASS operation names them.
Evidence: `service/mantle/public/AccountHub.js:35-39` signedIn; `:40-44` siteOf `if (!site || site.state !== "published") refuse("NotFound", ...)`; `:398-406` `const wasDisabled = ec.artifactExecution.disableAuthz()`
Evidence: `service/mantle/public/AccountHub.js:194-215` token mode `call("mantle.party.ConsentServices.resolve#UnsubscribeToken", {token: text(p.token)})`; `:287-292` `call("mantle.party.ConsentServices.apply#UnsubscribePreferences", {token: ..., listChoices: lists, unsubscribeAll: ...})`; `:360-368` oneClick
Evidence: `service/mantle/party/ConsentServices.xml` create#UnsubscribeToken (starts 1289) `token = ec.user.randomString(32)`, `tokenHash: ec.user.singleUseCodeHash(token)`, description `thruDate (or validDays) ends it; with neither it does not expire`
Evidence: `service/mantle/party/ConsentServices.xml` apply#UnsubscribePreferences (starts 1506) `const offered = new Map((state.listList || []).filter((entry) => entry.isCurrent && !entry.isArchived)...)`, `partyId: tokenRow.partyId, subscribe: choice.subscribed`
Evidence: `service/mantle/party/ConsentServices.xml` unsubscribe#ContactListParty (starts 1012) `if (scopeOrganization && scopeOrganization !== (tokenList.ownerPartyId ?? null)) { ec.message.addError(invalid); return }`
Evidence: `service/mantle/public/StoreTopics.js:413` `const code = checkout.checkoutId + "." + ec.user.randomString(32)`; `:424-433` checkoutOfCode `checkout.siteId !== siteId`, `limits.confirmDays * 86400000`
Evidence: `script/PassRoutes.js:274-277`; `script/PassAuthority.js:66-68`
Goes in: PASS authority operations, Account

## SITES B. Stale or wrong in the map

### SITES-B1. Event registration says which party an address matched
Map says (old line 195): "the buyer is a party made or matched by the address without saying which" and "never another attendee's answers, an entry code's digest, the order's lines or a party id"
Code says: `service/mantle/work/EventRegistrationPlaces.js:394` `attendeePartyId: firstPlace ? p.buyer.partyId : null`; `service/mantle/marketing/MarketingPortal.js` registrationView `attendeeName: row.attendeePartyId ? P.partyName(row.attendeePartyId) : ""`; `service/mantle/work/EventRegistrationPlaces.js:76-81` `if (person) return [person.firstName, person.lastName].filter(Boolean).join(" ") || partyId`
Corrected text: The buyer is a party made or matched by the address. The reservation's answer names each place's attendee by that party's stored name, so a matched address answers the directory name of its party (the party id when the party has no name).

### SITES-B2. The form answer's size limit is characters
Map says (old line 181): "an answer over 64 KB"
Code says: `service/mantle/marketing/MarketingPortal.js` `formPayloadChars: 65536` and `JSON.stringify(values).length > limits.formPayloadChars`
Corrected text: an answer whose JSON text is over 65,536 characters

### SITES-B3. publish#SitePage has two implementations
Map says (old line 183): "Staff write landing pages through `mantle.public.ThemeServices` and `mantle.public.SiteServices.publish#SitePage`, which take a page's app from its mount"
Code says: `service/mantle/public/SiteServices.xml:243` `ec.resource.script(input?.sitePageId ? '.../public/SitePages.js' : '.../forum/Forum.js').execute('publishSitePage', input || {})`
Corrected text: `publish#SitePage` with a `sitePageId` is the site page services' (the page's app from its mount, its permission and scope); without one it is Forum's role page publication, which needs the site's owner and the wiki's update right and is the only form a PASS request reaches.

## SITES C. Suspected weaknesses

### SITES-C1. An anonymous event reservation answers the directory name of the party that owns a typed email address  severity: Medium  confidence: confirmed in code
Where: `service/mantle/marketing/MarketingPortal.js` reserveRegistration (starts 1058), registrationView (starts 961), subscriberOf (198-231); `service/mantle/work/EventRegistrationPlaces.js:76-81`, `:276-282`, `:394`, complete (starts 422)
Reached by: anonymous, the PASS operation `reserveRegistration` on any site with a published, open event offer (`buyerEmail` is the input); also `completeRegistration` with an attendee's `email`.
What happens: The buyer party is the first existing directory party with that current email address (not disabled, merged or private), else a new person. The first place's attendee is the buyer party, and the answer to the same request names each place's attendee with `partyName(attendeePartyId)`, the party's stored first and last name or organization name, not the name typed. A visitor learns whether an address is known to the organization's party directory and the name kept for it (a customer contact, a supplier contact, an employee). An attendee's address at completion is matched the same way.
Evidence: `subscriberOf`: `if (party && party.disabled !== "Y" && !party.mergedToPartyId && !party.privateOwnerUserId) return {partyId: party.partyId, contactMechId: info.contactMechId}`
Evidence: `EventRegistrationPlaces.js:394` `attendeePartyId: firstPlace ? p.buyer.partyId : null`
Evidence: registrationView `attendeeName: row.attendeePartyId ? P.partyName(row.attendeePartyId) : ""`; reserveRegistration returns `registrationView(reservation, policy, "token", {buyerName: buyer.name})`
Evidence: `EventRegistrationPlaces.js` complete `: personOf(person.name, person.address)` then `attendeePartyId: party.partyId`
Not confirmed: the limits bound it (ten a client in ten minutes, five an address an hour, 500 a site an hour: `regLimits`), and it needs an open offer. The ticket and receipt mail text was not read for the same name.
Suggested fix: Keep the typed name on the registration (or the reservation) and show that, never the matched party's name; or do not match an unverified address to an existing party until the address is confirmed.

### SITES-C2. A site owner can publish any wiki page of an unrestricted space as the site's public page  severity: Medium  confidence: likely
Where: `service/mantle/forum/Forum.js` publishSitePage (starts 3275), getSitePage (starts 1976); `runtime/components/base/framework/service/org/moqui/resource/WikiServices.xml:1802-1808`
Reached by: a signed-in public account that is an owner of a PASS site (an owner is named by an operator at create#Site and can make other members owners with set#SiteRole), the PASS operation `publishSitePage` (PATCH `pages/{pageRole}`) with a `wikiPageId` and `versionName`.
What happens: The only checks beyond site ownership are the wiki's `canUpdate` for the page and that `versionName` equals the page's published version. `canUpdate` is true for any user account when neither the space nor the page has `restrictView` or `restrictUpdate` set, so the wiki's own rule does not separate a public account from staff; the page need not be in the site's publishing space or related to the site at all. The bound page's published text is then served to anonymous visitors by `getSitePage` (`guidelines` or `about`). The two refusals differ (`Wiki publication access required`, `Select the exact currently published wiki revision`), so the operation also tells an owner whether a page id exists and has that published version.
Evidence: `Forum.js` publishSitePage `.name('org.moqui.resource.WikiServices.get#WikiPageAccess').parameters({ wikiPageId: p.wikiPageId })` and `if (!page || !p.versionName || page.publishedVersionName !== p.versionName) invalid(...)`; no check of the page's space
Evidence: `WikiServices.xml:1802` `canView = adminGroup || ((space.restrictView !== 'Y' || ...) && (!page || page.restrictView !== 'Y' || ...))`; `:1807` `canUpdate = canView && !readOnly && (canAdmin || ((space.restrictUpdate !== 'Y' || spaceUser?.allowUpdate === 'Y') && (!page || page.restrictUpdate !== 'Y' || pageUser?.allowUpdate === 'Y')))`
Not confirmed: how guessable `wikiPageId` and the published version name are (not traced); whether deployments make non-staff accounts site owners; whether internal wiki spaces are created restricted by default (the entity fields have no default: `ResourceEntities.xml:789-790`). `updateSite` has the related gap: an owner sets `publishingWikiSpaceId` to any existing space (`one('moqui.resource.wiki.WikiSpace', {wikiSpaceId: p.publishingWikiSpaceId})`, NotFound otherwise).
Suggested fix: Require the page to be in a space bound to the site (the site's publishing space or a site page space) and require an internal party or an explicit wiki grant, not the wiki's default-open update rule.

### SITES-C3. Redeeming an invitation reactivates a member the site's staff suspended or removed  severity: Low  confidence: confirmed in code
Where: `service/mantle/forum/Forum.js` redeemInvitation (starts 2323)
Reached by: a signed-in public account holding an unredeemed invitation for its verified address, the PASS operation `redeemInvitation`.
What happens: The only check on an existing membership is its role. A row in state `suspended` or `ended` is rewritten to `active`. joinSite refuses the same account (`Joining is not permitted`). The invitation may come from another actor than the site's owner: an internal user inviting a contact to Billing, Supplier, Support or Sales (`ExternalAccess.js` invite).
Evidence: `const old = member(p.siteId)` / `if (old && old.role !== 'member') fail('Conflict', ...)` / `const values = {..., state: 'active', role: 'member', ...}` / `old ? update(old, values) : create(...)`
Not confirmed: a separate sanction row (`sanctioned(siteId, partyId, null, 'suspend')`) still applies where one exists; its relation to the membership state was not read.
Suggested fix: Refuse redemption (or give only the contact grant) when the existing membership is suspended or was ended by staff, as joinSite does.

### SITES-C4. A list link's token does not expire by default, is not single use, has no lookup limit and also subscribes  severity: Low  confidence: confirmed in code
Where: `service/mantle/party/ConsentServices.xml` create#UnsubscribeToken (starts 1289), resolve#UnsubscribeToken (1428), apply#UnsubscribePreferences (1506); `service/mantle/public/AccountHub.js:194-215`, `:280-303`
Reached by: anyone holding a list message's link (a forwarded message, a mail archive), the PASS operations `getEmailPreferences` and `storeEmailPreferences`.
What happens: The token reads the organization's name, the masked address and the names and states of the party's lists of that organization, and can set `subscribed` true on any of those lists the party left, recorded as a consent grant with source `PcsEmailLink`. Use marks `usedDate` and nothing else. The lookups are not counted against the requester, unlike `ExternalAccess.js` `tokenCapability` (100 in ten minutes); the token's 32 random characters make guessing impractical, so the limit is hardening.
Evidence: `ConsentServices.xml` create#UnsubscribeToken description `thruDate (or validDays) ends it; with neither it does not expire`; apply#UnsubscribePreferences `subscribe: choice.subscribed ... sourceEnumId: 'PcsEmailLink'` and `tokenRow.set('usedDate', ec.user.nowTimestamp)`
Not confirmed: whether the senders (`marketing/MarketingDispatch.js:1300`, `ContactListServices.xml:866`) pass `validDays` (not read).
Suggested fix: Give every token an expiry at creation, let a token only unsubscribe or undo a change made with that same token, and count token lookups as the other link kinds do.

### SITES-C5. PASS's one-click unsubscribe is not a confirmed unsubscribe on a list that asks confirmation  severity: Low  confidence: likely
Where: `service/mantle/public/AccountHub.js:360-368`; `service/mantle/party/ConsentServices.xml` apply#UnsubscribePreferences, set#ContactListPartySubscription (716)
Reached by: a mail client's RFC 8058 POST to the PASS `EmailPreferences/oneClick` address (`applyOneClickUnsubscribe`).
What happens: The operation calls apply#UnsubscribePreferences with the token's list set to not subscribed. That path calls set#ContactListPartySubscription without `confirmed`, so a list with an unsubscribe verification email goes to `CLPT_UNSUBS_PENDING` and a verification message is sent, where unsubscribe#ContactListParty with `listUnsubscribe=One-Click` confirms at once. The recipient stays on the list until they follow a second link.
Evidence: `AccountHub.js:363-366` `call("mantle.party.ConsentServices.apply#UnsubscribePreferences", {token: text(p.token), listChoices: [{contactListId: resolved.contactListId, subscribed: false}]})`
Evidence: `ConsentServices.xml` unsubscribe#ContactListParty `confirmed = oneClick || byMail`; set#ContactListPartySubscription description `CLPT_UNSUBS_PENDING ... when the list requires confirmation ... and the change is not confirmed`
Not confirmed: the body of set#ContactListPartySubscription between lines 760 and 880 was seen only through grep.
Suggested fix: Have oneClick call unsubscribe#ContactListParty with the token and `listUnsubscribe: 'One-Click'`.

### SITES-C6. The neutral limits of public subscription and registration can be used to shut out a site or an address  severity: Info  confidence: confirmed in code
Where: `service/mantle/marketing/MarketingPortal.js` requestSubscription (starts 419), reserveRegistration (starts 1058)
Reached by: anonymous, `requestSubscription` and `reserveRegistration`.
What happens: The per-site counters (1,000 and 500 an hour) and the per-address counters (5 an hour) are shared by all requesters. Thirty requests in ten minutes from each of a few addresses fill a site's hour, after which every visitor gets the receipt and nothing is kept (subscription) or a refusal (registration); five requests naming a victim's address stop that address's own request for the hour.
Evidence: `!allowed("mkt-client:" + requester(), limits.clientRequests, MINUTES_10) || !allowed("mkt-site:" + p.siteId, limits.siteRequests, HOUR) || !allowed("mkt-request:" + addressKey(address), limits.addressRequests, HOUR)` then `return receipt`
Not confirmed: the edge guard's and the frontend's own limits in front of these (slices 14 and 15).
Suggested fix: None needed if accepted; otherwise alert on a site counter reaching its limit.

## SITES D. Not settled

- `setSiteRole` calls `org.moqui.impl.UserServices.login#UserAccount` with the caller's username and the input's password and code inside a PASS operation. Whether a failure counts toward the account's lockout, what it does for an account with no password (SSO), and whether it changes the session's user were not traced. Stopped at `Forum.js` setSiteRole.
- The shape of `wikiPageId` (sequenced or random) and of a database page's version names, which decide how easily C2 is used, was not traced.
- `storeMounts` compares a mount's first segment with the reserved paths without lower-casing (`reserved.includes(m.pathPrefix.split('/')[1])`), where `PublicApps.js` `pagePathReserved` lower-cases. Whether the host's router matches paths case-insensitively was not checked.
- `public/Themes.js` getSiteGeneration, the account card services, `MarketingPortal.js` preferencesContext and changeTopics, and `forum/ForumLists.js` subscribeLists were not read.
- Whether `token` in a GET's query (`inspectInvitation`, `getSalesQuote`, `getSubscriptionRequest`, `getMarketingForm`) is redacted in the request log and telemetry rests on `moqui_core::telemetry::sensitive_key` (`crates/moqui-host/src/http.rs:1591-1606`), which was not read.
- The 30-day end of a survey invitation's link (old line 181) was not confirmed: `marketing/MarketingForms.js:403-408` uses `invitation.expireDate || new Date(thruMs)` and `thruMs` was not read.
- `storeEmailPreferences` for a signed-in account unsubscribes any `ContactListParty` row of the caller named in `choices.lists`, including a forum category's list, which the page does not show; whether that passes Forum's owner protection (`protectListOwner`) was not traced.

## SITES E. For other slices

- Slice 17 (Forum): `setAccessGrant` with `targetType: 'article'` accepts any existing `wikiPageId`, not one tied to the site (`forum/ForumIntegration.js:51-66`); what `articleReadable` then opens was not read.
- Slice 15 (front door, accounts): `ec.user.singleUseCodeHash` is a hash with one fixed salt (`crates/moqui-core/src/user/factor.rs:124-126`); it is used for invitation `emailHash`, rate-limit address keys and `getSiteInfo`'s `recoveryKey` (`hash(siteId + ':' + userId)`), so those digests of low-entropy values can be tested offline by anyone who reads the rows.
- Slice 15: the brief's seed says `TOKEN_WRITES` has 56 operations; the three lists each hold 57.
- Order content and entity writes: `getSalesOrderDocument` streams `OrderContent.contentLocation` of type `OctOrderConfirmation` with authorization off and a fixed `application/pdf` type (`order/SalesPortal.js:635-638`, `:806-815`); whoever can write an `OrderContent` row of that type chooses the file.
- Slice 14 (PASS frontend): the invitation, quote, form and subscription link tokens ride in page addresses (`/account/Invitation?token=`, `/CustomerQuote?token=`, `/SubmitForm?token=`, `/VerifySubscription?token=`); the referrer policy and history handling of those pages are the frontend's.
