# Android offline maps on the emulator, 2026-11-30

Pixel 8 AVD, Android 16 (API 36), debug x86_64 APK of mr-moqui master, debug server, the `MapsOfflinePackage` fixture
(a 915,266-byte package). The app reaches the server through `adb reverse` and a TCP proxy on this machine that paces
the package to 20 KB/s and drops every connection on a cut (`proxy.log`: each request line and Range header); airplane
mode on the emulator gives Android no default network. Not a real Wi-Fi or cellular loss.

| Check | Result |
| --- | --- |
| The walk (`walk/`) | Pass |
| Cut at a quarter, 15 s, restored (`cut/`, `cut-after-fix/`) | Pass: `failed OFFLINE retry`, WorkManager waits for a network, resumes with `Range: bytes=236614-`, installed |
| Process killed at a quarter (`run-as kill -9`, app in the background) (`kill/`) | Pass: WorkManager starts the app again with no activity, resumes with `Range: bytes=257094-`, installed |
| A place saved offline, app in the background, network back (`flush/`) | Pass: on the server 1 s later, launcher in front |
| The same with the app's process killed (`flush-killed/`) | Pass |
| Shared device: download, sign out (`shared/`) | Pass: `client/data/<account>.packages` gone |
| Progress while downloading | Found: "Downloading: 1 KB of 894 KB" at a quarter (`kill/at-quarter.png`); fixed in `5c67850c0` (`cut-after-fix/at-quarter.png`: 203 KB) |
