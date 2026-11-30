# P8a: MASVS-AUTH and MASVS-NETWORK, the mobile and desktop apps

Reader of groups MASVS-AUTH (1, 2, 3) and MASVS-NETWORK (1, 2), against MASVS v2.1.0, profiles L1, L2 and P. Paths are
from the repository root; `client` is `crates/moqui-client/src`, `tauri` is `crates/moqui-client-tauri/src`, `mobile`
is `crates/moqui-mobile`, `desktop` is `crates/moqui-desktop`. New findings are N1 to N6 in the notes.

## MATRIX
| Control | Topic | Weaknesses | Mobile | Mobile evidence | Desktop | Desktop evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [MASVS-AUTH-1](https://mas.owasp.org/MASVS/controls/MASVS-AUTH-1/) | Sign-in and access checks built on sound protocols | MASWE-0018 (L1, L2), MASWE-0019 (L1, L2) | Gap | Met (App): the password goes once, in a POST body, to the server `base_url` admits (`client/login.rs` `sign_in` over `moqui_lib::remote_login::sign_in`); only the device key it returns is kept, sealed by a Keystore AES-GCM key (`mobile/src/keystore.rs`, `KeyVault.kt`); the key goes only as the `login_key` header to that account's server (`client/proxy.rs` `upstream_url`, `send_within`; `client/http.rs` `client_with`: no redirect followed, no cookie store) and never to a page; SSO per RFC 8252 in the system browser: a 48-byte PKCE verifier (S256), a 24-byte state, one pending sign-in taken only for its state and refused after 15 minutes (`client/sso.rs` `start`, `callback`, `exchange`; `tauri/commands.rs` `sso_returned`); sign-out revokes the key on the server (`client/login.rs` `sign_out`); a 401 checks the key and signs a dead one out (`tauri/scheme.rs` `check_key`); the shell's commands need the current load's nonce (`mobile/src/host.rs` `PageState::is_shell`); a room link carries an HMAC compared in constant time (`mobile/src/calls.rs` `room_link_of`), a call or dial link a one-time nonce; the sign-in fields carry `autocomplete` (`username`, `current-password`, `one-time-code`) in a form (`desktop/shell/screens/SignIn.qvue`). Not met: SEC-CLI-88 (Low, open; confirmed here: `mobile/src/lib.rs:196-203` takes any `extra.link`, `mobile/src/commands.rs:184-189` opens it), SEC-CLI-97 (Info; `mobile/src/commands.rs:244-251` `shell_only` has no nonce), SEC-CLI-06 and SEC-CLI-99 (Info), SEC-CLI-81 (Medium, fixed in part: every account's pages still share `http://moqui-app.localhost`) | Gap | Client mode: the same `moqui-client` and `moqui-client-tauri` code as the phone (App), the key in the OS key store, a 0600 file only when there is none or in a development run (`desktop/src/client/keystore.rs` `open`), SSO back through `org.moqui.desktop:/sso`. Node modes: the node's own web sign-in and sessions (framework V6 and V7, inherited); the sidecar listener answers only the Hosts `127.0.0.1:<port>` and `localhost:<port>` (SEC-CLI-01, fixed; `desktop/src/node/mod.rs:277-298`). Not met: SEC-CLI-07 (Info; confirmed: `desktop/src/client/windows.rs:117` keeps the default `is_shell_page`, so the capability is the only gate), SEC-CLI-05 (Low, deferred), SEC-CLI-03 (Low, deferred: `node-bridge` reaches any local page of `main`), SEC-CLI-09 (Info; confirmed `desktop/src/os/instance.rs:137-140`), SEC-CLI-81 (Medium, fixed in part); N3 (the first-administrator form open to every local user in sidecar mode) | `client/sso_tests.rs` `a_start_has_a_fresh_verifier_its_challenge_and_the_redirect`, `the_challenge_is_rfc_7636s`, `only_the_pending_sign_ins_hand_back_gives_its_code`; `client/proxy_tests.rs` `the_page_cannot_send_credentials_cookies_or_an_origin`, `a_page_reaches_only_paths_on_its_server`; `mobile/src/host_tests.rs` `only_the_shells_current_load_with_its_nonce_has_the_shells_commands`; `mobile/src/keystore_tests.rs` `a_key_is_kept_sealed_and_opens_only_with_the_keystores_key`; to write: Rust (a 401 whose check fails forgets the key and signs the account out; sign-out posts `revokeLoginKey`), Android static (the exported components and their filters and permissions) |
| [MASVS-AUTH-2](https://mas.owasp.org/MASVS/controls/MASVS-AUTH-2/) | On-device user authentication done the platform's way | MASWE-0020 (L2), MASWE-0021 (L2), MASWE-0022 (L2) | N/A | The app authenticates no one locally: no biometric prompt, app PIN or app lock (no `BiometricPrompt`, Keyguard confirmation or `setUserAuthenticationRequired` in `mobile/src` or the Kotlin); every access decision is the server's, by the device key. The Keystore key that seals the device keys has no user-authentication or unlocked-device requirement, on purpose (`KeyVault.kt` `key`; Mobile-Client.md: the outbox and a ring need the keys on a locked phone), so the phone's own lock is the only local gate (Platform) | N/A | No local authentication either; the OS key store's own rules guard the keys (the Keychain item's owning app, an unlocked Secret Service collection, the Credential Manager's user), Platform | - |
| [MASVS-AUTH-3](https://mas.owasp.org/MASVS/controls/MASVS-AUTH-3/) | Extra authentication before sensitive operations | MASWE-0019 (L1, L2), MASWE-0023 (L2), MASWE-0024 (L2), MASWE-0025 (L2) | Gap | Met: the server's step-up refuses a key, an app password or a stale sign-in for the actions it guards (`crates/moqui-core/src/service/recent_auth.rs` `require_recent_auth`; framework V7.5.1); autofill as in AUTH-1; a shared-mode account's store, chat store keys and entry are deleted at sign-out (`tauri/commands.rs` `signed_out`, `remove_account`). Not met: in the app that step-up can never pass (N1); a personal account's mail and chat stay on the phone after sign-out (SEC-CLI-08, Info), a removed account's `.db.old` may stay (SEC-CLI-95, Info), its notifications and shortcuts stay (SEC-CLI-100, Info); a sign-out the server does not hear of leaves the key valid there (N4); no re-authentication when the app resumes (`mobile/src/lib.rs` `resumed`); the key renews itself with no absolute lifetime (framework V7.3.2, Gap); no trusted confirmation or user-bound signature for a critical action (MASWE-0025, notes) | Gap | Client mode as the phone, less SEC-CLI-100: N1, N4, SEC-CLI-08, SEC-CLI-95, no lock on return, framework V7.3.2. Node modes: the node's own step-up works in the window, which keeps the node's session cookie (`desktop/src/node/cookies.rs`, the file `node-cookies`, 0600); the same MASWE-0025 note | to write: Rust (a shared account's sign-out deletes its store, keys and entry; `forget` removes `<db>.old` once SEC-CLI-95 is fixed; N1 once fixed: a re-authentication through the proxy lets the retried action pass, against a test server); device (a signed-out account's notifications go, once SEC-CLI-100 is fixed) |
| [MASVS-NETWORK-1](https://mas.owasp.org/MASVS/controls/MASVS-NETWORK-1/) | All traffic encrypted, certificate and name checked | MASWE-0026 (L1, L2), MASWE-0027 (L1, L2) | Configuration | App: every request and socket of the app is Rust's: reqwest 0.13 with rustls and rustls-platform-verifier (`client/http.rs` `client_with`; no `danger_*` option in any client crate), and the sockets rustls with `with_safe_default_protocol_versions`, `with_platform_verifier` and the server's name (`client/socket.rs:245-256`); `base_url` refuses `http://` but to loopback (`client/account.rs:186-213`); the verifier is Android's trust manager (`mobile/src/android.rs` `init_verifier`), and when it does not start the app makes no request (`mobile/src/lib.rs` `network_ready`, `ShellHost::network_ready`). Platform: no network security config, so at targetSdk 37 the WebView and the trust manager take only system CAs (map); the patched wry overrides no `onReceivedSslError`. Configuration: the WebView's own loads are kept off clear text only by the manifest's `usesCleartextTraffic` (`AndroidManifest.xml:48`), `false` by default and `true` in the `debug` build type (`build.gradle.kts:45`, `:61`). Pushes cross FCM or a UnifiedPush distributor sealed to the account's keys | Gap | Client mode as the phone (App; the OS store through rustls-platform-verifier). The updater's feed must be https (`desktop/src/updates.rs` `has_feed`; the plugin refuses another scheme in a release build, `tauri-plugin-updater` 3.0.0-alpha.3 `src/config.rs:199-219`); its download URL may be http with only a warning (`src/updater.rs:829-836`), the minisign signature covering the bytes, so https there is the feed's (Configuration). Node modes: the window reaches the node in process or on loopback HTTP; the node's outbound links are the framework's (V12.3.1, V12.3.2: Configuration); a paired edge link is TLS with a pinned key. Not met: a server page's `http://` subresources load in clear text on the app origin (N2, likely) | `client/account_tests.rs` `plain_http_is_for_this_machine_only`; `client/socket_tests.rs` `a_page_opens_only_the_servers_sockets`; `tauri/scheme_tests.rs` `with_no_secure_connection_the_pages_answer_from_the_store_or_as_offline`; `desktop/src/updates_tests.rs` `feed_needs_a_pubkey_and_https_endpoints`; to write: Rust (the client's requests and sockets refuse a self-signed certificate and a wrong name), Android static (release `usesCleartextTraffic` false; no network security config admitting user CAs or clear text), device (a server page's http image refused on the phone; N2 on a CEF build) |
| [MASVS-NETWORK-2](https://mas.owasp.org/MASVS/controls/MASVS-NETWORK-2/) | Pin the identity of endpoints the publisher controls | MASWE-0028 (L2) | Gap | No pinning: every server's certificate is taken on any CA of the OS store (`client/http.rs`, `client/socket.rs`); `<client-conf>` has no pin setting, so a build made for one organization's server cannot pin it (`client/conf.rs` `ClientConf`, `mobile/client-conf.xml`); the push services are Google's and the distributor's (N6) | Gap | Met for the edge link (App, the framework's code in the node): a paired node pins the edge's link key (`crates/moqui-host/src/edge_link/pair.rs:217-256` `ServerTrust::Pinned`, `dial.rs:266`, `tls_pin.rs` `PinVerifier`). Not met: client-mode servers as on the phone; the updater feed, the publisher's own endpoint, is not pinned and its answer is not signed (the artifact's minisign key is built in; SEC-CLI-98) (N6) | `crates/moqui-host/src/tls_pin_tests.rs` `a_public_key_pin_holds_across_certificates_made_from_the_same_key` (the edge link's pin only); otherwise - |

## NOTES

### Sources

- The controls: MASVS v2.1.0, each control's page. The weaknesses: the front matter of the OWASP MASWE repository's
  `weaknesses/MASVS-AUTH` and `weaknesses/MASVS-NETWORK` files, read 2026-11-19 (the site's pages are mostly navigation
  to a fetch). Their profiles are L1, L2 and EUDIW; none of these eleven is of profile R or P only, so none is N/A by
  the R decision, and EUDIW is outside the decided profiles. Cross-mappings: MASWE-0018 is also PLATFORM-1 and
  STORAGE-2, MASWE-0019 is on AUTH-1 and AUTH-3, MASWE-0020 and MASWE-0022 are also CRYPTO-2, MASWE-0023 is also
  PLATFORM-3. The MASWE mapping is today's, kept after v2.1.0.

### Weaknesses weighed

- **MASWE-0018 (components without authentication or authorization).** Read: the manifest (of the app's own
  components only `.MainActivity` and `.CallConnectionService`, the latter behind `BIND_TELECOM_CONNECTION_SERVICE`,
  are exported; `DebugRingReceiver` only in debug, behind `DUMP`; the UnifiedPush connector's own receiver and
  service are exported by the library, and a push that does not open with the account's keys is dropped, per the map),
  the link handling in `mobile/src/lib.rs` `on_event` (SSO by state, room by HMAC,
  call and dial by nonce, join to an existing account), the shell's nonce, the desktop's capability gate, the token
  handling (the server validates the key on every request; the app validates nothing itself and needs nothing). The
  password sign-in is the app's own page for its own server (first-party, not a third party's page in a webview); SSO
  is in the system browser. Not met: the open register entries in the AUTH-1 row; the PLATFORM reader will cite the
  same ones.
- **MASWE-0019 (credential autofill).** Met as far as the apps can: the fields carry `autocomplete`, a `q-form` wraps
  them, the one-time code is marked, SSO uses the system browser, and nothing in the patched wry or the Kotlin turns
  autofill off. A password manager keys the saved password by `moqui-shell.localhost`, one origin for every server
  (the server field, `autocomplete="url"`, tells them apart); no app-to-site association is possible for servers the
  user chooses; passkeys only through an identity provider in the system browser.
- **MASWE-0020, 0021, 0022 (local authentication).** Nothing to weigh: the apps have no local authentication. The one
  path where the phone shows the app's pages past its own lock is an answered call (`CallManager.kt`
  `showOverLock`, `leaveLockScreen`: the call screen only, leaving it asks for the unlock); see "Not read".
- **MASWE-0023 (step-up).** The server's (`require#RecentAuth`, five minutes, never by a key) is the only step-up; the
  apps add none of their own and need none for their local actions (removing an account, a shared sign-out, both
  confirmed in a dialog). In the apps it cannot be satisfied (N1).
- **MASWE-0024 (data after the session ends).** Met: a shared account's data and keys go at sign-out; the server's
  sessions for the key end with the key. Not met: SEC-CLI-08, SEC-CLI-95, SEC-CLI-100, N4; no lock on resume; no
  absolute lifetime for a device key (framework V7.3.2).
- **MASWE-0025 (non-repudiation).** Not met and not filed: the device key is a bearer key, and no critical action is
  confirmed through Android's protected confirmation or signed by a key bound to the user. It is a feature the apps
  never claimed; the owner decides whether the business apps (approvals, payments in mr-boss) want it, or call this
  weakness out of scope.
- **MASWE-0026 (clear text).** The Rust side refuses plain http to anything but loopback; the WebView by the release
  manifest; the desktop's CEF does not (N2). Loopback http (N5) does not leave the device and does not change the
  status. The updater's download may be http (signed bytes; the feed's choice). The desktop's window to the sidecar is
  loopback HTTP.
- **MASWE-0027 (certificate checks).** Every TLS client of the apps uses the platform verifier with the server's name
  (`socket.rs:255`, reqwest's default); no `danger_accept_invalid_certs` or custom verifier in the client crates; the
  updater's `dangerous*` options are not in the generated config (`scripts/moq/desktop.sh` `desktop_updater_config`).
  A verifier that fails to start on Android leaves the app offline rather than unverified.
- **MASWE-0028 (pinning).** Only the desktop node's edge link pins (after a WebPKI pairing whose link key fingerprint the
  operator confirms).

### Hard calls

- **AUTH-1 is Gap on Low and Info entries.** The protocols are sound; the Gap is MASWE-0018's IPC and deep-link
  entries (SEC-CLI-88 Low, the Info ones, and SEC-CLI-81's open part). They are as much PLATFORM-1's; filed here
  because MASWE-0018 maps AUTH-1 too.
- **AUTH-2 is N/A, not Gap.** The control governs local authentication an app performs; these perform none, and no
  decision is left to the client. If the owner wants an app lock, its absence belongs under AUTH-3 (MASWE-0024: no
  re-authentication on resume), where it is already counted.
- **NETWORK-1 on the phone is Configuration, not App.** The app's own traffic is App, but the WebView's (server pages'
  subresources) is kept off clear text only by the build's manifest placeholder, which the `debug` build type turns
  the other way.
- **NETWORK-2 is Gap, not N/A.** The published app talks only to servers its users choose, so the project controls no
  endpoint to pin, and N/A could be argued for the store build. But a build is made for one organization
  (`client-conf.xml` says so for shared phones), whose server the builder does control, and there is no way to pin it;
  and the desktop updater's feed is the publisher's own endpoint. The owner may take N/A for the generic build.
- **The desktop's node modes inherit the framework.** The node's outbound links are the framework's V12 rows
  (Configuration) and its sign-in the V6 and V7 rows; they are not re-judged here.

### New findings

- **N1 (Low; likely: confirmed in code, not run). In the apps a step-up the server asks for can never pass.** A
  re-authentication (`/ReAuth/password`, `reauthenticate#User`) records the sign-in in the server's session
  (`crates/moqui-core/src/user/login.rs:1340-1358` `note_recent_auth_at`, read by `recent_auth`, `:1388-1393`). A
  page's requests in the apps carry no session: the proxy keeps no cookie and drops `Set-Cookie`
  (`client/http.rs:27-42`, `client/proxy.rs:61-72`, the key added at `:175-177`), so each request is a new session
  signed in by the key, which never counts as recent. `moqui.reauth.retry` asks, then sends the action again
  (`runtime/components/base/webroot/screen/webroot/js/WebrootReAuth.js:116`), and it is refused again; an SSO-only
  account's reauth goes to `/sso/login` in the webview, which the app sends to the system browser. So every action
  behind `require#RecentAuth` fails closed in the apps: starting or deleting a chat key backup, a cross-signing reset,
  revoking a device's chat keys, adding or ending a factor, an app password, an SSH key, changing the account's email.
  The user must use a browser, including to revoke a lost device's keys. Fix: have the server note a
  re-authentication made with a device key against that key (its `UserLoginKey` row) for the five minutes, or take
  the password with the guarded action in one request.
- **N2 (Low; likely, to check on a CEF build). On the desktop a server page's `http://` subresources load in clear
  text.** The pages are on `http://moqui-app.localhost` (`tauri/lib.rs:62`), an origin whose scheme Chromium does not
  treat as restricting mixed content, and the server's default CSP is not passed to them (`tauri/scheme.rs:326`,
  SEC-CLI-04), so nothing upgrades or blocks an `http://` image, script or fetch; `desktop/src/lib.rs:160-178` sets
  no switch or policy. On the web the same page, on https, has such loads upgraded or blocked. Reached by: a network
  observer or attacker on the path to a host that a server page or its users' content names by http (an image in
  `allow-html="safe"` rich text such as a Chatter entry, an email after "Show images"): a read receipt and an image
  swap; a script only if a server page names an http one. The node origins (`http://moqui-node.localhost`,
  `http://127.0.0.1:<port>`) are the same. The phone's release build refuses such loads (`usesCleartextTraffic`
  false). Fix: add `upgrade-insecure-requests` to every server document answered on the app and node origins, or
  refuse a page's http request to a host that is not loopback in the runtime's request handler.
- **N3 (Low; confirmed in code, residual of SEC-CLI-01). In sidecar mode, or with the tray's ports on, any local user
  can create the desktop node's first administrator until the owner does.** The node starts with
  `initial-admin-enabled` true on every start (`desktop/src/node/mod.rs:133-141`) and the form takes a loopback peer
  with no forwarding header (`crates/moqui-core/src/user/setup.rs:46-68`), which every local account is. The map says
  so (`docs/security/Attack-Surface-Clients.md:21`); no register entry holds it, and SEC-CLI-01's suggested fix (the app
  makes the first administrator, or a setup secret) was taken only for remote callers. Needs a multi-user machine and
  the window before the owner finishes setup. Fix: in the node modes have the app create the first administrator from
  its first-run window, or require the setup secret, which the app can read, from every caller.
- **N4 (Info; confirmed in code). A sign-out the server does not hear of leaves the device key valid there.** `revoke`
  is skipped when the app cannot make requests and only logs a failed `/rest/logout`; the key is then forgotten here
  (`tauri/commands.rs:409-423`, `client/login.rs:46-67`), valid on the server for the rest of its life, 90 days by
  default (`MoquiDefaultConf.xml:637` `device-expire-hours`), with no retry. Only a copy taken before the sign-out could
  use it. Fix: keep a sealed "to revoke" list and revoke when the server is next reached, or tell the user to remove
  the device from another one.
- **N5 (Info; confirmed in code). A release build accepts `http://localhost`, `127.0.0.1` and `[::1]` as a server.**
  `base_url` (`client/account.rs:199`) allows them for development (`adb reverse`). On a phone any app may listen on a
  loopback port, on a desktop any local user, so a user persuaded to type such an address hands that listener the
  password and then the key. Fix: allow loopback http only in a debug build or behind a developer setting.
- **N6 (Info; design). No identity pinning anywhere in the client.** No pin for a server (no `<client-conf>`
  attribute, no pin on first use), and the desktop updater's feed, the publisher's endpoint, is unpinned. Fix, if the
  owner wants L2 here: a `client-conf` list of SPKI pins per server host, checked in `http.rs` and `socket.rs` by a
  verifier over the platform one, and a pin (or a signed feed) for the updater.

### Not read, or read only in part

- rustls-platform-verifier's Kotlin component is a Maven artifact, not in the cargo registry; only its Rust side
  (`verification/android.rs`: the trust manager's answer, then the name in Rust) and README were read. That the
  trust manager takes only system CAs rests on Android's default for targetSdk 24 and later with no network security
  config (map).
- `tauri-runtime-cef`'s scheme handling and Chromium's mixed-content rule for its origins (N2) were not read; the
  certificate-error default of CEF was taken as Chromium's (cancel).
- That Android's WebView refuses clear text under `usesCleartextTraffic="false"` (for targetSdk 26 and later) is
  Android's documentation, not run.
- The incoming call over the lock screen past `CallManager.kt` `showOverLock`, `leaveLockScreen` and `changed`:
  whether every way off the call screen sends `offScreen` (`WebrootCall.js`) was not read, as the map's open
  questions say. It is the one way the app's pages show without the phone's unlock.
- The updater's signature check (`tauri-plugin-updater` `src/updater.rs` around 1932-1940) was not re-read: only its
  transport rules (`validate_endpoints`, the download's scheme warning).
- The server's `/sso/appLogin`, `/sso/appToken` and `renew#UserDeviceKey` were not re-read (framework V10 and V7
  rows).
