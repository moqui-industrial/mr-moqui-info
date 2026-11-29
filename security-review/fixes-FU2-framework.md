# FU2 framework: items 2, 4, 5 and 6 of the next security batch

Branch `worktree-agent-a2d5caad6c96f5a3d` (worktree `.claude/worktrees/agent-a2d5caad6c96f5a3d`), from master `b9c3d1969`.
Plan: `~/.claude/plans/address-the-medium-priority-dynamic-duckling.md`.

## 2. Account-owned email server (found during the fixes, SEC-MAIL-04 follow-up)

- **Status:** fixed, commit `1c90224bf`.
- **Fix:** `PATCH email/servers/{id}` is `org.moqui.mail.EmailServices.update#RelayServer`: a caller not in ADMIN is
  refused (Unauthorized, 403), an account-owned or missing server is "not found", a relay with `smtpHost` `edge:` or
  `EatOAuth2` is not changed (nor set so), only the given fields are written, nothing is answered; generic entity
  writes refuse an account-owned `EmailServer` for everyone, ADMIN included (`sensitive::account_owned_email_server`
  in `query_rest::rest` for `/rest/e1` and `service/rest.rs` `run_entity`); `moqui_mail::poll_server` answers an owned
  server as not found. Tests `an_account_owned_email_server_is_not_written_by_generic_rest_even_by_admin`,
  `RelayServers.spec.js`.
- **Map:** `Attack-Surface-Mail.md` "Tools REST mail resources" updated in the commit.
- **Test:**
  - `crates/moqui-core/src/service/rest_tests.rs`
    `an_account_owned_email_server_is_not_written_by_generic_rest_even_by_admin`: an ADMIN's `/rest/e1` PATCH and
    DELETE, and Service REST entity PATCH and DELETE, of the owned row are Unauthorized and the row is unchanged; a relay
    is still patched. It failed before (checked by reverting the two checks: panicked at the `/rest/e1` `unwrap_err`)
    and passes after.
  - `framework/test/RelayServers.spec.js` new feature: as john.doe (ADMIN) `update#RelayServer` of `SPEC_RELAY_OWNED`
    is "not found" and changes nothing, the relay is updated and nothing secret is answered, `poll#EmailServer` of the
    owned one is "No EmailServer found". Before: no such service, and poll reported "has no storeHost". Passes after.
  - `client/SecurityRest.spec.js` A01 "an email server host is not writable without ADMIN" still passes (403 now from
    the service's Unauthorized throw).
- **Notes / where the plan did not hold exactly:**
  - The generic-write check covers create and store as well as update and delete (a create naming an owned id is
    refused too; harmless).
  - `update#RelayServer` takes an explicit list of fields; the OAuth and edge bookkeeping fields (`oauthRefreshToken`,
    `oauthSignInDate`, `oauthProviderEnumId`, `edgePriorSmtpHost`) are not taken, and setting `smtpHost` to `edge:` or
    `authTypeEnumId` to `EatOAuth2` is refused ("only by its setup / account sign-in"). Passwords are still writable by
    an ADMIN, as the entity update allowed. It does not set `disabled` on a repoint as Admin's `store#Connection` does;
    the old entity PATCH did not either. Question for the owner: should a REST repoint also disable the relay until
    tested, as Admin does?

## 4. SSH upload-pack limits per round (found during the fixes, SEC-GIT-03 follow-up)

- **Status:** fixed, commit `df41df333`.
- **Fix:** over SSH an upload-pack is held to `max-request` and `fetch-max-lines` round by round, as HTTP holds each
  request: `serve_ssh` caps only a push's whole input, and `upload::upload_v0` / `serve_v2` wrap their input in a
  `limited::Capped` renewed (`Capped::renew`) for v0's want phase and each flush of haves (with a fresh
  `LineBudget::of_conf()`) and for each v2 command. Test `a_long_negotiation_over_ssh_is_held_to_the_limits_per_round`.
- **Map:** `Attack-Surface-Git.md` limits paragraph, `Git-Hosting.md` limits, `limited.rs` module doc, updated.
- **Test:** `crates/moqui-git/src/server/limited_tests.rs` `a_long_negotiation_over_ssh_is_held_to_the_limits_per_round`
  (git:// daemon harness, `max-request=16384`, `fetch-max-lines=300`, 600 local commits the server lacks made with
  `git fast-import`, fetched with protocol v0 and v2). Failed before (reverted upload.rs/mod.rs/limited.rs: "protocol
  v0: fatal: remote error: GitFetchRequestTooLarge ... 300 lines") and passes after (0.36 s for the module).
  `a_gzip_body_and_ssh_input_are_held_to_max_request` (one SSH round over the limit) still refused.
- **Notes:** the test is in `limited_tests.rs` (beside the other limit tests) rather than `server/tests.rs`; `tests.rs`
  gains `git_in_with(dir, home, args, stdin)` for fast-import's stream, with `git_in`'s hermetic environment (no
  askpass, no global config). Over HTTP the per-round cap is the same single cap per request (no renew on the stateless
  path). Rounds are counted on the bytes the parser reads (the cap sits over the `BufReader`), so they are exact.

## 5. SEC-RTE-08 (and SEC-ADM-09): state changes on GET

- **Status:** fixed (framework and Tools), commits `332a2eeca` and `c0ca0ae77` (only a transition that runs actions
  is marked: mr-marble's MessageThread tree links to `singleMessage`, a not-read-only transition with no actions, which
  must keep loading by GET). The mr-marble FieldList.xml half is the lead's (below).
- **Fix:** `apps/setPrefGoLast` is `method="post"` (a POST with the session token), `/sso/logout` is neither
  `read-only` nor `require-session-token="false"` (a cross-site GET is 403 via `cross_site_write`, the app's own link
  still runs), and Tools' `DataDocFields/FieldList` `createFieldDynamic` is not `read-only`: the field tree sends it as
  a POST with the token and its parameters in the body (`screen/tree.rs` `a_attr.loadMethod` "post"; qvt `m-link` →
  `loadContainer(id, url, method)` → `m-dynamic-container.load`; html `moqui-html.js` `postThenLoad`), and a GET with
  its parameters in the URL is refused (`insecure_transition`). Tests
  `a_tree_link_that_loads_through_a_writing_transition_is_a_post`, `SecurityScreens.spec.js` "a GET of sso/logout,
  setPrefGoLast or createFieldDynamic changes nothing".
- **Map:** `Attack-Surface-Web.md` CSRF list (sso logout added; the stale "There is no `Sec-Fetch-Site` check" line
  rewritten), `Attack-Surface-Routes.md` sso row and apps paragraph, `Attack-Surface-Tools.md` read-only list,
  `xml-form-3.xsd` `dynamic-load-id`, `Qvt-Client.md` `loadContainer`.
- **Test:**
  - `crates/moqui-core/src/screen/tests/forms.rs` `a_tree_link_that_loads_through_a_writing_transition_is_a_post`:
    loadMethod "post" and a plain href for a dynamic-load link through a writing transition, none for a read-only one
    or one with no actions,
    no `javascript:` href; the GET with a query is 400 and runs nothing; the POST with a body runs. Failed before (the
    href was `javascript:{$('#' + "Fields").load(...)}` and there was no loadMethod); passes after.
  - `framework/test/client/SecurityScreens.spec.js` new feature (run with `./moq test-client framework --serve --spec
    SecurityScreens,SecurityRest`: 52 passed): setPrefGoLast GET refused (status >= 400) and the preference unchanged;
    createFieldDynamic GET 400 "URL parameters"; cross-site `/sso/logout` 403 and still signed in. Before, each of the
    three ran (read-only transitions), so the feature would fail; not run against the old code.
  - `moqui-host/tests/it/sso.rs:414` sends a GET with no Sec-Fetch-Site/Referer, so it still runs (in test-framework).
- **Behaviour changes:**
  - The tree's `a_attr.href` is now the plain URL also for a `dynamic-load-id` link (the `javascript:` href needed a
    global jQuery, which no page has, so it did nothing in html mode; `load_href` and its unit test are removed).
  - In the terminal client (tui) a tree link still opens its URL by GET, so the field tree's "+ field" links there are
    refused with the URL-parameters message. Making the tui POST it is not done (moqui-tui `session/structure.rs`
    TreeNode keeps only the url).
  - `/sso/logout` by POST now needs the session token.
- **App-side (mr-marble, the lead):** `runtime/components/addon/mr-marble/screen/SimpleScreens/SimpleReport/EditReport/FieldList.xml:27`
  — drop `read-only="true"` from `createFieldDynamic`; nothing else is needed (a tree link to it with
  `dynamic-load-id` gets `loadMethod: post` from the framework):
  ```xml
  <transition name="createFieldDynamic"><service-call name="org.moqui.impl.EntityServices.create#DataDocumentField"/>
  ```
  (checked: `screen/SimpleScreens/SimpleReport/EditReport/FieldList.xml:27` is
  `<transition name="createFieldDynamic" read-only="true"><service-call .../>`; drop only `read-only="true"`). No
  link in mr-marble or mr-boss names `createFieldDynamic` today, so nothing else there changes; the only other
  dynamic-load-id tree link in the apps, `MyAccount/User/Messages/MessageThread.xml:56` (`singleMessage`, no actions),
  keeps loading by GET.

## 6. SEC-SCR-07: `ec.service.rest()` and internal addresses on production

- **Status:** fixed (framework), commit `14565c4e6`; formatting of the new code `e8a79e40a`. App callers are the lead's (below).
- **Fix:** on a production instance `ec.service.rest()` refuses an internal address unless the script says
  `allowInternal()`, in `call()` and `send()` alike; `denyInternal()` wins over it and now works with `send()` and with
  `addPropertyHeader` (`script/host/web.rs` `rest_denies_internal`, used by `rest_send`, `rest_send_held` and
  `rest_open`); `outbound::OpenRequest` gains `deny_internal` and `open` picks among four guarded clients (full guard or
  link-local × following or not), so the client that follows no redirect refuses link-local addresses too. Framework
  callers of a configured address say `allowInternal()` (ProxyServlet.js, `check#MoquiServer`, Admin's connection
  probe). Tests `on_production_rest_refuses_an_internal_address_unless_the_script_allows_it`,
  `open_refuses_internal_addresses_when_asked_and_link_local_always`, `web_scripts`
  `the_proxy_servlet_passes_requests_on_and_streams_a_large_answer` (now production).
- **API (final):**
  - `RestClient.allowInternal(allow?: boolean)`: `allowInternal()` / `allowInternal(true)` allows, `allowInternal(false)`
    undoes it. Effect: only on production (`web::is_production()`); elsewhere internal addresses are allowed as before.
  - `RestClient.denyInternal()`: refuses internal addresses on every instance; wins over `allowInternal()`; now honoured
    by `send()` (no more throw) and with `addPropertyHeader` (no more refusal).
  - Rule (host): `deny = denyInternal || (!allowInternal && is_production())`; link-local/metadata always refused.
- **Map:** `Attack-Surface-Outbound.md` (the `outbound::open` paragraph, a new script paragraph, the table row),
  `Attack-Surface-Scripts.md:35,139`, `Attack-Surface-Apps-BOSS.md:239,242` (written for the state after the lead's
  gateway edits below), `JS-Core-API.md` (`denyInternal`, new `allowInternal`, the addPropertyHeader note, the
  added-members list), `Web-Scripts.md` (calling out; ProxyServlet), `moqui-host.d.ts` and its typegen golden.
- **Test:**
  - `crates/moqui-core/src/service/script_ports_tests.rs`
    `on_production_rest_refuses_an_internal_address_unless_the_script_allows_it` (`TEST_PRODUCTION`): production
    `call()` and `send()` to 127.0.0.1 refused ("internal address"), `.allowInternal()` answered 200 for both,
    `.allowInternal().denyInternal()` and `.denyInternal().allowInternal()` refused; not production `call()` answered;
    `169.254.169.254` with `.allowInternal().followRedirects(false).send()` refused ("link-local address"). Fails before
    (no `allowInternal`, production `call()` answered 200).
  - `crates/moqui-core/src/outbound.rs` `open_refuses_internal_addresses_when_asked_and_link_local_always`: both
    following and not following, `deny_internal` refuses 127.0.0.1; without it the client tries; the metadata address
    is refused by both (the not-following client had no guard before).
  - `crates/moqui-host/tests/it/web_scripts.rs` runs the ProxyServlet test with `instance_purpose=production`, so its
  upstream on loopback is reached only through `.allowInternal()`.
- **Behaviour changes (release note):**
  - On production a `rest()` request without `allowInternal()` to a loopback/private address is refused; such a
    guarded request goes direct and ignores `HTTP_PROXY`/`HTTPS_PROXY` (the guarded client uses `no_proxy()`).
  - `send()` with `denyInternal()` no longer throws; `call()` with `denyInternal()` and `addPropertyHeader` is no longer
    refused (both are guarded instead).
  - The not-following client of `outbound::open` (ProxyServlet's `send()`, the model providers' and speech calls)
    refuses link-local and metadata addresses. The two moqui-llm sites pass `deny_internal: false` (a model endpoint is
    the configuration's, often local).
- **App-side callers (the lead's edits; repos under `runtime/components/addon/`):**
  - mr-pass `service/pass/Transport.js:270-281` `authorityClient` (pass_backend_url, a conf value): add
    `.allowInternal()` to the chain, e.g. after `.followRedirects(false)`:
    ```js
            .timeout(30)
            .followRedirects(false)
            .allowInternal()
            .addHeader('x-pass-client', clientId)
    ```
  - mr-mantle `service/mantle/smithy/SmithyImport.js:172-180` (smithy_github_api base, a conf value; GitHub
    Enterprise may be internal): add `.allowInternal()`, e.g. after `.timeout(30)`:
    ```js
            .timeout(30)
            .allowInternal()
            .call()
    ```
  - mr-mantle `service/mantle/ext/account/gateway/PayTrace.js:248` and `:289` — replace
    `if (gw.remote.allowPrivateNetwork === "N") client.denyInternal()` with
    ```js
            if (gw.remote.allowPrivateNetwork === "N") client.denyInternal()
            else if (gw.remote.allowPrivateNetwork === "Y") client.allowInternal()
    ```
    (both sites; the comment above the first one stays).
  - mr-mantle `service/mantle/ext/account/gateway/AuthorizeNet.js:122` — the same two lines in place of
    `if (gw.remote.allowPrivateNetwork === "N") client.denyInternal()`.
  - mr-mantle `service/mantle/ext/shipment/Shippo.js:187` (`send`; `client` is reassigned there) — replace
    `if (gw.remote.allowPrivateNetwork === "N") client = client.denyInternal()` with
    ```js
        if (gw.remote.allowPrivateNetwork === "N") client = client.denyInternal()
        else if (gw.remote.allowPrivateNetwork === "Y") client = client.allowInternal()
    ```
    `Shippo.js:218` `download` keeps `.denyInternal()`.
  - Unchanged (fixed public hosts, or already `denyInternal()`): mr-mantle `Currencies.js:520` (ECB),
    `GooglePartyServices.xml:57,116,172` (maps.googleapis.com), `ShipmentServices.xml:1983`, `CalendarServices.xml:923`,
    framework `GoogleServices.xml:34` (recaptcha), `ServerServices.xml:57` (freegeoip), `EmailClientServices.xml:4957`.
  - With the gateway edits, `allowPrivateNetwork` empty refuses on production only, which is
    `outbound::deny_private_network`'s rule; before, empty allowed everywhere.

## New

- (none beyond the plan)

## Results

- Commits: 1c90224bf (item 2), df41df333 (item 4), 332a2eeca and c0ca0ae77 (item 5), 14565c4e6 (item 6), e8a79e40a
  (formatting of the new code).
- `cargo lint`: clean (exit 0), after the last commit.
- `./moq test-framework` once, after c0ca0ae77 (exit 0, no flakes):
  - passed  cargo test --workspace (76 test binaries, none failed)
  - passed  scripts/moq-test.sh (424 passed, 0 failed)
  - passed  moqui test (framework): 643 features, 643 passed; 120 specs
  - passed  moqui test demo: 11 passed
  - passed  moqui test-client webroot --offline: 475 passed
  - passed  moqui test-client runtime/components/dev/dev-aide --offline: 49 passed
  - passed  moqui test-client --serve (framework): 159 passed
- No budget raised. No acceptance test run or added.
