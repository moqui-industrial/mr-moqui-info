# The phone APK (A4) on the emulator's telephony, 2026-12-03

The A4 checks of mr-moqui's `plans/Mobile-Desktop-Exit-Checks.md`: the phone APK (`org.moqui.phone`, "MR Moqui
Phone"), the mr-moqui app with the SIM texts and the phone app, on the emulator's own network (`adb emu sms send`,
`adb emu gsm call`). The roles, SIM texts, SIM sync with a browser as the desktop, carrier calls, call screening and
Recents. The walk found four bugs, all fixed. SIM sync's push to the phone went through a local ntfy server, which
needed a new setting (below).

Platform: the `moqui-36` AVD (Pixel 8 profile, `sdk_gphone64_x86_64`), Android 16 (API 36), WebView
157.0.8103.50. The emulator's SIM is "T-Mobile". Before the walk Google's Messages and Phone held the texting and
phone roles. UnifiedPush by ntfy 1.25.2 against a local ntfy server 2.38.3 through `adb reverse`, no Firebase. The
desktop side of SIM sync is Chromium.

Build: the phone APK 0.1.0, debug, from the branch of the A4 checks. The walk started at `e34eb5141`, the build fix,
and each later fix was installed as it was made; the plan's results give the build as `bbceed5fc`, the last app fix.
Each `before` ran on the build before its fix, and each `after` on the build with it (not yet committed then: the
commit is named with each bug). The server ran with `--debug`, mr-boss `0f710c25`. The branch is merged to mr-moqui
master in `d3b8c723c`. Two review follow-ups in that merge came after these runs and were not run on the emulator
here: `35193bae5` (the emergency fallback, a reply's cancel, the call screen's shape) and `4a772a8f9` (the loopback
push setting). See `device.txt`.

Layout:

- `walk/`: steps of the walk script (`scripts/android-phone.sh`), each with `note.txt` and some with `screen.png`.
  The numbers are the walk's.
- `bugs/`: the four bugs, each with its before and after.
- `by-hand/`: two checks done by hand: a code text on a PIN lock screen, and Merge.

Some steps keep only `note.txt`: their screen was the launcher, a dark screen or the same as another step's, which
shows nothing of the check. Numbers missing from `walk/` are tries that differed or failed and were run again after a
change to the walk script or the app; they are not kept. The walk's runs of bugs 2 and 3 before their fixes (walk
steps 08, 11 and 19 to 21) are not in `walk/`: `bugs/sms-reply` and `bugs/sms-links` have the same checks.

Each `note.txt` is the walk's own output, as written, with two changes: the push endpoint's path in
`walk/02-signed-in` is redacted (it is a capability URL), and the paths to other evidence in `walk/18-sms-code`,
`walk/19-sms-code-copy`, `walk/23-sync-waiting` and `walk/35-call-in-locked` are rewritten to this folder's. In
`bugs/*/command.txt` the path of `adb` is shortened to `adb`; in `device.txt` files the branch's local name is
replaced by "the branch of the A4 checks". `by-hand/lock-screen/note.txt` leaves out the PIN's digits.

No logcat, server log, build log, ntfy log or full system dump is published. These are excerpts: each
`test-excerpt.txt` and `build-excerpt.txt` (the lines of the test or the build that show the result, with paths
shortened to the repository's), and `by-hand/merge/telecom-calls.txt` (the three call lines of `dumpsys telecom`).
The notes of `walk/47-call-controls`, `walk/64-screen-blocked`, `walk/69-screen-desktop`, `walk/72-screen-desktop`
and `walk/74-screen-silence` quote a few Telecom lines that the walk took from logcat: excerpts too. Telecom masks
the numbers in them (`tel:**********`).

Phone numbers: every number is a fictional 650-555 number that the walk used on the emulator's network. The
emulator's own SIM number does not appear. The texts with codes ("Your verification code is 142419", "Your login
code is 773311") are made-up texts the walk sent to check how a code's notification shows; they sign in to nothing.
"Fran Friend" is a test contact. The desktop screenshot's times are in UTC (the walk's server), the phone's in its
local time (UTC−6).

## Checks

| Check | Result | Files |
| --- | --- | --- |
| The phone APK builds | Pass after a fix (bug 1) | `bugs/phone-build` |
| Sign-in | Pass: signed in as `a4.phone`; asked the app's reason (calls and notifications), the microphone and notifications; registered for push with the local ntfy server | `walk/02-signed-in` |
| Phone role: default texting app | Pass: Cancel in the app's dialog took nothing. Make default showed the app's RCS warning, then Android's "Set MR Moqui Phone as your default SMS app?"; the app picked, the role held, and Android 16 granted the SMS, phone-state and notification permissions with the role, so the app asked nothing after it | `walk/03-role-sms-cancel`, `walk/04-role-sms` |
| Phone role: default phone app | Pass: the app's dialog ("Emergency calls always go to the carrier through Android's own emergency dialer"), then Android's; the role held, no permission missing | `walk/05-role-dialer` |
| Phone role: lost and given back | Pass: with the texting role given to Messages, the row reads "Another app is the texting app now: this phone's SIM texts do not reach MR Moqui"; given back, held | `walk/18-role-lost`, `walk/19-role-lost` (note only) |
| SIM texts: in | Pass: a text by `adb emu sms send` written to the provider and notified 1.0 s later (channel `sim-texts`, Reply and Mark read), and listed in Chat's thread `+16505551212` | `walk/06-sms-in` |
| SIM texts: out | Pass: a text from Chat's SIM thread sent and delivered | `walk/10-sms-out` (note only) |
| SIM texts: Reply from the shade | Pass after a fix (bug 2) | `bugs/sms-reply` |
| SIM texts: Mark read | Pass: the text marked read, the notification gone | `walk/09-sms-read` (note only) |
| SIM texts: blocked senders | Pass: the texts of the Blocked number and of a number under the Blocked prefix written, not notified; another number's notified | `walk/12-sms-blocked` (note only) |
| SIM texts: a code on the lock screen | Pass: the code's notification is `SECRET`. With the walk's lock, neither text on the lock screen. By hand with a PIN (and Show all notification content on), the plain text shown and the code not | `walk/17-sms-code-lock-screen`, `walk/18-sms-code` (note only), `by-hand/lock-screen` |
| SIM texts: Copy code | Not there: a SIM text's notification has no Copy code, which a chat push has (open) | `walk/19-sms-code-copy` (note only) |
| SIM texts: `sms:` and `smsto:` links | Pass after a fix (bug 3) | `bugs/sms-links` |
| SIM texts: Reply with a text to a call | Pass: "I'll call you right back." sent, the call logged as declined | `walk/27-call-reply-text` (note only) |
| SIM texts: a send cut off | Pass: a desktop send cut off by killing the app as it was marked sending: nothing in the provider, the delivery `uncertain` and retryable, the desktop reads "Your phone may not have sent it" | `walk/75-sms-uncertain` |
| SIM sync: send from the desktop | Pass: the desktop's text went out on the SIM 1.1 s later by a `simSend` push through the local ntfy server, the app in the background | `walk/22-sync-send` (note only) |
| SIM sync: the phone off | Pass: with the app force-stopped, the room read "Waiting for your phone · last seen …" and the message "Waiting for your phone"; the text went when the app opened | `walk/23-sync-waiting` (`desktop.png` is the browser) |
| SIM sync: read on the desktop | Fails: the room read on the desktop did not clear the SIM thread's notification on the phone (open) | `walk/24-sync-read` (note only) |
| SIM sync: import again | Pass: the import run again added nothing (28, 3, 1 and 1 messages in the four rooms, before and after) | `walk/25-sync-import` |
| Calls: a ring on a locked phone | Pass: `adb emu gsm call` on the locked phone showed the ring over the lock screen (Decline, Reply with a text, Answer); Answer made it ACTIVE; the caller's hang-up ended it; a second ring declined | `walk/33-call-in-locked-ring`, `walk/34-call-in-locked-answered`, `walk/35-call-in-locked` (note only) |
| Calls: the controls | Pass: Mute (the system's mic mute), the keypad's 5 (Telecom's DTMF), Hold and Resume (ON_HOLD, ACTIVE), End. Speaker cannot be checked: the emulator has one output, the speaker | `walk/46-call-controls-held`, `walk/47-call-controls` (note only) |
| Calls: the call screen | Pass after a fix (bug 4) | `bugs/call-screen-idle` |
| Calls: Add call, Swap, Merge | Pass, with one open item: Add call opened the app's keypad, whose Call handed the number to the shell's Dialer, which placed it on SIM 1; the first call held, Swap swapped them, Merge made Telecom's conference with both calls ACTIVE. After Merge the call screen still showed one party ("On a call: …") and Merge again (open) | `walk/61-call-second-two`, `walk/62-call-second-after`, `walk/63-call-second` (note only), `by-hand/merge` |
| Calls: a second call ringing in | Not checkable on the emulator: a second `adb emu gsm call` during a call never reached Telecom | `walk/48-call-second-waiting` |
| Calls: out from the shell's Dialer | Pass: "Call on SIM 1 · T-Mobile", DIALING on the app's call screen, then ACTIVE | `walk/59-call-out-active`, `walk/60-call-out` |
| Calls: out from the app's keypad | Pass: Android's DIAL opened the app's keypad (`SimDialActivity`); with no account signed in, a number typed and Call placed it on the SIM, ACTIVE | `walk/82-call-keypad-signed-in`, `walk/83-call-keypad-active`, `walk/84-call-keypad` (note only) |
| Screening: blocked numbers | Pass: calls from the two blocked numbers refused by the app's screening (Reject, logged as blocked), another number rang | `walk/64-screen-blocked` (note only) |
| Screening: Silence unknown callers | Pass: turned on from the desktop; a number in no contact and never in the call log rang silently (`silenced: true`), a contact rang | `walk/74-screen-silence` (note only) |
| Screening: blocked on the desktop | Pass: a number blocked on the desktop still rang before the phone's copy of the list was refreshed, and was refused after it (the refresh at the app's start; while the app is in front it waits 10 minutes) | `walk/69-screen-desktop`, `walk/72-screen-desktop` (notes only) |
| Recents | Pass: the Dialer's Recents listed the SIM's calls by time, grouped by number, with the missed and blocked ones marked; viewing them marked the missed calls seen in the call log | `walk/70-recents` (note only) |
| Emergency calls | By reading the code only: never dialed. Bug 1 and its follow-up describe the fallback | |

Not on the emulator, or not tried: MMS, a group text, dual SIM, a failed MMS download, Bluetooth and wired audio,
the call bar, Android 8 and 9's role dialog, SIM sync's `phoneUnreachable` after its 72-hour wait and its 15-minute
job without a push, provider and Moqui calls in Recents.

## Bugs found and fixed

The commits are on mr-moqui master, merged in `d3b8c723c`. Each fix has a test that fails on the code before it.

### 1. The phone APK did not build (`bugs/phone-build`)

- Steps: `./moq android build --phone`.
- Expected: the phone APK builds.
- Actual: the Kotlin of the SIM dialer plugin did not compile: "Unresolved reference
  'createLaunchEmergencyDialerIntent'" (`SimCalls.kt:118`).
- Root cause: `TelecomManager.createLaunchEmergencyDialerIntent` is a system API (`@SystemApi`), not in the public SDK
  37 the plugin builds against. The emergency fallback used it.
- Fix: `e34eb5141`. The fallback opens the phone's own dialer by `ACTION_DIAL tel:`: the default dialer when another
  app holds the role, else the system's dialer, else another app that takes DIAL, never this app. A static check in
  `android_settings` refuses the system API's name. Review follow-up `35193bae5`: it tries each dialer that is not
  this app until one starts (the system's dialer first, which Telecom's emergency calls go to and which works over
  the lock screen, then the default dialer, then any other), and a throw no longer ends it as refused.
- Files: `before/` (on `f09059c66`) and `after/`: `build-excerpt.txt` (the build's result) and `test-excerpt.txt`
  (the plugin's JVM tests, `:tauri-plugin-sim-dialer:testDebugUnitTest`, which fail on the old code with the compile
  error). No screens: a build.

### 2. A SIM text's notification stayed after Reply from the shade (`bugs/sms-reply`)

- Steps: a text by `adb emu sms send`; in the shade, Reply on its notification, type, send.
- Expected: the reply goes on the SIM, the text is marked read, and the notification goes.
- Actual: the reply went and the text was marked read, but the notification stayed, with the reply in it ("You:
  Answered in the shade …"). The walk's steps 08 and 11 saw the same.
- Root cause: from Android 15, while a direct reply is under way Android keeps the notification
  (`FLAG_LIFETIME_EXTENDED_BY_DIRECT_REPLY`) and drops the app's cancel.
- Fix: `b6c96fbdb`. `SimNotifications.replied` posts the notification again quietly without that flag, waits for
  Android to have posted it, then cancels it. `android_settings`'
  `a_sim_texts_notification_goes_after_its_reply_on_android_15` fails on the old code. Review follow-up `35193bae5`:
  it posts again only from Android 15, and cancels only while the notification still shows the message replied to, so
  a newer text posted in that second stays.
- Files: `before-walk/01-sms-reply` and `after-walk/01-sms-reply`: the walk's step, with the shade a second after Send.
  Before, the notification is there with the reply; after, it is gone (6.1 s after Send). `before/` and `after/`:
  the command that ran the step, its output, `device.txt` and `test-excerpt.txt`. Their screens were the launcher and
  are not kept.

### 3. `sms:` and `smsto:` links opened an empty new thread, and a second compose kept the first's text (`bugs/sms-links`)

- Steps: open `smsto:6505553434?body=From%20a%20smsto%20link` (SENDTO), then `sms:6505551212?body=From%20a%20sms%20link`
  (VIEW, through Android's Open with: MR Moqui Phone, Just once). Both numbers have a SIM thread.
- Expected: Chat's compose opens each number's own thread, with its messages, and the link's text in the composer.
- Actual: each opened an empty new thread named as the link had it ("6505553434", "No messages yet"), and the second
  compose kept the first's text ("From a smsto link").
- Root cause: `SimComposeActivity` named the numbers as the link had them (6505551212), so Chat did not find the
  thread `+16505551212` and opened a new one. And a second compose to a new thread (`sim:new` again) kept the first's
  text in the composer.
- Fix: `db345ace0`. The activity names the numbers in E.164 with the SIM's country, as the threads' keys are, and
  the SIM thread takes a new draft (`Chat.qvue`). The `ShellSimCompose` client spec fails on the old Chat, and
  `android_settings`' `a_compose_from_android_names_its_numbers_in_e164` on the old activity. `f99ba04b6` later moved
  the spec's checks into `ShellSync`.
- Files: `before/19-sms-links-smsto`, `20-sms-links-sms` and `21-sms-links` (the walk's steps; 21 note only, its
  screen is 20's), `after/01-sms-links-smsto`, `02-sms-links-sms` and `03-sms-links` (03 note only), and each
  `test-excerpt.txt`. The before screens also show the shell's offline chip ("Offline: showing what was last seen"),
  which does not bear on this check: the SIM threads are on the phone.

### 4. The carrier call screen was made anew every second (`bugs/call-screen-idle`)

- Steps: with a call from 6505551212 ringing, `adb shell uiautomator dump`.
- Expected: a dump of the ring screen.
- Actual: "ERROR: could not get idle state." The screen was never idle. By the same cause TalkBack lost its place
  every second (from the fix's commit; not checked with TalkBack here).
- Root cause: `SimCallActivity`'s tick made the whole screen anew each second (`setContentView`), on the ring too.
- Fix: `bbceed5fc`. Only the status line's text changes each second; the views are made again only when anything
  else on the screen changed. `android_settings`' `the_call_screen_is_not_made_again_each_second` fails on the old
  code. Review follow-up `35193bae5`: the screen's shape includes the SIMs Telecom offers, so a late suggestion makes
  it again.
- Files: `before/` and `after/`: `command.txt` (the dump and its output), `screen.png` (the ring screen, the same
  both times), `device.txt` and `test-excerpt.txt`.

## Pushing to a local ntfy server

A Web Push to a push service on the server's own host (localhost, 127.0.0.1, `[::1]`) was refused along with every
internal address, so a test run could not use a local ntfy server, and ntfy.sh's daily quota had blocked the A3
re-runs (`../2026-12-03-comms`).

- `push/web@allow-loopback` (`cd1ed201b`), `false` in `MoquiDefaultConf.xml`, lets a test or development run push to
  a push service on this host. Any other internal address stays refused.
- `4a772a8f9`: a production instance refuses the setting and logs an error naming it once. The loopback push goes
  direct (no proxy) and posts to 127.0.0.1 for localhost, so the name never reaches a resolver. An IPv6 loopback with
  no port (`http://[::1]/path`) is read correctly.
- The app took only https distributor endpoints. A debug build now also takes plain http to the phone's own loopback
  (a local ntfy server through `adb reverse`); a release build takes https only.

This walk's push registration (`walk/02-signed-in`, path redacted) and SIM sync's `simSend` push (`walk/22-sync-send`)
went through the local ntfy server. The A3 notification and call checks ran again over it:
`../2026-12-03-comms/ntfy-rerun`.

## Open

- After Merge the call screen shows one party (`by-hand/merge`, `walk/62-call-second-after`).
- A read on the desktop does not clear the phone's SIM notification (`walk/24-sync-read`).
- A SIM text's notification has no Copy code (`walk/19-sms-code-copy`).
- Emergency calls are checked by reading the code only, never dialed.
