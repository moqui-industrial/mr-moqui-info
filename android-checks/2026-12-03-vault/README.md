# Android vault and device memory on the emulator, 2026-12-03

Pixel 8 AVD (`sdk_gphone64_x86_64`), Android 16 (API 36), WebView 157.0.8103.50; debug x86_64 APK of mr-moqui at
`b73a67e64` (branch of the Android checks A0 and A1), release server with mr-boss `41c262f6` and the fixture
`VaultAndroidFixtures`. `scripts/android-vault.sh` (the walk, `walk/`), PIN 1111 and emulated fingerprints.

| Check | Result |
| --- | --- |
| The app's dialog before remembering (V5-5) | Pass: "Remember your vault key on this phone?", the time ("1 hour") and the account line (`"vault.droid" on localhost`) from the app (`walk/03`), then the BiometricPrompt (`walk/04`, `05`) |
| Leaving the app locks the vault; Open from this device | Pass by finger (`walk/06`–`08`) and by the PIN (`walk/09`–`11`) |
| Not now; asked again within 30 s; no answer in 60 s | Pass: refused with the page's message, no second dialog during the pause, an unanswered dialog is a no (`walk/12`–`16`) |
| The device prompt cancelled | Pass: stays locked, "the device's lock or a biometric was not confirmed" (`walk/17`, `18`) |
| The power button (V5-2) | Pass: the page's next call shows the vault locked by the app (`walk/19`, `20`) |
| A second fingerprint enrolled | Opens the key (the key takes the PIN too, so only a biometric-only key would be invalidated; Vaults.md says so) (`walk/21`–`24`) |
| The page's Lock and sign-out (V5-7) | Pass: the memory forgotten, off the server's list, the passphrase asked after (`walk/25`–`29`) |
| Taken off the list, device revoked, with the app stopped (V5-6) | Pass (`walk/30`–`36`) |

Bugs found and fixed on the way (before and after in `bugs/`):

- `vault-use-biometric`: device memory never worked on a phone: `SecurityException: Must have USE_BIOMETRIC permission`
  at `KeyVault.kt:198`; the manifest now declares it.
- `vault-page-lock`: after the app locked the vault (Home, the power button) the page still showed it open; the app now
  says when it locked a page's session.
- `unifiedpush-ntfy`: the app never registered with a UnifiedPush distributor (it waited for one that had answered);
  ntfy 1.25.2 from its GitHub release, its digest and signer in `ntfy-apk-verified.txt`.
- Not shown here: no APK had built since the contacts sync commit (AGP 9's `resValues`), fixed first.
