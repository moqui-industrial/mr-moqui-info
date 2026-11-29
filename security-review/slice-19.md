# Slice 19: the BOSS business apps and the Mantle REST root

## Read
About 55 tool calls. Read: `mr-mantle/service/mantle.rest.xml` (outline, the `my` resource, the grants in `MantleSetupData.xml`), `crates/moqui-core/src/service/rest.rs` (path frames, `require_user`), `GatewayLib.js` (browser payment access, `dispatch`), `AuthorizeNet.js`/`PayTrace.js`/`Shippo.js` (request and webhook sites by grep), `GatewayConnections.js` (address rule, new remote), `ConfigurationConnections.js` (secret handling by grep), `PaymentServices.xml` (`check#PaymentGatewayAccess`, the security-code clearing), `PaymentMethodServices.xml` (info and bank account services), `CalendarServices.xml` (subscribe and fetch), `NachaServices.xml`/`OfxServices.xml`/`BaiServices.xml` (outline), `StoreChannels.js` (scope, credentials), `Commerce.js` (`setupStoreScope`, `storeScope`), `Commerce.xml`, the `BOSS_COM_WEBSITE` grants, `Themes.js`/`ThemeAuthoring.js` (permission calls, `storeThemeFile`), `OrderServices.xml` `approve#Order`, `PurchaseApprovals.js` and `SalesApprovals.js` self-approval rules, `ChatterServices.xml` lines 560-595, `TimeImportServices.xml` path building.
Sampled only: permission checks in eleven Mantle service files were counted with grep, not read service by service.
Not reached: the existing Sales and Marketing map sections were not checked against code; Customer Service, Marketing sends and imports, Warehouse/Handheld, Manufacturing, Products and its import, Maintenance, Insights, the 360 screens, EDI, PositivePay, `clean#Html`, CSV formula guards, page publishing, price/discount/credit/refund services.

## C. Suspected weaknesses
### C1. Calendar subscription makes the server fetch any URL, private addresses included  severity: Medium  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/work/CalendarServices.xml:785-822 and 898-925; runtime/components/addon/mr-boss/screen/Commons/Settings/Calendars.xml:64
Reached by: any signed-in member of `BOSS_USERS`, the subscribe transition of Commons/Settings/Calendars
What happens: `subscribe#Calendar` accepts any `http`, `https` or `webcal` URL with no host check and starts a background fetch at once; `fetch#CalendarSubscription` GETs it without `denyInternal`, every 5 minutes at the least. The status line of a failed fetch is stored in `lastFetchError` and a body that parses as iCalendar becomes the user's calendar events, so a staff user can probe loopback and LAN services from the server.
Evidence: `const match = /^(https?|webcal):\/\/([^\/?#:]+)/i.exec(text)` ... `ec.service.rest().method('GET').uri(uri).contentType('text/calendar').timeout(60).call()`; Attack-Surface-Outbound.md: `ec.service.rest()` internal-address guard "Off unless the request has `denyInternal: true`"
Not confirmed: whether the client follows redirects, whether `lastFetchError` is shown to the subscriber, and whether a guard outside the script (a fence, a conf default) refuses private addresses.
Suggested fix: call `.denyInternal()` on the subscription fetch (and on redirects), require https, and store a generic error instead of the status text.

### C2. A bank account number is copied whole into the payment method description  severity: Medium  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/service/mantle/account/PaymentMethodServices.xml:509 and :555; runtime/components/addon/mr-mantle/entity/AccountingAccountEntities.xml:1144-1145
Reached by: whoever creates or replaces a bank account payment method without a description (BOSS Accounting, the Mantle REST root); read by anyone who sees a payment method's description
What happens: `BankAccount.routingNumber` and `accountNumber` are stored in plain text, and the default `PaymentMethod.description` is the bank name plus the full account number. The description is the label of a payment method in lists and pickers, so the number reaches users and logs that have no need for it; the card path masks to the last four digits.
Evidence: `<if condition="!description"><set field="description" value="${bankName || 'Bank Account'} ${accountNumber || ''}"/></if>`; `<field name="accountNumber" type="text-medium"/>`
Not confirmed: which screens, exports and notifications show the description, and to which groups.
Suggested fix: build the description from the last four digits, and set `encrypt="true"` on `accountNumber` (and consider `routingNumber`).

### C3. A gateway's address is checked against its provider's hosts only on a production instance, and private addresses are refused only when `allowPrivateNetwork` is `N`  severity: Low  confidence: likely
Where: runtime/components/addon/mr-mantle/service/mantle/account/GatewayConnections.js:112-124; runtime/components/addon/mr-mantle/service/mantle/ext/account/gateway/AuthorizeNet.js:120-122; PayTrace.js:247, 288; ext/shipment/Shippo.js:186
Reached by: a holder of `ADMIN_CONNECTION_MANAGE` (Admin Connections); a member of `ADMIN` writing `SystemMessageRemote` through the entity REST methods or Tools, where `addressRefusal` does not run at all
What happens: on an instance where `production()` is false any `sendUrl` host is accepted, and the adapters call `denyInternal()` only when `allowPrivateNetwork === "N"`, so an unset value permits loopback and LAN addresses. The gateway then posts the API login and transaction key (or the OAuth client secret) to that address.
Evidence: `if (!Object.hasOwn(type.hosts, host)) { if (production()) return refused("PROVIDER_ADDRESS", ...); return null }`; `if (gw.remote.allowPrivateNetwork === "N") client.denyInternal()`
Not confirmed: what `production()` reads, the default of `allowPrivateNetwork` on a new remote, and whether the endpoint-change rule always clears the stored secrets before the first request to a new address.
Suggested fix: deny internal addresses unless `allowPrivateNetwork` is `Y`, and apply the provider host list wherever a payment gateway's remote is written.

### C4. `get#PartyPaymentMethodInfo` returns the whole card and bank account records and ignores its `partyId`  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/account/PaymentMethodServices.xml:17-70; runtime/components/addon/mr-mantle/service/mantle.rest.xml:140-146
Reached by: a member of `ADMIN` at `GET /rest/s1/mantle/parties/{partyId}/paymentMethods/...`; other callers were not found
What happens: the service finds the payment method by `paymentMethodId` alone and returns `creditCard` and `bankAccount` as maps next to `maskedCardNumber`, so a caller gets the stored card number (and a security code still held) and the full bank numbers of any party's method. The `partyId` in the path is never compared with the method's owner.
Evidence: `<entity-find-one entity-name="mantle.account.method.PaymentMethod" value-field="paymentMethod"/>` ... `<set field="creditCard" from="paymentMethod['mantle.account.method.CreditCard']"/>` with `<parameter name="creditCard" type="Map"/>` in out-parameters
Not confirmed: whether the map in the REST answer carries the decrypted `cardNumber`; callers under mr-boss and mr-pass (my grep used the wrong service name, so they were not traced).
Suggested fix: return only masked values, drop `cardSecurityCode` from every output, and refuse a method whose `ownerPartyId` is not the `partyId` given.

### C5. A card security code stays stored until an authorization succeeds  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/account/PaymentServices.xml:1891-1895; runtime/components/addon/mr-mantle/entity/AccountingAccountEntities.xml:1217
Reached by: any flow that stores a `CreditCard` with `cardSecurityCode` (the `create#CreditCard` and `update#CreditCard` services, the `paymentMethods` entity create of the REST root)
What happens: the only clearing read is in the service that marks a payment `PmntAuthorized`. A card that is declined, never authorized, or stored without a payment keeps its (encrypted) security code, which PCI DSS does not allow after the authorization attempt.
Evidence: `<!-- clear CreditCard.cardSecurityCode if present, required by PCI rules ... -->` `<if condition="creditCard?.cardSecurityCode"><set field="creditCard.cardSecurityCode" from="null"/>`
Not confirmed: a clearing on the declined and error paths or in a scheduled job; whether any current BOSS or PASS flow still stores a code (the gateway profile path stores `XXXX` + last four and no code).
Suggested fix: clear the code after every authorization attempt whatever its result, and refuse to persist it when no authorization follows.

### C6. Label fetches GET a stored URL with no internal-address guard  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/shipment/ShipmentServices.xml:1981; runtime/components/addon/mr-mantle/service/mantle/ext/shipment/Shippo.js:214-218
Reached by: a user who can print a shipment's labels, after a `labelUrl` or `returnLabelUrl` has been written to `ShipmentPackageRouteSeg`
What happens: the label print service GETs the stored URL with no `denyInternal` and no timeout, and sends the bytes to a network printer; `Shippo.js` `download` does the same for the URL in a Shippo answer. Whoever can write the URL field makes the server fetch an internal address.
Evidence: `const labelResponse = ec.service.rest().method("GET").uri(String(labelUrl)).call()`
Not confirmed: who can write `labelUrl` besides the carrier adapters (the REST root's entity methods are `ADMIN` only); whether a screen form exposes the field.
Suggested fix: add `.denyInternal()` and a timeout, and accept only https URLs of the carrier's hosts.

### C7. Under `/rest/s1/mantle` an administrator's calls run with no row filter set and past every BOSS sub-area DENY  severity: Info  confidence: confirmed in code
Where: runtime/components/addon/mr-mantle/data/MantleSetupData.xml:17-20; crates/moqui-core/src/service/rest.rs:466-471
Reached by: a member of `ADMIN`, any method below `/rest/s1/mantle`
What happens: `MANTLE_API_ADMIN` is an inheritable ALWAYS with no `ArtifactAuthzFilter`, so `MANTLE_USER_ORG`, `MANTLE_ACTIVE_ORG` and `MANTLE_PRIVATE_CONTACT` do not apply, an active organization does not narrow anything, and 159 entity methods write Mantle records with no service rule (party roles, identifications, payment methods). The BOSS roots give the same group `MANTLE_ACTIVE_ORG` and private-contact filters.
Evidence: `<authz artifactAuthzId="MANTLE_API_ADMIN" userGroupId="ADMIN" authzTypeEnumId="AUTHZT_ALWAYS" authzActionEnumId="AUTHZA_ALL"/>` (no `filters` child); `Authz::required_if(!more && auth_required(...))`
Not confirmed: nothing; `ADMIN` is unrestricted elsewhere too (entity REST, Tools), so this is a statement of reach.
Suggested fix: attach `MANTLE_ACTIVE_ORG` and `MANTLE_PRIVATE_CONTACT` to the row, or document that another user's private contacts are readable by `ADMIN` here.

### C8. The bank file services hold no permission or organization check  severity: Low  confidence: to check
Where: runtime/components/addon/mr-mantle/service/mantle/ext/account/NachaServices.xml:19, OfxServices.xml:16-53, BaiServices.xml:16-53
Reached by: whatever screen transition or REST method calls them (`ADMIN` through the REST root; the BOSS Accounting callers were not traced)
What happens: `generate#NachaFile`, `upload#OfxVersion1`, `import#OfxVersion1` and the BAI equivalents contain no `hasPermission` and no `check#` call. Under an app root's inheritable ALLOW any transition that names them runs them for any payment method id.
Evidence: grep of the three files for `hasPermission` and `check#` returns nothing
Not confirmed: the callers and their own checks (`AccountingPolicy.js`), and whether row filters on `Payment` limit the generated file.
Suggested fix: check treasury authority and the organization of the payment method inside each service.

### C9. The Commerce store limit is one entity filter set by one screen  severity: Info  confidence: to check
Where: runtime/components/addon/mr-boss/screen/Commerce.xml:32; runtime/components/addon/mr-boss/service/ironstone/commerce/Commerce.js:720-731; runtime/components/addon/mr-boss/data/BossSetupData.xml:2160-2163
Reached by: a store-limited Commerce staff member who also holds another app's group (Sales, Products, Customer Service)
What happens: `commerceStoreIds` is written only by the Commerce root's `always-actions`, and `COMMERCE_STORE` filters `ProductStore` alone and only on Commerce's authorization rows. Orders, carts, customers and stores read through another app root are limited by organization only.
Evidence: `if (storeIds) ec.user.context.commerceStoreIds = storeIds else delete ec.user.context.commerceStoreIds`; the only caller of `setup#StoreScope` is `Commerce.xml:32`
Not confirmed: whether the store limit is meant to hold outside Commerce; the services that apply `storeScope` themselves.
Suggested fix: state the limit's reach in the design, or attach the filter set to the other roots' rows for a store-limited user.

## E. For other slices
- Outbound: `Attack-Surface-Outbound.md` has no row for the calendar subscription fetch (`CalendarServices.xml:918`), the label fetches (`ShipmentServices.xml:1981`, `Shippo.js` `download`), the ECB rate fetch (`Currencies.js:520`) or the gateway and Shippo adapters; they are tabled in Apps-BOSS under "Integrations and stored credentials".
- Slice 18 (Row isolation): Commerce's Website sub-area ALWAYS rows do carry `MANTLE_USER_ORG` and `MANTLE_PRIVATE_CONTACT` (`BossSetupData.xml:1969-1990`), unlike the Accounting and People sub-area rows listed there.
- Routes: Apps-BOSS links `/rest/sm/{type}/{remote}` to `Attack-Surface-Routes.md` without an anchor; the heading that holds line 139 was not looked up.
- Framework: `fetch#CalendarSubscription` and `fetch#CalendarSubscriptions` are `authenticate="anonymous-all"` and skip `check#CalendarAccess` when authorization is disabled; their non-job callers were not traced.
- Admin slice: `SystemMessageRemote.sharedSecret` and `sendSharedSecret` encryption was not read (the grep was cut at ten lines); `password` and `privateKey` are `encrypt="true"`.
