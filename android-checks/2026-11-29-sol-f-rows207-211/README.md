# Sol F Android checks for rows 207 and 211

Made by GPT Sol, an automated agent. A human must review it before it is merged or trusted.

Tested on 2026-11-29 with a Pixel 8 Android 15 emulator and WebView 145.0.7632.218.
Wi-Fi was the active default network before the app opened.
The APK SHA-256 was `c95322a13bd583b098daf085c8812db9572de42cc6fcc1e567e7358f25702252`.
It came from PR #249 at `4330e9efd182b34feacb259799a1bbbd2c9b490c`.
The shared server executable came from `664668f7c858db3866b1ce5d2ad803ef55cf8841`.
Server components came from the PR #249 worktree.
The three browser profiles ran Chrome for Testing headless 156.0.8078.4.

## Row 207

Start a clear group call from the first browser. Answer from the second browser and the app.
On Android, open Share the screen. The Android consent dialog appears.
Press Cancel. The app logs `Screen share: consent refused`. Both browsers have no screen track.
Android reports no projection.

Open Share the screen again. Leave the consent selector on A single app and press Start.
Android opens the app picker. T3 Device reports insufficient foreground app content twice.
The walk stops before selecting an app.

- [Consent dialog](207-consent-picker-android.png)
- [Android after Cancel](207-cancel-android.png)
- [Browser after Cancel](207-cancel-b1.png)
- [Single-app picker](207-single-app-picker-android.png)
- [Android log excerpt](android-results.txt)

## Row 211 control

Use a separate browser-only SFrame group call. The first two browsers decrypt, and the third decrypts after it joins.
With captions enabled, request startRecording and startCaptions. Both return `encrypted`.
This control measures browser media. The Android screen share and its latency were not reached.

- [Browser output](211-browser-only-captions-enabled.log)
- [First browser](211-browser-only-b1.png)
- [Second browser](211-browser-only-b2.png)
- [Third browser](211-browser-only-b3.png)
- [Restored WebView and projection state](restored-device.txt)
