## MATRIX
| Control | Topic | Weaknesses | Mobile | Mobile evidence | Desktop | Desktop evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [MASVS-RESILIENCE-1](https://mas.owasp.org/MASVS/controls/MASVS-RESILIENCE-1/) | Checks that the device or OS is not compromised | MASWE-0051, MASWE-0052, MASWE-0053, MASWE-0054 (all profile R only) | N/A | Profile R, N/A by the owner's decision. For the record: no root, emulator or app-cloning check and no Play Integrity or key attestation anywhere in the Kotlin or Rust. | N/A | Profile R, N/A by decision; a desktop OS has no attestation for the app to ask. For the record: an AppImage may run Chromium with `--no-sandbox` (`crates/moqui-desktop/README.md`, map), which is PLATFORM's, not this control's. | - |
| [MASVS-RESILIENCE-2](https://mas.owasp.org/MASVS/controls/MASVS-RESILIENCE-2/) | Detects tampering with the app's code or resources | MASWE-0055, MASWE-0056, MASWE-0057, MASWE-0058 (all profile R only); the app's signature weighed with them | N/A | Profile R, N/A by decision. For the record: the release APK and AAB are signed with the upload key only when `MOQUI_ANDROID_KEYSTORE` is set, else unsigned with a warning (`gen/android/app/build.gradle.kts:25-41`, `:72-75`; `scripts/moq/desktop.sh` `android_signing_info`); Android checks the signature at install and update (platform); the shell is embedded in the APK as Tauri assets (`crates/moqui-mobile/README.md`). No runtime integrity check. | N/A | Profile R, N/A by decision. For the record: macOS signing and notarization only with the `APPLE_*` variables (README, map); `.deb` and AppImage unsigned; an update is checked by minisign against the built-in key after download and again at install (`tauri-plugin-updater` 3.0.0-alpha.3 `src/updater.rs:903-911`, `:1895-1922`), the feed must be HTTPS (`crates/moqui-desktop/src/updates.rs:86-101`), the signed version is not required (SEC-CLI-98); a runtime in the working directory or beside the executable is loaded before the bundled one (SEC-CLI-91, CODE-4's). | - |
| [MASVS-RESILIENCE-3](https://mas.owasp.org/MASVS/controls/MASVS-RESILIENCE-3/) | Makes static reverse engineering of the app harder | MASWE-0059, MASWE-0060, MASWE-0061, MASWE-0062 (all profile R only) | N/A | Profile R, N/A by decision (open source, CC0). For the record: R8 shrinks and renames the Kotlin in release (`build.gradle.kts:72-85`, keep rules `proguard-rules.pro:23-54`); wry's `Logger.kt:83-85` logs only in a debug build; the adb ring receiver is in the `debug` source set only (`src/debug/AndroidManifest.xml`); Rust logs at Info in release to logcat (`crates/moqui-mobile/src/lib.rs:157-165`); pushes are sealed end to end (RFC 8291, `crates/moqui-mobile/src/push.rs`). | N/A | Profile R, N/A by decision. For the record: the Dev tools (Dev AIDE, the browser terminal's shells) ship in the default bundle behind the tray's Developer tools, off by default (`crates/moqui-desktop/Cargo.toml` `default = ["maximal", "devtools"]`): a feature, documented in Attack-Surface-Dev, not a leftover. | - |
| [MASVS-RESILIENCE-4](https://mas.owasp.org/MASVS/controls/MASVS-RESILIENCE-4/) | Hinders debugging and runtime instrumentation of the app | MASWE-0051, MASWE-0053, MASWE-0063, MASWE-0064, MASWE-0065 (all profile R only) | N/A | Profile R, N/A by decision. For the record: only the debug build type is debuggable (`build.gradle.kts:59-71`; release keeps AGP's default); WebView debugging is turned on only under `debug_assertions` or wry's `devtools` feature (`crates/moqui-mobile/patches/wry/src/android/main_pipe.rs:254-261`), and the app's Tauri features are `["unstable"]` (`crates/moqui-mobile/Cargo.toml`). No debugger or hook detection. | N/A | Profile R, N/A by decision. For the record: the DevTools protocol opens only in a development run with `MOQUI_DESKTOP_DEVTOOLS_PORT` (`crates/moqui-desktop/src/lib.rs:160-178` `cef`); the runtime's DevTools need `debug_assertions` or its `devtools` feature (`tauri-runtime-cef` 3.0.0-alpha.6 `src/webview.rs:714-715`), which the app does not enable. | - |
| [MASVS-PRIVACY-1](https://mas.owasp.org/MASVS/controls/MASVS-PRIVACY-1/) | Asks only for the data and resources it needs | MASWE-0066, MASWE-0073 | Gap | Met: each runtime permission is asked at or near its use, notifications, the full-screen intent and the contacts with a reason first (`MainActivity.kt:335-395` `askForCallsOnce`, `askForFullScreenOnce`; `PhoneBook.kt:101-126` `askOnce`; texts `res/values/strings.xml:43-51`); contacts are read on the phone for the shell's page only, by a 2 to 100 character term or E.164 numbers, and never sent (`crates/moqui-mobile/src/commands.rs:544-620` behind `is_shell_page`); a calendar entry goes through `ACTION_INSERT` with no calendar permission (`CalendarIntent.kt:16-38`); no storage, phone-state, background-location or advertising-ID permission and no analytics or crash SDK (`AndroidManifest.xml:3-34`, `build.gradle.kts:113-136`); Firebase only in a build with `google-services.json` (`build.gradle.kts:10-16`, `:128-131`). Not met: SEC-CLI-90 (camera, microphone and location to every page and delegated frame once held); the microphone asked before any call with no reason of its own (RP-2); Firebase started before any account (RP-3); the Data safety draft incomplete (RP-4). | Gap | Met: the macOS entitlements are the microphone and camera only (`crates/moqui-desktop/entitlements.plist`) with their purpose texts (`Info.plist`); camera and microphone are answered Allow only for a window on the node's, the shell's or the app scheme's origin, other kinds left to Chromium (`crates/moqui-desktop/src/bridge.rs:416-439` `on_permission`, `media_allowed`); no contacts, no location entitlement, no telemetry or crash reporter in the app. Not met: the answer reads the window's URL, not the asking frame, so a frame a server page delegates them to gets them unasked, and on Linux nothing asks at all (RP-8). MASWE-0073 N/A: a `.dmg`, `.deb` or AppImage has no store data declaration. | `theContactsAreAskedForOnceAtTheFirstSearch` (`crates/moqui-mobile/gen/android/app/src/test/java/org/moqui/mobile/CallRulesTest.kt`); `the_phone_book_is_asked_only_a_term_and_e164_numbers` (`crates/moqui-mobile/src/commands_tests.rs`); `the_camera_and_microphone_are_only_for_the_app_s_own_pages` (`crates/moqui-desktop/src/bridge_tests.rs`); to write: Android static (the merged release manifest's permissions against an allowlist); to write: device (SEC-CLI-90, RP-8) |
| [MASVS-PRIVACY-2](https://mas.owasp.org/MASVS/controls/MASVS-PRIVACY-2/) | Keeps the user from being identified or tracked | MASWE-0067, MASWE-0068, MASWE-0069, MASWE-0070, MASWE-0071 | Gap | Met: a chat photo is drawn again before upload, which drops its EXIF and GPS, unless the user picks Original, whose tooltip names the location (`runtime/components/base/webroot/screen/webroot/js/WebrootChat.js:2397-2440` `chat.photos.compress`; `basic-comms/screen/BasicComms/Chat.qvue:1295-1297`, `:1643-1645`); no hardware, Android or advertising ID is read anywhere in the Kotlin or Rust; a revocable device key per account; SSO opens in the system browser, and so does the page's own navigation to the web (`crates/moqui-mobile/src/host.rs:211-235` `goes`; a frame inside a server page stays in the WebView); a location goes only from a share the user previews (`Chat.qvue` `chatLocationBox`); the server is asked the names of every number of a phone room, so it cannot tell which are in the contacts (Attack-Surface-Clients, map). Not met: SEC-CLI-96 (a rich-text image keeps its EXIF, GPS included); SEC-CLI-99 (a web page switches the current account); the UnifiedPush instance is the account id (RP-9); the device is named for the phone's model, which room members see (RP-1). | Gap | Met: the same photo redraw and per-account keys (shared code); a web page opens in the system browser (`crates/moqui-desktop/src/client/windows.rs:190` `goes`, map). Not met: the device key and the chat crypto device are named for the computer's host name, which every user sharing a room or call is answered (RP-1); SEC-CLI-96; the whole node's nightly backup goes to Documents by default, unannounced, with no switch in the tray (RP-7; its file modes are SEC-TLS-97). | `a photo goes smaller: 2048 px as a JPEG from 4000 x 3000, ...` (`runtime/components/base/webroot/test/client/pages/WebrootChat.page.js`); `the_device_is_named_for_the_phones_model` (`crates/moqui-mobile/src/lib_tests.rs`); to write: Rust (the desktop's device name holds no host name; the UnifiedPush instance is not the account id) |
| [MASVS-PRIVACY-3](https://mas.owasp.org/MASVS/controls/MASVS-PRIVACY-3/) | Tells users what it collects, sends and why | MASWE-0072, MASWE-0073, MASWE-0074, MASWE-0075 | Gap | Met in the app: the sign-in screen says what each device mode keeps and when it goes (`crates/moqui-desktop/shell/screens/SignIn.qvue:33-37`); each permission question has its reason (`strings.xml:43-51`); the notification check names the push service and the server's registration (`shell/screens/Root.qvue`); no tracking SDK or tracking domain, so MASWE-0074 has nothing to declare; the source is public. Not met: no privacy policy, and the Data safety draft (`docs/Build-Test.md:541-545`) leaves out location, photos and videos and the device name (RP-4); the build is not reproducible (RP-5); the WebView metrics opt-out is not set (RP-6). | Gap | Met: the same shell texts; updates are checked only from the tray (`crates/moqui-desktop/src/updates.rs:120-172`). Not met: no privacy notice (RP-4); the build is not reproducible (RP-5); Chromium's Safe Browsing, component updater and spelling downloads reach Google and are not mentioned (RP-6). MASWE-0073 and MASWE-0074 N/A: no store declarations for these packages. | - (documents); to write: Android static (each dangerous permission of the merged manifest named in the Data safety text; `android.webkit.WebView.MetricsOptOut`; the wrapper's `distributionSha256Sum`); to write: Rust (`cef()` sets the Google requests off) |
| [MASVS-PRIVACY-4](https://mas.owasp.org/MASVS/controls/MASVS-PRIVACY-4/) | Lets users manage, delete and control their data | MASWE-0076, MASWE-0077, MASWE-0078 | Gap | Met: personal or shared device chosen at sign-in (`SignIn.qvue:33-37`, `crates/moqui-client/src/modes.rs`); a shared account's store, keys and entry go at sign-out and Remove deletes them and revokes the key (`crates/moqui-client-tauri/src/commands.rs:487-583` `client_remove_account`, `remove_account`, `signed_out`; `crates/moqui-client/src/store/mod.rs:479-504` `forget`); the push keys go at sign-out (`crates/moqui-mobile/src/native.rs:678-694` `unregister_push`); unsent items are shown before sign-out and other device keys can be signed out (`Root.qvue`); room mute, the notification channels, screen security; the server's own switches for read receipts, typing, link previews, previews and away (`basic-comms/screen/BasicComms/Settings/Chat.xml:156-189`). Not met: SEC-CLI-95 (`.db.old` survives removal), SEC-CLI-100 (notifications and conversation shortcuts survive sign-out), SEC-CLI-89 (camera captures stay in external storage), SEC-CLI-08 (Info: a personal account's data stays after sign-out, as the sign-in screen says); Firebase starts with no choice (RP-3). | Gap | Met: the same device modes, sign-out and removal (shared code); the backup folder can be chosen and a backup restored from the tray (`crates/moqui-desktop/src/backup.rs:284-291`). Not met: SEC-CLI-95; the nightly backup cannot be turned off from the app, only by editing `backups` (RP-7). | `only_a_shared_account_is_forgotten_on_sign_out`, `a_personal_account_stays_personal_and_the_user_is_told` (`crates/moqui-client/src/modes_tests.rs`); `forget_closes_and_deletes_an_accounts_store_and_its_old_cache` (`crates/moqui-client/src/stores_tests.rs`); to write: Rust (`forget` removes `<db>.old`, SEC-CLI-95); to write: device (sign-out clears the account's notifications and shortcuts, SEC-CLI-100) |

## NOTES

Paths: the Kotlin files named alone (`MainActivity.kt`, `PhoneBook.kt`, ...) are in
`crates/moqui-mobile/gen/android/app/src/main/java/org/moqui/mobile/`; `AndroidManifest.xml`, `strings.xml` and
`build.gradle.kts` are the app module's (`crates/moqui-mobile/gen/android/app/`); wry's Kotlin is
`crates/moqui-mobile/patches/wry/src/android/kotlin/`; `basic-comms/` is `runtime/components/base/basic-comms/`, and
`ChatKeyServices.xml` is beside `ChatKeys.js` in `runtime/components/base/framework/service/org/moqui/chat/`. "map" marks a statement taken from a document, not from code read.
RP-n are the new findings at the end. Read 2026-11-19 against `master` at `a73f06673`.

### The profiles, checked

Each control's page and each weakness's page on mas.owasp.org was read for its profile tags. The fifteen RESILIENCE
weaknesses (MASWE-0051 to MASWE-0065) carry R only (beside the EUDIW tag); none is L1, L2 or P. Their MASTG tests carry R
too, the app-signing test (MASTG-TEST-0038, deprecated, under RESILIENCE-2) and the debuggable-flag and WebView-debugging
tests (MASTG-TEST-0226, MASTG-TEST-0227, under MASWE-0063) included. So all four RESILIENCE controls are N/A for both
apps by the owner's decision, with no L1, L2 or P weakness left to weigh. Three of them are also mapped to other
controls (MASWE-0057 to CODE-4, MASWE-0062 to NETWORK-1, MASWE-0063 to PLATFORM-2); their substance is those readers'.
The thirteen PRIVACY weaknesses (MASWE-0066 to MASWE-0078) carry P.

### RESILIENCE, weighed for the record

- Platform integrity (MASWE-0051 to 0054): nothing in either app. The device keys rest on the Android Keystore with no
  attestation and no unlocked-device requirement (STORAGE and CRYPTO's).
- Tampering (MASWE-0055 to 0058) and the signature. Android: the OS verifies the APK signature at install and update;
  without `MOQUI_ANDROID_KEYSTORE` the release is unsigned and does not install (`build.gradle.kts:25-41`); Play App
  Signing is a console step (`docs/Build-Test.md`, map). Desktop: the updater was read in full where it decides
  (`tauri-plugin-updater` 3.0.0-alpha.3 `src/updater.rs`): `check` sends the version, target and arch only when the feed
  URL names them, `download` warns but goes on over plain HTTP (`:829-838`), and both `download` and `install` call
  `verify`, which checks the minisign signature (legacy signatures allowed) and only then reads the trusted comment;
  the announced version must equal the signed one only when the signature names one (`:1927-1957`), and the generated
  config does not require it (`scripts/moq/desktop.sh:367`, SEC-CLI-98). With no comparator set, as here, only a
  newer version is taken (`:714-716`). A
  check runs only from the tray and the install only on the user's second choice (`src/updates.rs:120-224`). The
  macOS bundle runs under the hardened runtime with CEF's `disable-library-validation` (README, map), and Linux bundles
  are unsigned: Configuration, were the control in scope. SEC-CLI-91 (a runtime found beside the executable or in the
  working directory wins over the bundled one) is MASWE-0057's substance and CODE-4's.
- Static analysis (MASWE-0059 to 0062): R8 renames; the Rust library is a release build without debug info (the root
  profile's default) and AGP strips native symbols in release (map). Release logcat lines include refused URLs and the
  data directory (`crates/moqui-mobile/src/lib.rs:234-238`, `:317`): readable only through adb or by the app itself,
  STORAGE's logs control if anyone's.
- Dynamic analysis (MASWE-0063 to 0065): as in the matrix. `scripts/android-smoke.sh` checks a release APK has no
  DevTools socket (README, map).

### PRIVACY, weighed

- **MASWE-0066 permissions (mobile).** The app's own manifest (`AndroidManifest.xml:3-34`) has, each with a stated use:
  `INTERNET`; `POST_NOTIFICATIONS`, `USE_FULL_SCREEN_INTENT`, `MANAGE_OWN_CALLS`, `FOREGROUND_SERVICE` and its
  `PHONE_CALL`, `MICROPHONE` and `CAMERA` types, `WAKE_LOCK` (calls); `RECORD_AUDIO`, `CAMERA`,
  `MODIFY_AUDIO_SETTINGS` (call media); `REQUEST_IGNORE_BATTERY_OPTIMIZATIONS` (asked only from the notification
  check's tap); `ACCESS_NETWORK_STATE`; `READ_CONTACTS`; `ACCESS_COARSE_LOCATION` and `ACCESS_FINE_LOCATION`
  (foreground only). Not asked, rightly: storage, phone state, phone numbers (`READ_PHONE_NUMBERS` deliberately not
  asked), background location, `QUERY_ALL_PACKAGES`. Libraries add to the merged manifest:
  `tauri-plugin-notification` 3.0.0-alpha.3 adds `RECEIVE_BOOT_COMPLETED`, `WAKE_LOCK`, `POST_NOTIFICATIONS` and a
  direct-boot receiver that restores scheduled notifications the app never schedules (its
  `android/src/main/AndroidManifest.xml`); WorkManager needs `RECEIVE_BOOT_COMPLETED` anyway, so no finding, but the
  Attack-Surface list and any static proof must read the merged manifest, not the app's file. Asking: notifications
  and the full-screen intent once an account is signed in, with a reason; contacts at the first search, with a reason,
  then never again by itself (`PhoneBook.kt:52-126`); camera and location from the WebView at the use (wry's
  `RustWebChromeClient.kt:60-110`, `:250-288`) with Android's question only; the microphone up front (RP-2). Once
  held, SEC-CLI-90 gives them to every page and delegated frame.
- **MASWE-0066 (desktop).** Camera and microphone for the app's own origins, every `getUserMedia` reaching
  `on_permission` (the runtime's media path is asked per call); everything else `Default`, which on CEF's Chrome style
  shows Chromium's prompt (`tauri-runtime-cef` `src/cef_impl/client/permission.rs`). No location purpose text in
  `Info.plist`, so macOS gives no position. RP-8.
- **MASWE-0073 declarations.** Mobile: the Play Data safety text is a draft in `docs/Build-Test.md:541-545`; checked
  against the manifest and the code it misses location (chat location shares, precise), photos and videos (camera
  captures and attachments, sent to the user's server), the device name (the phone's model, sent at sign-in), and
  says nothing of UnifiedPush; RP-4. Desktop: no store, N/A.
- **Third-party SDKs (PRIVACY-1's text).** Mobile: Firebase Messaging (only with `google-services.json`), the
  UnifiedPush connector 3.3.5 (local IPC with a distributor app), AndroidX, Material, the rustls verifier's Kotlin
  part; no analytics, ads or crash reporting. Firebase is started at every launch (RP-3). Desktop: CEF, whose Google
  requests are on (RP-6); no crash reporter (CEF's needs a `crash_reporter.cfg`, which the crate does not ship; the
  bundle's contents were not listed, map).
  Neither app sends telemetry: the framework's telemetry is the server's own and exports only to a configured OTLP
  endpoint (`crates/moqui-core/src/telemetry/otlp.rs`), and browser RUM (`WebrootRum.js`) is not in the shell's
  scripts (`crates/moqui-desktop/shell/index.html`) and loads in a server page only when that server turns it on.
- **MASWE-0067 de-identification.** Chat photos: met by default, the Original button warns (matrix). HEIC and other
  formats the WebView cannot decode go as they are, and the composer says so (`WebrootChat.js:2406-2409`). Rich-text
  images keep their metadata (SEC-CLI-96, server side; a photo pasted into Compose or the rich composer). Account ids
  are a host plus a 48-bit unsalted hash of the base URL and username (`crates/moqui-client/src/account.rs:215-232`):
  fine inside the app, not as a name given to another app (RP-9). Device names: RP-1.
- **MASWE-0068 tracking identifiers.** None: no `ANDROID_ID`, serial, MAC, IMEI, advertising ID, machine id or
  `IOPlatformUUID` read (searched the Kotlin, wry's Kotlin and the four crates). Push ids are per install and per
  account; FCM's token is Google's own.
- **MASWE-0069 privacy-preserving functionality.** SSO in the system browser with PKCE (`crates/moqui-client/src/sso.rs`)
  and any third-party page outside the app; calendar by intent; photo capture by the camera app's intent and files by
  the system picker (`RustWebChromeClient.kt:310-440`). The contacts use `READ_CONTACTS` rather than the contact
  picker: the search as you type and the naming of phone rooms need it, and the data stays on the phone. Accepted.
- **MASWE-0070 awareness.** Location: a dialog with a preview and Send (`Chat.qvue` `chatLocationBox`). Original
  photo: tooltip. One-time code: private notification with a public version, copied as sensitive
  (`ChatNotifications.kt:250-251`, `ChatActionReceiver.kt:66`). The join link switches the account with no question
  (SEC-CLI-99). After each shown push the phone tells its server (`crates/moqui-mobile/src/native.rs:640-656`
  `ackClientPush`): a delivery check of the user's own server, documented in Mobile-Client; not filed.
- **MASWE-0071 defaults.** Device mode is `choose` in both builds (`crates/moqui-mobile/client-conf.xml`), so the user
  picks. The ring notification is public on the lock screen (`CallService.kt:157`), as a phone's own calls are; chat
  notifications take the user's lock-screen setting. The server's chat defaults have read receipts, typing, link
  previews and notification previews on (`basic-comms/service/org/moqui/comms/ChatScreenServices.xml:64-65`): the
  usual messaging defaults, each with its switch, and the server application's, not the clients'. Desktop backups:
  RP-7. Desktop device name: RP-1.
- **MASWE-0072 policy.** None in the repository, in the shell or in the docs for either app (searched `docs`,
  `plans/Mobile-Desktop.md`, both crates). RP-4.
- **MASWE-0074 tracking domains.** Nothing tracks; Android has no tracking-domain declaration. Met by having none.
- **MASWE-0075 reproducible builds.** Source public, CC0. Not reproducible: RP-5. The CEF archive is checked by SHA1
  from CEF's own index (`download-cef` 3.0.0 `src/lib.rs:256-326`); the rustls verifier's Maven archive is pinned to
  a commit (`build.gradle.kts:138-152`); `tauri`, the plugins and `tauri-runtime-cef` are pinned with `=`.
- **MASWE-0076 data management.** As in the matrix. The server-side data (mail, chat, profile) is managed in the
  server's own screens, which the apps show.
- **MASWE-0077 visibility.** The server's chat switches and the phone's notification channels, room mute and screen
  security; device lists in My devices and Apps and devices. Met as far as the clients go.
- **MASWE-0078 consent.** The app processes the user's own organisation's data for the user; its consents are the
  platform's permission questions, asked as above. The one processing with no choice is Firebase's start (RP-3).

### Hard calls

- RESILIENCE: N/A for both apps on all four rows, since every listed weakness is R only. The signature and the
  updater are recorded, not graded; were R in scope, RESILIENCE-2 would be Configuration for both (signing) with
  SEC-CLI-91 and SEC-CLI-98 against the desktop.
- Desktop PRIVACY-1 is Gap on RP-8 alone, an Info finding read in code but not run; without it the row is App.
- PRIVACY-2 mobile counts the phone model in the device name under RP-1 though a model is weakly identifying; the
  desktop's host name is the real case.
- SEC-CLI-08 is counted under PRIVACY-4 as Info: the sign-in screen tells the user a personal device keeps data after
  sign-out, which meets the awareness half.
- RP-7 (backups in Documents) is a privacy default, not a vulnerability; SEC-TLS-97 already holds its file modes.
- Status counts: mobile N/A 4, Gap 4; desktop N/A 4, Gap 4; no App, Platform or Configuration row.

### New findings (RP-n; numbers for the register to assign)

- **RP-1 (Low, confirmed in code). The desktop names its device for the computer's host name, and every user who
  shares a room or a call with the user is told it.** `device_name` is "MR Moqui desktop on <hostname>"
  (`crates/moqui-desktop/src/client/mod.rs:251-261`), used for the device key at sign-in and in the SSO URL handed to
  the system browser (`crates/moqui-client/src/sso.rs:105-113`), and written into the shell as `__moquiDeviceName`
  (`crates/moqui-desktop/src/client/windows.rs:396-414`), which `WebrootCrypto.js:205-213` takes as the chat crypto
  device's display name. `query#Keys` answers that name as `unsigned.device_display_name` to every user who shares a
  room or a live call (`runtime/components/base/framework/service/org/moqui/chat/ChatKeys.js:464-470`,
  `ChatKeyServices.xml:173-178`). Host names often carry the owner's name or an asset tag. The phone's is its model
  (`crates/moqui-mobile/src/lib.rs:487-517`). The user can rename the crypto device afterwards (`Settings/Devices`).
  Fix: name it "MR Moqui desktop on macOS/Linux" by default, and answer other users a neutral name.
- **RP-2 (Low, confirmed in code). The phone asks for the microphone before any call, with no reason of its own.**
  `askForCallsOnce` asks `RECORD_AUDIO` at the first resume after an account signs in; with notifications already
  allowed (or before Android 13) it asks at once with no dialog, and otherwise behind a dialog whose text speaks of
  notifications only (`MainActivity.kt:335-376`, `strings.xml:43-44`). The page's `notify` command, which any server
  page may call, raises Android's notifications question itself with no reason (`crates/moqui-mobile/src/commands.rs:117-127`).
  Fix: say why the microphone (a call answered on a locked phone) before asking, and let `notify` fail rather than ask.
- **RP-3 (Info, confirmed in code). Firebase starts on every launch, before any account is signed in.** `MainActivity`
  calls `Push.start`, which asks FCM for a token (`MainActivity.kt:110-114`, `Push.kt:30-42`,
  `src/fcm/java/org/moqui/mobile/PushService.kt:29-35`), and the manifest does not turn FCM's auto-init off, so
  Firebase Installations and FCM reach Google from the first start of a Firebase build, with nothing said in the app.
  Fix: start Firebase and register only once an account signs in, with auto-init off in the manifest.
- **RP-4 (Low, confirmed in docs). Neither app has a privacy notice, and the Play Data safety draft leaves out what
  the app asks for or sends.** `docs/Build-Test.md:541-545` omits precise and approximate location, photos and videos,
  the device's model and the UnifiedPush distributor; there is no privacy policy, which Play requires of an app with
  the camera, microphone, contacts and location permissions, and no link to one in the shell. Fix: write one notice
  per app (what stays on the device, what goes to the user's server, to Google with Firebase, to a distributor, to
  Google from Chromium or the WebView), link it from the account menu and the store listing, and derive the Data
  safety list from the merged manifest.
- **RP-5 (Low, confirmed in code). The apps' builds are not reproducible.** Each app's `Cargo.lock` is git-ignored
  (`.gitignore:118-125`) and replaced by a copy of the repository's whenever that is newer (`scripts/moq/desktop.sh:50-51`,
  `:147-148`); the repository's lock has no entry for Tauri, wry, CEF or the plugins, so every such build resolves
  their dependencies afresh. The Gradle wrapper has no `distributionSha256Sum`
  (`crates/moqui-mobile/gen/android/gradle/wrapper/gradle-wrapper.properties:3`) and Gradle has no dependency locking or
  verification metadata. Fix: commit each app's lock (merged with the root's when it moves), add the wrapper checksum
  and Gradle verification, and record the toolchain of a release.
- **RP-6 (Info, confirmed in code; traffic not observed). Background requests to Google that the apps neither turn
  off nor mention.** The desktop's `cef()` sets none of the runtime's `safe_browsing`, `component_updates` or
  `spell_checking` (`crates/moqui-desktop/src/lib.rs:160-178`), which `tauri-runtime-cef` leaves on: Safe Browsing
  list updates, the component updater (`update.googleapis.com`) and a dictionary download per language
  (`redirector.gvt1.com`) (`tauri-runtime-cef` `src/runtime.rs:1025-1068`). On Android the manifest sets no
  `android.webkit.WebView.MetricsOptOut`, so WebView metrics go to Google on a device whose owner allowed usage
  reports. Fix: decide per item (keep the component updater, which carries the revocation and CT lists), turn the rest
  off where the windows show only the app's content, and name what stays in the notice (RP-4).
- **RP-7 (Info, confirmed in code). The desktop backs up the whole node every night into Documents by default, without
  saying so, and the tray cannot turn it off.** `Settings::default` has `scheduled: true` and the folder
  `~/Documents/MR-Moqui Backups` (`crates/moqui-desktop/src/backup.rs:75-82`, `:143-148`), a folder that macOS (iCloud
  Desktop and Documents) and Windows (OneDrive) often sync to a cloud; the tray offers Back up now, Choose folder,
  Open, Restore and the last time, no switch (`:284-291`); only `scheduled=false` in the `backups` file stops it. Fix:
  tell the user where backups go at the first one, add an on and off item, and consider the app data directory or a
  folder the user picks. Related: SEC-TLS-97 (the dumps' modes).
- **RP-8 (Info, likely). On the desktop, a frame that a server page delegates the camera or microphone to gets them
  with no prompt.** `on_permission` decides by the window's URL (`crates/moqui-desktop/src/bridge.rs:416-439`), and the
  runtime gives the app's handler only the kind, never the frame or its origin (`tauri-runtime-cef` 3.0.0-alpha.6
  `src/cef_impl/client/permission.rs`, `on_request_media_access_permission` ignores `_frame`). A cross-origin frame
  with `allow="camera; microphone"` in a page on the node's or the app scheme's origin is therefore allowed; on Linux
  the OS never asks either. Not run. The desktop half of SEC-CLI-90's frame case. Fix: answer media only for the
  window's own origin, which needs the runtime to pass the requesting origin, or refuse it when it differs.
- **RP-9 (Info, likely). Each account's UnifiedPush instance is its account id, given to the distributor app.**
  `UnifiedPushes.registerAll` registers `UnifiedPush.register(app, account, ...)` with the account id
  (`UnifiedPushes.kt:99-121`), which is the server's host and 12 hex digits of an unsalted SHA-256 of the base URL and
  username (`crates/moqui-client/src/account.rs:215-232`). The distributor so learns which servers the user has
  accounts on and can test usernames against the hash. Whether a distributor sends instances to its own server was not
  read. Fix: register a random instance per account, kept in `push.json`.

### Register entries these rows cite

SEC-CLI-08, SEC-CLI-89, SEC-CLI-90, SEC-CLI-91, SEC-CLI-95, SEC-CLI-96, SEC-CLI-98, SEC-CLI-99, SEC-CLI-100, SEC-TLS-97,
each still open in the code read today (`file_paths.xml` still has the external root; the mobile webview has no
permission handler; `store::forget` still leaves `.old`; sign-out still clears no notification or shortcut).

### Not read

- What a Firebase build's merged manifest adds (for example `com.google.android.gms.permission.AD_ID` or Firebase's
  own components): no Firebase build or Gradle cache here. The UnifiedPush connector's manifest beyond what
  Attack-Surface-Clients lists.
- Whether CEF's Safe Browsing actually runs in this CEF build, and what Chromium's Chrome-style prompt does for
  geolocation and notifications in a child window with no browser UI; no run.
- `CallAudio.kt`, `CallManager.kt`, `CallService.kt` and `ChatNotifications.kt` past the lines named; the server side of
  `ackClientPush` and of the push health it feeds.
- How a distributor (ntfy and others) uses the instance name (RP-9).
- iOS: no iOS target exists, so the iOS halves of MASWE-0072 to 0074 (privacy manifests) were not weighed.
