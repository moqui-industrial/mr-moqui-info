# Android screen share walk, November 29, 2026

Made by GPT Sol, an automated agent. A human must review it before it is merged or trusted.

Pixel 8 AVD, Android 15 (API 35), Android System WebView 124.0.6367.219.
APK and server are debug builds from `664668f7c858db3866b1ce5d2ad803ef55cf8841`.
Local commands ran the imported walk with uncommitted changes against master `bc4a5dd57b97420587f04c8fa63443b4744d1c62`.

The first attempt timed out opening WebView DevTools. After both accounts signed in, the
walk timed out waiting for the Android call to connect. An instrumented retry hit the
same timeout. The browser sent ICE candidates and reached connected. Android exchanged
the SDP offer and answer but sent no candidates in the retry trace.

A separate WebView probe created an audio transceiver on an `RTCPeerConnection` with no
ICE servers, applied its local offer, and recorded `onicecandidate` and
`onicecandidateerror`. After seven seconds it reported `{"state":"gathering","events":[]}`.
DevTools also reported `typeof RTCRtpScriptTransform === "undefined"` on this WebView.

The screenshot shows Android reconnecting. Capture, rotation during capture, cleanup
after Stop and leave, and the SFrame call were not reached. The full device logs were
kept locally. Public evidence contains the relevant log lines and SDP media lines.
