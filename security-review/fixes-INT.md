# INT: integration fixes after merging G1-G5 and G9 on master

Main tree, master (from `9598dd2ae`), and the component repos' master. Failures from `target/sec-runs/test-framework-1.log`
and `test-apps-1.log`. Every security rule the groups added stays; the tests that relied on the old behavior follow the
new rule. No product code changed.

## 1. moqui-host `--test it` (G5's outbound guard, G5's Telnyx rule)
- **Cause:** the host integration tests run with `instance_purpose` production (the default-property; the log shows
  "Setting property instance_purpose from default with value [production]"). G5's `outbound::deny_private_network`
  denies an internal address on production to any row whose `allowPrivateNetwork` is not Y. The fixtures are on
  127.0.0.1 with the flag empty: AuthFlow MOCK (sso, both tests: the discovery fetch failed, so the login went to
  /Login and the app test parsed no IdP address, the AddrParseError), EmailServer (smtp, report_alerts), NetworkPrinter
  (tools_services), SystemMessageRemote and EntitySync (system_sync, failCount 1), ScrapeTarget/SyntheticCheck
  (monitor_edge). edge_chat: G5's SEC-COM-10 ignores `allowInternalAddresses` on production, so the fake Telnyx at
  http://127.0.0.1 was refused.
- **Change:** `f2d69a267`: each fixture row says `allowPrivateNetwork="Y"` (as an administrator sets it for a local
  service); edge_chat's local instance runs with `instance_purpose` test. The rules are unchanged.
- **Result:** the 8 tests pass alone and together.

## 1b. xmpp::xmpp_clients_sign_in_chat_with_the_web_page_the_archive_upload_publish_and_resume
- **Cause:** a timing flake, pre-existing. A stanza answer (the upload slot, once the MAM page) is not seen within the
  test's 5 s `WAIT` ("not in time; got []" at xmpp.rs:210). Not G1's: 12 copies at once, 3 rounds: master with the
  fixes failed 5 of 36; `72ecbaac5` (before the merges, built in a scratch worktree) failed 8 of 36, the same
  panic. Run alone it passes (10 of 10 here).
- **Change:** none.

## 2. demo spec: `the base seed's ADMIN grants are each ended or allowed`
- **Cause:** G5 seeded `MONITOR_PRIVATE_NETWORK` on ADMIN (MonitoringSecurityData.xml); the demo lock-down neither
  ended nor allowed it. It is the only new ADMIN grant in the base seed between `72ecbaac5` and master (G2 and G4 added
  none; `REPORT_SAVE_LOCATION`, now sealed, was ended already).
- **Change:** `3c69f517b`: DemoSecurityData.xml ends it (thruDate, as the other monitor permissions), Demo.spec.js
  lists it in `endedPermissions` (so "the security rows are the demo's" counts it too, and john.doe lacks it).
- **Result:** `./moq test -D demo_disabled=false demo`: 11 of 11.

## 3a. mr-pass ForumAccess `in local mode an access token calls no PASS operation; a password sign-in does`
- **Cause:** G2 (SEC-PFS-61) made an access token scope git; `loginUserKey(token)` is refused outside git, so the
  feature's token never signed in (`kind` null) and G9's facade rule (SEC-PSF-01) was never reached.
- **Change:** mr-pass `09ef745`: the feature checks that the access token does not sign in, then makes the same row a
  device's key (deviceName, no description or scope, as issue_device_key leaves one); it signs in as `device`, and its
  getMembership (not an installed app's operation) is refused by the facade; the password call is answered. Renamed
  "in local mode a device's key calls no PASS operation but an app's, an access token signs in to none; a password does".
- **Result:** ForumAccess 17 of 17.

## 3b. mr-mantle SmithyDevAide (two features)
- **Cause:** the same G2 rule: the spec's device and expired keys are made from an access token's row (now scope git)
  by setting deviceName and clearing description, so they kept scope git and signed in nowhere else: the app key's
  review got 403 (`:224`), and the next feature found no merge request 1 (`:267`).
- **Change:** mr-mantle `e220384f`: `issued()` also clears `scope` for those keys (the scoped key sets its own).
- **Result:** SmithyDevAide 6 of 6.

## 3c. mr-boss MailAccounts `Options saves the name, the sync window and the filing; a personal account has no members`
- **Cause:** G4's SEC-RTE-02 (`c52a5192f`): `GET <screen>/actions` answers only for a server-static template. The spec
  read isShared from `Add/Options/actions`, but the Options step has no `server-static` (never had): it is a server
  merge whose conditional members fields are decided on the server, so the package was never read by a browser and
  the rule is right.
- **Change:** mr-boss `c4ca7d04`: the spec checks that the personal account's render has no "Add people who share it"
  (the shared account's render in the next feature asserts it is there).
- **Result:** MailAccounts 19 of 19.

## 3d. mr-boss Code `Repositories: the demo's repositories by chip, ...` (`john.counts.archived == 0`, got 1)
- **Cause:** spec interference: john's count is over every repository in the shared test database (27 in the full
  run), and an archived one is left by another component's spec in the same run: mr-mantle
  `SmithyGithubImport.spec.js:627` sets its import repository's archivedDate and never clears it (the other Smithy
  specs that archive one restore it). That spec dates from 2026-11-14 (`652103fd`), before these merges; whether Code
  sees the repository depends on which worker runs first. In the second full run both ran on worker 1, SmithyGithubImport's
  "a run into an archived repository fails at once ..." (log line 6587) before Code (line 10563). It passes alone (`./moq test mr-boss --spec Code`: 9 of 9).
  G9 saw the same.
- **Change:** none. Either SmithyGithubImport clears the archivedDate after its feature, or Code counts only the demo's
  repositories (iron, acme-portal): a choice for the components' owner.

## Full runs (release, CARGO_BUILD_JOBS=8)
- `./moq test-framework` (`target/sec-runs/test-framework-2.log`): all passed. cargo test --workspace 5532 passed, 0
  failed (the xmpp flake did not show); moq-test.sh 424; moqui test framework 636 of 636 (18.6 s of its 21 s budget);
  demo 11 of 11; offline clients 475 and 49; framework client --serve 158.
- `./moq test-apps` (`target/sec-runs/test-apps-2.log`): moqui test 4728 of 4729 passed, the one failure the Code
  interference above (pre-existing); test-client --serve (apps) 39 of 39. No budget changed.
