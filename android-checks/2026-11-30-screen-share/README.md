# Android screen share on the emulator, 2026-11-30

Pixel 8 AVD, Android 16 (API 36), WebView 157.0.8103.50, debug x86_64 APK and debug or release server of mr-moqui
master at `8332bd90f` (PR #260, its follow-up, and the ports of #255 and #253) plus the stage-revision fix `4fc916398`.
Receivers: headless Chrome for Testing profiles (`calls.client.c`, `chat.crypto.a`, `chat.crypto.b`); the app signed
in as `calls.client.b`. The consent dialog is answered through uiautomator (`PROJECT_MEDIA` not pre-granted).
Times are from the consent tap (host clock) to the first `requestVideoFrameCallback` frame in each browser.

| Row / issue | Check | Result | Evidence |
| --- | --- | --- | --- |
| walk | `scripts/android-screen-share.sh`, two passes (clear share, rotation, Stop, leave, SFrame share) | Pass | `walk/pass-1.log`, `walk/pass-2.log` |
| 207 | Cancel in the consent dialog | Pass: no leg, no projection, no notification, nothing in either browser | `207-cancel/` |
| 207 | Share one app (Settings) | Pass: 0.70 / 1.61 s; browser shows Settings | `207-single-1/` |
| 207 | Share entire screen | Pass: 1.35 / 1.37 s and 1.36 / 1.39 s | `207-entire-1/`, `207-entire-2/` |
| 207 | Rotation during a share | Pass: landscape 1280×576 then portrait 576×1280 in both browsers | `207-entire-1/` timeline, walk |
| 207 | Stop in the call, Stop sharing in the notification, leave, end for everyone | Pass each: projection, notification and both browsers' screen gone | `207-stop-*/result.json` |
| 210 | FLAG_SECURE during a share (`moqui.chat.screen.set`) | Pass: mean luma 38.8 → 0.4 while frames advance, back to 38.8 after; only the status bar chip stays lit | `210-flag-secure/result.json` |
| 211 / #254 | Encrypted group share, key order fixed | Pass: screen key sent first; 0.49–1.70 s over 8 runs (debug and release) | `211-e2ee-after*/` |
| 211 | A third browser added during the share | Pass: KID 262146 → 262147 in all, the late one decrypts | `211-late-join-2/result.json` |
| 211 | startRecording, startCaptions (captions on) | Pass: both `encrypted` | `211-late-join-2/result.json` |
| #252 | Viewers ask low, mid, high (software `c2.android.vp8.encoder`) | Pass: encoder target 150,000 → 500,000 → 2,210,289 bps; decoding throughout | `252-bitrate/` |
| #256 | Consent → first frame, group of two receivers | Signalling 40–190 ms (join → joined 40–80 ms); the second receiver often waits 0.8–1.9 s for a later keyframe | `256-*/timeline.json` |
| found | Host's Add person during a share | Refused `stale` before `4fc916398`, passes after | `rev/` |
