# P8a fragment: MASVS-STORAGE (1, 2) and MASVS-CRYPTO (1, 2)

Reader of P8a, groups STORAGE and CRYPTO, 2026-11-19. Read only; nothing built or run. Weakness ids are the current
MASWE's (github.com/OWASP/maswe, `main`, which renumbered the beta's; the beta ids are in the NOTES). Paths are from the
repository root; `RustWebChromeClient.kt` and the other wry Kotlin files are under
`crates/moqui-mobile/patches/wry/src/android/kotlin/`, the app's Kotlin under
`crates/moqui-mobile/gen/android/app/src/main/java/org/moqui/mobile/`.

## MATRIX

| Control | Topic | Weaknesses | Mobile | Mobile evidence | Desktop | Desktop evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [MASVS-STORAGE-1](https://mas.owasp.org/MASVS/controls/MASVS-STORAGE-1/) | Sensitive data the app keeps on purpose is protected | MASWE-0001 (L2), MASWE-0002 (L1, L2), MASWE-0003 (L1, L2), MASWE-0004 (L1, L2) | Gap | Met: every key-store entry (device keys, chat store passphrases, each account's push key pair and auth secret, the room-link key) is sealed by a non-exportable AES-256-GCM key of the Android Keystore and kept in the app's private files, owner-only (`crates/moqui-mobile/src/keystore.rs` `SealedFileStore`, `open_keys`; `KeyVault.kt` `key`, `seal`, `open`; `crates/moqui-mobile/src/push.rs` `keys_for`; `crates/moqui-mobile/src/native.rs` `link_key`); the page never holds the device key (the proxy adds `login_key`); the accounts list, the offline store and its files are in `app_data_dir()/client`, 0600 under 0700 (`crates/moqui-client/src/files.rs` `write_private`; `crates/moqui-client/src/store/mod.rs` `create_private_file`, `connect`); nothing secret is in the package (`client-conf.xml` holds sizes only; `google-services.json` is git-ignored). Not met: the offline store (mail, chat, drafts, outbox files) is plain SQLite, protected at rest only by Android's file-based encryption, and a personal account keeps it after sign-out (SEC-CLI-08; MASWE-0001, L2); a photo taken from a page stays in the external files folder (SEC-CLI-89; MASWE-0002, L1), and a video goes where the camera app puts it (new, NOTES N1); a store rebuilt for a new schema can leave `.db.old` after removal (SEC-CLI-95); when the Keystore cannot make its key the keys go to a plain owner-only file (`keystore.rs:151-172`, the shell says `keyStore: file`) | Gap | Met: device keys and chat store passphrases in the OS key store through keyring-core (Keychain, Credential Manager, Secret Service; `crates/moqui-desktop/src/client/keystore.rs` `OsKeyStore`, `open`), kept in memory once read (`crates/moqui-client/src/keys.rs` `Keys`); the offline store, accounts list and files 0600 under 0700 as on the phone; the node's session cookie in `node-cookies` 0600 (`crates/moqui-desktop/src/node/cookies.rs` `save`); the bundle holds only the updater's public key and the runtime's `components/` and `conf/` (`scripts/moq/desktop.sh` `stage_desktop_runtime`, no `runtime/.env`), and the node's secrets are made per install at first boot into the app's runtime `.env` (`crates/moqui-core/src/context/conf_env.rs` `generate_secrets`). Not met: the offline store is plain SQLite (SEC-CLI-08); the node's backup dumps are written with the umask's modes into `~/Documents/MR-Moqui Backups` (SEC-TLS-97); keys in the file fallback (a development run, `MOQUI_DESKTOP_KEY_STORE=file`, no Secret Service) are 0600 plain text and are never moved or removed once the OS store answers (new, NOTES N2) | Existing: `a_key_is_kept_sealed_and_opens_only_with_the_keystores_key` and `plain_keys_a_run_without_the_keystore_left_are_sealed_and_removed` (`crates/moqui-mobile/src/keystore_tests.rs`); `a_file_key_is_the_owners_alone_and_can_be_forgotten` (`crates/moqui-client/src/keys_tests.rs`); `the_schema_is_made_once_and_kept` (0700 and 0600, `crates/moqui-client/src/store/tests.rs`); `the_cookies_are_kept_across_a_restart_in_a_file_only_the_user_reads` (`crates/moqui-desktop/src/node/cookies_tests.rs`). To write: Rust (desktop file keys moved or removed once the OS store answers; `forget` removes `.db.old`); Android static (`file_paths.xml` names no `external-path`); device (the Keystore key's properties, and no capture left outside private files) |
| [MASVS-STORAGE-2](https://mas.owasp.org/MASVS/controls/MASVS-STORAGE-2/) | Sensitive data does not leak through logs, backups or side effects | MASWE-0001 (L2), MASWE-0002 (L1, L2), MASWE-0005 (L1, L2), MASWE-0006 (L1, L2); cross-mapped ones in NOTES | Gap | Met: no backup and no device transfer (`AndroidManifest.xml:42-44` `allowBackup="false"`, `fullBackupContent="false"`; `res/xml/data_extraction_rules.xml` excludes all five domains from cloud backup and device transfer); every answer the WebView takes from the app's schemes is marked `no-store` (`RustWebViewClient.kt:49-51`); the Kotlin logs ids, kinds and states, never numbers, tokens or text (every `Log.` call read); wry's logger and the page console's forwarding run only in a debug build (`Logger.kt:83-85`, `RustWebChromeClient.kt:462-480`), and WebView debugging only with `debug_assertions` or the `devtools` feature (`patches/wry/src/android/main_pipe.rs:254-260`), which the app does not enable; a one-time code copied from a notification is marked sensitive (`ChatActionReceiver.kt:60-70`). Not met: camera captures left on external or shared storage (SEC-CLI-89; video: N1); a release build logs at Info, with a failed request's path and URL and a refused navigation's URL (new, N3); a signed-out account's notifications and shortcuts stay (SEC-CLI-100, PLATFORM-3's) | Gap | Met: the host's log files are owner-only (`crates/moqui-host/src/logging.rs` through `moqui_lib::private_fs`), and the client crates log account ids, server names and paths; a download is written only where the user picks in the save dialog (`crates/moqui-desktop/src/download.rs`); no temporary files; the CEF profile (the pages' storage) is Chromium's own under `{user cache}/org.moqui.desktop/cef` (tauri-runtime-cef `runtime.rs:622-634`; its mode is Chromium's, not read). Not met: the node's backups are readable by other local accounts by their modes (SEC-TLS-97), and are whole-database dumps in clear, by design in a folder the user's backup and any sync of Documents copy off the machine (new, N5) | To write: Android static (`allowBackup`, `fullBackupContent`, the extraction rules excluding every domain, release not debuggable); Rust (a backup dump made 0600 in a 0700 folder, once SEC-TLS-97 is fixed; a transport error logged without its URL); device (a capture leaves no file outside the app's private files) |
| [MASVS-CRYPTO-1](https://mas.owasp.org/MASVS/controls/MASVS-CRYPTO-1/) | Sound algorithms and modes, used correctly | MASWE-0007, MASWE-0008, MASWE-0009, MASWE-0010, MASWE-0011, MASWE-0012 (all L1, L2) | App | AES-256-GCM in the Keystore with the Keystore's random IV and a 128-bit tag (`KeyVault.kt` `seal`, `open`); RFC 8291 decryption with P-256 ECDH, HKDF-SHA256 and AES-128-GCM, the padding delimiter checked and the body bounded (`push.rs` `PushKeys::open`); room links signed with HMAC-SHA256 under a 32-byte random key, a 144-bit tag compared in constant time (`crates/moqui-mobile/src/calls.rs` `room_link_signature`, `room_link_of`); PKCE S256 with a 48-byte verifier and a 24-byte state (`crates/moqui-client/src/sso.rs` `start`, `challenge_of`, `random_text`); every key, nonce and reference from the OS's CSPRNG (`getrandom::fill`: `push.rs` `generate`, `native.rs` `link_key`, `crates/moqui-client/src/store/outbox.rs` `new_client_ref`); chat end-to-end encryption by matrix-sdk-crypto (vodozemac) and WebCrypto HKDF and AES-GCM with random IVs in the shell (`runtime/components/base/webroot/screen/webroot/js/WebrootCrypto.js` `sealLocal`); no MD5, SHA-1, CRC or non-cryptographic random for a secret in the clients' code. The app verifies no signature of its own; its package's is the platform's (Play, the package manager) | Gap | Met: the shared parts as on the phone (PKCE, `getrandom`, the shell's chat crypto). The updater checks the artifact's minisign Ed25519 signature against the built-in key, key id first, after the download and again at install (`tauri-plugin-updater` 3.0.0-alpha.3 `updater.rs:893`, `:925`, `:1895-1920`; `minisign-verify` 0.3.0 `lib.rs:351-371`), over HTTPS feeds only (`crates/moqui-desktop/src/updates.rs` `has_feed`). Not met: the feed's version is bound to the signature only when the signature carries one, and the generated config leaves `requireSignedVersion` off, so an older artifact signed with no version can be served as a newer release (SEC-CLI-98) | Existing: `the_rfc_8291_example_opens_with_its_keys`, `a_push_for_other_keys_or_not_json_is_refused` (`crates/moqui-mobile/src/push_tests.rs`); `a_room_link_names_a_real_account_and_opens_only_when_this_app_signed_it`, `a_call_link_is_taken_only_with_the_nonce_made_for_that_call_once_and_soon` (`crates/moqui-mobile/src/calls_tests.rs`); `a_start_has_a_fresh_verifier_its_challenge_and_the_redirect`, `the_challenge_is_rfc_7636s` (`crates/moqui-client/src/sso_tests.rs`); `feed_needs_a_pubkey_and_https_endpoints` (`crates/moqui-desktop/src/updates_tests.rs`). To write: Rust (the generated updater config sets `requireSignedVersion`; an artifact whose signed version differs from the feed's is refused); device (`KeyVault` seals and opens, a changed byte refused) |
| [MASVS-CRYPTO-2](https://mas.owasp.org/MASVS/controls/MASVS-CRYPTO-2/) | Keys made, kept, limited and rotated properly | MASWE-0001 (L2), MASWE-0003 (L1, L2), MASWE-0007, MASWE-0009, MASWE-0010 (L1, L2), MASWE-0013 (L1, L2), MASWE-0014 (L1, L2), MASWE-0015 (L2), MASWE-0016 (L2), MASWE-0017 (L2) | Gap | Met: keys made in the Keystore (AES-256) or from the OS's random source (the P-256 scalar, the 16-byte auth secret, the 32-byte link key); each key has one use (the Keystore key wraps key-store entries, the link key signs links, the push keys open pushes); the entries are wrapped by a key that never leaves the device and is out of every backup; no key is derived from a password or PIN; device keys are renewed with a third of their life left and revoked at sign-out (`crates/moqui-client/src/renewal.rs`, `crates/moqui-client/src/login.rs` `renew_due`), push keys deleted at sign-out (`native.rs` `unregister_push`). Not met (L2): the Keystore key is usable while the phone is locked and needs no user authentication (`KeyVault.kt:26-31`, a documented choice) and the app never checks for a secure lock screen (MASWE-0016, MASWE-0017; new, N4); the offline store is not encrypted (SEC-CLI-08); a Keystore that fails leaves the keys in a plain file (`keystore.rs:151-172`); the Keystore key and the link key are never rotated | Gap | Met: device keys and chat store passphrases in the OS key store; renewal and revocation as on the phone; the updater's private key is the builder's (`TAURI_SIGNING_PRIVATE_KEY`, Configuration), its public key built in. MASWE-0016 is the OS's (an item of the login keychain or the Secret Service collection opens with the user's session); MASWE-0017 has no desktop meaning (N/A, NOTES). Not met: the file fallback keeps keys in plain text, and keys there outlive the move to the OS store (N2); the offline store is not encrypted (SEC-CLI-08) | Existing: `a_key_is_renewed_when_less_than_a_third_of_its_life_is_left` (`crates/moqui-client/src/login_tests.rs`); `each_account_has_its_own_keys_made_once_and_never_replaced` (`push_tests.rs`); `chat_store_keys_are_kept_per_device_and_go_with_the_account` (`keys_tests.rs`); `the_variable_chooses_and_a_development_run_keeps_its_keys_in_a_file` (`crates/moqui-desktop/src/client/keystore.rs`). To write: device (the Keystore key is AES-256 GCM, not exportable, device-bound); Rust (the desktop moves or removes file keys once the OS store answers) |

Status counts: mobile App 1, Gap 3; desktop Gap 4.

## NOTES

### The weaknesses and how each was weighed

The four controls' weaknesses in the current MASWE are 0001 to 0017 (its STORAGE and CRYPTO groups). The beta ids, for
the register and older readers: 0001 was beta 0006, 0002 and 0118; 0002 was 0007 and 0002; 0003 was 0013, 0014 and
0016; 0004 was 0005, 0013 and 0036; 0005 was 0001; 0006 was 0004 and 0003; 0007 was 0020, 0012, 0022 and 0023; 0008
was 0021; 0009 was 0024 and 0012; 0010 was 0025 and 0012; 0011 was 0026; 0012 was 0027; 0013 was 0009 and 0017; 0014
was 0010; 0015 was 0011; 0016 was 0018; 0017 was 0008. Each is tagged L1 and L2, except 0001, 0015, 0016 and 0017 (L2
only); none of them is R or P, so the R decision removes nothing here.

- **MASWE-0001, unencrypted in private storage (L2).** Mobile Gap, desktop Gap. The store says so itself
  (`crates/moqui-client/src/store/mod.rs:19-22`, `docs/ui/Desktop-Client.md:119-120`): plain SQLite, the OS's disk
  encryption at rest, 0600 under 0700, `secure_delete` on. A personal account keeps its data after sign-out (SEC-CLI-08)
  and a failed rebuild's `.db.old` survives removal (SEC-CLI-95). What is met: the device key never reaches the page or
  the store; the chat crypto store in the WebView is encrypted by matrix-sdk-crypto under a store key the server derives
  and the app keeps sealed; held drafts are sealed (`WebrootCrypto.js` `sealLocal`). A removed account's browser storage
  and crypto store are scoped by account and cleared by the pages (`crates/moqui-mobile/src/bridge.js` `clearScopes`,
  `WebrootCrypto.js` `storePrefix`).
- **MASWE-0002, unencrypted outside private storage (L1, L2).** Mobile Gap: SEC-CLI-89 (a photo capture written to
  `getExternalFilesDir(DIRECTORY_PICTURES)`, `RustWebChromeClient.kt:503-509`, never deleted; the `FileProvider` over the
  external root and the cache root, `res/xml/file_paths.xml:3-4`) and N1 (video). Nothing else in the app writes outside
  its private files: `file_save` and attachments go to `data/<account>.files` (`crates/moqui-client/src/store/attach.rs`),
  no MediaStore or Downloads write in the app's code. Desktop Gap: SEC-TLS-97. A download goes where the user picks,
  which is the user's intent, not a leak.
- **MASWE-0003, keys outside the platform keystore (L1, L2).** Mobile met with a fallback: the Keystore key wraps every
  entry (envelope encryption, which the weakness allows when the key cannot live in the keystore itself; a P-256 key
  agreement key in the Keystore needs API 31, the app's minimum is 26). The fallback to a plain owner-only file when the
  Keystore will not make its key after two tries is counted as the part not met. `push.json` keeps each account's push
  public key and auth secret in clear (`crates/moqui-mobile/src/calls.rs:302-357`); the auth secret opens nothing without
  the sealed private scalar, so no finding. Desktop: the OS key store, else a 0600 file; N2.
- **MASWE-0004, sensitive data in the package (L1, L2).** Both met (App, with Configuration for what the builder adds).
  Mobile: no secret in code or resources; `client-conf.xml` holds sync sizes; `google-services.json` is git-ignored, and
  its Firebase client key, when a build has it, is an identifier the Firebase project restricts, not a secret; the release
  signing key comes from the environment (`gen/android/app/build.gradle.kts:25-41`). Desktop: the updater's public key
  only (`scripts/moq/desktop.sh:344-369`); the bundle stages the runtime's `components/` and `conf/`, not the runtime's
  `.env` (`desktop.sh:523-542`), and the node's secrets left at `CHANGEME` are made per install at first boot. A
  builder who puts a secret into a component or `conf/` ships it (rsync copies dot files there; `moqui-embedded` leaves
  them out, this staging does not).
- **MASWE-0005, sensitive data in logs (L1, L2).** Mobile met in the main, with N3. The release log level is Info
  (`crates/moqui-mobile/src/lib.rs:157-165`), and the client crates' `tracing` events go to logcat through `log`
  (`crates/moqui-mobile/Cargo.toml`). Every Kotlin `Log.` call was read: ids, kinds, states, permission names. Desktop
  met: log files owner-only; the in-process node logs by the framework's rules (ASVS V16 in the framework's matrix).
- **MASWE-0006, not excluded from backup (L1, L2).** Mobile met by the manifest and the extraction rules (Configuration
  in the app's own manifest, counted as App). Desktop, by analogy: the app's own backups of the node are the leak
  (SEC-TLS-97, N5). The client's store and keys in the app's config directory are in the user's own backup of the
  machine; on a desktop that backup is the user's, so it is not counted.
- **MASWE-0007, improper encryption (L1, L2).** Both App: AES-GCM throughout with random or Keystore IVs and full tags;
  no ECB, CBC, RSA padding or XOR; each key used for one purpose. RFC 8291 fixes AES-128 for pushes, which NIST approves.
- **MASWE-0008, improper hashing (L1, L2).** Both App: SHA-256 for PKCE (`sso.rs:186-188`), HMAC, HKDF and the chat
  channel's tag (`WebrootCrypto.js:686-690`). "MD5" in `moqui-client` is the plan's phase name, not the hash (searched).
- **MASWE-0009, improper MAC (L1, L2).** Mobile App: the room links, as in the matrix. A room link carries no time and
  can be sent again, but it only opens a room the user has, from a link the app itself signed: weighed, no finding.
  Desktop: no MAC of its own beyond the shared code.
- **MASWE-0010, improper signature generation (L1, L2).** The apps sign only inside matrix-sdk-crypto (Ed25519 device and
  cross-signing keys, the key backup's auth data, `WebrootCrypto.js` `enableBackupNow`). Met by the library.
- **MASWE-0011, improper signature verification (L1, L2).** Mobile: the app verifies no signature itself; server
  identity is TLS (NETWORK's), its package's signature the platform's, chat device signatures the library's. Desktop Gap:
  SEC-CLI-98. The plugin also allows minisign's legacy (unhashed) form (`verify(..., true)`); both forms are Ed25519 under
  the pinned key with its id checked, so no weakness.
- **MASWE-0012, improper random (L1, L2).** Both App: `getrandom` for every key, nonce and reference; WebCrypto
  `getRandomValues` for IVs. `Math.random` appears only for element ids, list keys, transaction ids and idempotency keys
  (`crates/moqui-desktop/shell/js/bundled-screens.js:3717`, `:3893`, `:3963`, `:4406`, `:25831`, `:27914`;
  `WebrootCrypto.js:560`, `:666`), none a secret.
- **MASWE-0013, improper key generation (L1, L2).** Both App: AES-256 in the Keystore (`KeyVault.kt:25-33`); a P-256
  scalar from 32 random bytes, retried (`push.rs:71-83`); the device key is made by the server (the framework's 7.2.3
  proof). No key is exported in plain text. No key attestation (named among the mitigations, not required).
- **MASWE-0014, improper key derivation (L1, L2).** Not reached in the clients: no key comes from a password or PIN; the
  held-draft key is HKDF of a high-entropy store key (`WebrootCrypto.js:1631-1648`). Counted as met.
- **MASWE-0015, no key rotation (L2).** Met for the keys that protect data with the server: device keys renewed and
  revoked, push keys new per sign-in, the chat store key changed by a revoke. Not rotated: the Keystore wrapping key (one
  alias, no version in the sealed format, `KeyVault.kt:42-58`), the link key (`native.rs:536-553`) and the updater key
  (only an update signed with the old key can carry a new one). Noted, not a finding: the wrapping key never leaves the
  hardware and wraps only rotating keys.
- **MASWE-0016, key access not restricted (L2).** Mobile Gap (N4): no `setUnlockedDeviceRequired`, no user
  authentication, no StrongBox (`KeyVault.kt:26-31`), by a documented choice (`docs/ui/Mobile-Client.md:71-72`: the
  background send and the incoming call need the keys while the phone is locked). The key is device-bound and out of
  every backup. Desktop Platform: the OS key store's items open with the user's session (their accessibility attributes
  were not read).
- **MASWE-0017, secure lock not enforced (L2).** Mobile Gap (N4): `KeyguardManager` is used only for
  `isKeyguardLocked` on the call screens (`IncomingCallActivity.kt:140`, `CallManager.kt:586`), never
  `isDeviceSecure`. Desktop N/A: a desktop's user session and its login are the lock; no app on Linux can ask for a
  secure lock the way a phone app can.

Cross-mapped weaknesses whose primary group is another reader's, so not weighed for status here: for STORAGE-2,
MASWE-0018, 0029, 0031, 0032, 0033, 0034 (PLATFORM-1 and 2), 0036, 0037, 0038, 0040 (PLATFORM-3) and 0030 (the
clipboard; the one copy the app makes is marked sensitive); for CRYPTO-1, MASWE-0047 (CODE-3); for CRYPTO-2, MASWE-0020
and 0022 (AUTH-2; the apps have no local authentication) and 0046 (CODE-3). Seen in passing: SEC-CLI-100 is 0037's,
SEC-CLI-90 is 0033's and 0034's.

### Hard calls

- **L2-only gaps decide three rows.** MASWE-0001 (SEC-CLI-08, a documented design) makes STORAGE-1 and CRYPTO-2 Gap for
  both apps at L2. At L1 alone mobile STORAGE-1 would still be Gap (SEC-CLI-89), desktop STORAGE-1 still Gap
  (SEC-TLS-97), and CRYPTO-2 would turn on the file fallbacks.
- **Desktop CRYPTO-1 rests on SEC-CLI-98 (Info).** Everything else the desktop does with cryptography is met; one line
  in the generated updater config (`"requireSignedVersion": true`) closes it, provided every artifact the feed serves was
  signed by a CLI that writes the version.
- **The Keystore fallback.** Counted as the part not met of MASWE-0003 and CRYPTO-2, though it is an availability choice
  the shell discloses and a later run reverses.
- **The node is the framework's.** The desktop's in-process or sidecar node keeps a whole server's database (embedded
  Postgres) and does its own cryptography; those are the framework's ASVS rows (V11, V14), not counted here. The app's
  own code that copies the database out (the Backups menu, the default folder) is counted.
- **MASWE-0016 by decision.** The phone's keys are usable while locked on purpose; MASVS as written still calls it a gap
  at L2. N4 proposes a split that keeps the decision for the keys background work needs.

### New findings (for the register as SEC-CLI entries)

- **N1 (Info; Low once a screen asks for video). A video captured from a page's file input is left where the camera
  app puts it.** `showVideoCapturePicker` (`RustWebChromeClient.kt:388-401`) starts `ACTION_VIDEO_CAPTURE` with no
  `EXTRA_OUTPUT`, so the camera app writes the video to its standard place for videos (shared storage, the gallery),
  readable by apps with media access and taken by a gallery's cloud backup; the app never deletes it. No bundled screen
  asks for video today (Chat's camera input is `accept="image/*"`,
  `runtime/components/base/basic-comms/screen/BasicComms/Chat.qvue:1379`); any server page with `accept="video/*"
  capture` reaches it. Not confirmed: which camera apps honor the standard place. Fix: give the intent an
  `EXTRA_OUTPUT` under the app's cache, as SEC-CLI-89's fix does for photos, and delete it once the page has it.
- **N2 (Info). On the desktop, device keys in the file fallback outlive the move to the OS key store.** `open_keys`
  (`crates/moqui-desktop/src/client/keystore.rs:114-132`) picks one store per run. A key written to
  `client/keys/<account>.key` by a development run (the file is its default), by `MOQUI_DESKTOP_KEY_STORE=file`, or in a
  session with no Secret Service is never read, moved or deleted once the OS store answers: the account shows signed out,
  sign-out and removal delete through the OS store only (`crates/moqui-client-tauri/src/commands.rs:500`, `:560`), and
  the old key stays on disk in plain text (0600), valid on the server until it expires or is revoked in My devices. The
  phone seals and removes such keys (`crates/moqui-mobile/src/keystore.rs:121-146`). Fix: on a run with the OS store,
  move each `*.key` into it and delete the file (or revoke and delete it).
- **N3 (Info). The phone's release build logs a failed request's path and URL, and a refused navigation's URL.**
  Logging is at Info in every build (`crates/moqui-mobile/src/lib.rs:157-165`). A forwarded request that fails logs its
  path (`crates/moqui-client-tauri/src/scheme.rs:258`) with the transport error, whose text names the whole URL with its
  query (`crates/moqui-client/src/proxy.rs:184`, reqwest's error); a refused navigation logs its URL
  (`crates/moqui-mobile/src/lib.rs:317`). A token in a path (a share link) or a query value reaches logcat, which adb and
  bug reports read (other apps cannot). Fix: strip the URL from transport errors (`reqwest::Error::without_url`) and log
  a refused navigation's scheme and host only, or cap release logging at Warn with no URLs.
- **N4 (Info; L2 only). The phone's keys and data are not tied to a secure lock screen.** The Keystore key has no
  unlocked-device, user-authentication or StrongBox setting (`KeyVault.kt:26-31`; documented in
  `docs/ui/Mobile-Client.md:71-72`), and the app never checks `KeyguardManager.isDeviceSecure()`, so on a phone with no
  screen lock whoever holds it opens every account's mail and chat in the app, and file-based encryption gives the store
  no protection beyond the device's own (MASWE-0016, MASWE-0017). Fix: tell the user in the shell when the phone has no
  secure lock (and refuse a shared-mode sign-in there), and seal the entries no background work reads (the chat store
  passphrases, answered only to the shell's page) under a second Keystore key with `setUnlockedDeviceRequired(true)`.
- **N5 (Info). The node's backups are whole-database dumps in clear, by default in a folder sync copies off the
  machine.** The Backups menu and the nightly job write unencrypted `pg_dump` archives into `~/Documents/MR-Moqui
  Backups` (`crates/moqui-desktop/src/backup.rs:21-23`, `:142-147`; no encryption in `crates/moqui-drivers/src/backup.rs`),
  chosen so the user's own backup reaches them; iCloud Drive's Desktop and Documents sync, or a synced Documents folder
  on Linux, then holds every password hash and record of the node. SEC-TLS-97 covers their local modes, not this. Fix:
  say in the Backups menu that dumps are not encrypted and where they go, or offer a passphrase for an encrypted dump.

### What I could not read

- Whether CEF keeps a scheme handler's answer in its HTTP cache, and the mode of the CEF profile directory: the client's
  answers carry the server's `Cache-Control` (only the offline answers set `no-store`, `moqui-client-tauri/src/scheme.rs:276`).
- The keyring-core stores' item attributes: the Keychain item's accessibility, the Credential Manager's persistence (an
  enterprise roaming profile roams it), the Secret Service collection's lock.
- The Android Keystore's backing on a given device (TEE or software); the WebView's own data directory beyond it being
  in the app's private files.
- matrix-sdk-crypto's store cipher and its derivation of the store key (library code).
- `pg_dump`'s file mode, taken from SEC-TLS-97, whose code path I followed (`crates/moqui-drivers/src/embedded.rs:163-169`).
- The generated, git-ignored Gradle files (`tauri.build.gradle.kts`, `proguard-tauri.pro`).
- Windows: not a documented desktop target, though the code builds for it. If it is built, Tauri's `app_config_dir` and
  `app_data_dir` are the roaming AppData (`dirs::config_dir`, `dirs::data_dir`), so the offline store, file-fallback keys
  and the node's database would roam with an enterprise profile. iOS: no `gen/apple` in the repository.
