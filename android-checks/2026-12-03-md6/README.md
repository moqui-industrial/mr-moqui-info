# Android app checks (MD6) on the emulator, 2026-12-03

The MD6 checks of mr-moqui's `plans/Mobile-Desktop-Exit-Checks.md`, with the MD4 and MD5 checks they repeat on the
phone.

Platform: the `moqui-36` AVD (`sdk_gphone64_x86_64`, x86_64, 2.4 GB of RAM), Android 16 (API 36), WebView
157.0.8103.50. UnifiedPush by ntfy 1.25.2, no Firebase. Offline is airplane mode with the relay to the server cut.

Build: the mr-moqui app 0.1.0, debug, from the branch of the MD6 checks. The by-hand checks and the walk ran at
`620d86555` with the fixes below as they were made (not yet committed then). The script run ran at `f6597f783`, with
all seven fixes, against a `--release` server with mr-boss `e0b4437c`.

Three sources:

- `by-hand/` and `bugs/`: checks run by hand. Each bundle has `screen.png`, `device.txt` and most a `command.txt`
  (the command and its output).
- `walk/`: steps of the walk script (MD4, MD5 and MD6 steps), `note.txt` and `screen.png`. Numbers are the walk's.
- `script-run/`: one end-to-end run of the same script (MD4-2, MD4-3, MD6-6) after the fixes.

No logcat or server log is published. Helper scripts in the commands (`cdp.py`, `rest.py`, `stats.py`,
`swipe-check.sh` and others) were local test helpers.

## Checks

| Check | Result | Files |
| --- | --- | --- |
| MD6-1 Install (release APK, Play) | Not run: needs a phone and a Play track | |
| MD6-2 The offline shell | Pass after a fix (bug 1): a fresh install opened in airplane mode to the sign-in, no crash. The shell says nothing of the connection before a sign-in is tried | `by-hand/md6-2-first-open`, `bugs/sign-in-offline` |
| MD6-3 Sign-in by password and a code | Pass after a fix (bug 2): the code asked; Apps and devices lists "MR Moqui on sdk_gphone64_x86_64" once for this install (the second entry is an earlier, uninstalled install); notifications and the microphone asked once, after the first sign-in. SSO not tried (no identity provider) | `by-hand/md6-3-code-asked`, `by-hand/md6-3-signed-in-devices`, `bugs/ask-after-sign-in` |
| MD4-2 Offline restart | Pass: after a swipe, offline: the offline chip, the encrypted room decrypted, the plain room and its chat draft, the Inbox and a thread, the Compose draft in Drafts. Bugs 3 and 4 were found here | `script-run/05`, `script-run/09`, `walk/15` |
| MD4-3 Queued sends | Pass after a fix (bug 5): offline a chat message, a room read, a mail with a 300 KB file and a thread archive; still queued after a restart; online each made once. A chat file offline is refused, as on desktop | `script-run/11`, `script-run/15`, `walk/21` (before), `walk/29` (after) |
| MD4-4 A reopened draft | Pass after a fix (bug 6): a draft saved online reopened offline, changed and sent; online one in Sent, none in Drafts | `walk/30` (before), `walk/35`, `walk/36` |
| MD4-5 Discarded | Pass: a queued chat message and a mail with a 200 KB file discarded offline, each asked first; nothing sent; the file gone | `walk/38`, `walk/39` |
| MD4-8 Encrypted room offline | Pass in part: decrypted offline (MD4-2); a server page's encrypted room says "Encrypted messages open in Chat". My devices badges this device "This browser" (an open item) | `walk/41`, `walk/43` |
| MD5-1 Lost answers | Pass in part: with the answers of POSTs dropped, a message, an edit and a reaction waited and were tried again; each made once. A poll vote not tried | `walk/46`, `walk/49` |
| MD5-5 One bad item | Fails (open, below) | `bugs/md5-5-refusal-retried` |
| MD5-6 A draft conflict | Pass: "Changed elsewhere: your version is kept as a copy"; the copy has the phone's version; Retry sent it once | `walk/55`, `walk/56`, `walk/58` |
| MD6-5 Process death mid-queue | Pass: killed (`kill -9`) while a reaction and a 1.2 MB mail were sending; opened again each made once. A message queued offline went by the background send with the app swiped away and not opened | `walk/59`–`63` (`60` note only) |
| MD6-6 Account switch, two servers | Pass: each account its own rooms and messages; a chat draft only in its account; the second account's server page gone at the switch | `script-run/17`, `script-run/19`, `script-run/21`, `walk/75`, `walk/77` |
| MD6-7 A ring on a locked phone | Pass in part, after a fix (bug 7): a full-screen ring over the lock screen by ntfy in 2.7 to 3.1 s; Answer showed the call over the lock screen, audio received (the emulator sends only silence); back to the lock screen about 5 s after the hang-up; Decline with the app swiped away ended the call; the caller's cancel removed the ring in 3.2 s; in Doze the ring came in 2.8 s. Not checked: an answer on another device of the user | `by-hand/md6-7-*`, `walk/93`, `walk/94`, `walk/95`, `walk/97`, `walk/98` (note only), `bugs/second-answer` |
| MD6-8 Bluetooth and speaker | Not run: needs a phone and a headset | |
| MD6-9 An encrypted call on WebView 157 | Pass: an end-to-end encrypted video call (`e2ee-sframe`) from Chromium answered in the app; audio and video both ways; no "frames do not decrypt". The first Answer asked for the camera and answered nothing; Answer again joined (an open item) | `by-hand/md6-9-encrypted-ring`, `by-hand/md6-9-encrypted-call-flow` |
| MD6-10 A network change mid-call | Pass (approximated): Wi-Fi off and on in the encrypted call; the call went on, no second without audio | `by-hand/md6-10-wifi-off-on-in-call` |
| MD6-11 Revocation | Pass: a message queued offline; the phone revoked from a browser; online nothing sent with the old key, the sign-in asked, the push registration gone; signed in again, the message sent once | `walk/78`, `walk/80`, `by-hand/md6-11-signed-in-again-sent-once` |
| MD6-12 An upgrade keeping the data | Pass: versionCode 1000 to 1001 by `adb install -r` offline: still signed in, the room's 16 messages there, the queued message sent once online, the push registrations kept | `walk/81` (note only), `walk/82`, `walk/84` |
| MD6-13 Startup and memory | Measured (indicative, a debug build on an emulator): cold start 809, 721, 628 ms; warm 27, 28, 35 ms; TOTAL PSS idle 178.6 MB. Battery not measured | `by-hand/md6-13-startup-memory` |

Notes on some screens:

- `by-hand/md6-7-hung-up-lock-screen` was taken right after the hang-up: the app is still in front, with the keyguard
  showing (`isKeyguardShowing=true` in its command). `walk/93` shows the lock screen about 5 s later.
- `by-hand/md6-9-encrypted-call-flow` and `by-hand/md6-10-wifi-off-on-in-call` show the call's "Not verified" banner
  over the video. The call's state is in `command.txt` (the `getStats()` bytes each way).
- `by-hand/md6-11-signed-in-again-sent-once` shows the contacts question after the sign-in. The message list is in
  `command.txt`.
- `by-hand/md6-3-signed-in-devices/command.txt` and `bugs/ask-after-sign-in/before/*`: the device list's `loginKey`
  values are redacted.

## Bugs found and fixed

The commit hashes are those of the branch of the MD6 checks. Each fix has a regression test in its commit.

### 1. A sign-in with no network showed the transport's error (`bugs/sign-in-offline`)

- Steps: a fresh install, airplane mode, open the app, sign in.
- Expected: a plain message that the server could not be reached.
- Actual: "http://localhost:18301/rest/login: error sending request for url (...)".
- Root cause: the sign-in's request errors were shown as the HTTP client gave them.
- Fix: `b509e0802`. A request that reached no server (a connect error or a timeout) says "The server could not be
  reached: check this device's connection and the server's address". Review follow-up `744fbd0ea`: an untrusted
  certificate and a server that does not answer in time each say so.
- Files: `before/` and `after/` (the message is in each `command.txt`).

### 2. Notifications and the microphone were not asked after the first sign-in (`bugs/ask-after-sign-in`)

- Steps: a fresh install; sign in with a password and a code.
- Expected: the "Calls and notifications" question right after the first sign-in, once.
- Actual: no question after the sign-in (`before/1`). It came only at the activity's next resume, Home and back
  (`before/2`, then the system's questions `before/3` and `before/4`). A ring before that found no notifications
  allowed.
- Root cause: `MainActivity` asked only in `onResume`, and a sign-in in the app in front brings no resume.
- Fix: `4823517c7`. The host's `account_signed_in` asks too, still once. Review follow-up `a5b87e835`: a resume and
  a sign-in cannot show the dialog twice.
- Files: `before/1`–`5` (`5` is after the questions were answered; its `command.txt` lists the device's entry, from
  `4`'s `devices.json`), `after/` (the question right after the sign-in).

### 3. Swiping the app away crashed it natively (`bugs/swipe-crash`)

- Steps: with the app in front, swipe it from the recent apps, eight times (`swipe-check.sh 8`), and read each exit's
  `ApplicationExitInfo`.
- Expected: each exit ended by the system, no crash.
- Actual: 3 of 8 ended in a native crash: SIGABRT "FORTIFY: pthread_mutex_lock called on a destroyed mutex" in
  `hwuiTask1`, or SIGSEGV in `RenderThread` (the crash lines are in `before/command.txt`).
- Root cause: the activity's end exited through Tauri, whose exit ran the C and C++ static destructors while the
  WebView's render threads still used what they destroy.
- Fix: `6dcc91858`. The app's end kills its own process (`Process.killProcess`) once the client has shut down.
- Files: `before/` and `after/` (8 of 8 ended by the signal). The screenshots are not kept: they show the recent apps
  and the launcher, not the crash.

### 4. A swipe was told as "The app was stopped" (`bugs/swipe-told-stopped`)

- Steps: swipe the app away, open it; then force-stop it, open it (`stopped-check.sh`).
- Expected: no notice after a swipe (pushes still work); the notice after a force stop.
- Actual: the notice after both. `walk/02-md4-2-sealed-offline` shows it after a swipe.
- Root cause: a swipe and a force stop are both `REASON_USER_REQUESTED`; the subreason that tells them apart is not
  public.
- Fix: `b8cf0d74a`. On Android 15 and later, `PushCheck` asks whether this process started after a force stop
  (`ApplicationStartInfo.wasForceStopped`).
- Files: `before/` and `after/` (`command.txt`: shown 2 and 0 times after the swipe). `after/screen.png` is the open
  after the force stop, where the notice is right.

### 5. An offline room read stopped one message short (`bugs/offline-read-short`)

- Steps: a message pushed to a room while online; offline, open the room so it is read; go online.
- Expected: the queued read is up to the last message shown; no unread count online.
- Actual: the read queued `lastReadEventSeq` 6 with message 7 shown; online the room still counted 1 unread
  (`walk/21-md4-3`, "MD6 Second still counts 1 unread").
- Root cause: offline, the room's `lastEventSeq` came from the last room view read online; a message the store kept
  since (a push) was newer.
- Fix: `a327b0531`. The offline room view and timeline raise the room's `lastEventSeq` to the latest kept event.
  Review follow-up `86344a4dc`: a thread reply kept by a push counts too.
- Files: `before/`, `walk/21-md4-3` (before), `walk/29-md4-3` (after: the room read).

### 6. A draft saved online did not reopen offline (`bugs/draft-offline`)

- Steps: save a Compose draft online; go offline; open it from Drafts.
- Expected: the draft opens, can be changed and sent.
- Actual: "This needs a connection to the server; open it again when the server can be reached", also after 2.5
  minutes online with the app open. In the walk the draft was not in Drafts offline (`walk/30-md4-4-failed`).
- Root cause: offline, the store answers a draft from its kept message row or its kept `composeData`. The app read
  the Drafts folder only at its next full run, and never asked the draft's `composeData` online.
- Fix: `4923fda2a`. Closing an email draft in the apps reads its `composeData` once, so the app keeps it. Review
  follow-up `fa26aa6de`: a draft left by Back or a link is kept too.
- Files: `before/` (`note.txt`, the two screens), `walk/35-md4-4-offline` and `walk/36-md4-4` (after).

### 7. A second call answered on the phone never joined (`bugs/second-answer`)

- Steps: on a locked phone, a call from a browser; Answer on the ring screen; hang up. A second call; Answer again
  (`twoanswers.py`).
- Expected: both calls join.
- Actual: the second opened the call screen and never joined; 30 s later "The page did not join ...: the call here
  ends". The caller stayed in the call. `walk/88-md6-7-failed` shows the same.
- Root cause: the call screen answers the phone's Answer once (`answered`), and kept `answered` true when its call
  changed to the next one.
- Fix: `c1ec4e17d`. The screen clears it for a new call. Review follow-up `f46837106`: a late answer for the call
  before is dropped.
- Files: `before/` and `after/` (`command.txt`: the second call "idle" after 40.5 s before, "connected" after 1.2 s
  after, with the app's call log lines).

## Open: MD5-5, a refused queued send is retried forever (`bugs/md5-5-refusal-retried`)

- Steps: offline, queue a message to a room, a message to another room and a reaction. The peer takes the user out
  of the first room. Go online.
- Expected: the other room's message and reaction are made; the refused message shows "Not sent" with Retry and
  Discard.
- Actual: the other two were made. The refused one stayed "retry" with "Chat room 100001 not found", waiting. When
  the peer added the user back, the next retry posted it (`second-timeline-after.txt`, event 12).
- Cause: the server answers this refusal with HTTP 500 (`server-refusal-status.txt`), and the outbox retries a 500 as
  a server fault.
- Not fixed. It needs the refusal answered as a 4xx, or the outbox to tell it apart.
- Files: `note.txt`, `screen.png` (the queued state, offline), `second-timeline-after.txt`,
  `server-refusal-status.txt`.
