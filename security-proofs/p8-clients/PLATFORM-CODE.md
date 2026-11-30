# P8a fragment: MASVS-PLATFORM and MASVS-CODE

Reader of MASVS v2.1.0 groups PLATFORM (1 to 3) and CODE (1 to 4), 2026-11-19. Read only: nothing built or run.
Weakness ids and profiles are from each control's page and the MASWE front matter (OWASP `maswe` repository, `main`).
None of these weaknesses carries the P profile; those that are R only (MASWE-0057, MASWE-0063) are N/A by the owner's
decision. "N1" and the like are the new findings under NOTES.

## MATRIX

| Control | Topic | Weaknesses | Mobile | Mobile evidence | Desktop | Desktop evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MASVS-PLATFORM-1 | Intents, links and other IPC handled safely | MASWE-0018 (L1, L2), MASWE-0029 (L1, L2), MASWE-0030 (L1, L2), MASWE-0031 (L1, L2; iOS only), MASWE-0032 (L1, L2) | Gap | Met: only `.MainActivity` (launcher, `VIEW` for `/sso`, `/room`, `/join`) and `.CallConnectionService` (guarded by `BIND_TELECOM_CONNECTION_SERVICE`) are exported; the receivers, services and `FileProvider` are not (`gen/android/app/src/main/AndroidManifest.xml:51-140`). Every PendingIntent is explicit and immutable but a Reply's, which is mutable with its ids in the data (`ChatNotifications.kt:387-422`, `CallService.kt:117-136`, `MainActivity.kt:268-270`). A link acts only when proven (`src/lib.rs:355-398` `on_event`): SSO by state and PKCE (`moqui-client/src/sso.rs:140` `callback`, `moqui-client-tauri/src/commands.rs:322` `sso_returned`), a room link by the app's own HMAC compared in constant time (`src/calls.rs:164` `room_link_of`), call and dial links by a one-time native nonce (`src/native.rs:104`, `:128`), a join link by host and token shape (`src/join.rs:76`). The one-time code reaches the clipboard only on the user's tap, marked sensitive on Android 13+ (`ChatActionReceiver.kt:60-74`). Implicit intents carry only what the user asked for (a URL of five schemes, `src/android.rs:422` `open_url`; a calendar entry, `CalendarIntent.kt`). Not met: any app can make the app open a server path through the notification plugin's unsigned `ACTION_MAIN` extra (SEC-CLI-88, `src/lib.rs:196-203`); a web page switches the current account through `/join` (SEC-CLI-99); the `FileProvider` spans the external root and the cache (`res/xml/file_paths.xml:3-4`, SEC-CLI-89). MASWE-0031: N/A, no iOS build. | Gap | By analogy the IPC is the OS links and the single-instance socket. Met: a `mailto:`, `tel:` or `sip:` link opens Compose or the Dialer filled in through `query_pairs_mut`, and the user sends or calls (`src/os/links.rs:44` `route`); launch arguments count only as links of the four schemes (`:35` `from_args`); the SSO hand-back is taken only for the waiting state (`sso_returned`); a later launch's message is at most 64 KiB under its header line and yields only those links (`src/os/instance.rs:31-49`). Not met: a node page sets where those links open, kept across runs (SEC-CLI-05, deferred); the socket is made with the umask's mode and restricted after `bind` (SEC-CLI-09). Clipboard: pages only, through CEF. MASWE-0031, MASWE-0032: N/A, no iOS extensions or Android intents on a desktop. | `calls_tests.rs` `a_room_link_names_a_real_account_and_opens_only_when_this_app_signed_it`, `a_call_link_is_taken_only_with_the_nonce_made_for_that_call_once_and_soon`; `dial_tests.rs` `a_dial_link_is_read_only_with_a_nonce_and_carries_no_number`; `join_tests.rs` `a_join_link_refuses_another_path_scheme_host_or_token`; `moqui-client/src/sso_tests.rs` `only_the_pending_sign_ins_hand_back_gives_its_code`; `ChatNotificationsTest.anActionTakesItsRoomFromItsDataNotItsExtras` (device); desktop `os/links_tests.rs`, `os/instance_tests.rs`, `bridge_tests.rs` `a_comms_root_is_an_app_path_only`; to write: Android static (exported components and their permissions, PendingIntent flags, `file_paths.xml`) |
| MASVS-PLATFORM-2 | Webview settings keep native power from page content | MASWE-0033 (L1, L2), MASWE-0034 (L1, L2), MASWE-0035 (L1, L2); MASWE-0063 (R: N/A) | Gap | Met: the patched wry gives Tauri's scripts and IPC to the main frame of the two app origins only (`patches/wry/src/android/kotlin/RustWebView.kt:30-36`, `Ipc.kt:23-36`), opens no window without a gesture (`RustWebView.kt:28`), and leaves a frame's navigation to the frame (`RustWebViewClient.kt:60-70`); no TLS error handler is set, so the WebView's default cancel holds (Platform). The one webview goes only to the shell, the account's server pages and `about:blank`; the web opens outside (`src/host.rs:211` `goes`). The shell's commands need the shell's origin and its current load's nonce (`host.rs:169`, `:716`), so a server page has only the sockets, outbox, drafts, `file_save`, `notify`, `open_external` and `scheme_fetch`, never the device key. The shell runs under `SHELL_CSP` (`moqui-client/src/assets.rs:35-40`). File access is the platform default (off at targetSdk 37: Platform). Not met: every page and delegated frame gets camera, microphone and location with no prompt (SEC-CLI-90); four shell commands check only the last load's origin (SEC-CLI-97); `scheme_fetch` takes the caller's own `Origin` and `Sec-Fetch-*` (SEC-CLI-06); server pages run with no CSP (SEC-CLI-04), on one origin for every account (SEC-CLI-81, fixed in part); the proxy's cross-site check never sees `Sec-Fetch-*`, so a cross-origin frame in a server page gets GETs sent with the device key (N1). Content access is left at its default, on (hard call). | Gap | Met: capabilities by window and origin (`src/bridge.rs:166` `capability`; `src/client/windows.rs:96` `add_capabilities`), so an app window has none of the shell's commands; camera and microphone only for the app's own origins (`bridge.rs:416-440`); downloads only from the node or the shell (`bridge.rs:378`); a client window stays on its origin (`client/windows.rs:190` `goes`); the DevTools port only in a development run with its variable (`src/lib.rs:160` `cef`); a server's worker script refused (`moqui-client-tauri/src/scheme.rs:437`); the hidden PDF window fails its page's requests (map). CEF runs Tauri's scripts in the main frame only and tags each IPC message with its frame's URL (map: `docs/ui/Mobile-Client.md:44`). Not met: the node-mode main window passes every scheme but five (SEC-CLI-03, deferred); the server's CSP is dropped (SEC-CLI-04); the shell's commands are not bound to a load (SEC-CLI-07); the Linux AppImage runs Chromium without its sandbox where user namespaces are restricted (N2); N1 on the client schemes and on the in-process node's scheme. Other permission kinds are left to CEF (not read). | `host_tests.rs` `only_the_shells_current_load_with_its_nonce_has_the_shells_commands`, `the_one_webview_goes_to_the_shell_and_the_servers_pages_and_the_web_goes_outside`; `lib_tests.rs` `the_bridge_defines_the_adapter_on_the_apps_two_origins_only`, `every_command_of_the_handler_is_in_the_manifest_and_allowed`; `scripts/android-frames.py` (device); `bridge_tests.rs` `the_capability_resolves_against_the_built_acl_to_the_bridge_commands_only`, `the_camera_and_microphone_are_only_for_the_app_s_own_pages`; `client/windows_tests.rs` `each_window_stays_on_its_origin`, `an_app_window_has_the_outbox_but_none_of_the_shells_commands`; `moqui-client-tauri/src/scheme_tests.rs` `no_servers_worker_runs_on_the_apps_origin`; `moqui-client/src/assets_tests.rs`; to write: Rust (N1), device (SEC-CLI-90's permission handler) |
| MASVS-PLATFORM-3 | What the screen shows does not leak sensitive data | MASWE-0023 (L2), MASWE-0036 (L2), MASWE-0037 (L2), MASWE-0038 (L2), MASWE-0039 (L2), MASWE-0040 (L2) | Gap | Met: the password field is masked (`crates/moqui-desktop/shell/screens/SignIn.qvue:32`, the shell both apps carry); `FLAG_SECURE` is held by reason: a view-once photo always, an encrypted room or the whole app by the user's chat setting (`ScreenSecurity.kt`, `src/commands.rs:295` `secure_screen` for the shell only, `WebrootChat.js` `chat.screen`); a chat push carries no text for an encrypted room or with previews off (`ChatNotifications.kt:175-260`; the server's payload, `ChatPushServices.xml:37-38`, `CHAT_NOTIFY_PREVIEW`), and a page's own notification none for a disappearing message (`WebrootChat.js:718`); a code's notification is private with a public version (`:246-256`); over the lock screen the app shows only the answered call's screen (`CallManager.kt:584` `leaveLockScreen`, `:593` `ownsLink`). Not met: screenshots and the recent-apps thumbnail show chat and mail unless the user turned screen security on (default off); no overlay defence (no `filterTouchesWhenObscured` or `setHideOverlayWindows`), which Android 12+ supplies but minSdk 26 reaches 8 to 11; no view marked sensitive for accessibility services; no local re-authentication anywhere (no `BiometricPrompt` or device credential); the code is shown on a lock screen left at "show all content" (N4, to check); a signed-out account's notifications stay (SEC-CLI-100). | Gap | Met: the same masked password field; notifications follow the same preview setting (map: `docs/ui/Desktop-Client.md:454`). Not met: no capture protection, a view-once photo included (no `secureScreen` in `src/bridge.js`; the window's content protection unused); no local re-authentication. MASWE-0039 and MASWE-0040: N/A, no overlay or accessibility-service attack of that kind on a desktop window. | `ChatNotificationsTest.aMentionGoesToMentionsAndAnEncryptedRoomShowsNoText` (device); `CallRulesTest.onlyTheLinkMadeForTheAnsweredCallShowsOverTheLockScreen`; to write: device (`FLAG_SECURE` held while a view-once photo shows; a code's notification on a locked screen) |
| MASVS-CODE-1 | Runs on, and is built for, a current OS | MASWE-0039 (L2), MASWE-0041 (L2), MASWE-0042 (L1, L2) | Gap | Configuration for L1: `targetSdk = 37` and `compileSdk = 37` (`gen/android/app/build.gradle.kts:42-48`, MASWE-0042). Not met at L2: `minSdk = 26` (`:47`; `tauri.conf.json` `minSdkVersion`) installs on Android 8.0 to 9, which get no security updates, and on 8 to 11 without the platform's overlay touch filter (MASWE-0041, MASWE-0039; N7). In part: the bridge says when the WebView has no web message listeners (`src/bridge.js:20-31`), and encrypted calls need WebView 141 (`CallManager.kt:636`). | Gap | By analogy the web engine is the bundled CEF of the pinned `tauri-runtime-cef` (`crates/moqui-desktop/Cargo.toml:61`), current when built (Configuration, MASWE-0042). Not met: no OS minimum is set (`tauri.conf.json` has no `bundle.macOS.minimumSystemVersion`; Tauri's default applies, not checked) and nothing refuses an OS past its support; the floor is what CEF itself needs (not checked). | to write: Android static (minSdk and targetSdk floors) |
| MASVS-CODE-2 | A way to make users update | MASWE-0043 (L2) | Gap | Nothing updates the app or blocks an old build: no Play in-app update and no minimum version; the server's `clientApi` is a feature level, and the shell only says to update when the server's is newer (`crates/moqui-desktop/shell/screens/Root.qvue:422-426`, `moqui_client::login::CLIENT_API`). | Gap | Configuration in part: a bundle built with `MOQUI_DESKTOP_UPDATER_PUBKEY` and `MOQUI_DESKTOP_UPDATER_ENDPOINT` has the updater (`scripts/moq/desktop.sh:343-368`; `src/updates.rs:74-101` `setup`, `has_feed`). The check runs only from the tray and installing is the user's choice (`updates.rs:121-224`); no automatic check, no refusal to run an old version; the same shell notice. The signature check, read in full, is sound but for SEC-CLI-98 (NOTES). | `updates_tests.rs` `feed_needs_a_pubkey_and_https_endpoints` (the feed part) |
| MASVS-CODE-3 | Components free of known flaws; toolchain hardening on | MASWE-0044 (L1, L2), MASWE-0045 (L2), MASWE-0046 (L2), MASWE-0047 (L1, L2), MASWE-0048 (L1, L2) | Gap | Met: TLS is rustls with Android's verifier, the crypto is RustCrypto, the Android Keystore's AES-GCM and `getrandom`, the room link an HMAC-SHA256, the updater minisign: no primitive of the app's own (MASWE-0047; `src/android.rs:112` `init_verifier`, `src/push.rs`, `src/calls.rs` `room_link_signature`). Rust's defaults give PIE, NX and RELRO (Platform, MASWE-0045; not checked on a built `.so`). Deprecated calls are behind version checks or harmless (`onBackPressed`, the pre-8.1 lock flags; MASWE-0046). The patched wry is vendored and `./moq android` stops on any other wry (`patches/README.md`). Not met: no advisory scan reaches the app. `deny.toml` checks the workspace graph for x86_64 Linux only, and `cargo deny` runs in no pipeline (framework matrix V15 15.2.1); the client crates' lock files are not kept (`.gitignore:118-125`); Gradle has no dependency verification and its wrapper no checksum (N3). Tauri and its plugins are alpha releases pinned by `=` (`crates/moqui-mobile/Cargo.toml:26-29`). | Gap | The same scan gap (N3). The bundled Chromium (`cef` 154.5.0) changes only when the user installs an update (CODE-2). The CEF archive is checked against a SHA-1 from the same CDN's index (`download-cef` 3.0.0 `src/lib.rs:173`, `:256-262`). The updater links `ring`, which `deny.toml` bans in the workspace (`tauri-plugin-updater` 3.0.0-alpha.3 `Cargo.toml` `rustls` with `ring`). macOS signing adds `disable-library-validation` for CEF (`entitlements.plist` comment; the Tauri CLI's). | to write: Android static (pinned versions, no dynamic or snapshot versions, a wrapper checksum) |
| MASVS-CODE-4 | Input from outside is checked before use | MASWE-0029 (L1, L2), MASWE-0034 (L1, L2), MASWE-0035 (L1, L2), MASWE-0045 (L2), MASWE-0049 (L2), MASWE-0050 (L1, L2); MASWE-0057 (R: N/A) | Gap | Met: each command checks its arguments in the host (`src/commands.rs`: `clip`, `external_url`'s five schemes, `contact_term`, `contact_numbers`, `calendar_insert`; `src/host.rs:239` `server_path`; `src/scheme.rs:199` `fetch_request`, same origin and 25 MiB at most); links and intents as in PLATFORM-1; a push opens only with an account's own keys and its ids are checked (`UnifiedPushService.kt`, `ChatRules.accountId`, `plainId`); the proxy keeps a page on its server's paths with fifteen headers (`moqui-client/src/proxy.rs:37`, `:214` `upstream_url`); the store binds its SQL values and its table names are constants (`moqui-client/src/store/`). Not met: SEC-CLI-88, SEC-CLI-06, SEC-CLI-97, SEC-CLI-86 (one server's clock rules another's expiry), SEC-CLI-85 (`Clear-Site-Data` passed), N1. MASWE-0049: the server's pages are remote code by design, kept from the shell's commands by the nonce (hard call). | Gap | Met: OS links and launch messages (PLATFORM-1); `external_url` (`src/bridge.rs:464`); `set_comms_root`'s shape (`:355`); the in-process node scheme's path and header filter (`src/node/scheme.rs:120-147`); the same proxy and store. Not met: a release build runs the first runtime it finds in its working directory or beside itself, unchecked, and loads its components (SEC-CLI-91, MASWE-0049); a download's name keeps bidirectional controls (SEC-CLI-87); SEC-CLI-05; N1 on both schemes. | `moqui-client/src/proxy_tests.rs` `a_page_reaches_only_paths_on_its_server`, `a_request_another_site_started_is_refused`; mobile `scheme_tests.rs` `a_pages_fetch_through_the_host_stays_on_its_origin`; `commands_tests.rs` `only_the_webs_and_the_handlers_links_open_outside_the_app`, `the_phone_book_is_asked_only_a_term_and_e164_numbers`; `node/scheme_tests.rs` `only_a_get_navigation_may_come_from_another_site`; `runtime_dir_tests.rs`; to write: Rust (N1: a GET with neither `Origin` nor `Sec-Fetch-*` from a frame) |

Counts: mobile Gap 7; desktop Gap 7. Each row's evidence names what is met; the status is the part not met.

## NOTES

### The weaknesses weighed

- **PLATFORM-1.** MASWE-0018: exported components and their permissions read in the manifest (with the `debug` and
  `fcm` source sets: `DebugRingReceiver` is exported but needs `DUMP`, `PushService` is not exported). MASWE-0029:
  every link kind `on_event` takes, in Rust, and the Kotlin that makes them. MASWE-0030: the one clipboard write of the
  native code; a page's writes are the WebView's (user gesture). MASWE-0031: iOS only, and there is no iOS build
  (`gen/` holds Android only): N/A. MASWE-0032: every `PendingIntent` and every implicit `Intent` in
  `gen/android/app/src` and the wry Kotlin. Desktop: the OS links, the deep-link scheme and the Unix socket stand for
  IPC; Tauri's page IPC is weighed under PLATFORM-2 (MASWE-0033).
- **PLATFORM-2.** MASWE-0033: the capabilities, every command's own check, the mobile nonce, the wry patch. MASWE-0034:
  file and content access, the `FileProvider`, the navigation handlers. MASWE-0035: what each webview may load, the
  CSP, the frames, the proxy's cross-site check. MASWE-0063 is R only: N/A (the debug WebView and DevTools were read
  anyway: off in a release build; desktop DevTools only in a development run).
- **PLATFORM-3.** All six are L2. MASWE-0023 is weighed as local re-authentication before sensitive screens or actions;
  the server's step-up is the framework matrix's. MASWE-0039 and MASWE-0040 are N/A on the desktop (Android
  overlays and accessibility services).
- **CODE-1.** MASWE-0042 is the only L1 weakness (met by targetSdk 37). MASWE-0041 and MASWE-0039 (L2) make it a Gap.
- **CODE-2.** MASWE-0043 (L2): weighed as "can an old build be made to stop"; a notice or a manual updater is not that.
- **CODE-3.** MASWE-0044 and MASWE-0048 as process (is there a scan, a lock, verification of what is fetched);
  MASWE-0045 by the toolchain's defaults; MASWE-0046 by a search for deprecated calls in the Kotlin; MASWE-0047 by the
  crates behind TLS, sealing and signatures. I did not check any version against an advisory database.
- **CODE-4.** MASWE-0029, 0034 and 0035 as in PLATFORM-1 and 2; MASWE-0045 as in CODE-3; MASWE-0049 by what code the
  app runs that it did not ship; MASWE-0050 by every value from a page, a link, a push, a server answer or a file.
  MASWE-0057 is R only: N/A.

### The desktop updater's signature check (read in full)

`crates/moqui-desktop/src/updates.rs`, `scripts/moq/desktop.sh:337-432`, and `tauri-plugin-updater` 3.0.0-alpha.3
(`src/updater.rs`, `src/config.rs`, `src/lib.rs`) with `minisign-verify` 0.3.0:

- The plugin is registered only with a public key and HTTPS endpoints (`has_feed`); the plugin also refuses a non-HTTPS
  endpoint in a release build (`config.rs` `validate_endpoints`). The build script refuses a key that is not base64 and
  an endpoint with a quote, a backslash or another scheme, and needs the signing key in the environment.
- No `dangerous*` option and no custom version comparator are set, so the default holds: the announced version must
  be greater than the running one (`updater.rs:716`).
- The bytes are verified after download (`:893`) and again by `install` (`:925`): Ed25519 over the BLAKE2b prehash,
  the key id must match, and the global signature covers the trusted comment (`minisign-verify` `verify`,
  `verify_ed25519`); legacy (not prehashed) signatures are allowed (`:1909`, `allow_legacy` true), still Ed25519.
- The signed version is compared with the announced one only when the signature carries one. The bundle step and
  `resign_desktop_update` both sign with the version (`tauri-cli` `bundle.rs:312`, `desktop.sh:417-432`), so only an
  artifact ever signed without one by the same key could be paired with a newer announced version:
  `requireSignedVersion` is off (SEC-CLI-98, Info, as recorded).
- What stays unsigned: the feed's answer (version, notes, URL). The notes are not shown; the version is a parsed
  semver. The download URL may be plain HTTP with a warning only (`:833`); the signature still covers the bytes.
- The feed's JSON and the whole artifact are read into memory with no size limit (`:625`, `:889`; N8).
- On Linux a `.deb` is written into a fresh temporary directory and installed with `pkexec` (or a `sudo` the plugin
  asks the password for through zenity or kdialog); an AppImage replaces itself through a rename in a temporary
  directory on the same mount. Both after the check.

### Hard calls

- **Every row is a Gap.** Most rows have strong App evidence; the rule takes the unmet part. The unmet parts in
  PLATFORM-1 desktop (SEC-CLI-05, Low, deferred) and CODE-1 desktop (no OS minimum) are the thinnest; CODE-1 desktop
  could be argued N/A (the desktop's "platform" for web content is the bundled CEF, not the OS), but an OS minimum is a
  real setting there, so it stays a Gap.
- **Screen security by default.** `FLAG_SECURE` is automatic only for view-once media; the rest is the user's setting
  (`CHAT_SCREEN_SECURITY`, default off). I counted the default-off app-switcher thumbnail as the unmet part of
  MASWE-0038; others may accept a user setting.
- **Server pages are remote code.** Both apps show the account's server's own pages and scripts by design. I did not
  count that as MASWE-0049: the code comes over TLS from the server the user signed in to, and the shell's commands
  and the device key are kept from it. What is counted are the leaks around it (SEC-CLI-81, -06, -97, N1).
- **Content access on Android.** `allowContentAccess` is left at its default (on) while the non-exported
  `FileProvider` covers the external storage root and the cache (`file_paths.xml:3-4`). A page can then name
  `content://org.moqui.mobile.fileprovider/...` in an image or a frame; the same-origin rule should keep script from
  reading it, and nothing in the app loads such a URL itself. Not tested; worth a device check with SEC-CLI-89's fix.
- **Native dialogs and notifications without an origin.** On the phone a page's `alert`, `confirm` and `prompt` are
  native dialogs with no origin shown (`RustWebChromeClient.kt:141`, `:171`, `:208`), and any page may show a native
  notification (`commands.rs:105` `notify`). A page of one server can therefore ask, in the app's own look, for
  another account's password (N9, Info). The desktop's CEF dialogs were not read.
- **The notification's lock-screen claim (N4).** `VISIBILITY_PRIVATE` with a public version hides the content only when
  the user set the lock screen to hide sensitive content, as I understand Android; under the default "show all content"
  the private version shows. Newer Android releases may redact codes themselves. To check on a device before it is
  filed above Info.

### New findings

- **N1 (Low; likely, to check on a build). With no `Sec-Fetch-*` on the app schemes, a GET that a cross-origin frame
  in a page starts reaches the server as the user.** Both runtimes hand the scheme handlers no `Sec-Fetch-*`
  (`crates/moqui-mobile/src/scheme.rs:130`; `crates/moqui-desktop/src/node/scheme.rs:114`; `docs/ui/Mobile-Client.md:60`).
  The proxy's cross-site refusal (`crates/moqui-client/src/proxy.rs:201` `cross_site`) then rests on `Origin`, which a
  navigation or a no-cors GET does not send, and the proxy forwards no `Referer` (`REQUEST_HEADERS`, `:37`), so the
  server's own rule for cross-site GETs (`crates/moqui-core/src/web/mod.rs:663` `started_by_another_site`) sees
  neither. A frame of another origin inside a server page (the server's CSP is dropped in the apps, SEC-CLI-04) can add
  a nested frame or a script whose URL is a non-read-only transition on `http://moqui-app.localhost`; the proxy adds the
  device key and the transition runs; `X-Frame-Options` stops only the display. On the desktop's in-process node the
  scheme lets any cross-site document GET through by design (`node/scheme.rs:116` `navigation`), the host's jar adds
  the node's session cookie, and the frame can withhold `Referer` (`referrerpolicy="no-referrer"`). The same absence
  leaves `worker_request` (`moqui-client-tauri/src/scheme.rs:437`) with only the `Service-Worker` header. Reached by: the
  origin of any third-party frame a server's (or the node's) page embeds. Fix: give server pages in the apps a policy
  with `frame-src` (SEC-CLI-04's fix) and refuse in the scheme a request that is not from the main frame of an app
  origin where the runtime says so (Android's `isForMainFrame`, CEF's request frame); or forward `Referer` and require
  a same-origin one for a GET of a transition that is not read-only. Proof to write: `cross_site` with neither header.
- **N2 (Low; Medium if a Windows build ships; confirmed in code). The Linux AppImage runs Chromium without its process
  sandbox on hosts that restrict unprivileged user namespaces (Ubuntu 23.10 and later).** `tauri-runtime-cef`
  3.0.0-alpha.6 `src/sandbox.rs:88-92` and `src/runtime.rs:3185-3195`; known to the project
  (`crates/moqui-desktop/README.md:237-239`, `scripts/moq/desktop.sh:396`) but not in the register or
  `docs/security/Attack-Surface-Clients.md`. A renderer bug reached by a server's page or its data then runs with the
  user's rights, beside the node's files and the key store; the bundled Chromium is patched only by an update the user
  installs (CODE-2). The same crate states that Windows always runs unsandboxed (`sandbox.rs:35`); no Windows bundle is
  built today (`tauri.conf.json` `bundle.targets`). Fix: make the `.deb` the Linux default, or have the AppImage refuse
  to start without a sandbox (`SandboxPolicy::Required`) with a message; record it in the attack surface.
- **N3 (Low; confirmed in code). No advisory scan or integrity pin covers the apps' dependencies.** `deny.toml` checks
  the workspace for `x86_64-unknown-linux-gnu`; the desktop, mobile and Tauri glue crates are workspaces of their own
  whose lock files are not kept (`.gitignore:118-125`) but copied from the root's and resolved at build
  (`scripts/moq/desktop.sh:50-54`), so Tauri, CEF, wry and the Android target's crates are never checked; `cargo deny`
  runs in no pipeline. Gradle has no `gradle/verification-metadata.xml` or lock, and
  `gen/android/gradle/wrapper/gradle-wrapper.properties` has no `distributionSha256Sum`. The CEF archive is checked by
  a SHA-1 from the same CDN (`download-cef` 3.0.0 `src/lib.rs:173`, `:256-262`). Fix: commit the apps' lock files, run
  `cargo deny check` on each app's manifest for its targets, turn on Gradle dependency verification and a wrapper
  checksum.
- **N4 (Info; to check on a device). A code's notification shows the code on a lock screen left at its default.**
  `ChatNotifications.kt:246-256`: the comment says the lock screen shows no code; with `VISIBILITY_PRIVATE` that holds
  only when the user hides sensitive content. Fix: leave the code out of the notification's text (the Copy action
  has it), or show the room's notification as `VISIBILITY_SECRET` while it holds a code.
- **N5 (Info; confirmed in code). No overlay defence on Android 8 to 11.** No `filterTouchesWhenObscured` or
  `setHideOverlayWindows` (`MainActivity.kt`, `IncomingCallActivity.kt`, the wry Kotlin); Android 12+ filters
  untrusted overlays itself, but minSdk is 26. Fix: `setHideOverlayWindows(true)` (API 31) is moot below 12; set
  `filterTouchesWhenObscured` on the activity's content view, or raise minSdk (N7).
- **N6 (Info; confirmed in code). No screen protection on the desktop, and no local re-authentication in either app.**
  The desktop bridge has no `secureScreen`, so a view-once photo can be captured there; neither app asks for the device
  credential or a biometric before showing the shell and its offline store. Fix: the window's content protection
  while a view-once photo shows (`secureScreen` in `src/bridge.js`); an optional app lock.
- **N7 (Info; confirmed in code). minSdk 26.** `gen/android/app/build.gradle.kts:47`: Android 8.0 to 9 receive no
  security updates. Fix: raise minSdk to a supported release (and drop the pre-8.1 paths).
- **N8 (Info; confirmed in code). The update feed and artifact are read whole into memory.** `tauri-plugin-updater`
  3.0.0-alpha.3 `src/updater.rs:625`, `:889`: a feed's host can make the app allocate without bound when the user checks.
- **N9 (Info; confirmed in code). A server page's native dialogs and notifications carry no origin.** See the hard call;
  `RustWebChromeClient.kt:141-240`, `src/commands.rs:105`. Fix: put the page's host in the dialog's title, or refuse
  `prompt` on the app origin.

### What I could not read or did not run

- Nothing was built, run or tried on a device; N1, N4 and the content-access call need a build.
- `tauri-runtime-cef`'s handling of frames and IPC (the map's claim that CEF runs Tauri's scripts in the main frame
  only), its permission defaults for kinds other than camera and microphone, and whether CEF acts on
  `Clear-Site-Data` (SEC-CLI-85) or registers service workers on a scheme origin.
- The UnifiedPush connector library (its exported receiver and how it authenticates a distributor), the notification
  plugin past `NotificationPlugin.kt:124-131`, and `CallAudio.kt` past its entry points.
- `WebrootCall.js`: whether every way off the call screen sends `offScreen` while the app shows over the lock screen.
- The server's step-up (re-authentication) for sensitive account actions; the framework matrix owns it.
- The minimum OS each bundled CEF needs, and Tauri 3's default `minimumSystemVersion`.
- No dependency version was checked against an advisory database (none was run, by the brief).
