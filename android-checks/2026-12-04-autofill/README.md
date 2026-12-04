# Android autofill, share target and Credential Manager provider on the emulator, 2026-12-04

Pixel 8 AVD (`sdk_gphone64_x86_64`), Android 16 (API 36), WebView 157.0.8103.50, Chrome 158.0.8127.42; debug x86_64 APK
of mr-moqui at `75c3b4034` (master, Autofill-Tools AT7 and AT8 with the fixes below), release server built from the
same tree with mr-boss `320ea2e8` and the fixture `VaultAndroidFixtures`. `scripts/android-autofill.sh` (the walk,
`walk/`: all steps passed in 294 s), PIN 1111 and an emulated fingerprint. The test site is the desktop tools walk's
(`crates/moqui-desktop/acceptance/site`), served on the host and reached through `adb reverse` as
`http://localhost:8621`. `desktop-passkey/` and `refresh/` are from earlier runs the same day (`d7a6fdcd5`,
`97328aa8f`); the desktop side has not changed since.

| Check | Result |
| --- | --- |
| The app as Android's autofill service; Chrome on "Autofill using another service" | Pass (`walk/04`). Chrome greys the choice out until the Android setting names another service, then asks to restart |
| Fill in Chrome, from an app process the OS started for the service | Pass: "Sign in with MR Moqui" under the username (`walk/05`), the BiometricPrompt (`06`), "Walk site · walker" (`07`), the form filled, the item's TOTP code on the clipboard (pasted and compared) (`08`) |
| Save a new sign-in from the OS's offer, the save screen turned to landscape while it shows | Pass (`walk/09`–`11`): "New sign-in in Autofill walk", the item read back in the app's vault |
| Update a password from the OS's offer | Pass (`walk/13`, `14`): "Update the password of Walk site · walker" |
| The vault locks with the phone's lock in a process the OS started for the service | Pass (`walk/15`–`18`): a fill opened the vault there (the finger), a second asked nothing, then the power button and the PIN, and the next fill asked for the finger again in the same process |
| Share a link to today's note | Pass (`walk/19`, `20`): Share to, today's note, the note read on the server |
| Share a PNG from the Files app to Files | Pass (`walk/21`–`23`): the share sheet, Share to › Files, the file in the user's Shared folder |
| The app as the preferred Credential Manager service | Pass (`walk/24`): Settings › Passwords, passkeys & accounts › Preferred service › Change. It sets `credential_service` and `credential_service_primary` (Google's service leaves `credential_service`) |
| A password through the provider's sheet (`navigator.credentials.get({password: true})`) | Pass (`walk/25`–`27`): Unlock, the prompt, then the sheet's sign-ins for the site |
| A passkey on `http://localhost:8621`: made, then used | Pass (`walk/28`–`30`): the create sheet ("In your MR Moqui vault"), the vault picked, the prompt. The get sheet and the prompt. The ES256 assertion verified on the host (UV set) |
| A passkey made in the desktop app's web tab signs in on the phone (AT8's goal) | Pass (`desktop-passkey/`). The desktop app (`./moq desktop dev`, client mode) signed in to the walk's server over `http://127.0.0.1:18092`, unlocked the vault in the quick viewer and made the passkey in a tab (`made-on-the-desktop.json`). On the phone: Unlock, the prompt, the passkey, and the assertion verified with the desktop's public key |
| A passkey the desktop made while the phone's vault session is open | Pass (`refresh/`): the phone's session was opened by its own passkey, the desktop then made one, and the phone's next get offered it with no Unlock (the open vaults read again past 30 s) |
| An app's own sign-in; Mute on a call's notification | Not run. No app on the image has a sign-in form ("Add this app" is in `src/autofill_tests.rs`). A call needs a second party (the comms walk) |

Bugs found and fixed (`a8e16c148`, `d7a6fdcd5`; after reviews, `97328aa8f`, merge `15bbf82d5`, `75c3b4034`):

- The autofill service offered nothing anywhere. It reads the signing certificates of the app it fills, which Android
  hides from it: logcat showed `AppsFilter: interaction: … org.moqui.mobile -> com.android.chrome BLOCKED`. The
  manifest's `<queries>` now names the known browsers, and `android_settings.rs` checks them against `KNOWN_BROWSERS`.
- In a process the OS started for the autofill or the provider alone, the app's start never ran, so there were no
  device memory keys. The unlock said "Device memory did not open the vault", and the provider's Unlock closed at once.
  `Native.autofill` and `Native.passkey` now set the keys.
- "New sign-in in " had no vault name. The host session read `vaultName`, which the server never keeps for a personal
  vault. It now opens the sealed header, as the page does.
- A share that started the app never opened Share to. It was told before the shell had its nonce, and Chat's
  `moqui.sim.told` dispatched it before the shell's root listened. It is now told when the nonce is handed, and the
  shell keeps early words until its root listens.
- A vault opened in a process the OS started for the service ran with no sweep: no idle lock, no lock after a
  sleep, and no end of a memory. It did not lock with the phone either. The sweep now starts there, and a screen-off
  receiver locks every vault session in any of the app's processes (`walk/15`–`18`).
- After the review rounds the relock failed again. Android 14 and later send SCREEN_OFF and SCREEN_ON as one
  most-recent delivery group, held back while a process is cached. The service's process, which by then also heard
  SCREEN_ON, got only the SCREEN_ON and its vault stayed open past the phone's lock. SCREEN_ON now locks too, before
  it notes the wake (`75c3b4034`, `walk/15`–`18`).
- A passkey made elsewhere was not offered while the phone's vault session was open: the session read its list once,
  at the unlock. A fill's or the provider's query now reads the open vaults again once the list is 30 s old
  (`refresh/`).
- Share to › Files never answered. `share_send` ran the upload on a Tokio worker with reqwest's blocking client and
  panicked ("Cannot drop a runtime…"). It now runs on the blocking pool.

For a person to look at (not changed):

- An item for an origin with a port (`http://localhost:8621`) never matches on Android. The OS names a browser's site
  by domain and scheme only (`localhost`), so the walk's item is for `http://localhost`. A sign-in saved from the
  phone is kept for the origin without its port.
- Before the refresh fix, a passkey made elsewhere was not offered while the phone's session was open. Chrome then
  fell back to Play services' "Choose which device has your passkey" (`desktop-passkey/stale-session-*`).
- The site's own `makeKey` (`residentKey` left at "discouraged") goes to Play services' security key and phone sheet,
  not to Credential Manager. Chrome sends only a discoverable credential's create to the provider, so the walk asks
  for `residentKey: "required"`.
- Other apps (`androidapp://` items) stay hidden from the autofill service. Filling them needs a broader query
  (`QUERY_ALL_PACKAGES`, or an intent query for launcher apps), which is a Play policy decision.
- The service offers "Sign in with MR Moqui" on Settings' own PIN screens. The walk turns the service off while it
  enrols the fingerprint.
- `adb shell am start --grant-read-uri-permission` cannot grant a MediaStore address: the app's read fails with a
  SecurityException. The walk shares through the Files app's share sheet instead, and `file:` is refused by design.

Each step's folder has its `screen.png`, `note.txt` and a `logcat-excerpt.txt` (the app's, autofill and credential
lines). The server's log and the Chromium logs are not kept.
