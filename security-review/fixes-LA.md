# Fixes LA: application Lows, batch A (2026-11-17)

Main tree, component repos committed in place (mr-pass, mr-mantle, mr-boss); the map lines in mr-moqui master 4f8f32a7f
(docs/security/Attack-Surface-Apps-PASS*.md, Apps-BOSS.md). Plan:
`~/.claude/plans/address-the-medium-priority-dynamic-duckling.md` (Batches A). Specs run with `./moq test <component> --spec
... --nobuild` on the main tree's release binary.

## SEC-PSF-05 (REST/gRPC transport sends the secret to any scheme)
- **Status:** fixed, mr-pass 17b0a35. Not already fixed by `addPropertyHeader`: that keeps the header to URLs under
  `pass_backend_url` but does not look at its scheme, and the visitor's `Authorization: Bearer` went regardless.
- **Fix:** A PASS frontend refuses an `http://` `pass_backend_url`, or a `grpc://` `pass_backend_grpc_url` (given or derived
  from an `http://` backend), whose host is not loopback, unless `pass_backend_insecure=true` (Transport.js `select` through
  `current`, and `authorityClient` for a direct caller; `clearToAnotherHost`); test `mr-pass Transport.spec.js` "a transport
  in clear text to another host is refused unless pass_backend_insecure says so".
- **Test:** failed before (the feature's REST and gRPC refusals were answered as transports), passes after.
- **Behaviour:** a frontend configured with clear text to a non-loopback authority stops calling it (each call
  Unavailable, naming the setting) until it uses https/grpcs or sets `pass_backend_insecure=true`. Documented in mr-pass
  docs/Deployment.md.
- **Map:** Apps-PASS: "the transport refuses clear text (http://, grpc://) to a host other than loopback unless
  pass_backend_insecure=true".

## SEC-PSF-04 (shell CSP: no default-src, 'unsafe-eval')
- **Status:** partly fixed, mr-pass 8724ff6. `'unsafe-eval'` stays: dropping it needs the islands moved to precompiled
  render functions (a build design; deferred).
- **Fix:** The PASS shell's policy (Shared/Headers.js `CSP`) adds `default-src 'self'`, `style-src 'self' 'unsafe-inline'`,
  `font-src 'self' data:` and `connect-src 'self'`, so frames, fonts, connections and workers come from the site alone; test
  `mr-pass ShopAccess.spec.js` (the policy text) and the Shop specs that read the relay's form-action.
- **Test:** failed before (the old policy text), passes after. Themes already run under `default-src 'self'` in the preview
  (ShopPreview.js) and their binary assets are images and woff2, all same-origin; nothing in PASS frames or fetches another
  origin.
- **Deferred:** drop `'unsafe-eval'` (precompile the `.qvue` islands' templates); question for the owner: worth a build
  step for PASS's islands?
- **Map:** Apps-PASS: "shell CSP: default-src 'self', script-src 'self' 'unsafe-eval', style-src 'self' 'unsafe-inline',
  font-src 'self' data:, connect-src 'self', img/media 'self', object-src 'none', form-action per route".

## SEC-PSF-08 (release file served with a script type)
- **Status:** fixed, mr-pass c773c88, mr-mantle 83052b72 (framework part handed back, below).
- **Fix:** A PASS download is answered with its own type only when inert (images, fonts, audio and video, PDF, plain text
  and CSV, archives), else `application/octet-stream`, with `Content-Security-Policy: default-src 'none'; sandbox`: in
  local mode `Facade.js` `downloadFile` and `downloadRanged` (`servedType`), for the remote transports Mantle's
  `PassAuthority.js` `run` (the download's `contentType`, `servedType`) and `PassApi.js` (the CSP on every streamed file);
  test `mr-pass Smithy.spec.js` "a release's file is answered as an inert type with a sandbox" (x.js served as an octet
  stream with the sandbox; the two lists agree).
- **Test:** failed before (application/javascript, no CSP; checked with the old Facade.js), passes after.
- **Framework (handed back):** (1) a run artifact sent by the engine (`send#RunArtifact`, `result.sent`) still takes its
  type from the report's file name (moqui-git `ci::service::send_run_artifact`): it should apply the same inert list and
  the sandbox CSP; (2) over gRPC the frontend's forwarded download gets its type from PassAuthority (now inert) but no
  sandbox CSP header (moqui-host `pass_authority/client.rs` download forwarding could add it).
- **Map:** Apps-PASS-Forum-Smithy: "a release file or any PASS download: inert type or application/octet-stream,
  nosniff, attachment, default-src 'none'; sandbox (an engine-sent run artifact excepted, framework)".

## SEC-PSA-03 (wrong client secret not counted on REST)
- **Status:** fixed (application part), mr-mantle bbad4979; the web protection's auth-failure note handed back (no script
  API for `web::note_auth_failure`).
- **Fix:** The PASS authority's REST servlet counts a present and wrong `x-pass-client-secret` per address, ten in ten
  minutes as the gRPC listener does (`PassApi.js` `checkSecret`, `record#Attempt` in its own transaction, and a log line);
  an address that has used them up is refused (429) every call naming a secret, right or wrong, until its window ends;
  test `mr-mantle PassAuthority.spec.js` "the servlet counts wrong client secrets by address".
- **Test:** failed before (the eleventh call, with the right secret, answered 200), passes after.
- **Framework (handed back):** a script host member to note an auth failure for web protection (as `note_auth_failure`
  for sign-ins), so a wrong PASS secret also feeds the `auth-failure` ban; then `checkSecret` calls it.
- **Map:** Apps-PASS: "REST: a wrong client secret is counted per address (10 in 10 minutes), then every call naming a
  secret is 429 until the window ends".

## SEC-PSA-05 (a registered client reads other sites as anonymous)
- **Status:** fixed, mr-mantle bbad4979 (and mr-pass 03334e5, a spec that relied on it).
- **Fix:** A registered client's call (a right secret, or a client the transport verified) for a site it does not serve is
  Not Found, no longer an anonymous read of that site (`PassAuthority.js` `run`); test `mr-mantle PassAuthority.spec.js`
  "a registered client reads only its own sites".
- **Test:** failed before (the other site's info answered), passes after. `ShopSubscriptions.spec.js` now registers its
  site for the remote client it calls through.
- **Behaviour:** a frontend whose `pass_client_<id>_sites` on the authority misses a site it serves gets Not Found for that
  site instead of anonymous answers; the edge link (`pass_client_edge_sites`) likewise.
- **Map:** Apps-PASS: "a registered client serves only its pass_client_<id>_sites; any other site is Not Found to it".

## SEC-PSS-03 (ten-minute download capability is an order link and renews itself)
- **Status:** fixed in the main, mr-mantle a8610d69 (+ 7bdb1658, the service description). Binding the capability to one grant is
  not done: the capability row has no field for it (`recordRevision` is a number) and the order link it comes from
  already reaches every grant of the order, so it widens nothing.
- **Fix:** `issue#Download`'s capability has a scope of its own, `DownloadFile` (ExternalAccess.js SalesOrder), which
  `get#DownloadFile` checks and `reachDownloads` (an order link's `Download`) does not accept, so the ten-minute token
  lists no downloads and issues no successor; test `mr-mantle StoreFulfillment.spec.js` "a guest's digital line ..."
  (the short token as an order link and as an issuer), its refund feature now issues `DownloadFile`.
- **Test:** failed before (the short token listed the downloads), passes after.
- **Map:** Apps-PASS-Commerce: "issue#Download: a DownloadFile capability of ten minutes, accepted only by get#DownloadFile".

## SEC-PSS-05 (anonymous cart creation limited per requester only)
- **Status:** partly fixed, mr-mantle 90c962f7.
- **Fix:** A guest's new cart also counts against its site's hour, 1,000 (`ShopCart.js` `createCart`, `record#Attempt` key
  `cart-site:<siteId>`, `limits.siteGuestCarts`), as Marketing's anonymous writes are; an account's cart is not counted;
  test `mr-mantle ShopCart.spec.js` "a site's new guest carts are bounded per hour".
- **Test:** failed before (the guest's cart was made past a full bucket), passes after.
- **Behaviour:** past 1,000 new guest carts in an hour a site's next visitor's first add is refused ("This shop takes no
  new carts just now"); one requester spread over many addresses can now close new guest carts for the hour (the
  trade-off of any site limit, as Marketing's).
- **Deferred:** make the guest party at checkout contact, not at the first add (a cart model change). Question for the
  owner: is 1,000 an hour right for the largest expected store, or should it be a store setting?
- **Map:** Apps-PASS-Commerce: "cart creation: 30 a requester in 10 minutes, and a site's guest carts 1,000 an hour".

## SEC-PSS-67 (Shop address and card setup have no requester limit)
- **Status:** fixed, mr-mantle 5c4906ae.
- **Fix:** `ShopCustomer.js` `storeAddress`, `beginPaymentMethodSetup` and `finishPaymentMethodSetup` count against the
  requester first (`ExternalAccess.js` `throttle`, `shop-account`, 30 in ten minutes); test `mr-mantle
  ShopCustomer.spec.js` "an account's address and card setup posts count against its requester".
- **Test:** failed before (all three ran past a full bucket), passes after.
- **Map:** Apps-PASS-Commerce: "store#Address, begin/finish#PaymentMethodSetup: 30 a requester in 10 minutes".

## SEC-PSS-26 (Billing's and bill upload's writes have no post limit)
- **Status:** partly fixed, mr-mantle 99096aff.
- **Fix:** `Portal.js` `startInvoicePayment`, `submitSupplierBill` and a contact's `issueInvoiceAccess` count against the
  requester first (`ExternalAccess.js` `throttle`, `billing-post`, 60 in ten minutes, Supplier's post limit); test
  `mr-mantle AccountingPortals.spec.js` "Billing's and the bill upload's posts count against the requester first".
- **Test:** failed before (the three ran past a full bucket), passes after.
- **Deferred:** a cap on open (unreviewed) submissions per order. Question for the owner: how many bills may a supplier
  have waiting for AP on one purchase order (10?), and should the cap refuse or hold the upload? Each `getInvoice` and
  `getPaymentResult` with a pending attempt still asks the gateway (`refresh`); a minimum gap between gateway lookups per
  attempt, as ShopCheckout's `lookupEveryMs`, would bound that too.
- **Map:** Apps-PASS: "Billing's pay, share and the bill upload: 60 posts a requester in 10 minutes".

## SEC-PSS-25 (rateArticle's nonce is any text)
- **Status:** partly fixed, mr-mantle e9f347bf; the nonce half handed
  back (framework).
- **Fix:** `rate#Article` also counts against its site's hour, 500 (`SupportPortal.js` `rateArticle`, `record#Attempt` key
  `article-rating-site:<siteId>`), beside the requester's 30 in ten minutes; test `mr-mantle SupportPortal.spec.js` "a
  site's article ratings are bounded per hour".
- **Test:** failed before (the rating went on to the article check past a full bucket), passes after.
- **Framework (handed back):** a signed nonce needs a MAC keyed by a server secret; scripts have none (`ec.resource.hmac`
  and `makeGrant` take the key from the caller, `singleUseCodeHash` is unkeyed, and no script reads a secret property). A
  host member such as `ec.resource.serverGrant(subject, ttlSeconds)` / `checkServerGrant(subject, token)` (HMAC with a key
  the server keeps) would let `getCustomerArticle` answer `serverGrant("article:" + siteId + ":" + wikiPageId, 3600)` and
  `rateArticle` check it. Keeping issued nonces instead costs a write per article view (a GET).
- **Map:** Apps-PASS (Support): "rate#Article: 30 a requester in 10 minutes and 500 a site an hour; its nonce is unsigned".

## SEC-PSS-44 (list link token: no expiry, not single use, no lookup limit, also subscribes)
- **Status:** partly fixed, mr-mantle c71f2205 (the lookup limit); expiry and scope deferred.
- **Fix:** `resolve#UnsubscribeToken` and `apply#UnsubscribePreferences` count each lookup against the requester before
  it (`record#Attempt`, `list-token:<requester>`, 100 in ten minutes, as `ExternalAccess.js` `tokenCapability`), so a
  requester over the limit is refused whether its token is good or not; test `mr-mantle Consent.spec.js` "list link lookups
  count against the requester first".
- **Test:** failed before (both answered past a full bucket), passes after.
- **Deferred (questions for the owner):** (1) an expiry for every token at creation: how long must an unsubscribe link in a
  sent message work (the law asks at least 30 days after sending; one year?); (2) a token that only unsubscribes or undoes
  a change made with that same token: the preferences page today lets the link's holder subscribe again to any list of the
  organization the party left (a consent grant with source PcsEmailLink). Keep that, or limit the link to unsubscribing
  and undoing its own change?
- **Map:** Apps-PASS (Account email preferences) and Mantle consent: "a list link's lookups count 100 a requester in 10
  minutes; the token has no default expiry and can resubscribe the party's left lists of that organization".

## SEC-PSS-65 (PortalMedia.sniff reads the whole upload)
- **Status:** fixed, mr-mantle 40e940cf.
- **Fix:** `PortalMedia.js` `sniff` reads the staged file's first eight bytes from the stream (`read(0, 8)`), not the whole
  file; test `mr-mantle SupportPortal.spec.js` "a staged file's type is read from its first eight bytes alone" (a PNG with
  a megabyte after its signature, a three-byte JPEG, a text, an empty file).
- **Test:** passes before and after: the finding is memory, which no spec measures; the feature guards the eight-byte
  read's results (short and empty files included).
- **Map:** none.

## SEC-PSS-24 (BillUpload page shows a superseded or unsent revision's total)
- **Status:** fixed, mr-mantle a942c9a2.
- **Fix:** `Portal.js` `orderView` (the bill page's order, `get#Submission`) leaves the live total out for a link of an
  earlier revision (`recordRevision` below `orderRevision`) and while a revision the buyer applied waits for its approval
  (`PurchaseRevisions.js` `awaitingApproval`); test `mr-mantle SupplierPortal.spec.js` (the superseded link's bill page in
  "Acknowledging the order ...", the held order's in "A signed-in contact sees only its supplier's documents ...").
- **Test:** both checks failed before (each half removed in turn), pass after.
- **Map:** Apps-PASS (Supplier): "the bill page's order: no total for a superseded link or an unsent revision".

## SEC-PSS-28 (public case form takes the typed email as the sender)
- **Status:** partly fixed, mr-mantle a2ecc113; "send no case link in its acknowledgement" refuted (already so); the unverified mark deferred.
- **Fix:** `create#IntakeRequest` answers a queue form's address past its five an hour as received, makes nothing and logs
  it (as the honeypot), so the answer no longer tells a known address from one the queue ignores (SusIgnore); a project's
  form keeps its refusal (its senders are always kept, so it tells nothing); test `mr-mantle SupportChannels.spec.js` "an
  address past its hourly requests through a queue's form gets the neutral receipt".
- **Test:** failed before (the sixth request was refused with the message), passes after.
- **Refuted part:** `send#IntakeConfirmation` mails the request's number and subject and "reply to this email"; it holds
  no case link or token (RequestServices.xml send#IntakeConfirmation). A reply from the real mailbox joins the request.
- **Deferred (question for the owner):** mark a form-filed case's sender "unverified" for staff (a CaseProfile field or a
  note, shown on the case header in Customer Service), since the typed address makes a case for a served customer with no
  proof. Also open: a queue's hourly limit (30) is shared by all senders, so one sender can close the form for the hour;
  per-requester limits on the form (SupportPortal's `support-case` throttle covers the PASS path only).
- **Map:** Apps-PASS (Support): "a queue's form: an address over 5 an hour gets the neutral receipt; the typed address is
  not verified".

## SEC-PSS-43 (redeeming an invitation reactivates a suspended or removed member)
- **Status:** fixed, mr-mantle b619835d.
- **Fix:** `Forum.js` `redeemInvitation` refuses ("Joining is not permitted", Unauthorized) when the account's membership
  is suspended or was ended by someone other than the member, as `joinSite` does; the invitation stays unredeemed; a member
  who left joins again; test `mr-mantle MailingLists.spec.js` "an invitation does not bring back a member staff suspended
  or removed".
- **Test:** failed before (both rows came back active), passes after.
- **Behaviour:** staff who want a suspended or removed member back change the membership themselves; an invitation no
  longer does it (nor its contact grant, which comes with redemption).
- **Map:** Apps-PASS-Forum-Smithy: "redeemInvitation: refused for a suspended or staff-ended membership, as joinSite".

## SEC-PFS-62 (webhook secret inside the receipt's stored hash)
- **Status:** fixed, mr-mantle d301022d.
- **Fix:** `SmithyGit.js` `storeWebhook` makes its operation receipt from `{...p, secret: undefined}`, as `storeMirror`
  does, so `ForumOperationReceipt.payloadHash` holds no trace of the secret; test `mr-mantle
  SmithyRepositorySettings.spec.js` "a Maintainer keeps the webhooks ..." (a retry of the operation with another secret
  answers the first webhook).
- **Test:** failed before (the retry was a Conflict: the hash included the secret), passes after.
- **Behaviour:** a retry of the same operationId with only a different secret now replays the first answer instead of a
  Conflict. Receipts made before keep their old hash until they expire.
- **Map:** none (Apps-PASS-Forum-Smithy already says secrets are never read back).

## SEC-PFS-01 (framework review-thread REST gives party ids and names of Smithy commenters)
- **Status:** fixed, mr-mantle 64dde822. No framework change: the REST passes the list `handle#GitReviewThread` answers.
- **Fix:** For a repository Smithy keeps, `mantle.work.GitServices.handle#GitReviewThread` find answers each comment with
  no `fromPartyId` and `authorName`/`authorHandle` from the site profile (`PublicSiteProfile`) when `SmithyCore.authorShown`
  lets the caller see it, else empty; other repositories (Projects') are as before; test `mr-mantle
  SmithyMergeRequests.spec.js` "a line comment is a post with its anchor ..." (the REST read as a viewer).
- **Test:** failed before (fromPartyId and "Smithy SMQ_..." legal names), passes after.
- **Map:** Apps-PASS-Forum-Smithy and Git: "framework REST review threads of a Smithy repository: author by profile handle
  as shown, no party id".

## SEC-PFS-63 (passwordless "sign in again" is any sign-in of the account)
- **Status:** partly fixed, mr-mantle 8a38e777 (remote frontends); local mode handed back (framework). The window is
  already five minutes (G10).
- **Fix:** Through a remote frontend the recent sign-in is the visitor's own: `PassAuthority.js` `run` puts the
  delegation's `issuedAt` in the call's context (`passSignedInAt`, cleared after the call) and `SmithyGit.js`
  `reauthenticate` takes it before the account's login history; test `mr-mantle SmithyGitAccess.spec.js` "an account with
  no password to give again signs in again instead" (a delegation issued ten minutes ago is refused while the account's
  history has a sign-in now; one issued a minute ago makes a token).
- **Test:** failed before (the old delegation made the key), passes after.
- **Framework (handed back):** in local mode the PASS session is the browser's own, but its sign-in may not be noted as
  the session's recent auth (`user::login::note_recent_auth`) when it came through the public account's
  `startSession`/`completeSession` (Account.js, `internalLoginUser`). Once a PASS public sign-in notes it,
  `reauthenticate` can call `org.moqui.sso.RecentAuthServices.check#RecentAuth` (maxAgeSeconds 300) in local mode instead
  of the login history.
- **Map:** Apps-PASS-Forum-Smithy GitAccess row: "passwordless: the delegation's sign-in within five minutes (remote); the
  account's login history in local mode".

## SEC-PSF-03, SEC-PSS-02, SEC-PSS-27 (bearer values in PASS URLs the log keeps)
- **Status:** PSS-02 fixed; PSF-03 partly fixed (query names; the path tokens handed back to the framework); PSS-27
  partly fixed (names; "answer the return key only the attempt's state" deferred). mr-mantle 9f62d658, mr-pass a40fb83.
- **Fix:** The links carry their bearer values in names the log's secret rule redacts: a checkout's, an invoice payment's
  and an event registration's return key as `returnToken` (ShopCheckout.js, Portal.js, EventRegistrationPayments.js
  `returnUrl`), a cart recovery link's token as `recoveryToken` (CartRecovery.js `shopLink`), a receipt's confirmation
  code as `confirmToken` (StoreTopics.js), and the authority's `getPaymentResult` (a GET, its input the REST query) takes
  `returnToken` (Schema.js and ForumSchema.js list it beside `returnKey`). PASS reads the new name first and the old one
  (`key`, `r`, `confirm`, `returnKey`) for links already sent: Checkout/return (ShopCheckout.js `returned`), InvoicePay
  (its return, redirect and "check again" link), Register, Recover (ShopRecovery.js), EmailPreferences (Hub.js
  `confirmParam`, its form and redirect); tests `mr-pass ShopCheckout.spec.js` (the provider's return address has
  `returnToken`, no `key`), `mr-mantle AccountingPortals.spec.js`, `CartRecovery.spec.js`, `EventRegistrations.spec.js`,
  `ShopCheckout.spec.js` (each reads the value from the link by its new name), client `mr-pass PortalHttp` and
  `ShopCheckoutWalk` (follow the returns).
- **Test:** the seven features failed against the old generators (stashed), pass after; the two client walks pass.
- **Behaviour:** new mails and returns use the new names; old links work. Upgrade note: a remote frontend of this
  version asks `getPaymentResult` with `returnToken`, which an older authority refuses as an unsupported field: upgrade
  the authority first.
- **Framework (handed back):** the path tokens `/forum/held-mail/{token}`, `.../-/forum/held-mail/{token}`,
  `.../-/held-report/{token}` and Shop's `/preview/{token}` are recorded whole: `screen::token_route::redact_url` knows
  only the framework's token routes. A `public-site` (or a component's conf) could declare token path patterns (a
  segment name before a token, under a mount) that `redact_url` and the Visit's path redaction apply; a sign-in link's
  `returnTo` holding one of those paths is then covered too (it goes through `redact_url`).
- **Deferred (PSS-27, question for the owner):** the return key reads the attempt and its invoice (party names, lines,
  totals) while pending (up to seven days) and for a day after; InvoicePay's return page shows the invoice by design
  ("the gateway return's reference shows the attempt and its invoice"). Answer the key the attempt's state only, and
  show the invoice only with the pay link's session or a sign-in?
- **Map:** Apps-PASS: "return keys, recovery and confirmation codes ride as returnToken, recoveryToken, confirmToken
  (redacted by the log's secret rule); PASS's own path tokens are not redacted yet (framework)".

## SEC-BOS-07 (reset-factor skill declared reversible)
- **Status:** fixed, mr-boss 5f04667a.
- **Fix:** `skill/reset-factor.md` declares `risk: confirm`, as `offboard-user` and `invite-staff` do; test `mr-boss
  AdminSecurity.spec.js` "Admin's skills that reset a sign-in or end a user's access declare that their writes need
  confirming".
- **Test:** failed before (reversible), passes after.
- **Map:** Apps-BOSS (Assist skills): "reset-factor, offboard-user, invite-staff: risk confirm".

## SEC-BOS-05 (published calendar password in the query string)
- **Status:** fixed, mr-boss 8e6fdab9.
- **Fix:** `PublishedCalendar.xml`'s `events` transition is a POST (`read-only`, `require-session-token="false"` as
  PublicShare's `open`) and `PublishedCalendar.qvue` posts its parameters, so the password is in the body and never in an
  access or proxy log or the browser's history; a GET of it is refused; test `mr-boss PublishedCalendar.spec.js` (visits
  by POST; "a link with a password ..." checks a GET with the password answers nothing; the component posts).
- **Test:** failed before (the GET answered the events; the POSTs failed on the GET transition), passes after.
- **Better place than suggested:** the suggested grant exchange (as PublicShare's `open`) would also keep the page from
  sending the password on each month's load; it needs a grant check through three layers (mr-boss get#PublishedCalendar,
  Mantle get#PublishedCalendarEvents and get#FullCalendarData each check the password). Not needed for the logs; left as an
  option. No client spec covers the page (none existed); the POST follows PublicShare's pattern through the token route.
- **Map:** Apps-BOSS (Commons calendar): "/cal/<token>/events: POST; the password in the body".

## SEC-PSS-23 (a guest's order link authorizes cancel, return and case writes)
- **Status:** deferred (owner decision); map updated (mr-moqui 4f8f32a7f, Apps-PASS-Commerce "Orders and the guest
  order link": the link is a write credential).
- **Why deferred:** the comments record it as intended (Shop P6, F27), and both suggested fixes change what customers
  can do: a scope of its own for the cancel and return writes leaves every link already mailed (scopes `OrderView` or
  `OrderView,Download`) without them, and requiring a sign-in when `customerImmediateCancel` is on stops a guest cancelling
  at once from the link.
- **Proposed fix:** new links carry `OrderView,OrderChange` (ExternalAccess.js SalesOrder scopes; ShopCheckout.js and
  ShopFulfillment.js `create`), `CustomerOrders.js`, `CustomerReturns.js` and `SupportPortal.js` `askers` ask
  `OrderChange` for the cancel, return and case writes, and links made before keep working until they expire (read
  `OrderView` as also `OrderChange` for a capability created before the change's date); or, narrower, an immediate cancel
  by link only when `customerImmediateCancel` is off, else a request staff approve.
- **Question for the owner:** should a mailed guest order link stay a write credential (cancel, return, case), and if not,
  is the narrower "an immediate cancel needs a sign-in" enough?

## Test results (2026-11-17, main tree, release binary of 2026-11-16 18:46, `--nobuild`)
- `./moq test-apps --nobuild` (log `target/sec-runs/test-apps-LA-1.log`): server 4761 features: 4746 passed, 5 failed, 10
  skipped (728 specs, 343 s); feature time mr-mantle 676.6 s of 745, mr-boss 368.0 of 405, mr-marble 0.6 of 5, mr-pass 19.7
  of 23; client 41 of 41 passed (mr-boss 90.2 s of 94, mr-marble 7.2 of 10, mr-pass 5.7 of 9). No budget raised.
- The five failures:
  - `mr-pass ShopAccount` "a guest's order link reads its one order ..." and `mr-mantle SalesQuoteApprovals` "an entered price
    over the rule ...": pass alone (run interference: shared requester buckets, a timestamp holding "85").
  - `mr-mantle WorkTimesheets` "joe fills his week ...", `mr-boss Resources` "Allocations' Requested list ...", `mr-boss
    TimeEntries` "TimeSettings keeps the policy ...": fail alone and fail the same way with the three component repos at
    their commits before this batch (mr-pass 6cf8cc1, mr-mantle 2b7caeea, mr-boss ec990c95): not this batch's. The two
    Projects screens show template text ("Rate Text", "text-inline ${offered") that the latest pull's screen changes
    expect a newer binary for (the binary predates master's framework screen commits of 19:25 on); WorkTimesheets is dated
    work of the week of 2026-11-16.
- `./moq run --nobuild lint --screens`: 166 sites in 2384 files; none in the screens changed here.

## Framework changes needed (handed back)
1. SEC-PSF-03: redaction of PASS's own path tokens (`/forum/held-mail/{token}`, `-/forum/held-mail/{token}`,
   `-/held-report/{token}`, `/preview/{token}`) in `screen::token_route::redact_url` and the Visit, e.g. token path patterns
   a `public-site` or a component's conf declares.
2. SEC-PSF-08: `send#RunArtifact` (moqui-git) answers by the file name's type; apply the inert list and
   `default-src 'none'; sandbox`; the gRPC download forwarding (moqui-host `pass_authority/client.rs`) adds no sandbox CSP.
3. SEC-PSA-03: a script host member to note an auth failure for web protection (wrong PASS client secret over REST).
4. SEC-PSS-25: a server-keyed MAC for scripts (`serverGrant`/`checkServerGrant`) to sign the article rating nonce.
5. SEC-PFS-63: note a PASS public sign-in (Account.js `startSession`/`completeSession`) as the session's recent auth, so
   local mode can use `check#RecentAuth`.

## Questions for the owner
- PSF-04: precompile PASS's islands to drop `'unsafe-eval'`?
- PSS-05: 1,000 new guest carts a site an hour, or a store setting? Make the guest party at checkout instead of at the
  first add?
- PSS-23: should a mailed guest order link stay a write credential (cancel, return, case)?
- PSS-26: a cap on a supplier's unreviewed bills per order (how many; refuse or hold)?
- PSS-27: should the payment return key read only the attempt's state, not the invoice?
- PSS-28: mark a form-filed case's sender "unverified" for staff?
- PSS-44: a default expiry for list link tokens (how long), and may a link only unsubscribe and undo its own change?


## Round 2: app-side edits over the merged framework (L5), 2026-11-17
Binary: release, rebuilt by `./moq test-framework` with L5 merged. Commits:
- mr-pass 886c8d6 (PSF-03 path half: `MoquiConf.xml` `token-path` /**/held-mail/{token}, /**/-/held-report/{token},
  /preview/{token}; no spec: scripts have no redaction member, L5's token_route tests cover the rule), 8873a9f (PSF-08, the
  owner's call: `Facade.js` `sandboxed` leaves an inline PDF unsandboxed; `Smithy.spec.js` checks it), bb997af (PFS-63:
  `Account.js` `startSso` passes `reauth: true` when an account is already signed in; no spec, the test conf's flow has no
  provider; the framework's sso tests cover reauth).
- mr-mantle ff650805 (PSA-03: `PassApi.js` `checkSecret` calls `ec.web?.noteAuthFailure()`), c822ab91 (PSS-25: the rating
  nonce is a view id and `ec.user.serverGrant("article-rating", siteId:wikiPageId:view, 3600)`, checked by
  `checkServerGrant` in `rateArticle`; `SupportPortal.spec.js` "an article's rating takes only the nonce the server signed
  ...": a signed nonce rates once, an unsigned, another article's, an edited and another view's are Unprocessable; failed
  on the old SupportPortal.js), 0f7a6233 (PFS-63: `SmithyGit.js` `reauthenticate` asks `check#RecentAuth` (300 s) when there
  is no delegation's time; `SmithyGitAccess.spec.js` refuses a fresh history row alone and passes the session's own
  password sign-in; failed on the old code), cb683f86 (PSF-08: `PassApi.js` leaves an inline PDF unsandboxed).
- Status now: PSF-03 fixed (query names and paths; PSS-27's read scope still deferred), PSA-03 fixed, PSS-25 fixed,
  PFS-63 fixed, PSF-08 fixed (engine-sent artifacts and gRPC headers are L5's).
- `./moq test-apps --nobuild` (`target/sec-runs/test-apps-LA-2.log`): server 4762 features, 4755 passed, 2 failed, 5
  skipped (728 specs, 290 s); client 41 of 41. Feature time mr-mantle 592.8 s of 745, mr-boss 327.5 of 405, mr-pass 18.2
  of 23, mr-marble 0.6 of 5; client mr-boss 85.0 of 94, mr-pass 5.7 of 9, mr-marble 6.9 of 10. No budget raised.
  - `mr-mantle SmithyRepositorySettings` "a Maintainer keeps the webhooks ...": fails alone, and at mr-mantle 2b7caeea
    (before this batch) too: L2's merged rule (2c9ca9934, git-server `webhook-private-network`) refuses the spec's
    `http://127.0.0.1:9/hook` ("an http URL is allowed only with git-server webhook-private-network"). With
    `https://127.0.0.1:9/hook` the spec passes (checked, not committed: L2's to fix or the lead's).
  - `mr-mantle WorkTimesheets` "joe fills his week ...": fails alone and before this batch (dated entries of the week of
    2026-11-16; not this batch's).
- The earlier failures on the new binary: `mr-boss Resources` and `TimeEntries` pass now (they were the stale binary);
  `mr-pass ShopAccount` and `mr-mantle SalesQuoteApprovals` passed in this full run (interference before); WorkTimesheets
  as above.
