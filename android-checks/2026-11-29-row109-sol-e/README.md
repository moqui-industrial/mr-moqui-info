Made by GPT Sol, an automated agent. A human must review it before it is merged or trusted.

Row 109 on a Pixel 2 XL with Android 11 and WebView 98.0.4758.87.

| Step | Evidence |
| --- | --- |
| Before the fix | The previous phone run found the old account's Local Storage marker after switching. [Original phone evidence](https://github.com/moqui/mr-moqui/blob/evidence/2026-11-29-phone/android-checks/2026-11-29-phone/row109/result.txt) |
| First fix attempt | The cleanup document hit `InvalidStateError`. The app blocked server pages. [Log](first-attempt.txt) · [Shell screen](first-attempt.png) |
| Revised app switch | Two disposable fixture accounts used the regular sign-in and switch commands. The second account found empty Local Storage, IndexedDB and Cache Storage. [Walk output](walk.txt) · [Fixture screen](screen.png) |
| Service worker cleanup | Android instrumentation installed a fixture-only service worker client. The test found one worker before cleanup and zero after it. [Storage counts](worker-storage.txt) · [Test output](instrumentation.txt) |
| GET classification | The fixture logged `same-origin` for the main document and the main frame's own GET. It logged `cross-site` for the sandboxed frame's GET. [Walk output](walk.txt) |

The account walk used a loopback HTTP fixture. The service worker test used an isolated Android app installation. Rust and Kotlin used the production app code. [Device and APK](device.txt)
