# Row 177 on Android, November 29, 2026

Made by GPT Sol, an automated agent. A human must review it before it is merged or trusted.

The Pixel 8 AVD ran Android 15 (API 35). The original APK and shared debug server came from
`664668f7c858db3866b1ce5d2ad803ef55cf8841`. The fixture used the server artifacts from
`bc4a5dd57b97420587f04c8fa63443b4744d1c62`. The walk came from PR #245 at
`d2d916ca6225ca79f87a7ecb0552d58e24f9be31`.

| Run | Build and device | Result |
| --- | --- | --- |
| [Baseline](baseline/walk.log) | Original APK, WebView 124.0.6367.219 | Clear call, rotation, Stop, and leave passed. WebView reported `unsupportedClient` at SFrame setup. |
| [Baseline 1](webview145-baseline/walk.log), [baseline 2](webview145-baseline-2/walk.log) | Original APK, WebView 145.0.7632.218 | Both printed `PASS row 177`. WebView logged an Opus BUNDLE collision. |
| [Patched 1](patched-1/walk.log), [patched 2](patched-2/walk.log) | Same APK and WebView 145, patched method loaded in both pages through DevTools | Both printed `PASS row 177`. WebView logged zero Opus BUNDLE collisions in either run. |
| [Packaged 1](packaged-1/walk.log), [packaged 2](packaged-2/walk.log) | Rebuilt debug APK, WebView 145. No DevTools source override. | Both printed `PASS row 177`. Both sent ICE candidates and logged zero Opus BUNDLE collisions. |

The walk used ports 18160 for HTTP and 18162 for UDP media. The DevTools ports were
9360 for WebView and 9362 for Chromium. The walk kept the branch's test steps and used
the T3 device command for Android screenshots and rotation.

The local SDK's Android 37 Google APIs x86_64 product image supplied WebView 145
and its Trichrome library. The replacement WebView signer matched the installed package.
The Pixel 2 XL ran Android 11 with WebView 98.0.4758.87. Its bare probe completed with
two UDP host candidates.

The earlier failed AVD lost its Wi-Fi default network just before WebRTC initialized.
Android reported route errors and destroyed sockets. The controlled A/B test reproduced
the exact stall with no call code and no ICE servers. Disable both radios in the emulator.
Wait for Android to report no default network, then relaunch the app. The audio and data
probes on WebView 124 stayed at gathering with zero events. The candidate pool did not help.
Restore Wi-Fi and wait for a validated default network. The same process completed gathering
with zero host candidates. Relaunch the app on that network. Each probe gathered two UDP host
candidates. See [the network reproduction](network-reproduction/).

The updated method passed the focused call and SFrame regression specs (25 checks).
The new DTX case failed against the original implementation. Swap use exceeded the
workspace limit, so the initial build skipped. The guarded retry built and verified the
APK after memory recovered. Its source commit was `887bd082a0035281142cd3dbf26b72338e41c6be`.
Only docs changed before the final PR head. The full framework suite did not run.
