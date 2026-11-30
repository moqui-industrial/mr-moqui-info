# Android live location on the emulator, 2026-11-30

Pixel 8 AVD, Android 16 (API 36), WebView 157, debug x86_64 APK of mr-moqui master `8332bd90f`, release server.
`scripts/android-location-share.sh` and a copy of its walk with extra cases (Not now, sign-out, a revoked permission).

| Check | Result |
| --- | --- |
| The walk: confirmation, Send, notification, Ben sees the position, moved in the background, notification Stop | Pass (`walk/`) |
| Not now in the app's dialog | Pass: nothing sent, no notification, Ann has no active share, Ben sees none |
| Maps while the phone sends | Shows "Sharing your location with Walk family … sent from this phone" with Stop (`signout/maps-active.png`) |
| Sign-out while sharing | Pass: Ben's read no longer lists it at once, notification gone, Ann has no active share |
| Location permission revoked while sharing (`pm revoke`) | Android ends the app's process; no position is sent after, but the share stays listed (stale) for Ben, also after the app starts again |
