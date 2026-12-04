# Comms on a phone (A3) on the emulator, 2026-12-03

The Phase A3 checks of "Comms on a phone" from mr-moqui's `plans/Testing-Needed.md`: the phone layout,
notifications, calls with a browser, and some messaging features. The first walk found four bugs. Six fix rounds
followed, each with its own runs on the emulator, and fixed a fifth on the way (the call screen).

Platform: the `moqui-36` AVD (Pixel 8 profile, `sdk_gphone64_x86_64`), Android 16 (API 36), WebView
157.0.8103.50. UnifiedPush by ntfy 1.25.2 on ntfy.sh, no Firebase. The browser side of each call is Chromium.

Build: the mr-moqui app 0.1.0, debug, from the branch of the A3 checks. The walk started at `aeda92d0f`. Each
`before` ran on the build before its fix, and each `after` on the build with it. The last notification run
(`walk/notify-r7`) ran on the code of `41e9e8fb5`, the branch's last app change. The branch is merged to mr-moqui
master in `0c95a2816`. The server ran with `--debug`, mr-boss `9e95f451`. See `device.txt`.

Layout:

- `walk/`: steps of the walk script, each with `note.txt` and most with `screen.png`. The folder under `walk/` is
  the run (`layout`, `layout-after`, `notify`, `notify-after`, `calls`, `msg`, `msg2`, and after the fix rounds
  `back-check` and `notify-r7`), and the numbers are that run's.
- `bugs/`: the five bugs, each with its before and after.
- `ntfy-rerun/`: the notification cases, the ring on a locked phone and reminders run again later the same day over a
  local ntfy server, in place of ntfy.sh (below).

Some steps keep only `note.txt`: their screen was the launcher or a dark screen (the app in the background, the
screen off, Doze), which shows nothing of the check. This is so for every step of `walk/notify-r7` and of the
bursts in `bugs/notify-order`. Each `note.txt` is the walk's own output, as written.

No logcat, server log, walk log or full system dump is published. The `log-excerpt.txt` and
`notification-excerpt.txt` files are excerpts: a few lines of the app's own entries from logcat or
`dumpsys notification`, with the rest left out. `walk/notify-r7/walk-excerpt.txt` is an excerpt: the walk log's
timed PASS lines, one per step, with the step headings and the closing summary left out.
`walk/msg/12-faces/note.txt` is an excerpt too: four lines about other apps' notification channels are left out.

The test photo for Attach and Photos was a generated 1600 by 1200 JPEG with a test GPS tag. It is not published.
The camera photo in `bugs/attach-camera/after/screen.png` is the emulator camera's built-in scene.

## Checks

| Check | Result | Files |
| --- | --- | --- |
| Phone layout: keyboard | Pass: in a room the keyboard shrank the WebView from 840 to 527 CSS px, with the composer above it (its bottom at 1479 px, the keyboard's top at 1517 px) | `walk/layout/07-layout-keyboard` |
| Phone layout: long press | Pass after a fix (bug 1): a long press opened the message sheet with the WebView's haptic (45 ms); the page's `navigator.vibrate(300)` vibrated 301 ms | `bugs/vibrate/after` |
| Phone layout: Back | Pass: from the message sheet, Back closed the sheet, then the details pane, then the room; the app stayed in front | `walk/layout/12-layout-back-start`, `walk/layout/14-layout-back` |
| Phone layout: Back from the room list | Pass, not a bug: from Chat's room list Back went back in the shell's history (to the apps' home, `/apps`, then out of the app), and never opened a room by itself. An earlier run's room after a Back on the list was that run's own history: the walk had opened Chat again after opening a room | `walk/back-check/01-back-from-list`: the page's state after each of three Backs |
| Phone layout: Camera | Pass after a fix (bug 2): Attach › Camera opened the emulator's camera, and its JPEG (34 KB) was sent | `bugs/attach-camera/after` |
| Phone layout: Gallery | Pass: Attach › Photos and videos opened Android's photo picker; the picked JPEG was sent | `walk/layout-after/03-layout-attach-gallery` |
| Notifications: five states | Pass: 20 messages by ntfy and 20 by the debug injector (`DebugRingReceiver`) with the app open, in the background, swiped away, in Doze (deep IDLE) and after a reboot. All shown, each within 1.09 s; most within 0.3 s. Again on the final code, by the debug injector alone: 5 of 5 in each state, each within 0.31 s | `walk/notify/01-notify-open`, `02-notify-background`, `03-notify-swiped`, `04-notify-doze`, `11-notify-reboot`; `walk/notify-r7/04` to `08` |
| Notifications: read on the desktop | Pass: three messages; each notification shown in about 0.3 s and gone in 0.31 to 0.35 s after the read on the desktop. In `walk/notify-r7/12-notify-read` the read has a real seq (`lastReadEventSeq` 3, 4, 5); its clear comes by the push service, so with the debug injector alone it is not seen (`gone_s: null`, as the walk expects) | `walk/notify/06-notify-read`, `walk/notify-r7/12-notify-read` |
| Notifications: encrypted room | Pass: "A3 Sealed: Pat Peer", "New message: open the app to read it"; the message's text is not in the notification | `walk/notify/07-notify-sealed` |
| Notifications: Mark read | Pass: Mark read in the shade read the room on the server (unread 2 to 0) and removed the notification | `walk/notify/09-notify-actions` |
| Notifications: Reply | Pass by hand. The walk's step did not find the Reply button (`reply_button: false`): its shade expansion collapsed the newest notification. Done by hand: "Shade reply test" from Pat Peer, answered "Shade answer 1" from the shade | `walk/notify/09-notify-actions`; the reply shows in `walk/msg/02-send-later-plain-scheduled/screen.png` |
| Notifications: offline catch-up | Pass in part: after 3 minutes offline, 9 messages to 3 rooms gave one notification per room, but each without a count (`number: 1`), which is open. Two rooms showed an earlier message than their last (bug 3) | `walk/notify/10-notify-offline` |
| Notifications: bursts | Pass after the fix (bug 3), by the debug injector: 30 pushes of one room in a shuffled order end on the 30th; 30 more in order over two rooms end on the 59th and the 60th; six rooms at once all show; Android shed nothing. Not run again over ntfy (the quota, below) | `bugs/notify-order`, `walk/notify-r7/09` to `11` |
| Notifications: the app's tests | Pass: `ChatNotificationsTest`, 24 instrumented tests on the emulator, on the final code | `walk/notify-r7/ChatNotificationsTest.txt` |
| Calls: voice ring | Pass: a voice call from Chromium rang on the phone in 2.3 s, and connected 0.5 s after Answer. The app was in front: the ring by push was blocked (below) | `walk/calls/01-call-lock-voice` |
| Calls: voice and video | Pass: the browser's camera on, then off, in one call. One Telecom call, no new ring; the phone received video, then none. The call screen under the banner was off the screen (bug 5) | `walk/calls/02-call-lock-video`, `03-call-lock-voice-again` |
| Calls: encrypted video | Pass: an encrypted video call (`e2ee-sframe`) rang in 2.2 s; audio and video both ways; no frames failed to decrypt | `walk/calls/04-call-lock-e2ee` |
| Calls: the full-screen call's banners | Pass after a fix (bug 5): one column on the screen, the banner's text shown, the hang-up bar on the screen, in the light and dark themes | `bugs/call-screen` |
| Calls: picture in picture | Pass: Home in a video call went to picture in picture; video in, audio both ways | `walk/calls/06-call-background-pip` |
| Calls: screen off | Pass: a voice call for 1 minute with the screen off; audio both ways; the call service ran with the phone call and microphone types | `walk/calls/07-call-background-screen-off` (note only) |
| Calls: a server page mid-call | Pass: opening a server page ended the Telecom call and its service | `walk/calls/08-call-background-server-page` |
| Calls: renderer crash | Pass after a fix (bug 4) | `bugs/renderer-crash` |
| Calls: a second call | Pass: a second call from a second Chromium rang in the page. Answer held the first (Telecom ACTIVE and ON_HOLD); Swap swapped them; the held party's hang-up ended the held call. The held call's banner showed no name (bug 5) | `walk/calls/11-call-second-ring`, `12-call-second-answered`, `13-call-second-swapped`, `14-call-second-held-gone` |
| Calls: Wi-Fi off and on | Pass: Wi-Fi off, then on, in a voice call. ICE restarted each time ("The network changed during a call"); audio both ways throughout | `walk/calls/16-call-network` |
| Messaging: voice note | Pass: recorded by the composer's mic (the emulator's silent microphone); sent as a 183 KB WebM of 11.3 s; played on the phone and in a browser | `walk/msg2/01-voice-note` |
| Messaging: Send later | Pass in part: a long press on Send opened Send later and vibrated. The encrypted room's message went 44 s after its time, with the app open. The plain room's never went (open) | `walk/msg/02-send-later-plain-scheduled`, `03-send-later-sealed-scheduled`, `04-send-later` |
| Messaging: photos | Pass: the test JPEG (644 KB, with GPS) went compressed as 380 KB with no GPS, and with Original whole (644 KB, with its GPS) | `walk/msg2/02-photos-compressed`, `walk/msg2/03-photos-original` (note only) |
| Messaging: notification faces | Pass in part: the message notification has the sender as a person and the room's shortcut. The face itself was not seen. An outside sender's avatar and the sign-out's removal of cached faces were not checked | `walk/msg/12-faces` |
| Messaging: calling account state | The notification check's calling-account row is `off` (no server number). `on` and `disabled` were not checked | `walk/msg/13-calling-account` (note only) |

Not checked: view-once, events, location, invite links, screen security, a new device, people across networks and
contacts sync. The walk's view-once and events steps did not reach their screens, and are not kept.

## Bugs found and fixed

The commits are on mr-moqui master, merged in `0c95a2816`. Each fix has a test in its commit.

### 1. A page's vibration did nothing (`bugs/vibrate`)

- Steps: in a room, long-press a message; then call `navigator.vibrate(300)` from the page.
- Expected: the long press vibrates, and the page's call vibrates 300 ms.
- Actual: the WebView's own long-press haptic came, but `navigator.vibrate(300)` answered true and vibrated
  nothing. So Chat's swipe to reply and Send later's buzz were silent.
- Root cause: the manifest had no `VIBRATE` permission. Chromium needs it for the page's vibration.
- Fix: `0487e8f5d`. The manifest declares `VIBRATE`. A static check fails without it.
- Files: `before/` and `after/`. Each `note.txt` lists the vibrations Android recorded: after the call, none
  before the fix, and one of 301 ms after it.

### 2. Attach › Camera opened the photo picker (`bugs/attach-camera`)

- Steps: in a room, Attach › Camera.
- Expected: the camera opens, and its photo is attached.
- Actual: the photo picker opened. Nothing was attached.
- Root cause: on Android 11 and later, package visibility hid the camera app from this app. The WebView client
  found no activity for `IMAGE_CAPTURE` and fell back to the picker.
- Fix: `0487e8f5d`. The manifest names `IMAGE_CAPTURE` and `VIDEO_CAPTURE` in `<queries>`. A static check fails
  without them.
- Files: `before/` and `after/`. Each `log-excerpt.txt` has the activity that started: the photo picker before,
  the camera after.

### 3. Notifications went out of order, and bursts ended short (`bugs/notify-order`)

- Steps: send 30 messages to a room at once. Send messages to three rooms while the phone is offline, then bring it
  back. Later, by the debug injector: 30 pushes of one room in a shuffled order, then 30 in order over two rooms
  back to back (one room's newest is the 59th, the other's the 60th); and six rooms at once.
- Expected: each room's notification shows its last message.
- Actual, on the code before any fix: the 30 ended on the 28th ("Burst 28 of 30", 3 new messages); the 29th and
  30th were never shown. After the offline spell two rooms showed an earlier message than their last
  (`walk/notify/10-notify-offline`).
- Actual, after the first fix (`74ee3d602`): the order check passed and one room's shuffled 30 ended on the 30th,
  but the bursts over two rooms still ended short: on the 35th and the 38th, then the 31st and the 52nd, instead
  of the 59th and the 60th. Android's log had "Package enqueue rate is 5.09 … Shedding" and "… 6.89 … Shedding"
  for the app's room notification each time.
- Root cause, in two parts:
  - A room's pushes can come out of order (two of its outbox rows sent at once, or the push service's order), and
    each push replaced the room's notification, so an older message replaced a newer one.
  - Android's NotificationService sheds a package's notification updates above about five a second. Each push was
    its own post, so a burst's last updates were dropped.
  - The first fix (`74ee3d602`) handled only the first part, and that by Android's list of shown notifications,
    which lags a post. It was superseded.
- Fix, as merged (`77771fd82`, `99731839b`, `7d03ab69f`, `afb71c4f4`, `415255fed`, `41e9e8fb5`; the walk's and
  docs' commits `5da9313dc`, `610f642bf`, `84eafea07`, `6440cd4e4`, `9c33bae96`, `a5adfb76f`; the desktop
  bridge's check `f14c26e11`):
  - Ordering: a room's chat notifications are ordered by event seq. While the room's notification shows, a lower
    seq never replaces it. Otherwise a lower seq is dropped within 60 s of the newest. A server whose seqs started
    again shows nothing new in a room until that room's notification is dismissed.
  - Pace: a post goes out at once when none went in the last 400 ms, else when the rest of the 400 ms is up, with
    at most four rooms in a batch. One post per room and one summary per account.
  - Read floor: a read sets the room's floor, from the server's clear (its `lastReadEventSeq`), the page's read
    (this phone's or another device's, with its seq), Mark read and Reply. No message at or below the floor shows
    again; a newer unread message stays. A mark unread clears nothing.
  - Sign-out: a push is stamped with the account's sign-out as it is received, before it is opened, so one
    received before a sign-out shows nothing of the account after it.
  - Failures: a failed reply and a failed Mark read show notices of their own ("The room was not marked read"),
    which go with a read of the room and with a sign-out. After a failed reply, or a reply while a newer message
    shows, the room's notification is posted again as it was, so Android's reply spinner ends.
  - Tests: `ChatNotificationsTest` (24) and `ChatRulesTest` (19), with cases that fail on the code before each
    round.
- Files:
  - `before-burst/`: the 30 at once over ntfy, on the code before any fix.
  - `before/` and `first-fix/`: the order check by the debug injector (messages 30, 28, 31). Before, the 28th
    replaced the 30th. With the first fix, the 30th stayed and the 31st replaced it.
    `first-fix/test-old-code.txt` and `test-new-code.txt`: the first fix's `ChatNotificationsTest` case fails on
    the code before it and passes with it.
  - `burst-before/`: the bursts on the first fix. `03` to `06`, one room's shuffled 30, end on the 30th; `07` and
    `08`, one room's 30 and then two rooms' 30, end short, with one "Shedding" line each.
    `test-two-rooms-old-code.txt`: the new two-room burst test on the first fix's code ends on message 46 of 60.
  - `burst-after/`: the bursts on the code of `77771fd82`: the three rooms end on the 30th, the 59th and the 60th,
    with no Shedding. `04-notify-order` differs: it ran right after the burst, whose higher seqs dropped its
    pushes (a walk fault, fixed in `610f642bf`); `05-notify-order`, run again, passes. `test-new-code.txt`: 17
    tests pass.
  - `walk/notify-r7/`: the final evidence, on the code of `41e9e8fb5`. Every notify step passes, the bursts by the
    debug injector's own rooms end on the 30th, the 59th and the 60th, all six rooms of `11-notify-rooms-debug`
    show, with no Shedding, and `ChatNotificationsTest` passes its 24 tests. Rounds r3 to r6 of the same steps,
    between the fix rounds, passed alike (with 17, 17, 19 and 22 tests) and are not kept.
  - The re-run over ntfy after the fix was blocked (below): every run after the fixes was by the debug injector
    alone (`"ntfy": {"shown": 0, "of": 0}` in each note).

### 4. A renderer crash mid-call ended the whole app (`bugs/renderer-crash`)

- Steps: in an answered call, crash the WebView's renderer (DevTools `Page.crash`).
- Expected: the app stays open, loads its shell again, and the call ends on the phone.
- Actual: the app's whole process died, and the person was left at the home screen.
- Root cause: the WebView client did not handle `onRenderProcessGone`, so Android ended the process. The app's
  WebViews share one renderer, so the site sign-in's and the storage reset's WebViews needed the handler too.
- Fix: `f0b563430`. The client handles it: it drops the dead WebView and makes the activity again. The shell loads,
  and the page's call ends on the phone. A second loss within a minute ends the activity. `54492b118`: the site
  sign-in's and the storage reset's WebViews handle it too (the sign-in closes with no answer, the reset reports
  not cleared). A static check asks it of every WebViewClient of the app.
- Files: `before/` and `after/`. In `before/`, the screen is the launcher, and `log-excerpt.txt` shows the
  renderer, then the app, dying. In `after/`, the app is in front, and `log-excerpt.txt` shows the renderer gone,
  the activity made again and the shell loaded. The banner "You are in a call" still shows in `after/screen.png`:
  the browser kept the phone's side of the call until the server's timeout.

### 5. The full-screen call was pushed off the screen, under a white banner (`bugs/call-screen`)

- Steps: answer a voice call from a browser in the app; turn on the browser's video, so the call shows the video
  prompt banner. Also: hold a call for a second one.
- Expected: the call's title bar, stage and hang-up bar fill the screen under the banner, and the banner's text
  shows.
- Actual: the call's stage was off to the right (at x 403 of a 411 CSS px view), and the banner was white text on
  white: "Turn on my video" showed with no prompt (`walk/calls/02-call-lock-video`, `04-call-lock-e2ee`), and the
  held call's banner had no name (`walk/calls/12-call-second-answered`, `13-call-second-swapped`).
- Root cause: the full-screen call's root was Quasar's column, which wraps, so a banner pushed the stage into a
  second column. Its tonal banners kept the page's light colours. In the light theme the banner's button kept the
  page's colour on its dark tint: "Turn on my video" at 1.53:1. The compact view's screen-high minimum height
  pushed the hang-up bar below the screen under a banner.
- Fix: `dedd04923`, `0e1183595`, `00ad1f0f7`, `f738487d5`. The root is a column that does not wrap, the banners
  are a tint of the call's dark background and keep their height, and the call's precompiled render is made again
  (without it the shell showed no call screen). The full-screen call sets the dark theme's colour variables on
  itself in either theme: the button 6.17:1 and the text 13.66:1, in the light and the dark theme. The compact
  view gives up its minimum height in the full-screen call, so the hang-up bar stays on the screen (752 to 832 of
  840 CSS px). `WebrootCall`'s cases fail on the code before.
- Files:
  - `before/`: on the code before the fix: the stage at x 403.4 of 411, the banner white on white
    (`rgb(255,255,255)` on `rgb(255,255,255)`). `before-rerun-1/` and `before-rerun-2/`: the same check twice more,
    each after a reinstall, with the same numbers (their screens were the same, and are not kept).
  - `after/`: with `dedd04923`, `0e1183595` and `00ad1f0f7`: one column (the stage at x 8), the banner's prompt
    shown. The hang-up bar is still below the screen here; `f738487d5` fixed that.
  - `themes/`: on the code of `f738487d5`, the contrast of the banner's text and buttons, and where the hang-up bar
    is. `01-call-theme-light-pages-colors`: the light theme with the page's colours on the banner, as before the
    fix: "Turn on my video" 1.53:1. `02-call-theme-light` and `03-call-theme-dark`: the fix, 6.17:1 for the
    button and 13.66:1 for the text in both.

## Blocked: ntfy.sh's daily quota

ntfy.sh allows an anonymous sender 250 messages a day per IP address. The walk used them up:
`walk/notify-after/ntfy-sh-account-limits.json` shows 254 sent and 0 left. It holds no token or account (the user is
`*`, anonymous).

This blocked:

- the re-check of the ring on the lock screen by push (it passed by ntfy in the MD6 checks, `2026-12-03-md6`);
- reminders;
- running the notifications over ntfy again after the fix of bug 3. Every later run (the bursts and
  `walk/notify-r7`) used the debug injector alone; the quota still blocked ntfy through the last fix round.

The notes of the blocked re-runs are in `walk/notify-after/`: `01-notify-burst` ended on the 29th of 30, and in
`03-notify-actions` and `04-notify-offline` no notification came. They do not count either way: the quota ran out
during these runs.

## Again over a local ntfy server (`ntfy-rerun/`)

Later the same day, with the A4 checks (`../2026-12-03-phone`), the server could push to a local ntfy server:
`push/web@allow-loopback` (`cd1ed201b`, off by default, and refused on a production instance since `4a772a8f9`), and
a debug build of the app takes a plain http distributor endpoint on the phone's own loopback. The steps blocked by
the quota ran again over a local ntfy server 2.38.3 on the host, reached through `adb reverse` on port 18680, with
no ntfy.sh. Same AVD, WebView and ntfy app 1.25.2 as above.

Two runs, each with its own `device.txt`:

- `ntfy-rerun/notify/`: the app at `bbceed5fc`, mr-boss `0f710c25`.
- `ntfy-rerun/calls/`: the app at `864846e52`, mr-boss `ce26dea8`. It ran the walk's two fixes from the first run
  (`15987e836`: the walk gives ntfy's `adb reverse` back after the reboot, and opens the group's chevron before
  Reply), and repeats those two steps.

Both are on the branch of the A4 checks, merged to mr-moqui master in `d3b8c723c`. Each step has its `note.txt`, the
walk's own output as written. Screens are kept where they show the check (`notify/04`, `notify/13`, `calls/04` to
`calls/09`); the others were the launcher or a dark screen. No logcat, server log, ntfy server log or full
`dumpsys notification` is published; `notify/12-notify-sealed/notification-excerpt.txt` is an excerpt (the encrypted
room's notification: its header, actions and text lines). The screens of the calls show the app's "Contacts on this
phone" question over the call; it is asked after a sign-in and is not part of these checks.

| Check | Result | Files |
| --- | --- | --- |
| Notifications: four states | Pass: 12 messages by the local ntfy server and 12 by the debug injector with the app open, in the background, swiped away and in Doze (deep IDLE). All shown; by ntfy the median 0.3 s from send to notification and at most 0.85 s (the first after the swipe) | `notify/04-notify-open`, `05-notify-background`, `06-notify-swiped`, `07-notify-doze` |
| Notifications: after a reboot | Pass: 12 of 12 by ntfy, 11 within 3 s and the first at 4.68 s (the walk marks it DIFFERS for that one); 12 of 12 by the debug injector. The first run's reboot showed 3 of 12 by ntfy: the pushes sent before the walk gave ntfy's `adb reverse` back were lost (a walk fault, fixed in `15987e836`) | `calls/13-notify-reboot`; `notify/08-notify-reboot` (first run) |
| Notifications: a burst | Pass: 30 messages sent in 0.7 s; the notification ended on "Burst 30 of 30", shown 0.57 s after the last send | `notify/09-notify-burst` |
| Notifications: read on the desktop | Pass: three messages, each shown in about 0.31 s and gone 0.05 to 0.06 s after the read on the desktop | `notify/10-notify-read` |
| Notifications: offline catch-up | Pass in part: after 3 minutes offline, one notification per room with its newest message, but without a count (`number: 1`), which stays open | `notify/11-notify-offline` |
| Notifications: encrypted room | Pass: "A3 Sealed: Pat Peer", "New message: open the app to read it"; the message's text is not in the dump | `notify/12-notify-sealed` |
| Notifications: Reply and Mark read | Pass: Reply in the shade sent the reply as the user's ("Answered from the shade …"); Mark read read the room on the server (unread 1 to 0) and took the notification off. The first run's step did not find the Reply button (the group's chevron was not opened: a walk fault, fixed in `15987e836`) | `calls/04-notify-actions-replied`, `calls/05-notify-actions`; `notify/13-notify-actions-replied`, `notify/14-notify-actions` (first run) |
| Calls: a ring on a locked phone | Pass: a voice call from Chromium rang over the locked phone in 3.1 s by the local ntfy server, and connected 0.6 s after Answer, with audio both ways. The browser's video on, then off: the phone received video, then none, in the same Telecom call with no new ring. An end-to-end encrypted video call (`e2ee-sframe`) rang in 2.7 s, with audio and video both ways and no frames failing to decrypt | `calls/06-call-lock-voice`, `07-call-lock-video`, `08-call-lock-voice-again`, `09-call-lock-e2ee`, `10-call-lock` (note only) |
| Reminders | Not shown: a reminder set with the app swiped away did not show. The walk's server ran no reminder job (`send#DueReminders`), so this says nothing of the app; filed in mr-moqui's `plans/Remaining-Work.md` with Send later's. The reminder during Do not disturb was not reached (`12-reminder-failed`: the walk found no page on the app's DevTools port) | `calls/11-reminder-closed`, `calls/12-reminder-failed` (notes only) |

The local ntfy server's endpoints are capability URLs; none is published.

## Open

- Offline catch-up: one notification per room, but without the count of its messages.
- Send later in a plain room: the message never went in 5 minutes, on the walk's server (`moqui test --serve`).
  Whether its every-minute job runs there is not known.
- Done later over a local ntfy server (`ntfy-rerun/`): the lock-screen ring re-check and the notifications over
  ntfy after the fix. Reminders were not shown there: the walk's server ran no reminder job.
- Notification faces: an outside sender's avatar, and the removal of cached faces at sign-out.
- The calling-account row's `on` and `disabled` states, on Android 11, 13 and 15.
- After a renderer crash, the browser keeps the phone's side of the call until the server's timeout.
- The composer's placeholder is cut at the phone's width (for example `walk/layout/07-layout-keyboard`).
- Chat's times show in UTC while the phone's clock shows local time (UTC−6): in
  `walk/back-check/01-back-from-list/screen.png` the messages of 1:49 PM show as 7:49 PM. Times are in the zone the
  server gives the session (UTC on the walk's `moqui test --serve` server, whose users have none of their own),
  not the device's. Filed in mr-moqui's `plans/Remaining-Work.md` as a decision to make.
