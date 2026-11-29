# G5 fixes: outbound address guard and TLS

Branch `worktree-agent-a2f038b7ba5e1f8f4` (worktree `.claude/worktrees/agent-a2f038b7ba5e1f8f4`), on local master
`f2d9145be` (G1, G2, G3 merged; `git merge master` was a fast-forward). Commits, in order:
`e2d593a4a` (shared guard: OUT-12, COM-23), `3dca9d997` (OUT-02, OUT-03/TLS-13), `45b963848` (MAIL-02, OUT-01,
OUT-04/MAIL-66), `d316bd5cb` (TLS-12), `1cee7a14d` (TLS-08), `e889359c1` (OUT-11), `ea7187b13` (COM-10), follow-ups
`4408767bd` (TelemetryTargets.js gives its `execute`; docs/tools/Monitoring.md) and `a55d07eab` (the test#EmailServer
kind for an internal host says "internal address", which ConfigurationConnections.js's relay test looks for).

## The shared rule
- `moqui_lib::net::internal_address` is the one list of non-public addresses (IPv4: loopback, private, link-local,
  multicast, 0/8, CGNAT 100.64/10, 192.0.0/24, 198.18/15, the documentation ranges, 240/4; IPv6: everything outside
  global unicast 2000::/3, plus 2001::/23 (Teredo, benchmarking, ORCHID), 2001:db8::/32 and 3fff::/20; IPv4-mapped,
  NAT64 64:ff9b::/96 and 6to4 2002::/16 judged by the IPv4 inside). TURN's `is_public` (moqui-rtc, which has no
  moqui-lib dependency on purpose) takes the same IPv6 rule; it stays stricter on NAT64 (refused whole).
- `moqui_lib::net::link_local_address` / `non_link_local_addresses`: 169.254/16, fe80::/10, fd00:ec2::254,
  100.100.100.200 and those inside IPv6. `RestClient::deny_link_local_addresses(true)` checks them in the resolver and
  on a literal and a redirect, as the internal guard does; `service::shared_http_client()` (every `outbound::send`
  without `deny_internal`) now has it, so no framework request reaches the metadata service, whoever gave the URL.
- `RestClient::deny_internal_addresses(true)`, and the host's own guarded SSO and IPP clients and the MTA-STS fetch,
  call `no_proxy()` (OUT-12). The link-local-only guard keeps an environment proxy (then only a literal is checked).
- `moqui_core::outbound::deny_private_network(allowPrivateNetwork)`: N denies, Y allows, anything else denies on a
  production instance (`web::is_production`) and allows elsewhere. Used by AuthFlow, SystemMessageRemote, printers,
  EmailServer (SMTP, IMAP, POP: `implementation::private_network_denied`), ScrapeTarget, SyntheticCheck, EntitySync.

## SEC-OUT-02
- **Status:** fixed, `3dca9d997` (mail half in `45b963848`).
- **Fix:** `outbound::deny_private_network` treats anything but `Y` as deny on a production instance, for `AuthFlow`
  (`service/sso.rs`), `SystemMessageRemote` (`system_sync/message.rs`), network printers (`service/tools.rs`
  `server_of`, the printer line only) and `EmailServer` (`implementation::private_network_denied`); other instance
  purposes keep N-only. `ConfigurationConnections.js` (`privateAllowed`) and `ConfigurationProviders.js` show and test
  with the same rule. Tests `outbound::http_tests::a_row_that_does_not_say_y_is_denied_on_production`,
  `implementation::tests::a_server_not_allowed_the_private_network_is_refused_on_production_and_credentials_need_tls`.
- **Map:** Outbound, "A stored row turns the guard on": one rule for every row family now: N denies, Y allows, empty
  denies on production. The SMTP, OIDC, system message and IPP rows: "On unless Y on production; on only with N
  elsewhere".
- **Test:** the outbound test is new with the function; the mail test's EMPTY server on production connected before
  (old code: `== "N"` only), refused after. Both pass.
- **Lead must know (behavior change):** a production instance whose SYSTEM `EmailServer`, printer, IdP or system
  message remote is on loopback or the private network with an empty flag (a local postfix relay at 127.0.0.1, a LAN
  printer, an internal Keycloak) stops reaching it until an administrator sets `allowPrivateNetwork` Y. Worth a line in
  the release notes / readiness check.

## SEC-OUT-03 and SEC-TLS-13
- **Status:** fixed, `3dca9d997`.
- **Fix:** `ScrapeTarget` and `SyntheticCheck` get `allowPrivateNetwork` (entity field), read by
  `outbound::deny_private_network` in `scrape_one` and the check sender; a link-local or metadata address is refused
  always (the shared client). Monitor/Checks saves through new `TelemetryServices.store#ScrapeTarget` /
  `store#SyntheticCheck` (`TelemetryTargets.js`): setting Y, or changing the URL of a row that has Y, needs the new
  `MONITOR_PRIVATE_NETWORK` (seeded on ADMIN), the pattern of RecoveryAdapter's `MONITOR_RECOVER_ADMIN`. Both
  entities are in `sensitive.rs` `SERVICE_WRITTEN_ENTITY_KEYS`, so entity REST, the Tools record editor, the data grid
  and loads cannot set the flag past the service. `EntitySync` gets `allowPrivateNetwork` and the rule for
  `targetServerUrl` (`entity_sync.rs`). `remote-rest`: on production a location whose scheme/user/host/port a call
  parameter fills is public only (`remote.rs` `caller_names_host`); the definition's own host is not checked. An
  `http(s)://` resource location is public only on production (`resource.rs` `http_get`). Tests: spec
  `tools/test/MonitorChecks.spec.js` (non-holder refused Y and refused moving a Y row's URL; holder sets Y),
  `remote::tests::on_production_a_host_from_a_parameter_is_refused_when_internal`,
  `outbound::http_tests::deny_internal_refuses_an_internal_address` (metadata refused on the shared client),
  `sensitive.rs` classification test.
- **Map:** Outbound table rows: Metrics scrape and Synthetic check: "On unless the row's allowPrivateNetwork is Y
  (production; elsewhere also when empty); Y needs MONITOR_PRIVATE_NETWORK; link-local never". EntitySync push: the row
  rule. `remote-rest`: "On, on production, when a parameter fills the host; else link-local only". http resource
  location: "On on production; else link-local only". Every row "Off" in the table that goes through
  `outbound::send` is now "link-local and metadata refused" (the shared client).
- **Test:** the remote test fails before (no host check: the chosen loopback address was connected to); the spec's
  refusals did not exist before (no service, no field). Rust tests pass; the spec result is under "Tests run".
- **Lead must know:** a production EntitySync to a private-network target needs `allowPrivateNetwork` Y on its row
  now; existing scrape targets/checks of a local exporter on production need Y (set by an ADMIN in Monitor › Checks).
  A production instance that read `http://` resource locations from an internal host stops.

## SEC-MAIL-02
- **Status:** fixed, `45b963848`.
- **Fix:** `inbound::connect_tcp(host, port, deny_internal)` looks the host up once, checks every address and connects
  to one of them: none internal when `private_network_denied` (so on production every account-owned server, which
  `create#EmailAccount` / the wizard never give Y), and never link-local/metadata. `StoreSettings` and `ServerInfo`
  carry `deny_internal`; SMTP uses the same rule in `smtp_transport`. `test#EmailServer` answers a fixed failure kind
  (`implementation::test_failure` / `test_failure_kind`: address not allowed, host not found, TLS failed, connection
  refused, timed out, sign-in refused, not a mail server) and logs the full text at info; this server's own
  "offers no STARTTLS ... storeAllowPlain" refusal is still shown verbatim (matched against `plain_refused`, so a peer
  cannot echo its own text through it). Tests `implementation::tests::a_server_not_allowed_the_private_network_...`
  (kinds included), existing `sync_tests::a_plain_store_signs_in_only_with_tls_or_when_allowed`,
  `client_tests::test_email_account_against_local_servers`.
- **Map:** Outbound: add IMAP and POP rows ("the EmailServer row; the row rule, one lookup, connect by address;
  link-local never"); SMTP row the same; the server test answers kinds only (an internal or unlisted host is named as
  such: our own refusal).
- **Test:** the kind assertions fail on the old code (it returned `SMTP place: <server text>`); `cargo test -p
  moqui-mail` 168 passed.

## SEC-TLS-12
- **Status:** fixed, `d316bd5cb`.
- **Fix:** `store#RecoveryAdapter` refuses a `urlProperty`, `secretProperty` or `headerPropertiesJson` property that
  does not start with `recovery_` and is not in the conf property `monitor_recovery_properties` (comma list); a URL or
  header property the conf marks secret (`ExecutionContextFactory::conf_property_is_secret`, new: is-secret, or the
  pass/pw/key name rule) needs the list too; the HMAC key may be secret (not sent). The run checks the same
  (`execute::property_allowed`), so an older row reads nothing it may not. Test
  `recovery::execute::tests::an_adapter_reads_only_recovery_properties_and_sends_no_conf_secret`. G4's
  `System.getProperty` work is not depended on.
- **Map:** Recovery webhook row: "headers and URL from `recovery_*` properties, or ones `monitor_recovery_properties`
  lists; no conf secret unless listed".
- **Test:** new function; on the old code any name was stored and read.
- **Lead must know:** an existing adapter whose properties do not start with `recovery_` fails its webhook until they
  are renamed or listed in `monitor_recovery_properties`.

## SEC-OUT-01
- **Status:** fixed, `45b963848`.
- **Fix:** `smtp_tls_mode`: smtpSsl → TLS from the start; a session that signs in (password or OAuth token) →
  `Tls::Required` unless the host is loopback/localhost; otherwise smtpStartTls → opportunistic, else none. Test
  `smtp_tls_mode` cases in the mail test above.
- **Map:** SMTP row limits: "With credentials STARTTLS is required unless smtpSsl or loopback; an unauthenticated relay
  upgrades when offered".
- **Test:** new function; the old code built opportunistic/none for these rows.

## SEC-OUT-04 and SEC-MAIL-66
- **Status:** OUT-04 fixed, MAIL-66 partly fixed (`45b963848`).
- **Fix:** `mx.rs` `hosts` drops an MX host's internal addresses; a domain whose hosts have only internal ones is
  refused ("has no public address"); `mail_mx_override` still names any. `sts::fetch` resolves through `PublicOnly`
  with no proxy. Test `mx::tests::an_mx_host_with_only_internal_addresses_is_not_tried`.
- **Deferred:** MAIL-66's downgrade half (STARTTLS failure falls back to clear text; any certificate accepted without
  an enforce policy) needs a design (a per-domain require-TLS setting, DANE, TLS-RPT): a product decision.
- **Map:** MX delivery row: "internal addresses refused unless `mail_mx_override`; MTA-STS fetch public only".

## SEC-TLS-08
- **Status:** partly fixed, `1cee7a14d`.
- **Fix:** `deploy/git.rs` `check_url` parses with the url crate (`url_host`, scp form as ssh); on production a host
  that does not resolve, or has any internal address, is refused. Test
  `deploy::git::tests::on_production_an_internal_or_unknown_deploy_host_is_refused` (user info no longer hides
  127.0.0.1; fails on the old code).
- **Deferred:** "pass deny_internal to the fetch": the fetch is `moqui_git` `GitProvider::fetch_branch` (gitoxide) and a
  `git` child; pinning the address needs an API in moqui-git (G6's) and, for the child, `-c http.curloptResolve=` for
  https (ssh has no equivalent). The check-then-fetch second lookup remains.

## SEC-OUT-11
- **Status:** fixed, `e889359c1`.
- **Fix:** `provider::check_address` also resolves a host name and refuses any address `internal_address` names that
  is not loopback, unless `allow-private-network` or `local`; loopback stays allowed (local model servers). Test
  `provider::tests::a_private_address_needs_allow_private_network_and_loopback_is_allowed` (new CGNAT, 198.18 and
  6to4 cases fail on the old code). The call still resolves again (admin configuration; not a resolver-level pin,
  since the shared guard would refuse loopback). New `moqui_lib::http::host_and_port`.

## SEC-OUT-12 and SEC-COM-23
- **Status:** fixed, `e2d593a4a` (and the host clients' `no_proxy` in `3dca9d997`).
- **Fix:** see "The shared rule". Tests `net::tests::internal_address_covers_every_range_that_is_not_public_unicast`,
  `net::tests::link_local_and_metadata_addresses_are_refused_and_private_ones_are_not`,
  `http::tests::a_link_local_guard_refuses_the_metadata_address_and_lets_loopback_through`, TURN's
  `an_xmpp_users_credential_relays_to_public_addresses_only` (fec0::1, ::ffff:0:a00:1, 2001:10::1, 2001:2::1, 3fff::1
  added; fec0::1 was public before).
- **Map:** "The internal-address guard" paragraph: replace the "does not name" sentence with the new list; a guarded
  client takes no proxy; add the link-local-only guard and that the shared client has it; the open question on
  `no_proxy` is answered.
- **Lead must know:** a deployment that needs an outbound proxy now sends guarded requests (chat link previews, web
  push, A2A push, remote agents and MCP...) direct.

## SEC-COM-10
- **Status:** fixed, `ea7187b13`.
- **Fix:** Telnyx `start` takes `http://` only with `allowInternalAddresses`, and `Config::of` ignores that setting on
  a production instance (the finding asked for dev/test only; "not production" was used, as for the other rules here,
  so an instance with no purpose set keeps working). Test
  `tests::a_bridge_sends_its_key_over_https_and_reaches_no_internal_address_on_production` (moqui-channels).
- **Map:** Telnyx row: "On unless allow_internal on an instance that is not production; https only otherwise".

## SEC-SCR-07
- **Status:** deferred.
- **Why:** default-deny for `ec.service.rest()` on production would break callers that legitimately reach internal
  services: `webroot/script/ProxyServlet.js` (`proxyTo`, documented as `http://127.0.0.1:9200`),
  `framework/service/org/moqui/dev/InstanceServices.xml` (8 calls to the Docker Engine API on an instance host's
  `hostAddress:adminPort`; G4's file), `ConfigurationConnections.js` (test HEAD, already passes `denyInternal` by the
  row rule). Mantle's callers (AuthorizeNet.js, Shippo.js, Currencies.js, GooglePartyServices.xml,
  CalendarServices.xml, ShipmentServices.xml) go to public providers. The fix needs an explicit opt-in
  (`.allowInternal()`) added to the script host (`script/host/tools.rs` `rest_send`, JS-Core-API.md, moqui-host.d.ts)
  and to those two callers, then the default flipped on production. Every rest() call already refuses link-local and
  metadata addresses now (the shared client).

## Tests run
- `cargo test -p moqui-lib --features http --lib -- net:: http::` 16 passed; `-p moqui-rtc` TURN test passed;
  `-p moqui-core --lib -- outbound:: service::remote::tests` 14 passed; `cargo test -p moqui-mail` 168 passed;
  `-p moqui-report --lib -- recovery::` 8 passed; `-p moqui-devkit --features git --lib -- deploy::git` 15 passed;
  `-p moqui-llm --lib -- provider::tests::a_private_address remote::` 4 passed; `-p moqui-channels` the new test passed.
- `./moq build --debug`, then `./moq test framework tools webroot dev-aide example basic-comms --debug --nobuild`:
  all pass (560 + 75 features; MonitorChecks 2/2; AdminConnectionServices passed after `a55d07eab`). framework shows
  23.8 s of its 21 s budget (a warning, under the 1.5x limit); I added no framework spec, so it is the machine's load
  or was so before (not measured on master: no disk to build it). tools 4.3 s of 6 s with MonitorChecks. No budget
  raised.
- Not run: `./moq test-framework` as a whole (its `cargo test --workspace` and `cargo lint` need a full rebuild of
  every test binary, and the disk had under 2 GB free, with other agents building), `moqui test-client` specs. The
  lead should run `./moq test-framework` after merging.

## New (not fixed)
- `crates/moqui-mail/src/discover.rs` autoconfig: the Thunderbird URL and a configured list are fetched unguarded
  (the map already says so); with the shared client they now refuse link-local only.
- `moqui-git` mirror/deploy fetch: check-then-fetch second lookup (TLS-08 above).

## Disk
- The root filesystem filled during the work (0 bytes free; other agents' builds too); a write of `telnyx.rs` was
  truncated and restored from git. I removed my own `target/debug/incremental` to recover space and built with
  `CARGO_INCREMENTAL=0`.
