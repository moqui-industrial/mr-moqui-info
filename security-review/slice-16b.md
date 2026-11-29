# Slice 16b: the Mantle services behind the PASS public applications (continued)

## Read

Paths: `M` is `runtime/components/addon/mr-mantle/service/mantle`, `S` is `runtime/components/addon/mr-mantle/script`,
`P` is `runtime/components/addon/mr-pass`, `T` is `crates/moqui-core/src/script/theme`.

Applied to the map (`docs/security/Attack-Surface-Apps-PASS.md`): the first report's A1 to A10, BSS-A1 to A5,
SITES-A1 to A6 (only the statements whose cited lines were read here, see below), SITES-B1, B2, B3, slice-15's B4 (the
three "anonymous write" sentences), and from slice-14 A1 to A7 and slice-15 A1, A2, A6 the parts on the frontend and the
authority as a whole. New sections: `How PASS reaches the authority`, `Shop`, `Billing`, `Supplier`, `Support`,
`Sites, members and the account hub`, `Open questions`.

Read for the appendix items (cited lines, not whole files):
- `M/account/Portal.js` 28-38, 120-130, 145-150, 172-186, 206-212, 244-262, 272-306, 334-342, 368-382, 424-430, 484-520;
  the service declarations of `PortalServices.xml` and `SupplierPortalServices.xml`.
- `M/order/SupplierPortal.js` 44-47, 146-192, 320-328, 360-366, 655-660, 684-688, 1088-1092; `M/party/PortalMedia.js` whole.
- `M/request/SupportPortal.js` 44-48, 105-118, 130-170, 222-234, 255-282, 372-378, 468-482, 736-762, 945-952, 1019-1042;
  `M/request/Channels.js` 43-44, 690-696; `M/order/CustomerReturns.js` 60-73, 310-322, 446-450, 468-504;
  `M/order/CustomerOrders.js` 54-62, 144-147, 172-176; `M/request/CaseFeedback.js` 659-663, 735-740.
- `M/forum/ForumCore.js` 62-90; `M/forum/Forum.js` by grep (the lines 309, 345, 398, 502, 637, 662-675, 2131, 2180,
  2276-2353, 2836, 3286, 5931); `M/forum/ForumIntegration.js` 51-66 and four grep lines; `M/public/AccountHub.js` 33-45,
  192-216, 285-293, 358-370, 396-408; `M/public/StoreTopics.js` 411-434; `M/public/SiteServices.xml` 136-141, 240-245;
  `M/party/ExternalAccess.js` 284-300, 319-346, 358-414 and the record table's scope lines.
- `S/PassApi.js` 204-258; `S/PassAuthority.js` 376-436.

Read for the four priority areas:
1. Registration: `M/marketing/MarketingPortal.js` 195-232, 961-972, 1008-1030, 1058-1106;
   `M/work/EventRegistrationPlaces.js` 72-82, 272-284, 388-396. SITES-B1 is right; the map is corrected (C61).
2. Theme renderer: `T/mod.rs` 1-300; `T/expr.rs` 14-204 (whole logic); `T/markup.rs` 100-520, 600-686;
   `T/package.rs` 14-110; `template.rs` 1440-1452, 1574-1600 and grep; `M/public/Themes.js` 60-90, 728-806;
   `P/screen/Shop/ShopTheme.js` 205-370; `M/public/ThemeAuthoring.js` 1060-1080, 1112-1140. Not read: `compose.rs`
   (only its call of the locked renderer), `settings.rs`, `svg.rs`, `check_css` beyond its deny list, `ThemeView.js`.
3. `M/party/ShopCustomer.js` 64-80, 436-455, 577-670, 743-828 (addresses, payment methods, the order document);
   `M/product/StoreReviews.js` 500-580, 744-775 (the image staging and the image read). Subscriptions were not read again
   (the first report's A7 stands).
4. `P/screen/Shop/PaymentRelay.xml`, `MethodRelay.xml`, `PaymentResult.xml`, `PaymentMethods.xml` whole;
   `P/screen/Shared/Headers.js` 1-125; `P/screen/Shop/ShopCheckout.js` 36-96, 886-935; `ShopAccount.js` 812-852.

Not reached: `Marketing/RegistrationRelay`, `Checkout/return`, `resultPage`; the gateway's hosted setup and sync
services; `ThemeView.js` `contract()`; `SitePages.js`; `ConsentServices` token resolve and apply; `Knowledge.js`;
`OrderChanges.js`; `Payables.js`; the mail a registration sends. Appendix statements whose cited lines were not read here
were left out of the map and are listed under its `Open questions`. Tool calls used: 44.

## C. Suspected weaknesses

### C61. An anonymous event reservation answers the stored name of the party that owns a typed email address  severity: Medium  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/marketing/MarketingPortal.js:198 (subscriberOf), :1019, :1058; runtime/components/addon/mr-mantle/service/mantle/work/EventRegistrationPlaces.js:76, :394
Reached by: anonymous, the PASS operation `reserveRegistration` (a `TOKEN_WRITES` name) with `buyerEmail`, on any site with a published, open event offer.
What happens: The buyer is the first existing directory party with that current email address, else a new person; the first place's attendee is that party, and the answer to the same request names the attendee with `partyName(attendeePartyId)`, the stored first and last name or organization name (or the party id), not the name typed. A visitor learns whether an address is known to the organization and the name kept for it, and the reservation, its order and its capability are attached to that existing party. This confirms the first report's unchecked `SITES-C1`.
Evidence: `if (party && party.disabled !== "Y" && !party.mergedToPartyId && !party.privateOwnerUserId) return {partyId: party.partyId, contactMechId: info.contactMechId}`; `attendeePartyId: firstPlace ? p.buyer.partyId : null,`; `attendeeName: row.attendeePartyId ? P.partyName(row.attendeePartyId) : "",`; `if (person) return [person.firstName, person.lastName].filter(Boolean).join(" ") || partyId`
Not confirmed: the guard found is the limits only (`regLimits`: 10 a client in ten minutes, 500 a site an hour, 5 an address an hour); the receipt and ticket mail were not read for the same name; `completeRegistration`'s attendee match was not read.
Suggested fix: Keep the typed name on the reservation and show that; do not attach an unverified address to an existing party until the address is confirmed.

### C62. A theme may hold a `<meta>` element and links to any host  severity: Low  confidence: to check
Where: crates/moqui-core/src/script/theme/markup.rs:124 (DENIED_ELEMENTS), :175 (DENIED_ATTRIBUTES), :628 (check_url, navigation)
Reached by: a Commerce user with `COMMERCE_THEME_EDIT` and `COMMERCE_THEME_PUBLISH` in a store's scope; every visitor of that store's Shop pages receives the published layout.
What happens: The layout is the whole HTML document and `meta` is not a denied element (only the `http-equiv` attribute is), so `<meta name="referrer" content="unsafe-url">` passes the source and output checks. If a browser lets it replace the `Referrer-Policy: same-origin` header, a visitor who follows a theme link to another host (`a href` may be any `http` or `https` address) sends the page address, which on some Shop pages carries a bearer value in the query (`Checkout/return?ref=…&key=…`, `Recover?token=…`).
Evidence: `const DENIED_ELEMENTS: &[&str] = &["script", "iframe", "frame", "frameset", "object", "embed", "applet", "form", "base", "portal", "noscript", "xmp", "plaintext", "noembed", "noframes", "math", "isindex", "keygen", "fencedframe"];`; `Some("http" | "https") => { if kind == UrlKind::Navigation || approved(&url) { Ok(()) }`; `theme/starter/layouts/store.html.fancy-locked:3` `<head>`
Not confirmed: the precedence a browser gives a meta referrer policy over the header; whether the pages that carry a key in the URL are rendered through the theme or redirect at once; the author is the merchant's own staff.
Suggested fix: Allow `meta` only with an allow-listed `name` (`viewport`, `description`, `robots`, `theme-color`) or `charset`, and refuse `name="referrer"`.

### C63. The theme expression check does not see a property name built at run time  severity: Info  confidence: confirmed in code
Where: crates/moqui-core/src/script/theme/expr.rs:140
Reached by: a Commerce user with `COMMERCE_THEME_EDIT`, in a template expression of a draft or a published theme.
What happens: A computed member is checked only when its property is a string literal or a template literal with no expression, so `x["con" + "structor"]` passes the name deny list. What stops it is the locked sandbox (a frozen global, the view snapshot only) and the output check, not this check.
Evidence: `// A name built at run time (x["con" + "structor"]) is not seen here; the frozen sandbox holds nothing it could reach.` and `Some("Literal") => property.and_then(|property| property.get("value")), Some("TemplateLiteral") => ... _ => None,`
Not confirmed: whether a function's `constructor` reached this way can compile and run new code inside the locked renderer; if it can, it runs under the one second and memory budgets with nothing but the snapshot, and its output is checked as any other.
Suggested fix: Refuse a computed member whose property is not a literal string or number, or remove `Function` and `eval` from the locked realm.

### C64. The checkout relay writes the answered form address without the host check the card relay makes  severity: Info  confidence: confirmed in code
Where: runtime/components/addon/mr-pass/screen/Shop/ShopCheckout.js:891; runtime/components/addon/mr-pass/screen/Shop/ShopAccount.js:832
Reached by: a visitor with a submitted checkout, `GET {shop}/PaymentRelay?ref=…`; the address is the authority's answer to `getCheckoutPaymentForm`.
What happens: `relayPage` of `ShopCheckout.js` puts `form.formUrl` into the form's `action` and submits it with the payment token; `relayPage` of `ShopAccount.js` first requires `https://(accept|test).authorize.net/`. The guard that exists is the route's CSP `form-action`, which names the same two origins.
Evidence: `'<section class="shop-payment-relay"><h1>Payment</h1><form method="post" id="ShopPaymentRelay" action="' + esc(form.formUrl) +` against `!/^https:\/\/(accept|test)\.authorize\.net\//.test(form.formUrl)`
Not confirmed: a browser without CSP support or a later gateway with another form host; the authority side builds `formUrl` from the gateway service's answer, which was not read.
Suggested fix: Make the same host check in `ShopCheckout.js` `relayPage` before writing the form.

### C65. `PortalMedia.sniff` reads the whole staged upload into memory to compare eight bytes  severity: Low  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/party/PortalMedia.js:20
Reached by: any caller of an upload operation that stages through it (`createCustomerCase`, `submitSupplierBill`, `submitProductReview` were read); `createCustomerCase` stages before it looks at the caller.
What happens: Each accepted upload of up to 10 MiB is read whole into the script's memory (`readAllBytes`) only to take its first eight bytes. Several at once multiply that on the authority.
Evidence: `head = Array.from(stream.readAllBytes().slice(0, 8)).map(b => b & 0xff)`
Not confirmed: the guards found are the 10,485,760 byte cap and the per-requester post limits (30 or 60 in ten minutes); the worker's memory ceiling was not read.
Suggested fix: Read only the first eight bytes of the stream.

### C66. `check()` skips the organization comparison when its caller names none, and the intake form's check names none  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/party/ExternalAccess.js:386; runtime/components/addon/mr-mantle/service/mantle/request/Channels.js:694
Reached by: anonymous, `createCustomerCase` or `getCaseIntake` with a `CaseIntake` token, on a site whose `support` mount is another organization's.
What happens: `check()` compares the capability's organization only when `p.organizationPartyId` is given. `formTarget` calls it with the record type, scope and token only, so at that check a queue form token of one organization is accepted whatever organization the site serves.
Evidence: `(p.organizationPartyId && row.organizationPartyId !== p.organizationPartyId)` and `checked = externalAccess().check({recordType: "RequestCategory", scope: intakeScope, token})`
Not confirmed: `intakeCase(p, organizationPartyId, key, staged)` receives the mount's organization and may compare it with the queue's afterwards; that function and `create#IntakeRequest` were not read.
Suggested fix: Pass the mount's organization to `check()` in `formTarget`, or make `check()` refuse a token lookup with no organization.

### C67. Shop's address and card setup operations have no per-requester limit  severity: Low  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/party/ShopCustomer.js:587, :751, :779
Reached by: a signed-in public account with a verified email (anyone can register one), the PASS operations of `store#Address`, `begin#PaymentMethodSetup` and `finish#PaymentMethodSetup` (`mantle.party.ShopCustomerServices`).
What happens: None of these functions calls the requester throttle the cart, checkout, review and download operations call. Each `beginPaymentMethodSetup` calls the store gateway's hosted setup service and each `storeAddress` may call the carrier's address validation, so one account can drive outbound gateway and carrier calls without bound.
Evidence: `out = lib.probe(gateway.capabilities.hostedSetupService, {partyId, paymentGatewayConfigId: ..., setupReference: reference, returnUrl, ...})` and `call("mantle.shipment.CarrierServices.validate#PostalAddress", {contactMechId, partyId, shippingGatewayConfigId: ...})`; no `throttle(` in lines 577-828
Not confirmed: the guard found is `limits.addresses` (a cap on new addresses only, a change still calls the carrier); a limit inside the gateway or carrier service, or at the frontend's `<rate-limit>`, was not looked for.
Suggested fix: Count these posts against the requester as the other Shop writes do.

## E. For other slices

- Routes: `Attack-Surface-Routes.md` has no row for the PASS authority REST servlet (`/rest/s1/pass/v1/sites/*`); the row is in `Attack-Surface-Apps-PASS.md#how-pass-reaches-the-authority` and the Routes table may want a pointer. Slice-15's B1, B2, B3, B5, B6 and slice-14's B items are about other files and were not applied.
- Routes or Web: `/rest/s1/mantle/my/payments/{paymentId}/authorizeNet|payTrace` and what a payment webhook changes (first report A9, A10) are written under `Billing` in the PASS file only.
- Web: slice-15 A6's list of what `ALL_USERS` grants a public account on the business host was not applied; only the sign-in fact is in the PASS file.
- Functional, not security: `mr-pass/screen/Shop/ShopAccount.js:829` redirects to `{mount}/PaymentMethods/relay`, but the screen is `MethodRelay.xml` and the CSP route that allows Authorize.Net's `form-action` is `/MethodRelay`; `PaymentMethods.xml` has no `relay` transition.
- First report: `BSS-C2` (the upload is staged before the caller is checked) and `BSS-C5` (the rating nonce is any client text of 24 to 64 characters) were re-read here and agree with the code; `SITES-C1` is C61.
- Forum and Smithy sections of the PASS file: the resolver, the facade, local mode and the write rule are already in `How PASS reaches the authority`; Smithy's own route grammar (`service/pass/SmithyRoutes.js`) is only named there.
