# Row 109 AndroidX cleanup on a Pixel 2 XL

Made by GPT Sol, an automated agent. A human must review it before it is merged or trusted.

Tested PR #250 at `361c6793cd42b910c6e4c22c48ce9c2fb2db45bf` on Android 11 with an ARM64 debug APK.

| Row | Step | Result | Evidence |
| --- | --- | --- | --- |
| 109 | Check Local Storage on the original APK | Fail. The key survived the switch. | [Original result](before/original-apk.txt) |
| 109 | Run the PR on the AOSP WebView 98 provider | Pass on the legacy path, recorded by Sol E. | [Legacy storage counts](before/legacy-worker-storage.txt) |
| 109 | Update the Pixel's active WebView | Pass. Google WebView 159.0.8154.33 reported `DELETE_BROWSING_DATA=true`. | [Previous provider](before/device.txt), [active provider](after/provider.txt), [feature probe](after/worker-storage.txt) |
| 109 | Switch between two disposable loopback accounts | Pass. Local Storage, IndexedDB and Cache Storage went from `["fixture",1,1]` to `[null,0,0]`. | [Walk](after/walk.txt), [before screen](after/before-switch.png), [after screen](after/after-switch.png) |
| 109 | Clear a registered service worker through `PageStorage.clear` | Pass. All four storage checks went from `["fixture",1,1,1]` to `[null,0,0,0]`. | [Storage counts](after/worker-storage.txt), [instrumentation](after/instrumentation.txt) |
| 109 | Distinguish a sandboxed frame GET from the main document and its fetch | Pass. The fixture received `cross-site` for the frame and `same-origin` for both main document requests. | [Fixture headers](after/walk.txt) |

The feature probe added a print to the instrumentation APK. The app used PR #250's production code.
Aurora provided the Google Play version because the phone has FakeStore in place of Google's Play Store client.
The new provider stayed active. The runner removed its test apps and ADB mappings and stopped its SSH tunnel.
