# P5: commits since 2026-11-27 whose message names a security matter

Made by `scripts/p5_commits.py` from each repository's master. The plan names a narrow and a wide keyword list without spelling them out; the lists used are in the script. Narrow: words that name a weakness or a review id (security, bypass, injection, SEC-xxx-nn, authorization...). Wide adds words that often go with a security change (permission, refuse, token, session, guard, limit, origin, upload...). The message is matched, not the diff, so a fix whose message names none of them is missed; and a wide hit is often not a security change. `In demo` says whether the commit is in what demo.moqui.org runs (rc2 plus commits to about 2026-12-20 13:37 -0600). Diffs: `git -C <repo> show <commit>`. These are leads to read, not findings.

| Repository | Commits since 2026-11-27 | Narrow | Wide only |
| --- | ---: | ---: | ---: |
| mr-moqui | 3762 | 148 | 860 |
| mr-mantle | 682 | 43 | 243 |
| mr-boss | 683 | 37 | 159 |
| mr-pass | 106 | 8 | 23 |
| mr-marble | 471 | 10 | 125 |
| mr-l10n | 85 | 0 | 13 |
| mr-gpl-helper | 19 | 0 | 2 |

## Narrow matches

| Repo | Commit | Date | Subject | Words | Size | In demo |
| --- | --- | --- | --- | --- | --- | --- |
| mr-moqui | `cd7a4ab64` | 2026-12-18T14:22 | Seed existing recovery codes without bypassing recent sign-in checks | bypassing | 1 file, 7 +, 3 - | yes |
| mr-moqui | `c34e7bd96` | 2026-12-18T07:39 | Git: a fetch's error has its kind, NotFound for a repository or branch the remote lacks and Unauthorized for a token asked for or refused, kept for a source the caller named and a fault at a repository's own remoteUrl | unauthorized | 7 files, 149 +, 25 - | yes |
| mr-moqui | `30bd89d13` | 2026-12-17T22:06 | Mail: only a mail administrator lets a plain store sign in without TLS (storeAllowPlain), from the account page with a warning that it loosens transport security (Big-Reviews1 Joins, storeAllowPlain) | SEC-MAIL-84, security | 5 files, 96 +, 5 - | yes |
| mr-moqui | `4eb7dd595` | 2026-12-17T21:30 | Attack surface: the search's per-hit rules leave out a task its own record rule keeps from the user (Big-Reviews1 small faults 2) | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `55b874fe5` | 2026-12-17T20:54 | Guides: workers that write, in Dev-AIDE, Assist and Attack-Surface-Dev | attack | 3 files, 38 +, 13 - | yes |
| mr-moqui | `a52822098` | 2026-12-17T10:37 | Dev Assist's builds: no forged evidence, and no slot that fills a disk | forge | 26 files, 984 +, 236 - | yes |
| mr-moqui | `6d8a10706` | 2026-12-17T04:21 | Mail: the Rspamd check and the MTA-STS policy fetch each reuse one HTTP client (Big-Reviews1 5.3, R:A4) | SEC-MAIL-66 | 2 files, 42 +, 17 - | yes |
| mr-moqui | `caf00c763` | 2026-12-16T23:37 | Merge assist2/lane2: an agent makes its worktree and lands it, always asked, on a card that shows what decides security and what runs (Assist-Upgrades2 D) | security | 58 files, 5254 +, 209 - | yes |
| mr-moqui | `43ccf79df` | 2026-12-16T21:44 | Plans: Security-Review2's check-first rows after the fix pass of December 16, and Big-Reviews1's decisions of the pass | security | 2 files, 68 + | yes |
| mr-moqui | `66452440a` | 2026-12-16T21:44 | Under verify-full a guarded MySQL connection refuses a name the guard narrowed (5C follow-up, SEC-TLS-101) | SEC-TLS-101, sec-tls-101 | 2 files, 61 +, 7 - | yes |
| mr-moqui | `5c80faaf8` | 2026-12-16T18:05 | Plans: Big-Reviews1, the security items fixed through the third wave (1.2, 1.8, 1.9, 2.1, 2.8, the framework halves of 2.4 and 2.5) | security | 1 file, 9 +, 9 - | yes |
| mr-moqui | `be0aaf0ea` | 2026-12-16T16:20 | Merge origin/master: the security items of Big-Reviews1 | security | 31 files, 289 +, 71 - | yes |
| mr-moqui | `679837a40` | 2026-12-16T15:38 | Plans: Big-Reviews1, the security items fixed so far (1.3, 1.4, 1.14, 1.15's security part, 1.16, 1.17) | security | 1 file, 8 +, 8 - | yes |
| mr-moqui | `c53504d9b` | 2026-12-16T05:28 | First pass on Threat-Model as part of plans/Security-Review2.md; made with Fable on Duet | security | 1 file, 250 + | yes |
| mr-moqui | `39a3ebae1` | 2026-12-15T18:04 | Attack surface: the gateway refuses a content part that names a URL, on every endpoint | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `e023bd774` | 2026-12-15T10:10 | Security-Review2.md plan updates, a few more decisions; made with Fable | security | 1 file, 48 +, 35 - | yes |
| mr-moqui | `e7ce8bab0` | 2026-12-15T10:04 | Plan for security review, round 2, for the pre-release review; made with Fable on Duet | security | 1 file, 527 + | yes |
| mr-moqui | `a47390bda` | 2026-12-14T16:18 | Attack surface: the registration offer's entity name | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `5381eaf3b` | 2026-12-11T14:23 | Qwen4: no copy room where prompts run on the CPU, the state leak fixed, faster decode (plans/Qwen4-Local.md S3) | leak | 8 files, 227 +, 22 - | yes |
| mr-moqui | `495934a21` | 2026-12-11T01:23 | Remote members: review fixes, turn binding, reads kept to open turns, the outbox | SEC-AI-01 | 8 files, 1041 +, 120 - | yes |
| mr-moqui | `c53e93c9e` | 2026-12-09T14:43 | ML helper protocol: a hello agreed on its versions before the rest reads, open engine and device names, finite numbers, spill files not leaked or written through a link (ML-Helper H-3) | leaked | 4 files, 639 +, 79 - | yes |
| mr-moqui | `3195ab2ef` | 2026-12-09T11:29 | Tests: the provider fixture test's HTTP sender no longer leaks into the gateway audio test | leaks | 2 files, 25 +, 2 - | yes |
| mr-moqui | `13f0ea24a` | 2026-12-05T18:50 | HEMP: an actor name split from an activity is called named, not token, so the constant-time check does not take it for a secret | constant-time | 2 files, 7 +, 7 - | yes |
| mr-moqui | `5387244d7` | 2026-12-05T15:57 | HEMP docs follow what is built through P4: the attack surface's service table, Rename in the guide, the book's tense | attack | 8 files, 42 +, 21 - | yes |
| mr-moqui | `a4554628a` | 2026-12-05T11:29 | Docs of the Overview's map and counts: the book's chapter 2, Dev-AIDE, the attack surface | attack | 4 files, 64 +, 11 - | yes |
| mr-moqui | `124a92f33` | 2026-12-05T08:39 | Dev AIDE: the Book spec calls the figures transition, a figure sent as image/png and a traversal refused | traversal | 1 file, 14 +, 1 deletion(-) | yes |
| mr-moqui | `a575cbd5f` | 2026-12-05T08:04 | Docs: the HEMP book as the guide in docs/README.md, book/ in the Dev AIDE README, the Book route in Attack-Surface-Dev | attack | 3 files, 7 +, 1 deletion(-) | yes |
| mr-moqui | `44ee48e56` | 2026-12-05T03:11 | Merge the BOSS UI review's framework Rust fixes: actions transition authz, TUI messages once, xlsx line breaks, row dialog availability, report delivery refusals, plain-screen-link lint | authz | 14 files, 493 +, 12 - | yes |
| mr-moqui | `82a7543a8` | 2026-12-05T02:29 | Screen authz: the actions transition's view rule documented and its grant cases tested (BOSS ADM-UI-001) | authz | 3 files, 44 +, 5 - | yes |
| mr-moqui | `2be397a36` | 2026-12-05T00:22 | Screen authz: a screen's actions transition is the screen's to view (BOSS ADM-UI-001) | authz | 2 files, 67 +, 2 - | yes |
| mr-moqui | `59f15e15b` | 2026-12-04T06:30 | Autofill-Tools Credential Manager review: UV only after a verification, an app's passkeys by their own vault, one run per operation | SEC-CLI-137 | 21 files, 620 +, 166 - | yes |
| mr-moqui | `a73a5157a` | 2026-12-04T06:11 | Autofill-Tools: the phone app as an Android Credential Manager provider of passwords and passkeys | SEC-CLI-137 | 25 files, 1893 +, 13 - | yes |
| mr-moqui | `a9370361b` | 2026-12-04T05:35 | Dogfood DG11 built: the Forgejo-compatible API merged in mr-pass and mr-mantle | forge | 2 files, 36 +, 20 - | yes |
| mr-moqui | `3c500adb3` | 2026-12-03T16:47 | Desktop: the app's own CEF helper on macOS, no window.ipc in a web tab (SEC-CLI-132) | SEC-CLI-131, SEC-CLI-132, sec-cli-132 | 16 files, 518 +, 50 - | yes |
| mr-moqui | `99731839b` | 2026-12-03T14:36 | Android: a room's pushes ordered by seq and sent date in a tested RoomOrder; clears never race a post | SEC-CLI-100 | 3 files, 259 +, 62 - | yes |
| mr-moqui | `38fc0bef5` | 2026-12-03T12:02 | MD5-5: a throw that restates recorded refusals, and a status-flow refusal, are refusals | SEC-RTE-90 | 7 files, 60 +, 22 - | yes |
| mr-moqui | `eb9259e5e` | 2026-12-03T11:17 | MD5-5: a web answer with refused errors is 400, a fault stays 500 | SEC-RTE-90 | 20 files, 313 +, 77 - | yes |
| mr-moqui | `12abd1f9e` | 2026-12-03T11:14 | Desktop: web tabs, with the app's own chrome and the side panel (Autofill-Tools AT3) | SEC-CLI-131, SEC-CLI-132 | 21 files, 2022 +, 17 - | yes |
| mr-moqui | `9ca131cbf` | 2026-12-03T11:14 | tauri-runtime-cef patch: web content, a webview with none of the app's parts | SEC-CLI-131, SEC-CLI-132 | 7 files, 189 +, 12 - | yes |
| mr-moqui | `006487196` | 2026-12-03T07:56 | Merge the Android checks A0 and A1 on the emulator: the APK builds again, device memory and UnifiedPush work, the vault walk | SEC-CLI-104 | 21 files, 1592 +, 54 - | yes |
| mr-moqui | `8c128f8a5` | 2026-12-03T07:26 | Desktop: the capabilities name webviews, not windows, so a child webview gets no command | SEC-CLI-130, SEC-CLI-131 | 8 files, 97 +, 22 - | yes |
| mr-moqui | `ad46ee2bc` | 2026-12-03T06:37 | SEC-CLI-104: Gradle dependency verification checked on an Android build; the desktop's lock is left | SEC-CLI-104, sec-cli-104 | 2 files, 2 +, 2 - | yes |
| mr-moqui | `797347272` | 2026-12-03T04:46 | Merge the framework security fixes: private topics, capture gate, checkTables, posted stamps, login history, menuData | security | 31 files, 860 +, 94 - | yes |
| mr-moqui | `6c7aa8fed` | 2026-12-03T04:29 | Desktop checks on a Mac: MD3-2 (second factor), MD4-6 and MD4-8 pass; V5-1 and V5-3 pass after the vault fix; the vault rule in the security docs | security | 4 files, 17 +, 6 - | yes |
| mr-moqui | `23c1dcfd1` | 2026-12-03T03:29 | Login history: no two rows of a user share a fromDate | SEC-WEB-85 | 3 files, 97 +, 21 - | yes |
| mr-moqui | `edd82fbf9` | 2026-12-03T02:54 | Desktop checks on a Mac (dev run, local server): MD3-1, MD3-6, MD3-8, V5-2 in part, SEC-CLI-81 and -102 recorded; the verification request that did not reach a desktop device | SEC-CLI-81, sec-cli-81 | 5 files, 11 +, 4 - | yes |
| mr-moqui | `2383e52b9` | 2026-12-03T00:32 | Security audits: the phone APK's plugin crates are client code, out of the server's unsafe scan; the new header-name and scrub compares listed | security | 2 files, 11 +, 2 - | yes |
| mr-moqui | `516844b8f` | 2026-12-02T23:03 | Merge origin/master: Assist-Presenter archived and its security pass, the Gallery golden's new bridge types | security | 91 files, 2078 +, 343 - | yes |
| mr-moqui | `91da5494c` | 2026-12-02T21:35 | android_settings: the phone APK's plugin libraries scanned, and the default APK's rules | SEC-CLI-127 | 1 file, 312 +, 35 - | yes |
| mr-moqui | `86d672f4e` | 2026-12-02T21:35 | get#RoomBridges: a SIM bridge's phone, when it was last seen and whether it is signed out | SEC-COM-98 | 2 files, 44 +, 4 - | yes |
| mr-moqui | `9a200b241` | 2026-12-02T21:32 | Comms-Messaging2 MG7b: Sync's card PHOTO in Mantle and the contacts feed; the attack surface of the card photo and the feed | attack | 2 files, 10 +, 4 - | yes |
| mr-moqui | `de8e7b078` | 2026-12-02T21:32 | Assist-Presenter: the security pass | SEC-AI-103, SEC-AI-104, SEC-AI-105, SEC-AI-106, SEC-AI-107, SEC-AI-108, SEC-AI-1 | 16 files, 250 +, 53 - | yes |
| mr-moqui | `845dca9de` | 2026-12-02T20:55 | moqui-mobile: the contacts sync's commands, Native.contactsSync and the sign-out's forget | forge | 10 files, 1020 +, 10 - | yes |
| mr-moqui | `95033ef72` | 2026-12-02T18:01 | Android: a reminder shows its body and opens the message; a chat notification has the sender's face | SEC-CLI-100 | 4 files, 413 +, 16 - | yes |
| mr-moqui | `44c786e3d` | 2026-12-02T08:34 | Merge origin/master: Chat Mesh CM9 and CM10, the demo's CHAT_COMMAND, the constant-time scan | constant-time | 96 files, 9406 +, 123 - | yes |
| mr-moqui | `4005e39d7` | 2026-12-02T05:57 | Constant-time scan: the pin check is moqui-lib's since CM1; the mesh's fake radio compares a channel secret | constant-time | 1 file, 3 +, 2 - | yes |
| mr-moqui | `c98b0aaff` | 2026-12-01T19:00 | Themes: a scheme's color is found by its color name, not a variable the constant-time scan reads as a secret token | constant-time | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `38f020375` | 2026-12-01T00:02 | mobile: the site sign-in's activity in its own file, and SiteSignIn.start kept for R8 | SEC-CLI-116, SEC-CLI-127 | 4 files, 146 +, 132 - | yes |
| mr-moqui | `14c6acb26` | 2026-11-30T05:01 | Sealed-Secrets S15: a seal, an unseal, a rotation and an accepted keyring reset are security events | security | 3 files, 20 +, 4 - | yes |
| mr-moqui | `16788b0e8` | 2026-11-30T04:29 | Sealed-Secrets S15: revoke#AllAccess, security events for alerts outside the server, and the incident runbook | security | 19 files, 709 +, 7 - | yes |
| mr-moqui | `d56e0e159` | 2026-11-30T03:52 | Merge Assist discovery: the discover tool, authz-aware results and refusals that name a grant | authz | 27 files, 3319 +, 119 - | yes |
| mr-moqui | `6c3ac4ac9` | 2026-11-30T02:15 | Assist withholding: a narrowed session can no longer widen through inheritance, row filters, authz services or async work | authz | 17 files, 852 +, 149 - | yes |
| mr-moqui | `e52a8fd3a` | 2026-11-30T01:45 | Sealed-Secrets S7a: constant-time compares, ipAllowed and the lock read one way | constant-time | 28 files, 435 +, 80 - | yes |
| mr-moqui | `e8e420eb5` | 2026-11-29T04:52 | Security review: its reports are in mr-moqui-info | security | 3 files, 25 +, 25 - | yes |
| mr-moqui | `2da6cf1c7` | 2026-11-28T22:03 | Runtime-Config RC11-d: a SIP listener that did not open is opened by the retry on the running engine | SEC-COM-26 | 16 files, 1228 +, 271 - | yes |
| mr-moqui | `306200793` | 2026-11-28T17:36 | AS7: a gateway client's key made in System › LLM › Gateway, shown once | SEC-TLS-109 | 8 files, 293 +, 9 - | yes |
| mr-moqui | `6e1913014` | 2026-11-28T14:04 | Runtime-Config RC9: the services carried on the web listeners switch while the server runs | SEC-AI-88 | 52 files, 3135 +, 414 - | yes |
| mr-moqui | `75972acec` | 2026-11-28T02:00 | CalcGrid CG4.1: a dataset's parameters in the panel editors | SEC-TLS-91 | 17 files, 725 +, 26 - | yes |
| mr-moqui | `260deb5dc` | 2026-11-27T14:13 | Merge origin/master: the client start screen, Windows desktop builds, the App-Startup and Agent Code plans | SEC-CLI-128, SEC-CLI-129, SEC-FIL-64 | 94 files, 6789 +, 586 - | yes |
| mr-moqui | `506bb24c1` | 2026-11-27T14:12 | Archive Security-Review: every finding fixed, refuted, accepted or moved | SEC-CLI-81, SEC-COM-19, SEC-COM-26, SEC-DAT-82, SEC-DAT-86, SEC-PSA-11, SEC-TLS- | 258 files, 511 +, 432 - | yes |
| mr-moqui | `3e1635465` | 2026-11-27T13:46 | moqui-mail: the relay's recorded recipients only with imap, so the lite build compiles (SEC-MAIL-91) | SEC-MAIL-91, sec-mail-91 | 1 file, 1 insertion(+) | yes |
| mr-moqui | `1c0e966a1` | 2026-11-27T11:58 | Merge security batch F2: the framework's open mail, files, comms, cluster and client findings | SEC-BOS-125, SEC-BOS-133, SEC-COM-19, SEC-COM-26, SEC-COM-84, security | 126 files, 4439 +, 537 - | yes |
| mr-moqui | `08abc7d31` | 2026-11-27T11:44 | Merge PR #224: plans: App-Startup, 50 ms app startup, with a prototype | SEC-CLI-128 | 20 files, 593 +, 3 - | yes |
| mr-moqui | `f8bd82ffb` | 2026-11-27T11:43 | Security review: the Medium findings left are two fixed in part and one proposed design's | security | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `53ae2a1fb` | 2026-11-27T11:35 | App-Startup plan, review round 1: a proposed status, ID order, the HTML note, two prototype fixes | SEC-CLI-02, SEC-CLI-126, SEC-CLI-127, SEC-CLI-128, SEC-CLI-129 | 6 files, 27 +, 19 - | yes |
| mr-moqui | `924427464` | 2026-11-27T11:27 | Security review: SEC-COM-19 notes on location pushes, PEP notifications and what a refusal tells | SEC-COM-19, sec-com-19, security | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `0cac205e7` | 2026-11-27T11:27 | Security F2: a detached session keeps no other user's location positions, only a shown share's end (SEC-COM-19, SEC-COM-93) | SEC-COM-19, SEC-COM-93, sec-com-19, sec-com-93, security | 2 files, 45 +, 1 deletion(-) | yes |
| mr-moqui | `3561f36a4` | 2026-11-27T11:24 | Merge master into sec-f2: F1, C1, C2, Location-Sharing and Maps, the acceptance rule | SEC-BOS-125, SEC-BOS-133 | 353 files, 16600 +, 1417 - | yes |
| mr-moqui | `db93c6f46` | 2026-11-27T11:23 | App-Startup plan: D1 to D3 proposed, their security cost, and the prototype under plans/proto | SEC-CLI-02, SEC-CLI-128, SEC-CLI-129, security | 20 files, 43 +, 25 - | yes |
| mr-moqui | `356297894` | 2026-11-27T11:21 | Security review: F2 re-review recorded (COM-19, COM-93, MAIL-91, FIL-11, COM-84, MAIL-93, CLU-92, CLI-92) | security | 1 file, 8 +, 8 - | yes |
| mr-moqui | `f2f53545c` | 2026-11-27T11:21 | Security F2 re-review: a mail sync stops before its next batch once the server is stopping (SEC-MAIL-93) | SEC-MAIL-93, sec-mail-93, security | 1 file, 20 +, 2 - | yes |
| mr-moqui | `4e3aad2f5` | 2026-11-27T11:21 | Security F2 re-review: the SSH check at each request reads the account and changes nothing (SEC-FIL-11) | SEC-FIL-11, sec-fil-11, security | 4 files, 59 +, 3 - | yes |
| mr-moqui | `76b783b86` | 2026-11-27T11:21 | Security F2 re-review: a delivery row of before envelopeJson never bounces its item (SEC-MAIL-91) | SEC-MAIL-91, sec-mail-91, security | 2 files, 24 +, 1 deletion(-) | yes |
| mr-moqui | `1c7e6e47f` | 2026-11-27T11:21 | Security F2 re-review: another user's routed stanzas never queue for a detached session, which is offline to them (SEC-COM-19, SEC-COM-93) | SEC-COM-19, SEC-COM-93, sec-com-19, sec-com-93, security | 7 files, 66 +, 26 - | yes |
| mr-moqui | `90fc5829d` | 2026-11-27T11:04 | Security review: SEC-BOS-109 negative range and SEC-BAP-104 manufacturing-class note recorded | SEC-BAP-104, SEC-BOS-109, sec-bap-104, sec-bos-109, security | 1 file, 2 +, 2 - | yes |
| mr-moqui | `5996db202` | 2026-11-27T10:58 | Security review: SEC-BOS-125's host types follow | SEC-BOS-125, sec-bos-125, security | 2 files, 2 +, 2 - | yes |
| mr-moqui | `3b5570d54` | 2026-11-27T10:58 | getServiceDefinition's serviceName, verb and noun in the host types (SEC-BOS-125) | SEC-BOS-125, sec-bos-125 | 2 files, 8 + | yes |
| mr-moqui | `8044b1923` | 2026-11-27T10:41 | Security review: C2 review follow-ups recorded (BAP-104, BOS-06, BAP-131, BAP-114, BAP-117, BOS-125, BOS-109, DAT-86) | security | 1 file, 8 +, 8 - | yes |
| mr-moqui | `1136ac607` | 2026-11-27T10:40 | JS-Core-API: getServiceDefinition's serviceName, verb and noun (SEC-BOS-125 reads verb) | SEC-BOS-125, sec-bos-125 | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `ad1cd7a46` | 2026-11-27T10:40 | Security review: F2 follow-ups recorded (MAIL, FIL, COM, CLU, CLI) and SEC-BOS-133 fixed | SEC-BOS-133, sec-bos-133, security | 5 files, 24 +, 24 - | yes |
| mr-moqui | `63f646aaa` | 2026-11-27T10:39 | Security F2 follow-up: later bounces count for recorded recipients only, relay included, marked per recipient, bounced when all failed, with a clean send error (SEC-MAIL-91) | SEC-MAIL-91, sec-mail-91, security | 7 files, 409 +, 82 - | yes |
| mr-moqui | `4085d2a63` | 2026-11-27T10:39 | Security F2 follow-up: due mail accounts synced by a pool of workers, one per owner at a time, the quota checked before each batch (SEC-MAIL-93) | SEC-MAIL-93, sec-mail-93, security | 2 files, 306 +, 58 - | yes |
| mr-moqui | `ab48e5e4b` | 2026-11-27T10:25 | Security: a screen write's risk comes from a loaded skill that names its URL path (SEC-BOS-133) | SEC-BOS-133, sec-bos-133, security | 3 files, 83 +, 14 - | yes |
| mr-moqui | `50ba7f360` | 2026-11-27T10:25 | Security F2 follow-up: a user's rich-text uploads counted under their account's row lock; the apps' release toolchain recorded (SEC-CLI-92, SEC-CLI-104) | SEC-CLI-104, SEC-CLI-92, sec-cli-104, sec-cli-92, security | 3 files, 65 +, 2 - | yes |
| mr-moqui | `9f2676cc7` | 2026-11-27T10:25 | Security F2 follow-up: TURN refuses the /64 of the host's IPv6 addresses and reads its interfaces every 5 minutes (SEC-COM-18) | SEC-COM-18, sec-com-18, security | 3 files, 84 +, 9 - | yes |
| mr-moqui | `35ee358b2` | 2026-11-27T10:25 | Security F2 follow-up: a pairing's record cap is counted in the apply's transaction under its row lock (SEC-CLU-92) | SEC-CLU-92, sec-clu-92, security | 4 files, 141 +, 18 - | yes |
| mr-moqui | `e88d0d573` | 2026-11-27T10:25 | Security F2 follow-up: .trash compared without case; a share link needs its maker's access when used (SEC-FIL-98, SEC-FIL-10) | SEC-FIL-10, SEC-FIL-98, sec-fil-10, sec-fil-98, security | 2 files, 49 +, 24 - | yes |
| mr-moqui | `1e225473e` | 2026-11-27T10:25 | Security F2 follow-up: a sender's pass is trusted only for mail delivered here (SEC-MAIL-10) | SEC-MAIL-10, sec-mail-10, security | 2 files, 44 +, 11 - | yes |
| mr-moqui | `b60eaaf2e` | 2026-11-27T10:25 | Security F2 follow-up: SSH permissions follow the account's sign-in state, app-password logins included (SEC-FIL-11) | SEC-FIL-11, sec-fil-11, security | 2 files, 66 +, 28 - | yes |
| mr-moqui | `5fbb9e91d` | 2026-11-27T10:25 | Security F2 follow-up: a mirror's token is offered only over https or ssh (SEC-FIL-101) | SEC-FIL-101, sec-fil-101, security | 2 files, 37 +, 1 deletion(-) | yes |
| mr-moqui | `120b5c3a3` | 2026-11-27T10:25 | Security F2 follow-up: Opus packets checked against RFC 6716 3.4, a leg's decoder stopped after 100 failures (SEC-COM-87) | SEC-COM-87, sec-com-87, security | 2 files, 144 +, 2 - | yes |
| mr-moqui | `ff9241370` | 2026-11-27T10:25 | Security F2 follow-up: a detached session drops another user's stanza past its bounds, block caches cleared on every session, a floor on routed-rate (SEC-COM-19, SEC-COM-93) | SEC-COM-19, SEC-COM-93, sec-com-19, sec-com-93, security | 5 files, 61 +, 4 - | yes |
| mr-moqui | `2b8bad954` | 2026-11-27T10:25 | Security F2 follow-up: SIP sources by their /64, a total cap on unknown sources, the limits in the default conf, a UDP Contact's transport (SEC-COM-26, SEC-COM-84) | SEC-COM-26, SEC-COM-84, sec-com-26, sec-com-84, security | 12 files, 178 +, 16 - | yes |
| mr-moqui | `095e10cb3` | 2026-11-27T10:11 | Security review: SEC-BAP-104 follow-up recorded | SEC-BAP-104, sec-bap-104, security | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `bdad7cafd` | 2026-11-27T09:38 | Security review F2 specs: Voice.spec.js's emergency email check parses; EdgeVoice reads a recording refusal by its text | security | 2 files, 2 +, 2 - | yes |
| mr-moqui | `fa872dc56` | 2026-11-27T09:30 | Security review: C2 follow-ups recorded (SEC-BAP-126 check placement, SEC-DAT-88 setup block) | SEC-BAP-126, SEC-DAT-88, sec-bap-126, sec-dat-88, security | 1 file, 2 +, 2 - | yes |
| mr-moqui | `1de6fa4f1` | 2026-11-27T09:14 | Security review: batch F2 calls, cluster and clients areas recorded (SEC-COM, SEC-CLU, SEC-CLI) | security | 5 files, 77 +, 70 - | yes |
| mr-moqui | `da8f2ce20` | 2026-11-27T09:13 | Security review SEC-CLU-07, 86, 89, 92, 94: cluster and edge node | SEC-CLU-07, sec-clu-07, security | 11 files, 131 +, 21 - | yes |
| mr-moqui | `b426a91a8` | 2026-11-27T09:10 | Security review: the Data map follows SEC-DAT-86 and SEC-DAT-88 | SEC-DAT-86, SEC-DAT-88, sec-dat-86, sec-dat-88, security | 1 file, 2 +, 2 - | yes |
| mr-moqui | `eb131c40b` | 2026-11-27T09:08 | Security review: batch C2 recorded (BOS, BAP, DAT-86, DAT-88) | security | 2 files, 105 +, 105 - | yes |
| mr-moqui | `3c08182eb` | 2026-11-27T09:08 | Merge security batch F1: the framework's open web, routes, admin, tools, AI, git, data, script, outbound and dev findings | SEC-DAT-82, SEC-DAT-86, SEC-TLS-118, security | 170 files, 4509 +, 559 - | yes |
| mr-moqui | `d8d0671c7` | 2026-11-27T09:07 | Security review: F1 follow-up register entries (TLS-118 stored states and peers, DAT-96 sweep, DAT-13 wording) | security | 2 files, 3 +, 3 - | yes |
| mr-moqui | `1226a42e4` | 2026-11-27T09:07 | Security review SEC-DAT-96 follow-up: the hourly temporary file cleanup sweeps runtime/tmp/private | SEC-DAT-96, sec-dat-96, security | 2 files, 14 +, 4 - | yes |
| mr-moqui | `aed378832` | 2026-11-27T09:07 | Security review SEC-TLS-118 follow-up: stored states checked when a room opens or merges them, deep documents named | SEC-TLS-118, sec-tls-118, security | 4 files, 161 +, 8 - | yes |
| mr-moqui | `6fd4985b8` | 2026-11-27T08:55 | Security review SEC-COM-18, 19, 24, 26, 29, 30, 85, 87, 93, 95, 96, 97, 98, 99, 100, 101: calls, chat and messaging | SEC-COM-18, SEC-FIL-64, sec-com-18, security | 53 files, 1041 +, 113 - | yes |
| mr-moqui | `8c0c6b0d4` | 2026-11-27T08:49 | Docs: Privacy's operator sentence names server scripts once; Attack-Surface-Clients' shell commands all use the nonce check | attack | 2 files, 5 +, 5 - | yes |
| mr-moqui | `70395c2b2` | 2026-11-27T08:46 | Security review: batch F2 mail and files areas recorded (SEC-MAIL, SEC-FIL) | security | 4 files, 44 +, 44 - | yes |
| mr-moqui | `3463e7529` | 2026-11-27T08:44 | Security review SEC-FIL-10, 11, 64, 66, 91, 92, 94, 95, 97, 98, 101: files, DAV, SSH and the terminal | SEC-COM-95, SEC-FIL-10, sec-fil-10, security | 18 files, 562 +, 52 - | yes |
| mr-moqui | `518429677` | 2026-11-27T08:44 | Security review SEC-MAIL-10, 68, 89, 91, 93, 95, 96, 97: mail senders, bounces, sync and identities | SEC-MAIL-10, sec-mail-10, security | 18 files, 857 +, 143 - | yes |
| mr-moqui | `1e942e2c4` | 2026-11-27T08:32 | Security review: F1 follow-up register entries (TLS-118, TLS-114, TLS-104, AI-88, AI-94, DAT-94, DAT-96, DAT-97, DAT-13, OUT-91, SCR-92, SCR-11, GIT-94) | security | 3 files, 16 +, 16 - | yes |
| mr-moqui | `7d29b4e14` | 2026-11-27T08:32 | Security review SEC-OUT-91 follow-up: pinned Postgres payload sums, first-download sums for OpenSearch and quick-sharun | SEC-OUT-91, sec-out-91, security | 5 files, 36 +, 3 - | yes |
| mr-moqui | `b73f9493b` | 2026-11-27T08:32 | Security review SEC-GIT-94 follow-up: an update whose user is gone runs its events with no user | SEC-GIT-94, sec-git-94, security | 3 files, 28 +, 11 - | yes |
| mr-moqui | `eac2107ec` | 2026-11-27T08:32 | Security review SCR follow-up: remote screen schemes as the facade reads them, a wiki space's root | SEC-SCR-11, SEC-SCR-92, security | 7 files, 28 +, 18 - | yes |
| mr-moqui | `a6f076635` | 2026-11-27T08:32 | Security review DAT follow-up: reply row bytes, the load wrap's text in a private file, MySQL TLS notes | SEC-DAT-94, SEC-DAT-96, SEC-DAT-97, SEC-TLS-104, security | 14 files, 221 +, 16 - | yes |
| mr-moqui | `a0e79a69a` | 2026-11-27T08:32 | Security review AI follow-up: gateway credentials before a large body, ai-opt-out finds in every agent render | SEC-AI-88, SEC-AI-94, security | 6 files, 179 +, 8 - | yes |
| mr-moqui | `00954b5c7` | 2026-11-27T08:32 | Security review TLS follow-up: nesting depths never written from an update's claim, prefixed workbooks, update previews | SEC-TLS-104, SEC-TLS-114, SEC-TLS-118, security | 9 files, 529 +, 191 - | yes |
| mr-moqui | `89b3d24d9` | 2026-11-27T07:11 | Security review F1: the admission test's MCP server on, the gate deploy test's component under a components directory | security | 2 files, 10 +, 3 - | yes |
| mr-moqui | `bf149dc13` | 2026-11-27T06:59 | Security review: SEC-PSA-06 and SEC-PFS-107 second follow-ups recorded | SEC-PFS-107, SEC-PSA-06, sec-pfs-107, sec-psa-06, security | 1 file, 2 +, 2 - | yes |
| mr-moqui | `500f1d792` | 2026-11-27T06:59 | Security review follow-up SEC-PSA-06: a capitalized account verifies, and an account never lacks its challenge | SEC-PSA-06, sec-psa-06, security | 1 file, 57 +, 57 - | yes |
| mr-moqui | `2b9b5b4e7` | 2026-11-27T06:49 | Security review F1: the CSV cell's code indented and its golden rewritten, a login test past the 104-week interval, the markup import spec with its target | security | 4 files, 67 +, 20 - | yes |
| mr-moqui | `6b0903559` | 2026-11-27T06:47 | Security review: C1 review follow-ups recorded (SEC-PSS-04, PSA-06, PFS-102, PFS-90, PSF-06, PFS-107, PFS-65) | SEC-PSS-04, sec-pss-04, security | 1 file, 7 +, 7 - | yes |
| mr-moqui | `772ab5503` | 2026-11-27T06:46 | Security review follow-ups SEC-PSA-06 and SEC-PFS-90: case-blind registration, no code in a queued call, cached patterns | SEC-PFS-90, SEC-PSA-06, sec-pfs-90, sec-psa-06, security | 3 files, 130 +, 56 - | yes |
| mr-moqui | `a0a9ec34b` | 2026-11-27T06:12 | Security review: F1 register entries (WEB, RTE, ADM, TLS, AI, GIT, DAT, SCR, OUT, DEV) | security | 3 files, 135 +, 134 - | yes |
| mr-moqui | `94431418d` | 2026-11-27T06:12 | Security review DEV: extend tier description, sim refusals and restart fence, shared demo login, approved real runs, loopback hosts, task source tokens | SEC-DEV-07, security | 12 files, 130 +, 13 - | yes |
| mr-moqui | `26e03e27d` | 2026-11-27T06:12 | Security review OUT: trunk profile, OpenSearch and image docs, published sum required, transport error chain | SEC-OUT-86, security | 8 files, 61 +, 14 - | yes |
| mr-moqui | `586f2c143` | 2026-11-27T06:12 | Security review SCR: remote screens, XML edit depth, CSV cells, location fields, tui links | SEC-SCR-11, security | 11 files, 221 +, 11 - | yes |
| mr-moqui | `d7b5a7e6e` | 2026-11-27T06:12 | Security review DAT: snapshot imports, auto form secrets, Postgres message bound and DETAIL, kept service elements, MySQL TLS | SEC-DAT-89, security | 12 files, 256 +, 22 - | yes |
| mr-moqui | `80e7d7f28` | 2026-11-27T06:12 | Security review GIT: written trees, agreement answers, import credentials, fetch errors, pipeline file size, update events, user trailers | SEC-GIT-20, security | 16 files, 446 +, 80 - | yes |
| mr-moqui | `a99dce493` | 2026-11-27T06:11 | Security review AI: canvas label, tool exposures, A2A limits, gateway reads, open runs, step errors, invented links, confirms, opt-out finds, MCP count, private model servers, skill card | SEC-AI-05, security | 32 files, 708 +, 89 - | yes |
| mr-moqui | `651b2b76f` | 2026-11-27T06:11 | Security review TLS: recovery callback, restore siblings, grid views, deployed components, git sync, workbooks, ETL audit, co-edit nesting | SEC-TLS-100, SEC-TLS-104, SEC-TLS-108, SEC-TLS-114, SEC-TLS-115, SEC-TLS-118, SE | 21 files, 995 +, 47 - | yes |
| mr-moqui | `c362d3fee` | 2026-11-27T06:11 | Security review ADM: mapped email claim, translation markup, connection creation by key | SEC-ADM-85, SEC-ADM-86, SEC-ADM-88, security | 6 files, 120 +, 8 - | yes |
| mr-moqui | `70a8d3b85` | 2026-11-27T06:11 | Security review WEB and RTE: Host ports, cipher order, policy defaults, restricted hosts, tokenRoute, search cache, echopath, JSON 400 | SEC-RTE-11, SEC-RTE-18, SEC-RTE-88, SEC-RTE-89, SEC-RTE-90, SEC-WEB-82, SEC-WEB- | 26 files, 375 +, 70 - | yes |
| mr-moqui | `a04987064` | 2026-11-27T05:54 | Security review: batch C1 recorded (PSF, PSA, PSS, PFS) | SEC-PFS-03, SEC-PSA-11, SEC-PSF-07, SEC-PSS-07, security | 2 files, 90 +, 90 - | yes |
| mr-moqui | `ac46e6a93` | 2026-11-27T05:54 | Security review SEC-PFS-90: StringUtilities.regexTest and regexMask match in linear time | SEC-PFS-90, sec-pfs-90, security | 4 files, 56 +, 1 deletion(-) | yes |
| mr-moqui | `2aa2c936d` | 2026-11-27T05:30 | Security review PSA-06, 10, 12, 81: registration's answer, the gRPC session handle, the checked client, CHANGEME | SEC-PSA-06, SEC-PSA-10, SEC-PSA-12, SEC-PSA-81, security | 5 files, 51 +, 21 - | yes |
| mr-moqui | `99b900177` | 2026-11-27T04:41 | Security review: the accepted and moved statuses, and the others the tables use, defined under Method | security | 1 file, 8 + | yes |
| mr-moqui | `e790035ca` | 2026-11-27T01:30 | Location sharing LL2 third review: My location shares for every owner, the chip's target, the security docs | security | 10 files, 166 +, 33 - | yes |
| mr-moqui | `c5895e19d` | 2026-11-26T22:01 | Location sharing LL1: Maps "Live location", the privacy line and the grant's attack surface row | attack | 3 files, 55 + | yes |
| mr-mantle | `5cc84438` | 2026-12-17T19:49 | Sales orders: check#SalesOrderAddress checks the ship-to with the order's own carrier gateway when the order is taken (Big-Reviews1 E:C1-9) | SEC-BAP-101 | 3 files, 215 + | yes |
| mr-mantle | `fe5afe78` | 2026-12-17T19:46 | Payables: a supplier's bill file read by the model bound to documents into a draft a person checks (Big-Reviews1 B-3) | SEC-BOS-126 | 3 files, 232 +, 1 deletion(-) | yes |
| mr-mantle | `8ae7b522` | 2026-12-16T23:47 | Regression budget raised with the user's agreement to the quiet test-apps after the security fix pass (Dec 16): 915.7 s measured | security | 1 file, 3 +, 1 deletion(-) | yes |
| mr-mantle | `62bc2bd8` | 2026-12-16T18:12 | An administrator's every-organization reach is a permission, not the ADMIN group beside it (Big-Reviews1 1.5, review) | SEC-BOS-02, SEC-BOS-84 | 25 files, 103 +, 43 - | yes |
| mr-mantle | `4edcc6cf` | 2026-12-15T22:48 | Smithy, portals, recruiting and the shop follow the framework's renamed fields and companions | SEC-PFS-102 | 36 files, 98 +, 63 - | yes |
| mr-mantle | `6bef7bc8` | 2026-12-12T14:04 | Self-approval: a budget's approval refused to anyone who wrote its amounts; production's to the requester unless allowed | SEC-BOS-126 | 11 files, 179 +, 13 - | yes |
| mr-mantle | `dbdcd6ec` | 2026-12-09T07:02 | Work access after review: a task of no project for ADMIN and PROJECT_MANAGE, another's timer only under the policy any, expense submit checks the period | SEC-BOS-97 | 5 files, 93 +, 14 - | yes |
| mr-mantle | `a95c48b2` | 2026-12-04T05:19 | Merge smithy-forgejo-api: Dogfood DG11, a Forgejo-compatible API on a Smithy root site (acetousk, Nov 23) | forge | 1 file, 2 +, 1 deletion(-) | yes |
| mr-mantle | `1d279da3` | 2026-11-29T21:55 | Specs: WorkResources counts its own project's placeholders; SupportPortal builds its megabyte as a Uint8Array | SEC-PSS-65 | 2 files, 9 +, 4 - | yes |
| mr-mantle | `34f85ca5` | 2026-11-27T14:12 | References: mr-moqui's security review registers are archived, at plans/archive/ | security | 12 files, 12 +, 12 - | yes |
| mr-mantle | `b0c2f119` | 2026-11-27T11:04 | Security review SEC-BOS-109 follow-up: a negative maxRangeDays is the 400-day default; only 0 lifts the cap | SEC-BOS-109, sec-bos-109, security | 2 files, 5 +, 3 - | yes |
| mr-mantle | `c051a197` | 2026-11-27T10:40 | Security review SEC-BOS-109 follow-up: the calendar range cap is the caller-facing reads', not a booking's own checks | SEC-BOS-109, sec-bos-109, security | 4 files, 22 +, 10 - | yes |
| mr-mantle | `fffea9b7` | 2026-11-27T10:38 | Security review SEC-BAP-117 follow-up: only an EDI order of zero or less waits for the seller's approval | SEC-BAP-117, sec-bap-117, security | 1 file, 6 +, 6 - | yes |
| mr-mantle | `89bb7d5c` | 2026-11-27T10:35 | Security review SEC-BAP-131 follow-up: a price change conflicts on any draft quantity beyond the packed shipments' invoices | SEC-BAP-131, sec-bap-131, security | 2 files, 48 +, 3 - | yes |
| mr-mantle | `81eb6f5b` | 2026-11-27T10:33 | Security review SEC-BOS-06 follow-up: init#PartyAccountingConfiguration starts self approval off unless its maker holds ACCOUNTING_SELF_APPROVAL | SEC-BOS-06, sec-bos-06, security | 2 files, 31 + | yes |
| mr-mantle | `4947fe9d` | 2026-11-27T10:30 | Security review SEC-BAP-104 follow-up: book#Resource and create#Event hold equipment to the user's organizations and the bookable | SEC-BAP-104, sec-bap-104, security | 3 files, 67 +, 2 - | yes |
| mr-mantle | `0cb5341b` | 2026-11-27T09:06 | Security review SEC-BAP-135: an EDI profile document's grammar and mapping are refused unless they are an EDI grammar and service | SEC-BAP-135, sec-bap-135, security | 3 files, 45 + | yes |
| mr-mantle | `e254d3d8` | 2026-11-27T09:04 | Security review SEC-BAP-131: a sales order price change of a line on a draft invoice billed before shipment is a billing conflict | SEC-BAP-131, sec-bap-131, security | 2 files, 32 + | yes |
| mr-mantle | `138d1596` | 2026-11-27T09:02 | Security review SEC-BAP-129: a promotion rule's percent is 0 to 100 and its amounts and quantities 0 or more | SEC-BAP-129, sec-bap-129, security | 2 files, 12 + | yes |
| mr-mantle | `b81b594d` | 2026-11-27T09:00 | Security review SEC-BAP-123: a contact an audience import makes is the list's organization's | SEC-BAP-123, sec-bap-123, security | 2 files, 12 + | yes |
| mr-mantle | `1944ff6c` | 2026-11-27T08:57 | Security review SEC-DAT-86: search#Party and get#ProjectParties read the organization limit from every filter set | SEC-DAT-86, sec-dat-86, security | 3 files, 38 +, 8 - | yes |
| mr-mantle | `a87e1b36` | 2026-11-27T08:57 | Security review SEC-DAT-88: organization filters with no organizations match no rows | SEC-DAT-88, sec-dat-88, security | 4 files, 56 +, 18 - | yes |
| mr-mantle | `755e759e` | 2026-11-27T08:51 | Security review SEC-BAP-117: an 850's SAC05 is unsigned, and an EDI purchase order is never approved by the system | SEC-BAP-117, sec-bap-117, security | 3 files, 28 + | yes |
| mr-mantle | `accdc92d` | 2026-11-27T08:42 | Security review SEC-BAP-100: a sending profile's From domain and site are refused when they are another organization's | SEC-BAP-100, sec-bap-100, security | 2 files, 94 +, 3 - | yes |
| mr-mantle | `ed9549ac` | 2026-11-27T08:40 | Security review SEC-BAP-03: a gateway's credentials reach an internal address only when its connection allows the private network | SEC-BAP-03, sec-bap-03, security | 4 files, 62 +, 10 - | yes |
| mr-mantle | `df070a36` | 2026-11-27T08:29 | Security review SEC-BAP-115: lookup#ById no longer answers a party by an identification number | SEC-BAP-115, sec-bap-115, security | 2 files, 9 +, 10 - | yes |
| mr-mantle | `74e4193f` | 2026-11-27T08:27 | Security review SEC-BOS-124: a statement or return file over 10 MB is refused before it is read, and amounts match a linear pattern | SEC-BOS-124, sec-bos-124, security | 4 files, 40 +, 2 - | yes |
| mr-mantle | `ee0fae0a` | 2026-11-27T08:24 | Security review SEC-BOS-125: Positive Pay runs a named format service only when it is one | SEC-BOS-125, sec-bos-125, security | 2 files, 27 +, 4 - | yes |
| mr-mantle | `56db09da` | 2026-11-27T08:21 | Security review SEC-BOS-123: NACHA and Positive Pay text fields are printable ASCII cut to their width | SEC-BOS-123, sec-bos-123, security | 3 files, 68 +, 16 - | yes |
| mr-mantle | `62225161` | 2026-11-27T08:19 | Security review SEC-BOS-119: who made an expense claim or changed it or its lines does not decide it | SEC-BOS-119, sec-bos-119, security | 4 files, 70 +, 3 - | yes |
| mr-mantle | `0560508c` | 2026-11-27T08:19 | Security review SEC-BOS-115: a results batch's uploader and reconciler are preparers of the pay run it makes | SEC-BOS-115, sec-bos-115, security | 2 files, 10 +, 5 - | yes |
| mr-mantle | `7258c450` | 2026-11-27T08:02 | Security review SEC-BOS-109: get#FullCalendarData covers at most 400 days | SEC-BOS-109, sec-bos-109, security | 2 files, 18 +, 1 deletion(-) | yes |
| mr-mantle | `dd598dc0` | 2026-11-27T08:02 | Security review SEC-BOS-140: the posting guard lets only ACCOUNTING_ALL_ORGANIZATIONS post to another organization | SEC-BOS-02, SEC-BOS-140, sec-bos-140, security | 2 files, 49 +, 1 deletion(-) | yes |
| mr-mantle | `812d8774` | 2026-11-27T08:02 | Security review SEC-BOS-06: turning accounting self approval on takes ACCOUNTING_SELF_APPROVAL (ADMIN's) | SEC-BOS-06, sec-bos-06, security | 3 files, 44 +, 1 deletion(-) | yes |
| mr-mantle | `45d14532` | 2026-11-27T08:02 | Security review SEC-BAP-118: check#LabelUrl refuses user info, a backslash or an escape in the URL's authority | SEC-BAP-118, sec-bap-118, security | 2 files, 14 +, 3 - | yes |
| mr-mantle | `e942b58f` | 2026-11-27T08:02 | Security review SEC-BAP-139: a shipment load's category id is letters, digits, _, - and . only before it is quoted into SQL | SEC-BAP-139, sec-bap-139, security | 2 files, 22 +, 2 - | yes |
| mr-mantle | `6f9ed092` | 2026-11-27T08:02 | Security review SEC-BAP-134: the Google place search no longer logs its URI, which carried the API key | SEC-BAP-134, sec-bap-134, security | 1 file, 3 - | yes |
| mr-mantle | `0612a7da` | 2026-11-27T06:59 | Security review follow-up SEC-PFS-107: sites go in the order of their oldest due row | SEC-PFS-107, sec-pfs-107, security | 1 file, 15 +, 10 - | yes |
| mr-mantle | `80d8d486` | 2026-11-27T06:46 | Security review follow-ups: guest claim without contacts, webhooks held to their setter, rules, dispatcher, masking | SEC-PFS-102, SEC-PFS-107, SEC-PFS-65, SEC-PFS-90, SEC-PSS-04, security | 13 files, 165 +, 86 - | yes |
| mr-mantle | `294c719e` | 2026-11-27T05:52 | Security review PFS: rules in linear time, members who left, tags, webhooks, bounces, locks, Smithy reads | SEC-PFS-102, SEC-PFS-104, SEC-PFS-105, SEC-PFS-106, SEC-PFS-107, SEC-PFS-108, SE | 17 files, 380 +, 68 - | yes |
| mr-mantle | `f544671e` | 2026-11-27T05:25 | Security review PSS: theme previews and package roots, case form staging, opt-in codes, return keys | SEC-PSS-90, SEC-PSS-91, SEC-PSS-92, SEC-PSS-93, SEC-PSS-94, security | 10 files, 179 +, 31 - | yes |
| mr-mantle | `8f8e74d2` | 2026-11-27T05:18 | Security review PSA and PFS-103: the authority's verified client, action names, downloads, polled mail | SEC-PFS-103, SEC-PSA-08, SEC-PSA-12, SEC-PSA-13, SEC-PSA-81, security | 7 files, 158 +, 22 - | yes |
| mr-mantle | `0bbed978` | 2026-11-27T05:18 | Security review PSF and PSS: links, a site's lists, guest claims, free orders, search counts | SEC-PSF-84, SEC-PSF-89, SEC-PSS-04, SEC-PSS-06, SEC-PSS-08, security | 12 files, 210 +, 9 - | yes |
| mr-boss | `57320e36` | 2026-12-17T22:02 | Attack surface: store#CalendarHolidays takes METHOD_RESOURCES for a work center's calendar (Big-Reviews1 small faults 10) | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `ef66069b` | 2026-12-17T21:10 | Docs: the attack surface file says what Un-ship and Un-deliver send and keep, after the shipment rules' change (Big-Reviews1 E:C1-6) | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `0eb92da8` | 2026-12-17T20:56 | Invoice datasets: the grant's comment and the security map say what the document grant reaches, and that the export no longer opens it (Big-Reviews1 D-1, review) | security | 2 files, 4 +, 2 - | yes |
| mr-boss | `2a8ff28e` | 2026-12-11T03:19 | Attack surface, Marble ERP: round 3's writes through Mantle, the report mount and the record panels on Marble | attack | 1 file, 3 +, 1 deletion(-) | yes |
| mr-boss | `0631ce26` | 2026-12-10T22:56 | InsightsDatasets: the steward's widen of the sales orders document is refused where another app's groups read it too | SEC-TLS-92 | 1 file, 11 +, 6 - | yes |
| mr-boss | `12e7634f` | 2026-12-09T18:24 | Attack surface: the legacy return status services' check by side | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `fd8bb7c4` | 2026-12-09T16:20 | Attack surface: legacy runs' update and the packing services' person check | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `db0dc139` | 2026-12-09T16:05 | Attack surface: Bank Files' requests with and without a bank account, as they run | attack | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `2a21b36c` | 2026-12-09T15:47 | Attack surface: Marble's bank files on two screens, the Money group's under Accounting | attack | 1 file, 2 +, 2 - | yes |
| mr-boss | `e8c7e5e3` | 2026-12-09T13:03 | Attack surface: MarbleErpAdmin deprecated with Full's grants (mr-marble r2decide) | attack | 1 file, 2 +, 2 - | yes |
| mr-boss | `4eadd940` | 2026-12-09T08:03 | Security map: Marble's record files and mail, each download for a file of the record named and visible to the user | security | 1 file, 13 + | yes |
| mr-boss | `2b019ebd` | 2026-12-09T07:27 | Merge mru/docs: one key scheme across records with the keys guide, the lead-task skills, the README's position and upgrade notes, the plan's implementation status, Marble in the security map, and the bank payment files guarded (MR Upgrade phases 4 and 5) | security | 1 file, 30 +, 8 - | yes |
| mr-boss | `69880cdb` | 2026-12-09T07:26 | Security map: the bank files paragraph names the fixed code (file of the payment method, runApprove) | security | 1 file, 3 +, 3 - | yes |
| mr-boss | `456acae1` | 2026-12-09T07:11 | Security map: Marble's bank payment files guarded, and the merged projects batch's task rules | security | 1 file, 7 +, 7 - | yes |
| mr-boss | `43b88e0c` | 2026-12-09T07:01 | Security map: a Marble ERP section, now that Marble's writes go through Mantle (MR Upgrade 8) | security | 1 file, 29 +, 7 - | yes |
| mr-boss | `203f5367` | 2026-12-09T06:09 | Review of mru/parties: the duplicate find's scope in the attack surface map, the moved service in impl-purchasing | attack | 2 files, 3 +, 3 - | yes |
| mr-boss | `5189a526` | 2026-12-09T05:47 | Attack surface: Mantle's find#SupplierDuplicates and update#ReturnHeader, and Marble's return, supplier and credit writes | attack | 1 file, 3 +, 1 deletion(-) | yes |
| mr-boss | `6cea47ac` | 2026-11-27T14:12 | References: mr-moqui's security review registers are archived, at plans/archive/ | security | 5 files, 7 +, 7 - | yes |
| mr-boss | `cabae852` | 2026-11-27T10:37 | Security review SEC-BAP-114 follow-up: a return is also opened against a sale shipped from the facility or of the user's organizations | SEC-BAP-114, sec-bap-114, security | 2 files, 19 +, 4 - | yes |
| mr-boss | `5ee3a3ca` | 2026-11-27T10:30 | Security review SEC-BAP-104 follow-up: Commons books no manufacturing equipment and lists only its organizations' equipment | SEC-BAP-104, sec-bap-104, security | 6 files, 48 +, 7 - | yes |
| mr-boss | `6d2023e1` | 2026-11-27T10:11 | Security review SEC-BAP-104 follow-up: manufacturing equipment stays bookable under its resource policy | SEC-BAP-104, sec-bap-104, security | 2 files, 11 +, 11 - | yes |
| mr-boss | `6f01af42` | 2026-11-27T09:28 | Security review SEC-BAP-126 follow-up: the label URL check runs before labelDocument answers | SEC-BAP-126, sec-bap-126, security | 2 files, 28 +, 19 - | yes |
| mr-boss | `b7a26d5c` | 2026-11-27T09:10 | Security review: the BOSS map follows batch C2 (invitation POSTs, public share grantToken, self approval, posting guard, Mantle REST and store limit) | security | 1 file, 10 +, 10 - | yes |
| mr-boss | `8b247fd5` | 2026-11-27T08:59 | Security review SEC-BAP-119: Customer Service's agents and case types choices keep to the user's queues and organizations | SEC-BAP-119, sec-bap-119, security | 2 files, 12 +, 1 deletion(-) | yes |
| mr-boss | `b0361047` | 2026-11-27T08:47 | Security review SEC-BAP-114: a customer return is opened only against a sale of the receiving facility's organization | SEC-BAP-114, sec-bap-114, security | 2 files, 37 + | yes |
| mr-boss | `5497bb16` | 2026-11-27T08:45 | Security review SEC-BAP-104: equipment is listed and booked by its organization's people, never manufacturing equipment | SEC-BAP-104, sec-bap-104, security | 3 files, 48 +, 3 - | yes |
| mr-boss | `595cb1b6` | 2026-11-27T08:27 | Security review SEC-BOS-124: a payment run's return file over 10 MB is refused before it is read | SEC-BOS-124, sec-bos-124, security | 1 file, 3 + | yes |
| mr-boss | `17da65aa` | 2026-11-27T08:11 | Security review SEC-BOS-146: an invitation's steps (accept, create the account, confirm the factor) are POSTs | SEC-BOS-146, sec-bos-146, security | 3 files, 45 +, 8 - | yes |
| mr-boss | `38fff0c7` | 2026-11-27T08:08 | Security review SEC-BOS-145: the text message factor dialog says a text can be redirected and an authenticator is safer | SEC-BOS-145, sec-bos-145, security | 1 file, 2 + | yes |
| mr-boss | `4a03d5ac` | 2026-11-27T08:07 | Security review SEC-BOS-143: a public share's grant travels as grantToken, a name the request log leaves out | SEC-BOS-143, sec-bos-143, security | 3 files, 13 +, 11 - | yes |
| mr-boss | `bd3d5517` | 2026-11-27T08:05 | Security review SEC-BOS-141: Commons Account lists every live session of the user, however old, to end it | SEC-BOS-141, sec-bos-141, security | 2 files, 13 +, 6 - | yes |
| mr-boss | `b96fda86` | 2026-11-27T08:03 | Security review SEC-BOS-138: Accounting's users and groups choices are the organization's people's | SEC-BOS-138, sec-bos-138, security | 2 files, 59 +, 7 - | yes |
| mr-boss | `8da8c4f0` | 2026-11-27T08:03 | Security review SEC-BOS-137: the payroll payee choice lists the shared directory's and the user's organizations' parties only | SEC-BOS-137, sec-bos-137, security | 2 files, 30 +, 4 - | yes |
| mr-boss | `91d6e700` | 2026-11-27T08:03 | Security review SEC-BOS-142: the html branches of a gateway outcome and a work center's offline reason are encoded, as the qvt ones | SEC-BOS-142, sec-bos-142, security | 3 files, 3 +, 3 - | yes |
| mr-boss | `e2574df5` | 2026-11-27T08:03 | Security review SEC-BOS-136: a duplicated Knowledge page keeps its restriction, as it keeps its page members | SEC-BOS-136, sec-bos-136, security | 2 files, 18 +, 4 - | yes |
| mr-boss | `9a7dabad` | 2026-11-27T08:03 | Security review SEC-BOS-06: Accounting preferences offer turning self approval on only to ACCOUNTING_SELF_APPROVAL | SEC-BOS-06, sec-bos-06, security | 1 file, 7 +, 1 deletion(-) | yes |
| mr-boss | `b62b21ce` | 2026-11-27T08:03 | Security review SEC-BAP-126: the label preview redirects to a stored label URL only when check#LabelUrl passes it | SEC-BAP-126, sec-bap-126, security | 3 files, 44 +, 1 deletion(-) | yes |
| mr-pass | `ae15132` | 2026-12-16T07:12 | Forum and Smithy designs and the attack surface follow the forum's operation receipt and the Smithy group index | attack | 3 files, 3 +, 3 - | yes |
| mr-pass | `39d4a33` | 2026-12-13T20:08 | Follow shared shop limits in the storefront checks and security guide | security | 2 files, 2 +, 2 - | yes |
| mr-pass | `ed12fe2` | 2026-12-04T05:19 | Merge smithy-forgejo-api: Dogfood DG11, a Forgejo-compatible API on a Smithy root site (acetousk, Nov 23) | forge | 11 files, 1431 +, 8 - | yes |
| mr-pass | `40ff3c2` | 2026-11-27T06:59 | Security review follow-up SEC-PSA-06: an unclaimed account stored with capitals verifies by its own link | SEC-PSA-06, sec-psa-06, security | 1 file, 37 + | yes |
| mr-pass | `cd700a7` | 2026-11-27T06:47 | Security review follow-ups: the PASS maps and matrix follow the C1 review's fixes | security | 4 files, 7 +, 7 - | yes |
| mr-pass | `f616458` | 2026-11-27T06:46 | Security review follow-ups: the preview host check's silent failure, mixed-case registration fixtures | SEC-PSA-06, SEC-PSF-06, security | 3 files, 82 +, 36 - | yes |
| mr-pass | `8c7ed0e` | 2026-11-27T05:52 | Security review C1: the import limits, the bounce rule's spec, and the PASS maps and ASVS matrix | SEC-PFS-106, SEC-PFS-112, security | 7 files, 106 +, 79 - | yes |
| mr-pass | `14c1acc` | 2026-11-27T05:18 | Security review PSF and PSS-64: the frontend's output, shell names and relays | SEC-PSA-06, SEC-PSF-06, SEC-PSF-09, SEC-PSF-85, SEC-PSF-86, SEC-PSF-87, SEC-PSF- | 18 files, 196 +, 25 - | yes |
| mr-marble | `a6280d92` | 2026-12-11T03:05 | Reports: the BOSS steward's widen conflict noted where both are installed; review nits recorded | SEC-TLS-92 | 2 files, 24 +, 7 - | yes |
| mr-marble | `4091cb69` | 2026-12-09T08:03 | Merge mru/content: record content, email and label downloads only for a file of the record named and visible to the user (MR Upgrade security follow-up) | security | 24 files, 421 +, 50 - | yes |
| mr-marble | `0241f565` | 2026-12-09T07:43 | Terminal pass after review: My Requests and the calendars by the user's scope; assignments, move links, resolution | SEC-DAT-98 | 12 files, 122 +, 17 - | yes |
| mr-marble | `539583e8` | 2026-12-09T07:31 | Merge mru/rssfix: RecordScreenScope's SEC-DAT-98 feature sees its project through the project-visibility guard, and still not the hidden work order | SEC-DAT-98, sec-dat-98 | 1 file, 6 +, 2 - | yes |
| mr-marble | `7de58f57` | 2026-12-09T07:27 | Merge mru/docs: one key scheme across records with the keys guide, the lead-task skills, the README's position and upgrade notes, the plan's implementation status, Marble in the security map, and the bank payment files guarded (MR Upgrade phases 4 and 5) | security | 39 files, 1046 +, 160 - | yes |
| mr-marble | `33ee2384` | 2026-12-09T03:47 | Shell review: shell grants in a seed file, choose refused by GET, prefill documented, like text escaped | SEC-RTE-08 | 8 files, 156 +, 85 - | yes |
| mr-marble | `0e55588b` | 2026-11-27T14:12 | References: mr-moqui's security review registers are archived, at plans/archive/ | security | 30 files, 35 +, 35 - | yes |
| mr-marble | `4a6e1f59` | 2026-11-27T10:40 | Security review SEC-BOS-109 follow-up: Marble's calendars ask get#FullCalendarData with the 400-day cap | SEC-BOS-109, sec-bos-109, security | 4 files, 4 +, 4 - | yes |
| mr-marble | `63374b3b` | 2026-11-27T10:33 | Security review SEC-BOS-06 follow-up: Marble's Accounting Preferences keeps self approval as stored unless the user holds ACCOUNTING_SELF_APPROVAL | SEC-BOS-06, sec-bos-06, security | 2 files, 65 +, 1 deletion(-) | yes |
| mr-marble | `1e2da511` | 2026-11-27T08:57 | Security review SEC-DAT-86: Marble's party and product lookups read the organization limit from every filter set | SEC-DAT-86, sec-dat-86, security | 3 files, 15 +, 9 - | yes |

## Wide only matches

| Repo | Commit | Date | Subject | Words | Size | In demo |
| --- | --- | --- | --- | --- | --- | --- |
| mr-moqui | `d21b12cd8` | 2026-12-20T17:10 | A process group is killed by kill(2), not the kill program | kill, killed | 5 files, 25 +, 16 - | no |
| mr-moqui | `b6989e818` | 2026-12-20T12:00 | demo: no visitor's address is kept | visitor | 4 files, 58 + | yes |
| mr-moqui | `70f56decc` | 2026-12-20T12:00 | Login's water fills the page on graphics chips with 16-bit mediump | login | 1 file, 6 +, 3 - | yes |
| mr-moqui | `4a5cb0096` | 2026-12-19T22:58 | moq desktop build on macOS: the dmg build passes its own checks, and the app's signature verifies | signature, verifies | 6 files, 123 +, 18 - | yes |
| mr-moqui | `edb7ab6d1` | 2026-12-19T16:02 | Keep Standard HTML actions inside the page by limiting negative margins to grid rows | limiting | 2 files, 14 +, 1 deletion(-) | yes |
| mr-moqui | `5d17525e1` | 2026-12-19T16:02 | Merge origin/master with the local desktop and Metal updates | origin | 142 files, 12120 +, 751 - | yes |
| mr-moqui | `3a003f118` | 2026-12-19T12:57 | Merge #303 and #304 with bounded telemetry, backup alerts and private run outputs | bounded, private | 32 files, 2073 +, 44 - | yes |
| mr-moqui | `a00da9799` | 2026-12-19T12:57 | Merge #305 and keep the HTML login usable without animation | login | 7 files, 226 + | yes |
| mr-moqui | `dc6a770f3` | 2026-12-19T11:39 | Protect stored vectors and enforce local embedding defaults | protect | 25 files, 916 +, 265 - | yes |
| mr-moqui | `bdb0d41f5` | 2026-12-19T08:19 | Merge remote-tracking branch 'origin/master' | origin | 51 files, 458 +, 97 - | yes |
| mr-moqui | `7a2506b83` | 2026-12-19T07:31 | The Maps and CalcGrid walks' fixtures sign in to write grants and ADMIN memberships | sign in | 2 files, 4 + | yes |
| mr-moqui | `e63627f07` | 2026-12-19T07:15 | moq desktop build on Linux: no root password at the AppImage's start, and a first build after a new CEF | password | 2 files, 56 +, 4 - | yes |
| mr-moqui | `cc3dafe67` | 2026-12-18T23:59 | Authorization record: the deferred Accounting failures closed, what the access walks found, and what stays open | access, authorization | 2 files, 45 +, 6 - | yes |
| mr-moqui | `f93e486f9` | 2026-12-18T22:06 | Merge remote-tracking branch 'origin/master' | origin | 206 files, 5302 +, 1334 - | yes |
| mr-moqui | `61c2f6281` | 2026-12-18T22:00 | Archive the original authorization review as supplied | authorization, original | 1 file, 685 + | yes |
| mr-moqui | `c0a68c834` | 2026-12-18T21:59 | Merge origin/master for stable framework references and embedded runtime build changes | origin | 92 files, 2046 +, 618 - | yes |
| mr-moqui | `86e6c1faf` | 2026-12-18T21:38 | A dev instance's session cookie names its port, so two servers on localhost keep their sessions | cookie, session, sessions | 13 files, 109 +, 33 - | yes |
| mr-moqui | `050620f08` | 2026-12-18T21:38 | A borrowed login ends without signing its user out: SMS spam, iMessage and chat bridges | login | 3 files, 6 +, 4 - | yes |
| mr-moqui | `1897ffdec` | 2026-12-18T21:00 | Record authorization decisions, permission coverage and deferred verification | authorization, permission, verification | 3 files, 678 + | yes |
| mr-moqui | `9f03b96f5` | 2026-12-18T20:59 | Enforce caller identity across nested services and scope trusted callbacks and test fixtures | scope | 49 files, 503 +, 221 - | yes |
| mr-moqui | `76a5779e2` | 2026-12-18T15:39 | podman/build.sh: the build image shares the host's cargo git dependencies | host | 3 files, 10 +, 7 - | yes |
| mr-moqui | `6de1cbbb7` | 2026-12-18T15:16 | Verify live binding authority before delegating protected organization access | access, organization, protected, verify | 2 files, 134 +, 10 - | yes |
| mr-moqui | `176a38772` | 2026-12-18T15:07 | Guard internal chat callbacks and exercise framework fixtures under their application grants | guard | 30 files, 346 +, 205 - | yes |
| mr-moqui | `36d1c3f33` | 2026-12-18T14:45 | Authorize communication callbacks and install protected test grants as their holders | protected | 60 files, 657 +, 368 - | yes |
| mr-moqui | `825ccd00d` | 2026-12-18T14:45 | Limit initial administrator provisioning to the locked first account and enforce recent authentication on manual SSO links | limit | 10 files, 279 +, 38 - | yes |
| mr-moqui | `20b5fb4b2` | 2026-12-18T13:59 | Check nested calls, sign queued delegations and enforce audit, backup and owner service policies | audit, owner | 34 files, 629 +, 97 - | yes |
| mr-moqui | `e00092780` | 2026-12-18T13:54 | Build: a runtime file edit or a commit relinks the binary instead of rebuilding the host | host | 42 files, 823 +, 511 - | yes |
| mr-moqui | `b88827cc1` | 2026-12-18T13:21 | Protect policy definitions, scoped grants and memberships even under disabled authorization | authorization, protect, scoped | 19 files, 296 +, 43 - | yes |
| mr-moqui | `a19951092` | 2026-12-18T09:54 | IronCalc at 4f6fd71f: upstream's 132 commits merged into the fork, and the evaluation time limit that calc@max-ms sets | limit | 2 files, 7 +, 19 - | yes |
| mr-moqui | `e5489dcd5` | 2026-12-18T09:48 | Sheets: an export has no time limit, a refresh's two calculations share one, the tried copy has none, and a room may be held to a limit of its own (the two-editor test, which set a process property before) | limit | 7 files, 68 +, 29 - | yes |
| mr-moqui | `8b280ffc2` | 2026-12-18T08:49 | Merge origin/master: Data-Model-Review2 (PostgreSQL types and online DDL, lifecycles as status flows, lists of ids as rows, the locking convention and edit stamps, names), orderByKey, and test snapshots made whole | origin | 357 files, 5020 +, 1843 - | yes |
| mr-moqui | `e0ab77b5a` | 2026-12-18T08:34 | Git fetch: gix's classes decide the kind first, its text second; tests of each text and of a refused credential's redaction | credential, refused | 2 files, 78 +, 2 - | yes |
| mr-moqui | `66995787a` | 2026-12-18T08:34 | Seal: a TPM program that succeeds without reading its input is an error, not an empty answer | seal | 2 files, 26 +, 2 - | yes |
| mr-moqui | `d59e13a50` | 2026-12-18T08:22 | Merge assist2/lane2: a page or board deleted before it is indexed leaves the index, git fetch errors have kinds, and three tests that failed in full runs (the TPM seal's broken pipe, the dev replay's index build, MapsConfig recorded) | seal | 16 files, 216 +, 45 - | yes |
| mr-moqui | `6b111a021` | 2026-12-18T08:11 | Merge assist2/lane1: Dev AIDE's gaps: vcs marks an untrusted AGENTS.md, the told-once notes are kept, generated files come back as the main tree's attributes say, the build slot holds a full test build, the Devices list shows map packages, and moqui check compiles .qvue templates with Vue's compiler | untrusted | 40 files, 1073 +, 90 - | yes |
| mr-moqui | `1d919b8d2` | 2026-12-18T07:40 | Seed texts fit their fields, so every data file loads on MySQL; the new entities and the audit purge on their lists | audit | 11 files, 86 +, 13 - | yes |
| mr-moqui | `29583e772` | 2026-12-18T07:39 | Seal: a TPM program that refuses before reading its input is reported by its own words, not as a broken pipe (a full run's flake) | refuses, seal | 2 files, 23 +, 4 - | yes |
| mr-moqui | `c32d440eb` | 2026-12-18T07:15 | Dev AIDE: vcs marks an AGENTS.md that is not its owner's, in a diff and in a file's two sides | owner | 3 files, 104 +, 4 - | yes |
| mr-moqui | `5f70fc83f` | 2026-12-18T06:55 | Merge origin/master: Dev AIDE's writing workers and AGENTS.md roots, the live location chat links, and the per-client limit of guest reads | limit, origin | 103 files, 5047 +, 237 - | yes |
| mr-moqui | `3d5492dfa` | 2026-12-18T05:45 | Relationships for the ids of LLM quota reservations, XMPP uploads and SMS spam numbers | uploads | 3 files, 7 + | yes |
| mr-moqui | `29c1e00da` | 2026-12-18T04:57 | Types: lists and paths that fit, schedule days as dates, request headers encrypted | encrypted | 16 files, 48 +, 56 - | yes |
| mr-moqui | `c9cc6d131` | 2026-12-18T03:39 | Merge agent/real-guest-rate-limit (Dev Assist on Opus with a review, ranked first blind): an integration test of the per-client limit on guest location reads | limit | 3 files, 141 +, 4 - | yes |
| mr-moqui | `052d6d659` | 2026-12-18T02:52 | Tests: a guest link's reads (/location/*/read) are limited per client at the edge, and read again after the wait | limited | 3 files, 141 +, 4 - | yes |
| mr-moqui | `436763182` | 2026-12-18T16:46 | Login: the html sign-in page uses navy water in the theme's own blue. | login, sign-in | 5 files, 227 + | yes |
| mr-moqui | `4df945efd` | 2026-12-18T02:08 | Live location chat links: specs of a removal and a block after the message has disappeared, and of a clean whose links cannot be deleted; such a share is kept with its links and counted as failed | block | 5 files, 148 +, 21 - | yes |
| mr-moqui | `e9b9dccf6` | 2026-12-18T01:05 | Merge origin/master: Data-Model-Review R25 revised (WorkRequirementFulfillment restored) and Big-Reviews1's final run | origin | 4 files, 13 +, 8 - | yes |
| mr-moqui | `3f03f82b7` | 2026-12-18T00:32 | Merge assist2/lane1: Dev AIDE gives its agents a repository's AGENTS.md: the committed text of the roots it found or an admin trusts, as the owner's instructions; others' as information, marked untrusted | owner, untrusted | 36 files, 1695 +, 51 - | yes |
| mr-moqui | `59d7fb339` | 2026-12-18T00:13 | Plans: Big-Reviews1, what the final run found (the deny pattern's new verbs, Retail now in Chicago by its working-hours calendar) | deny | 1 file, 4 + | yes |
| mr-moqui | `849d6e110` | 2026-12-17T23:54 | Merge agent/real-deploy-kinds (Dev Assist on Fable, reviewed): component deploy's errors have kinds, a missing permission 403 | permission | 12 files, 616 +, 285 - | yes |
| mr-moqui | `7cc6823b9` | 2026-12-17T23:54 | Merge agent/real-model-400 (Dev Assist on Fable, reviewed): Assist and A2A answer a refusal by its kind, with its client text | refusal | 7 files, 136 +, 18 - | yes |
| mr-moqui | `93edc2a33` | 2026-12-17T23:54 | Merge origin/master: Big-Reviews1's remainder (agent, admin, homes, accounting joins and framework faults), release archives and the desktop's dependencies | origin | 109 files, 2863 +, 261 - | yes |
| mr-moqui | `4d8666917` | 2026-12-17T23:49 | Dev AIDE: propose_edit names a folder's AGENTS.md with what it wrote, and refuses nothing for it | refuses | 3 files, 52 +, 17 - | yes |
| mr-moqui | `619dfb626` | 2026-12-17T23:48 | Dev AIDE: a followed AGENTS.md is told in a block no file text closes, and the cap is all of them together | block | 7 files, 103 +, 38 - | yes |
| mr-moqui | `8973d0724` | 2026-12-17T23:46 | Dev AIDE: every answer of an AGENTS.md that is not the owner's is marked, a later page, a grep and a folder's search too | owner | 3 files, 117 +, 33 - | yes |
| mr-moqui | `9ac4f7048` | 2026-12-17T23:30 | LLM: an external harness's turn may report its 1-hour cache writes (cacheWrite1hTokens), costed at twice the input price | tokens | 2 files, 42 +, 11 - | yes |
| mr-moqui | `5e4338ceb` | 2026-12-17T23:30 | Component deploy: a user without COMPONENT_DEPLOY is an authorization refusal (403), and an update's database error stays a fault, not "not deployed" | authorization, refusal | 5 files, 50 +, 16 - | yes |
| mr-moqui | `ebe4695ca` | 2026-12-17T23:10 | Assist answers a refusal by its documented kind, 404 not_found, 409 conflict or 400 invalid, and Assist and A2A send its client text, never a script's stack | refusal | 6 files, 66 +, 23 - | yes |
| mr-moqui | `f097d4f2e` | 2026-12-17T22:59 | Dev AIDE: a component that is not loaded is looked for by the path after it too, and an unread session is a warning | path, session | 2 files, 14 +, 2 - | yes |
| mr-moqui | `5132fbebe` | 2026-12-17T22:42 | Component deploy: a refusal has its kind where it is made, so the load and deploy services record a fault as a fault | refusal | 12 files, 576 +, 279 - | yes |
| mr-moqui | `d298c8627` | 2026-12-17T22:20 | Mail: storeAllowPlain goes back to N when anyone but a mail administrator moves the store's host, port or protocol, so the allowance never follows it to another server (Big-Reviews1 Joins, storeAllowPlain, review) | host | 2 files, 16 +, 4 - | yes |
| mr-moqui | `9629f41ba` | 2026-12-17T22:12 | Dev AIDE: the roots a worker is told, and a hint's search, leave out other sessions' worktrees | sessions | 1 file, 46 +, 16 - | yes |
| mr-moqui | `54c22bd85` | 2026-12-17T22:12 | Assist and A2A answer a caught refusal by its kind: a model a caller named that cannot be used is a 400 and INVALID_PARAMS, not a 500 | refusal | 7 files, 86 +, 10 - | yes |
| mr-moqui | `c681e0093` | 2026-12-17T22:11 | Dev AIDE: where a file is, by its whole path and with every root that has it | path | 4 files, 158 +, 94 - | yes |
| mr-moqui | `1e297c5de` | 2026-12-17T22:07 | Shell: /qapps loads the semantic find (MoquiFind.js) for a signed-in user where an embedding model is set up, so a page may attach it; elsewhere Ctrl+F stays the browser's (Big-Reviews1 B-12, A2-07) | signed | 4 files, 37 +, 1 deletion(-) | yes |
| mr-moqui | `ec33ca283` | 2026-12-17T22:06 | Wiki: search#WikiPages takes retrieval hybrid, which also finds pages by meaning where the install has an embedding model, with the view scope as the filter of every branch (Big-Reviews1 B-11) | scope | 2 files, 20 +, 5 - | yes |
| mr-moqui | `6ccabe678` | 2026-12-17T21:32 | LLM: an endpoint's connect-timeout-seconds bounds the opening of each connection to it, within the call's whole time (Big-Reviews1 remainder) | bounds | 13 files, 126 +, 20 - | yes |
| mr-moqui | `f497d8ac1` | 2026-12-17T21:14 | Merge br/r1-acct: Big-Reviews1 remainder, accounting and banking joins; governed documents refused to non-Tools export and view | banking, refused | 6 files, 51 +, 4 - | yes |
| mr-moqui | `b81de92ae` | 2026-12-17T21:03 | Imports: the workbook reader is the transfer library's, for owners' own importers too, and a steps target's stage is given sheetName (Big-Reviews1 remainder) | owners | 3 files, 59 +, 35 - | yes |
| mr-moqui | `02a694d19` | 2026-12-17T21:03 | Tools: DocumentExport.json refuses a business dataset's document to anyone without Tools, whatever group grant it has (Big-Reviews1 D-1, review) | refuses | 5 files, 33 +, 3 - | yes |
| mr-moqui | `803692b56` | 2026-12-17T18:20 | Merge origin/master: Big-Reviews1's sweeps (status-chip, the script library's copies, form defaults) and telemetry partitions | origin | 210 files, 2945 +, 2767 - | yes |
| mr-moqui | `387a18512` | 2026-12-17T17:38 | Merge assist2/lane3: Dev Assist's read-only workers dev-explore and dev-review, their evaluations, and proposed code held from secrets (Assist-Upgrades2 G) | secrets | 100 files, 3938 +, 313 - | yes |
| mr-moqui | `383c503f2` | 2026-12-17T17:38 | Proofs: fifteen reviewed unsafe sites, the model files' record on Windows among them | unsafe | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `07d1202e0` | 2026-12-17T17:37 | Tests: the two Windows calls that read a model file's id and its volume are listed among the reviewed unsafe sites | unsafe | 1 file, 3 +, 1 deletion(-) | yes |
| mr-moqui | `fca7929e0` | 2026-12-17T17:04 | Preferences: a secret of the process or of .env is never a preference | secret | 2 files, 26 + | yes |
| mr-moqui | `08f0823f7` | 2026-12-17T16:32 | Merge origin/master: Assist-Upgrades2, feature complete | origin | 283 files, 24198 +, 1978 - | yes |
| mr-moqui | `1e37ad781` | 2026-12-17T15:10 | A search that put its term through likeText into a like condition uses the contains operator, with the same case handling: contains escapes the term itself and writes ESCAPE for the database, so the copies that escaped it by hand go where nothing else calls them (Big-Reviews1 5.2, 4.2) | escape, escaped | 1 file, 1 insertion(+), 2 - | yes |
| mr-moqui | `434aa8ece` | 2026-12-17T15:00 | A test run opens nothing of the checkout's runtime, and a killed one's branch goes too | killed | 4 files, 66 +, 28 - | yes |
| mr-moqui | `7e9278409` | 2026-12-17T13:28 | Auto-approve asks for files, untyped data and tokens as it did, not for setup or a dashed word, and each card counts what is hidden | tokens | 18 files, 264 +, 72 - | yes |
| mr-moqui | `e5753d502` | 2026-12-17T12:39 | Tests: the idle helper's model stays loaded while the test looks at it, and an idle unload waits for the session to be let go | session | 2 files, 14 +, 4 - | yes |
| mr-moqui | `4a57c6ef3` | 2026-12-17T10:22 | The SSH login dialog test waits for the app list after logging in and for each refusal before the next try, in place of fixed sleeps (ssh::the_login_dialog_lets_in_a_client_with_no_key) | login, refusal | 1 file, 16 +, 4 - | yes |
| mr-moqui | `3c4291e73` | 2026-12-17T10:22 | The cascade test waits for room frames that cross the link both ways once it is there, not for john's connection, which can come before the origin has the link (rtc::cascade::a_call_on_two_nodes_carries_media_both_ways_and_changes_a_layer_at_the_leg_node) | origin | 1 file, 26 +, 4 - | yes |
| mr-moqui | `b46a5a9e1` | 2026-12-17T10:17 | Sheets: only the process that tries Assist's edit is limited, and it does all that the server will do with it | limited | 19 files, 171 +, 192 - | yes |
| mr-moqui | `b8e56dd74` | 2026-12-17T10:07 | Form defaults: a column's widgets take its alignment from the column's rule, and the static Find Options guard counts header fields as the server-merged renderer does (Big-Reviews1 4.3, review) | guard | 6 files, 74 +, 13 - | yes |
| mr-moqui | `f8b9a5c38` | 2026-12-17T09:44 | Merge origin/master: Big-Reviews1 5.2's script library, 4.6, 4.8, 1.10, 6.6 and the sweeps' preparations | origin | 82 files, 9844 +, 241 - | yes |
| mr-moqui | `a0941f6d0` | 2026-12-17T09:18 | status-chip checks a bound color and icon in the browser, guards its condition and reads a literal status in a static list (Big-Reviews1 5.1) | bound, guards | 9 files, 90 +, 44 - | yes |
| mr-moqui | `4da89335a` | 2026-12-17T08:58 | libeq.mjs binds a name a copy uses to a definition of the same script whose block holds it (the innermost, then the nearest before), and its table has an array (["Y"]) and refusal texts with a code after other text and with no space after the colon, so CalendarServices.xml:84's yes and Readiness.js:44's reasonCode differ; the list now has 673 equal and 1,302 that differ, and the spec takes the array too (Big-Reviews1 5.2, re-review) | block, refusal | 3 files, 411 +, 357 - | yes |
| mr-moqui | `649cdb735` | 2026-12-17T08:52 | ScriptLib's refused is refusal, an answer, apart from Refusals.js's refused, an error to throw; the docs warn that the library's denied returns the error where Mantle's EntityLib.denied throws, and that a read or call keeping authorization is a function of another name; the spec takes the harness's new inputs (white space inside text, a tab, an invalid Date) (Big-Reviews1 5.2, review) | authorization, denied, refusal, refusals, refused | 4 files, 37 +, 24 - | yes |
| mr-moqui | `0665af3f0` | 2026-12-17T08:31 | libeq.mjs proves equal only what it can: a copy that declares more parameters than the library's function, calls its file's helper or another module, or answers otherwise with no row, an empty row, or errors left by a call (error marks included) differs; every library parameter is passed, with repeated ids and a fourth rowsIn argument, white space inside text, a tab, an invalid Date and blank pick fields, and a timestamp the model does not know answers a value of its own; a denied that throws itself is never swapped. The list now has 675 equal and 1,300 that differ (Big-Reviews1 5.2, review) | denied | 2 files, 1514 +, 1351 - | yes |
| mr-moqui | `5d8874de7` | 2026-12-17T08:31 | script-lib-copy: a find, call or probe is a copy only when its body turns authorization off as the library's does, and the finding says the library's reads and calls run with authorization off; the 53 helpers that keep authorization leave the baseline, the copies of the library's refusal keep theirs under the name refused (Big-Reviews1 5.2, review) | authorization, refusal, refused | 5 files, 43 +, 63 - | yes |
| mr-moqui | `9a7453d2c` | 2026-12-17T08:11 | An optional call after a guard's error returns from the actions, is never a multi call, and takes no library code for a refusal (Big-Reviews1 4.6, review) | guard, refusal | 9 files, 113 +, 18 - | yes |
| mr-moqui | `7e4db8432` | 2026-12-17T08:08 | Merge br/b4-misc: Big-Reviews1 6.6 follow-ups (bounded spreadsheet reads, slots, part caps) | bounded | 12 files, 668 +, 107 - | yes |
| mr-moqui | `63d5b5335` | 2026-12-17T08:07 | Spreadsheets: a text extraction short of a slot is tried again, two parts of one name are refused, and the engine is given at most 4 million elements (Big-Reviews1 6.6, fourth review) | refused | 9 files, 238 +, 24 - | yes |
| mr-moqui | `de097b302` | 2026-12-17T07:56 | moqui lint --scripts refuses a new local copy of a script library function (script-lib-copy): a definition under a ScriptLib name or a name its copies go by, with the library function's parameters and a mark of its body, in a server script, its finding giving the import; the 1,517 copies there are a built-in baseline that only shrinks, which names an entry whose copy is gone (Big-Reviews1 5.2) | refuses | 5 files, 2049 +, 6 - | yes |
| mr-moqui | `c302d8a2c` | 2026-12-17T07:44 | The script library's equality harness and its list: libeq.mjs runs each local copy of a ScriptLib function in the server scripts and the library's of the same meaning over the same inputs, with a recording ec and the session's zone apart from JavaScript's, and scriptlib-copies.tsv has today's 1,960 copies, 1,046 proved equal (each with the import that replaces it) and 914 that differ, for the sweep (Big-Reviews1 5.2) | session | 2 files, 2920 + | yes |
| mr-moqui | `3d8004e1b` | 2026-12-17T07:41 | Merge origin/master: Big-Reviews1 batches b1 to b7 (find operators, conf names, screens' errors, spreadsheet reads) | origin | 192 files, 4403 +, 779 - | yes |
| mr-moqui | `24cffdcf1` | 2026-12-17T07:28 | ScriptLib.spec.js: each library function over the equality harness's table of inputs (null, "", white space, numbers, decimals, epoch, ISO and local text, Dates), the session's zone in Kolkata and Los Angeles, and the entity reads, refusals and calls (Big-Reviews1 5.2) | refusals, session | 1 file, 347 + | yes |
| mr-moqui | `72d852b5e` | 2026-12-17T07:28 | ScriptLib.js: the framework's script library, the helpers server scripts copy with one meaning for each name (blank, text and textOrNull, dec, toMillis and the day texts, yes, likeText, the entity reads without authorization, active, enumText and statusText, refused, paging, the call and refusal helpers), an inert module imported by destructuring, never as globals (Big-Reviews1 5.2) | authorization, refusal, refused | 1 file, 283 + | yes |
| mr-moqui | `fa32d178d` | 2026-12-17T07:06 | Client: moqui.t is the browser's localize, and the screens' own copies of the guard use it (Big-Reviews1 5.3, R:A12) | guard | 58 files, 111 +, 82 - | yes |
| mr-moqui | `773a402fa` | 2026-12-17T07:05 | Sheets: Assist's edit is tried in a process of its own, and an open sheet calculates within a limit | limit | 24 files, 823 +, 125 - | yes |
| mr-moqui | `71c170c3e` | 2026-12-17T06:57 | An optional service-call takes back only its own errors in a transaction of its own, and says whether it was refused or failed (Big-Reviews1 4.6) | refused | 16 files, 929 +, 9 - | yes |
| mr-moqui | `beba23f4b` | 2026-12-17T06:44 | Docs: random ids only for public or secret records, every other record sequenced and reached by its id through a scope check; Big-Reviews1 5.4 lists the forum's and Smithy's records as public, secret or internal (Big-Reviews1 5.4) | scope, secret | 2 files, 23 +, 2 - | yes |
| mr-moqui | `3f25d9d91` | 2026-12-17T06:34 | Merge br/b4-misc: Big-Reviews1 6.6 (bounded spreadsheet reads), 5.3 R:A3, A4, A14 | bounded | 30 files, 1945 +, 171 - | yes |
| mr-moqui | `38dca1875` | 2026-12-17T06:30 | Spreadsheets: the open guard fails closed, counts every style and shared string, and a read is held to a request's cells in one of four slots (Big-Reviews1 6.6, re-review) | guard | 8 files, 554 +, 131 - | yes |
| mr-moqui | `74c441d03` | 2026-12-17T06:01 | Over A2A a worker's run is no task and its conversation no context; what it waits for its owner with is on its manager's | owner | 8 files, 330 +, 28 - | yes |
| mr-moqui | `973456163` | 2026-12-17T05:39 | Spreadsheets: every read holds an ods to what calamine would make of it before it opens, and refuses an xls (Big-Reviews1 6.6, review) | refuses | 16 files, 657 +, 100 - | yes |
| mr-moqui | `8eca79269` | 2026-12-17T04:35 | Docs: addReportError is called last of a screen's actions, after its guards and filters (Big-Reviews1 4.7, review) | guards | 1 file, 2 +, 1 deletion(-) | yes |
| mr-moqui | `76ceafe7c` | 2026-12-17T04:21 | Import wizard: an xlsx, xls or ods file is staged as a CSV of its sheet, read within limits (Big-Reviews1 6.6, E:A2-02) | limits | 10 files, 747 +, 15 - | yes |
| mr-moqui | `cdb67a91b` | 2026-12-17T03:46 | A csv text of a list cell's render-mode is guarded and quoted as the cell's value (Big-Reviews1 1.7) | guarded | 5 files, 33 +, 9 - | yes |
| mr-moqui | `876875152` | 2026-12-17T03:19 | An out-map on an async service-call is refused when the actions load, where it was dropped (Big-Reviews1 4.5) | refused | 4 files, 30 +, 2 - | yes |
| mr-moqui | `68f2508c4` | 2026-12-17T02:59 | Tests: the unit tests' in-memory database reads LIKE ... ESCAPE 'c' (Big-Reviews1 4.2, review) | escape | 2 files, 85 +, 12 - | yes |
| mr-moqui | `5ab3bf873` | 2026-12-17T02:59 | Entity REST: a dynamic view's condition takes the find operators and refuses another (Big-Reviews1 4.2, review) | refuses | 1 file, 66 +, 15 - | yes |
| mr-moqui | `161d59804` | 2026-12-17T02:15 | Merge remote-tracking branch 'origin/master' | origin | 43 files, 4260 +, 305 - | yes |
| mr-moqui | `b96c0b60f` | 2026-12-17T02:07 | Conf: the times MR Moqui added name their unit, and a conf that still sets an old name is refused at boot naming the new one (Big-Reviews1 4.1) | refused | 34 files, 389 +, 129 - | yes |
| mr-moqui | `91abd2cb4` | 2026-12-17T01:35 | Data grid: a save stores what its card shows, or refuses the row | refuses | 11 files, 532 +, 39 - | yes |
| mr-moqui | `4f1d364cb` | 2026-12-17T01:35 | Sheets: Assist's edits are bounded, keep the sharing, and go back or say what stays | bounded | 19 files, 1656 +, 468 - | yes |
| mr-moqui | `08582f6f1` | 2026-12-17T00:00 | Merge origin/master: Big-Reviews1's follow-ups (remote URLs of git repositories, MySQL's guard under verify-full, DMARC, refusals) | guard, origin, refusals, verify | 33 files, 877 +, 77 - | yes |
| mr-moqui | `27967df01` | 2026-12-16T23:42 | Merge remote-tracking branch 'origin/master' | origin | 145 files, 7810 +, 448 - | yes |
| mr-moqui | `c2a122766` | 2026-12-16T23:34 | Plans: Self-Audit, with no local model a private conversation says in the chat that it goes to a remote one | audit, private | 1 file, 6 +, 3 - | yes |
| mr-moqui | `d274a405c` | 2026-12-16T23:32 | Plans: Self-Audit, a private conversation keeps to local models (SA7) | audit, private | 2 files, 14 +, 3 - | yes |
| mr-moqui | `9f5a616e4` | 2026-12-16T23:19 | Plans: Self-Audit, an administrator may open a private conversation with a stated reason (SA6) | audit, private | 2 files, 5 +, 3 - | yes |
| mr-moqui | `79afd82da` | 2026-12-16T23:18 | Plans: Self-Audit, private conversations as its first step, and who may use it by a Deny that only an Always allow passes | audit, deny, private | 2 files, 47 +, 17 - | yes |
| mr-moqui | `fb2e4b759` | 2026-12-16T23:10 | Plans: Self-Audit, for 0.1.0: the owner's model reviews their system, with an internal report and one for upstream | audit, owner | 4 files, 140 +, 43 - | yes |
| mr-moqui | `becfed7d5` | 2026-12-16T23:00 | Plans: Future-Plans, a self audit of the system by the owner's model, with reports for upstream | audit, owner | 1 file, 42 + | yes |
| mr-moqui | `7c96e85a3` | 2026-12-16T22:58 | Demo: the demo login does not hold GIT_REPOSITORY_ADMIN or WIKI_ANY_HTML, as it does not hold GIT_CI_ADMIN (Big-Reviews1 2.2) | login | 2 files, 3 +, 1 deletion(-) | yes |
| mr-moqui | `81a490fcf` | 2026-12-16T21:44 | Plans: Assist-Upgrades2, D's rules and C are merged; E19, whose commits are signed | signed | 1 file, 6 +, 3 - | yes |
| mr-moqui | `67e3cb225` | 2026-12-16T21:44 | Under verify-full the MySQL guard checks each address of one lookup, so a rotating answer is not refused (5C review) | guard, refused, verify | 3 files, 40 +, 10 - | yes |
| mr-moqui | `91e895cac` | 2026-12-16T21:44 | An entity ECA's authorization refusal is a 403: GitRepositoryRemoteUrl and the wiki space rules throw Refusals.js's (5C review) | authorization, refusal, refusals | 5 files, 45 +, 7 - | yes |
| mr-moqui | `bba8277f4` | 2026-12-16T21:44 | ec.user.withheldArtifactGroupIds(): the artifact groups the session's user turned off for agents (5C follow-up) | session | 5 files, 48 + | yes |
| mr-moqui | `561d0ba58` | 2026-12-16T21:44 | A fetch from a repository's own file, ssh or path remoteUrl is GIT_REPOSITORY_ADMIN's with authorization on (5C follow-up, Big-Reviews1 2.2) | authorization, path | 3 files, 130 +, 4 - | yes |
| mr-moqui | `ff728e791` | 2026-12-16T21:44 | The sealed permissions' fallback list seals GIT_REPOSITORY_ADMIN and WIKI_ANY_HTML as the conf does (5C follow-up) | permissions, sealed, seals | 1 file, 25 +, 1 deletion(-) | yes |
| mr-moqui | `8e472b1be` | 2026-12-16T21:44 | An unmarked refusal is a script lint error in every component, not a warning in the add-ons (5C follow-up) | refusal | 4 files, 27 +, 47 - | yes |
| mr-moqui | `ffbb8e22e` | 2026-12-16T21:11 | Auto-approve's judge is told when a worktree's unjudged files could not be read; container wraps a denial's reason | denial | 10 files, 121 +, 39 - | yes |
| mr-moqui | `57e19e7af` | 2026-12-16T21:04 | Merge origin/master: Big-Reviews1's access items (permissions in place of groups, refusals as 403s, link-local guards, mail's authentication results) | access, guards, origin, permissions, refusals | 73 files, 3528 +, 346 - | yes |
| mr-moqui | `eb5ee466b` | 2026-12-16T20:29 | container: the names of its files reach the model as untrusted text, and one that would be another file's does not come back | untrusted | 7 files, 228 +, 61 - | yes |
| mr-moqui | `6f25f3614` | 2026-12-16T20:26 | Plans: Big-Reviews1, the access items of step 2 fixed (1.5, 2.2 to 2.7, 2.9) | access | 1 file, 10 +, 10 - | yes |
| mr-moqui | `bc4d3a813` | 2026-12-16T20:10 | Docs: the NoteWriter filters come with a seed load; a person's payment from the organization and the reviewed services (Big-Reviews1 2.6, 2.1, review) | organization | 1 file, 8 +, 7 - | yes |
| mr-moqui | `d9b1ac057` | 2026-12-16T19:48 | Qwen4 takes a prompt of more than 65,536 new tokens | tokens | 2 files, 27 +, 1 deletion(-) | yes |
| mr-moqui | `f0f2168b6` | 2026-12-16T19:35 | Merge remote-tracking branch 'origin/master' | origin | 289 files, 24079 +, 1897 - | yes |
| mr-moqui | `0bf3c9606` | 2026-12-16T19:25 | The link-local guard leaves a name's link-local addresses out instead of refusing it; a printer may be link-local (R:A4 review) | guard, refusing | 7 files, 203 +, 40 - | yes |
| mr-moqui | `f09d16a05` | 2026-12-16T19:25 | Rspamd, and SSO and printers allowed the private network, never reach a link-local or metadata address (Big-Reviews1 R:A4) | private | 16 files, 172 +, 63 - | yes |
| mr-moqui | `21c52c210` | 2026-12-16T19:11 | Auto-approve goes by where an act takes effect: work in the session's own worktree runs unjudged | session | 24 files, 562 +, 38 - | yes |
| mr-moqui | `fbd50caa9` | 2026-12-16T18:50 | Merge assist2/lane2: run_specs tests the session's worktree, in a container or asking on the host; an extender's session worktree is used (Assist-Upgrades2 B) | host, session | 44 files, 3347 +, 758 - | yes |
| mr-moqui | `051c253b7` | 2026-12-16T18:28 | A screen's tools are told again by a press when the conversation lost them, and a page's path reads the same from its binding | path | 9 files, 190 +, 27 - | yes |
| mr-moqui | `fe7255dc6` | 2026-12-16T18:25 | Docs: a withheld reach ends systemAdmin() for the session; the two framework permissions need a seed load (Big-Reviews1 1.5, 2.2, review) | permissions, session | 3 files, 10 +, 2 - | yes |
| mr-moqui | `d0507a737` | 2026-12-16T18:22 | GIT_REPOSITORY_ADMIN is sealed, seeded on every load and asked by the framework's mirror checks (Big-Reviews1 2.2, review) | sealed | 7 files, 44 +, 14 - | yes |
| mr-moqui | `50fee452a` | 2026-12-16T18:22 | Assist: a permission turned off is not held by Mantle's has() either (Big-Reviews1 1.5) | permission | 1 file, 2 +, 2 - | yes |
| mr-moqui | `bbfc86abe` | 2026-12-16T18:13 | An extender's session works in its worktree, never in the main tree in its place | session | 9 files, 235 +, 103 - | yes |
| mr-moqui | `1c32b4fc1` | 2026-12-16T18:10 | The search of screens' tools: screens that refuse the user take no place, and find_tools waits for no first look at the screens | refuse | 6 files, 65 +, 16 - | yes |
| mr-moqui | `00bb31432` | 2026-12-16T17:43 | Screen tools: a refusal of a screen above stands for a tool, and a leave for a document is ended by a POST alone | refusal | 3 files, 42 + | yes |
| mr-moqui | `d7ef28274` | 2026-12-16T17:37 | run_specs tests the session's own tree, in a container | session | 28 files, 1936 +, 527 - | yes |
| mr-moqui | `60a5822a0` | 2026-12-16T17:36 | Docs: isPermittedOwn's type says it asks with authorization required; authorize_own says it does not | authorization | 3 files, 14 +, 2 - | yes |
| mr-moqui | `668853865` | 2026-12-16T17:36 | moqui lint --scripts reads a localized refusal, and holds the dev components to the framework's rules | refusal | 5 files, 43 +, 10 - | yes |
| mr-moqui | `2f2874785` | 2026-12-16T17:36 | The Rust readiness providers refuse a caller without the permission with a 403, not a 500 (Big-Reviews1 2.5) | permission, refuse | 5 files, 50 +, 6 - | yes |
| mr-moqui | `c8c8e350d` | 2026-12-16T17:25 | Merge origin/master: guards' refusals stand, GET transitions are read-only, view-once files post (Big-Reviews1) | guards, origin, refusals | 36 files, 943 +, 79 - | yes |
| mr-moqui | `89b8ff394` | 2026-12-16T17:12 | moqui lint --scripts: find maps that drop a key, and refusals thrown as faults (Big-Reviews1 2.8, 2.5) | refusals | 12 files, 1970 +, 4 - | yes |
| mr-moqui | `06ad27032` | 2026-12-16T17:12 | The framework's refusals for a caller without the right are 403s, not 500 faults (Big-Reviews1 2.5) | refusals | 9 files, 84 +, 25 - | yes |
| mr-moqui | `ff6be2e03` | 2026-12-16T17:12 | isPermittedOwn asks the user's own grant with authorization required, also where a caller disabled it (Big-Reviews1 2.4) | authorization | 9 files, 132 +, 31 - | yes |
| mr-moqui | `2fcab1c7d` | 2026-12-16T17:09 | find_tools and discover name the tools of other screens, with the path to go to | path | 7 files, 353 +, 22 - | yes |
| mr-moqui | `f72ecf915` | 2026-12-16T17:09 | An agent is told of a screen's tools when it comes to the screen: the block once, a line after, again after a compaction | block | 18 files, 1238 +, 63 - | yes |
| mr-moqui | `43205f536` | 2026-12-16T16:53 | Host test of telemetry in Postgres: the template is built before its early line, so a run that has to build it does not lose the line | host | 2 files, 7 + | yes |
| mr-moqui | `6dde03edb` | 2026-12-16T16:37 | Bundled screens: the apps' precompiled Chat posts a view-once photo's file with the session token (Big-Reviews1 1.9) | session, token | 1 file, 5 +, 2 - | yes |
| mr-moqui | `49ae6716b` | 2026-12-16T16:36 | The path's error mark counts adds, so a clearErrors cannot hide a refusal behind an error held before the path | path, refusal | 4 files, 72 +, 14 - | yes |
| mr-moqui | `d45ea4f1b` | 2026-12-16T16:36 | A view-once photo's file is a POST with the session token, not a read-only GET | session, token | 3 files, 21 +, 11 - | yes |
| mr-moqui | `de788e9a0` | 2026-12-16T16:36 | Only an error the path's own always-actions or pre-actions add stops it; a failed login keeps answering 401 | login, path | 5 files, 69 +, 16 - | yes |
| mr-moqui | `493589ea1` | 2026-12-16T16:36 | ec.user.isPermissionWithheld: whether the session's user turned a permission off for agents | permission, permissionwithheld, session | 5 files, 40 + | yes |
| mr-moqui | `769b3006b` | 2026-12-16T16:36 | DocumentExport.json refuses a report document no group of the user reads, unless the user may use Tools | refuses | 2 files, 17 +, 2 - | yes |
| mr-moqui | `a23c21f73` | 2026-12-16T16:36 | A success message is not written beside an error, and return error="true" with no message refuses | refuses | 6 files, 182 +, 9 - | yes |
| mr-moqui | `33a15f978` | 2026-12-16T16:36 | A GET transition is read-only, and the lint refuses a read-only write and an anchor to a write | refuses | 13 files, 241 +, 33 - | yes |
| mr-moqui | `eef50202b` | 2026-12-16T16:36 | A guard's refusal in always-actions stands: no screen actions run after it, and ignore-error takes back only its own errors | guard, refusal | 7 files, 215 +, 17 - | yes |
| mr-moqui | `e42265627` | 2026-12-16T14:50 | Match terminal test prerequisites and gate Unix symlink cases in host tests | host | 4 files, 15 +, 3 - | yes |
| mr-moqui | `f62891bfe` | 2026-12-16T15:23 | Screen tools: the screen's guards see what a call gives, and a tool is held until its commit | guards | 23 files, 759 +, 217 - | yes |
| mr-moqui | `38cdf2973` | 2026-12-16T15:01 | Container runs shared by Run locally and agents: the tree, the limits, the line and the cleanup | limits | 25 files, 3722 +, 556 - | yes |
| mr-moqui | `ed048aa09` | 2026-12-16T14:57 | Merge remote-tracking branch 'origin/master' | origin | 4 files, 326 +, 78 - | yes |
| mr-moqui | `bc6e3d285` | 2026-12-16T13:52 | Tracing volume: sample roots and bound what a failed or slow trace keeps | bound | 8 files, 922 +, 24 - | yes |
| mr-moqui | `d20cac140` | 2026-12-16T14:49 | Stored text in the framework's qvt screens is text: an inbox status and an entity's doc text, and a trace's or a rule's text mode unescaped (Big-Reviews1 1.16) | escaped | 6 files, 9 +, 6 - | yes |
| mr-moqui | `0240953ee` | 2026-12-16T14:49 | Stored text in a qvt page is text: encodeHtml and the .html.fancy escape write { as a character reference | escape | 17 files, 119 +, 40 - | yes |
| mr-moqui | `aec12059b` | 2026-12-16T14:31 | A killed client test run takes its browsers with it | killed | 1 file, 118 +, 7 - | yes |
| mr-moqui | `af4ce85fd` | 2026-12-16T14:00 | A change of an open document is an effect the fence refuses, and a fence for a tool of one document | refuses | 16 files, 461 +, 23 - | yes |
| mr-moqui | `038c9714f` | 2026-12-16T13:58 | The new-device notice does not take a sign-in the server made as a known client | sign-in | 2 files, 32 +, 7 - | yes |
| mr-moqui | `d21d0f6a4` | 2026-12-16T13:42 | A qvt load or an m-form answer goes where its JSON says only when it is application/json, and a redirect only to a followable link | redirect | 7 files, 117 +, 15 - | yes |
| mr-moqui | `12415c267` | 2026-12-16T12:29 | The data model review archived; its scripts to scripts/data-model, the import evidence's fixtures to the host's tests | host | 183 files, 478 +, 373 - | yes |
| mr-moqui | `2f2e64041` | 2026-12-16T11:35 | Merge remote-tracking branch 'origin/master' | origin | 44 files, 471 +, 214 - | yes |
| mr-moqui | `ac7990015` | 2026-12-16T11:03 | Merge origin/master: Assist-Upgrades and Qwen4's vision | origin | 376 files, 24251 +, 1566 - | yes |
| mr-moqui | `5dd863378` | 2026-12-16T09:43 | Built-in engine: a stopped call's session is always let go, and a small image does not tell how long a large one takes | session | 3 files, 36 +, 6 - | yes |
| mr-moqui | `b4e396054` | 2026-12-16T07:44 | Merge assist-vision-f1: reading an image is bounded in memory, and a tower is checked against its body | bounded | 16 files, 1240 +, 104 - | yes |
| mr-moqui | `c7c96261d` | 2026-12-16T07:32 | Qwen4 vision: reading an image is bounded in memory, for one and for all at once | bounded | 10 files, 767 +, 37 - | yes |
| mr-moqui | `aa99f4acf` | 2026-12-16T05:59 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 26 + | yes |
| mr-moqui | `b25de486f` | 2026-12-16T05:56 | Merge origin/master: the data model review's renamed keys and fields, companions and import | origin | 705 files, 22448 +, 5928 - | yes |
| mr-moqui | `7ce47e4c9` | 2026-12-16T05:31 | Merge origin/master: the first pass of the threat model | origin | 1 file, 250 + | yes |
| mr-moqui | `9b8808d86` | 2026-12-16T05:23 | The import passes a real Java rehearsal: own seed rows looked up per target, deferred references, held prices and the audit's reads | audit | 21 files, 1029 +, 144 - | yes |
| mr-moqui | `5240bf931` | 2026-12-16T03:09 | Import Java's unchanged tables, login history and agent skills, with the source's password hash type | login, password | 24 files, 4856 +, 140 - | yes |
| mr-moqui | `bf45e962e` | 2026-12-16T01:26 | Merge remote-tracking branch 'origin/master' | origin | 34 files, 2044 +, 58 - | yes |
| mr-moqui | `4173a9301` | 2026-12-16T01:15 | A protected read finds its relying record under the caller's authorization, and scripts reach readObservedContent | authorization, protected | 2 files, 34 +, 8 - | yes |
| mr-moqui | `ab3c2fdab` | 2026-12-16T01:15 | What only reads changes nothing outside the database: a service says what it does there, and the read fence refuses it | refuses | 65 files, 724 +, 165 - | yes |
| mr-moqui | `c65667266` | 2026-12-16T01:14 | What an act of Assist's loads is fenced on the server, and more of what may hear an act refuses it | refuses | 9 files, 283 +, 109 - | yes |
| mr-moqui | `f8f67be47` | 2026-12-16T00:05 | Speech: the test of an endless answer takes either limit that cuts it off | limit | 1 file, 5 +, 1 deletion(-) | yes |
| mr-moqui | `e04954fea` | 2026-12-15T23:12 | A sign-in's history row is written once its transaction ended, so it finds the Visit the sign-in started | sign-in | 3 files, 65 +, 7 - | yes |
| mr-moqui | `5b86e2e3e` | 2026-12-15T23:12 | A web session that takes a picture of a page as its user: it only reads, holds what agents may, and ends by itself | session | 9 files, 259 +, 18 - | yes |
| mr-moqui | `b470328bd` | 2026-12-15T23:05 | Auto-approve: any model may judge, and how it did in our test is said and never blocks | blocks | 36 files, 1071 +, 395 - | yes |
| mr-moqui | `ba09ffb3f` | 2026-12-15T22:47 | Plans: Assist-Upgrades, a judge's test results inform and never block | block | 1 file, 6 +, 2 - | yes |
| mr-moqui | `3dfb02a44` | 2026-12-15T22:32 | Framework names and running state: companions, the retried-row fields, tokens, shares, disabled, hashes and JSON (data model review, batch 2C) | tokens | 364 files, 3789 +, 2012 - | yes |
| mr-moqui | `c71e31be0` | 2026-12-15T22:30 | Merge origin/master: Auto-approve, Assist's page view, and secrets kept from AI | origin, secrets | 175 files, 24030 +, 572 - | yes |
| mr-moqui | `c456167b4` | 2026-12-15T22:22 | Import Java's identifications, order recurrences and campaign organizations to their new shapes | organization | 25 files, 718 +, 37 - | yes |
| mr-moqui | `f0c06a076` | 2026-12-15T21:11 | Assist's page, from the review: what cannot be told to be safe is left out, and never an old screen under a new path | path | 14 files, 612 +, 117 - | yes |
| mr-moqui | `5a5878772` | 2026-12-15T21:11 | Secrets a screen shows once are kept from AI, in the browser and in an agent's render | secrets | 18 files, 120 +, 25 - | yes |
| mr-moqui | `794a4cc71` | 2026-12-15T21:00 | Auto-approve, from the review: rules by the act, the act shown whole, and only the user's own words and sign-in | sign-in | 26 files, 1570 +, 446 - | yes |
| mr-moqui | `f4ee72fb6` | 2026-12-15T20:48 | Import Java's order decisions, budget reviews and refused contacts into the approval model and consent | refused | 24 files, 1333 +, 28 - | yes |
| mr-moqui | `2a3aa4bf7` | 2026-12-15T20:24 | Auto-approve: its host test builds only with the development tools, as Plan's does | host | 1 file, 1 insertion(+) | yes |
| mr-moqui | `da3232dcf` | 2026-12-15T19:00 | Merge remote-tracking branch 'origin/master' | origin | 141 files, 4373 +, 1538 - | yes |
| mr-moqui | `cfabc26c5` | 2026-12-15T18:48 | Merge origin/master: Assist modes, plans and images | origin | 196 files, 14583 +, 710 - | yes |
| mr-moqui | `ae8434873` | 2026-12-15T18:22 | Framework model: settings as preferences, report and mail extensions, sequenced path and policy ids, one call consent, email rule rows, the LLM quota lock, and agent-code's unbuilt entities in the design (data model review, batch 1A) | path | 123 files, 3583 +, 1520 - | yes |
| mr-moqui | `383365fc2` | 2026-12-15T18:04 | Assist images, from the review: a model gets an image with the same bytes in every call, or without the reasoning bound to it | bound | 16 files, 731 +, 156 - | yes |
| mr-moqui | `c93c9090e` | 2026-12-15T16:26 | Assist: in Plan every write is refused, and the model is told its mode at the end of the history | refused | 37 files, 1544 +, 27 - | yes |
| mr-moqui | `e21fd6eed` | 2026-12-15T15:10 | Tool lines, from their review: secrets in JSON, addresses and quoted values are taken out, and a failed setup is not passed | secrets | 7 files, 156 +, 37 - | yes |
| mr-moqui | `46e836366` | 2026-12-15T13:50 | Test: the acceptance models location's absolute path is absolute on Windows too | path | 1 file, 4 +, 2 - | yes |
| mr-moqui | `864527381` | 2026-12-15T13:49 | Merge pull request #302: a theme fragment is read across the character tokens a carriage return splits | tokens | 2 files, 54 +, 6 - | yes |
| mr-moqui | `125d05abd` | 2026-12-15T13:31 | LLM quota: the error says which limit and where it is set, and a refused call leaves the conversation usable | limit, refused | 13 files, 336 +, 52 - | yes |
| mr-moqui | `62f975220` | 2026-12-15T12:03 | Seal: an outside instance@purpose does not lower a production instance | seal | 7 files, 127 +, 19 - | yes |
| mr-moqui | `36136ce6b` | 2026-12-15T10:45 | Terminal agent mode: tree rows by path, find in an editor's text, do never writes in it | path | 10 files, 671 +, 11 - | yes |
| mr-moqui | `8f4ff59f3` | 2026-12-14T16:37 | Merge remote-tracking branch 'origin/master' | origin | 7 files, 1346 + | yes |
| mr-moqui | `d6ea1d05d` | 2026-12-14T16:26 | Let the audit rehearsal's operator raise the sequences | audit | 1 file, 5 +, 2 - | yes |
| mr-moqui | `3bd74d54f` | 2026-12-14T16:26 | Put a supplied slot file at the application's own path, in one transaction | path | 4 files, 180 +, 55 - | yes |
| mr-moqui | `5fdb85695` | 2026-12-14T16:26 | Refuse an import source that is not in UTC, and keep old history off new records | refuse | 21 files, 912 +, 106 - | yes |
| mr-moqui | `9458587c2` | 2026-12-14T16:26 | Give Java's audit history the new keys of its records | audit | 16 files, 1304 +, 47 - | yes |
| mr-moqui | `a5ee8a15d` | 2026-12-14T14:25 | Merge remote-tracking branch 'origin/master' | origin | 15 files, 113 +, 43 - | yes |
| mr-moqui | `4cd46f474` | 2026-12-14T10:53 | Record what is left of Steps 4 to 6, and expect a rule's write to roll back with a refused update | refused | 2 files, 25 +, 2 - | yes |
| mr-moqui | `f448bb171` | 2026-12-14T08:30 | Compare the stamp an ordinary import-scope update gives with the stored one, not a raw integer | scope | 1 file, 2 +, 4 - | yes |
| mr-moqui | `5bf66d1c4` | 2026-12-14T08:22 | Report an imported request whose named store, facility or project has no internal owner | owner | 2 files, 18 +, 2 - | yes |
| mr-moqui | `0df2f8717` | 2026-12-14T08:09 | Read an imported file's observed bytes for display, and document the protected-content members | protected | 6 files, 46 +, 3 - | yes |
| mr-moqui | `9061925af` | 2026-12-14T07:53 | Let a view member be filtered through another member's organization record | organization | 5 files, 124 +, 12 - | yes |
| mr-moqui | `d24dbae3c` | 2026-12-14T06:16 | Handle protected message attachments in Inbox and retire the maintenance timestamp key | protected | 4 files, 3 +, 2 - | yes |
| mr-moqui | `0c6abecb6` | 2026-12-14T05:48 | Bind protected bytes to relying actions and import Java record attachments by full source key | protected | 24 files, 865 +, 19 - | yes |
| mr-moqui | `7e8f6f1dc` | 2026-12-14T05:33 | Reconstruct seller orders and route historical shipments and applications by their original lines | original | 11 files, 1486 +, 5 - | yes |
| mr-moqui | `9214e1164` | 2026-12-14T04:58 | Project Java invoices into shared lifecycles and evidenced organization books | organization | 13 files, 552 +, 44 - | yes |
| mr-moqui | `9921438ee` | 2026-12-14T04:35 | Resolve transaction owners from frozen Java roles, periods and stock evidence | owners | 11 files, 806 +, 6 - | yes |
| mr-moqui | `3220646be` | 2026-12-14T04:11 | Map Java store policy periods and verify interrupted import against clean targets | verify | 10 files, 60 +, 19 - | yes |
| mr-moqui | `45772d63c` | 2026-12-14T03:48 | Map historical business roles and verify repeated assignments across restarts | verify | 10 files, 154 +, 15 - | yes |
| mr-moqui | `d9b99669d` | 2026-12-14T03:26 | Import work and asset histories and verify recovery on clean PostgreSQL targets | verify | 10 files, 637 +, 11 - | yes |
| mr-moqui | `9d490ee37` | 2026-12-14T02:31 | Map party contact periods and hold unverified solicitation grants for review | verified | 7 files, 85 +, 2 - | yes |
| mr-moqui | `b9100c5d2` | 2026-12-14T02:22 | Identify communication grants by period and recheck current access under lock | access | 30 files, 353 +, 150 - | yes |
| mr-moqui | `d1ba995de` | 2026-12-14T02:13 | Give event histories and screen redirects stable keys and preserve their Java identities | redirects | 30 files, 503 +, 78 - | yes |
| mr-moqui | `e90116f02` | 2026-12-14T02:07 | Reconcile overlapping Java grants and preserve each original audit key | audit, original | 11 files, 666 +, 11 - | yes |
| mr-moqui | `8a6ed86f9` | 2026-12-14T01:22 | Lock grant periods in one order and resolve an old-key period in the administration path | path | 17 files, 155 +, 19 - | yes |
| mr-moqui | `6e18c5f10` | 2026-12-14T01:21 | Keep the written version on a value and guard reloads, null stamps and status flows | guard | 13 files, 544 +, 87 - | yes |
| mr-moqui | `e73df5aed` | 2026-12-14T14:33 | Read a theme fragment across the character tokens a carriage return splits. | tokens | 2 files, 54 +, 6 - | yes |
| mr-moqui | `71cc0bad3` | 2026-12-13T22:10 | Allow bounded tile reads for Overture address and place layers | bounded | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `4c56e1da3` | 2026-12-13T20:42 | Allow bounded reads of public Overture base and transportation tile archives | bounded | 1 file, 11 +, 6 - | yes |
| mr-moqui | `2fdcdecdb` | 2026-12-13T20:59 | Give grant periods stable identities and verify the Java snapshot across a clean restart | verify | 115 files, 3619 +, 594 - | yes |
| mr-moqui | `de2a3a295` | 2026-12-13T20:49 | Isolate receipt authorization and keep replay writes inside the caller transaction | authorization | 2 files, 36 +, 7 - | yes |
| mr-moqui | `caf14d5e5` | 2026-12-13T19:27 | Check model compatibility and protect versioned writes and history | protect | 131 files, 4632 +, 373 - | yes |
| mr-moqui | `b9df4fcfe` | 2026-12-13T17:19 | Allow the Android shell to read public Overture catalogs and bounded Parquet ranges | bounded | 5 files, 45 + | yes |
| mr-moqui | `64684ae50` | 2026-12-13T16:45 | Merge origin/master: ongoing location shares, data model decisions | origin | 44 files, 3864 +, 1233 - | yes |
| mr-moqui | `46890ca40` | 2026-12-13T14:43 | candle at the fork's picks/batch-arm 01919069: half-precision matmuls widen a block at a time | block | 7 files, 19 +, 19 - | yes |
| mr-moqui | `58cfad663` | 2026-12-13T01:30 | Entity Export's zip is written again; no unknown permission feature; an aborted load is not a warning | permission | 4 files, 14 +, 5 - | yes |
| mr-moqui | `175e8a63f` | 2026-12-12T19:57 | Merge remote-tracking branch 'origin/master' | origin | 66 files, 566 +, 231 - | yes |
| mr-moqui | `df8a0d280` | 2026-12-12T19:49 | moqui-ml: the chat timings measure a prompt to its first token | token | 1 file, 3 +, 1 deletion(-) | yes |
| mr-moqui | `9ad92b671` | 2026-12-12T18:40 | Merge remote-tracking branch 'origin/master' into HEAD | origin | 3246 files, 531522 +, 19724 - | yes |
| mr-moqui | `79cee8f4e` | 2026-12-12T19:34 | Merge remote-tracking branch 'origin/master' | origin | 75 files, 1394 +, 288 - | yes |
| mr-moqui | `ad240373e` | 2026-12-12T18:26 | Merge remote-tracking branch 'origin/master' | origin | 32 files, 1002 +, 139 - | yes |
| mr-moqui | `1fa3b31cd` | 2026-12-12T17:34 | Merge remote-tracking branch 'origin/master' | origin | 55 files, 798 +, 513 - | yes |
| mr-moqui | `715d6b510` | 2026-12-12T17:20 | One block list for chat and XMPP | block | 10 files, 275 +, 42 - | yes |
| mr-moqui | `588a8c79e` | 2026-12-12T17:20 | TerminalSession's thread fields defined once; an extension that retypes a field is said | session | 2 files, 10 +, 10 - | yes |
| mr-moqui | `d0232face` | 2026-12-12T17:20 | UserLoginHistory keyed by an id of its own | login | 5 files, 19 +, 47 - | yes |
| mr-moqui | `84be3fe84` | 2026-12-12T17:20 | The audit log logs deletes, and the rows of one write share a change id | audit | 7 files, 244 +, 21 - | yes |
| mr-moqui | `1d61620b8` | 2026-12-12T17:04 | moq: archive --ml-helper-downloads; release-test refuses without glslc | refuses | 5 files, 382 +, 20 - | yes |
| mr-moqui | `737da0a8c` | 2026-12-12T16:31 | moq: glslc checked for GL_EXT_bfloat16 before the helper's build; archive refuses a helper without Vulkan | refuses | 7 files, 167 +, 76 - | yes |
| mr-moqui | `d40cfddca` | 2026-12-12T16:26 | ML helper link: a protocol-4 helper that never says it is ready is killed; moqui models reads the probe record | killed | 4 files, 223 +, 11 - | yes |
| mr-moqui | `b18637a85` | 2026-12-12T15:50 | Merge remote-tracking branch 'origin/master' | origin | 4 files, 27 +, 10 - | yes |
| mr-moqui | `953cda41b` | 2026-12-12T15:44 | moqui-ml: the Vulkan decode attention checks candle's limits before copying the queries | limits | 1 file, 3 +, 1 deletion(-) | yes |
| mr-moqui | `112f315f5` | 2026-12-12T15:10 | Columns too short for what they hold: a deployment's fetch token hash, a dataset's added fields and conditions | token | 3 files, 20 +, 3 - | yes |
| mr-moqui | `709c65465` | 2026-12-12T14:42 | Merge origin/master: a shared opening for one user's Qwen4 conversations, review faults T5 T8 T9 S1 | origin | 27 files, 848 +, 201 - | yes |
| mr-moqui | `99e1ba559` | 2026-12-12T14:37 | Reasoning levels: an unknown effort refused, a level's options under the body's own, the gateway's local chat too | refused | 7 files, 146 +, 48 - | yes |
| mr-moqui | `c04e55e9b` | 2026-12-12T14:33 | Merge Q3: a call's prompt run a piece at each batched step, beside the others' tokens (plans/Qwen4-Local.md §6) | tokens | 14 files, 768 +, 76 - | yes |
| mr-moqui | `beeccd347` | 2026-12-12T14:32 | Qwen4: no token accepted before a queued prompt runs; the prompt-in-pieces test checks the rows beside a piece | token | 3 files, 117 +, 11 - | yes |
| mr-moqui | `e47c624fc` | 2026-12-12T14:22 | Merge remote-tracking branch 'origin/master' | origin | 112 files, 8457 +, 1072 - | yes |
| mr-moqui | `4a1ddb2ae` | 2026-12-12T14:20 | moqui-ml: attention's general path scales the queries in f32, and floors only where a row can be masked whole | path | 1 file, 9 +, 3 - | yes |
| mr-moqui | `938ae1169` | 2026-12-12T14:11 | Merge remote-tracking branch 'origin/master' | origin | 94 files, 8014 +, 900 - | yes |
| mr-moqui | `0897562ea` | 2026-12-12T14:10 | A model script asks onToken() without a token whether a call goes on | token | 4 files, 74 +, 12 - | yes |
| mr-moqui | `ae7a4e533` | 2026-12-12T14:10 | Qwen4 contexts run a queued prompt a piece a step, beside the others' tokens | tokens | 6 files, 332 +, 35 - | yes |
| mr-moqui | `89c3d095e` | 2026-12-12T14:06 | Standalone helper scripts: a private group must hold the user, NIS compat refused, statfs magics as u32 | private, refused | 5 files, 85 +, 34 - | yes |
| mr-moqui | `1a9b56d75` | 2026-12-12T14:04 | Data model review: the first round of fixed faults recorded; the brief names the Java checkout without an old path | path | 2 files, 17 +, 17 - | yes |
| mr-moqui | `45ddda9f5` | 2026-12-12T13:58 | Standalone helper scripts: pins fail closed by the root as named, a private group by its members, locks checked | private | 6 files, 310 +, 52 - | yes |
| mr-moqui | `39616b156` | 2026-12-12T12:52 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 5 + | yes |
| mr-moqui | `bbb99a9b3` | 2026-12-12T12:39 | Merge remote-tracking branch 'origin/master' | origin | 30 files, 2326 +, 126 - | yes |
| mr-moqui | `8bc5fb5f2` | 2026-12-12T12:27 | Merge remote-tracking branch 'origin/master' | origin | 26 files, 1304 +, 806 - | yes |
| mr-moqui | `fe8c5bcfe` | 2026-12-12T12:25 | Ml-Helper: the serve mode's group caps and what they still do not bound | bound | 1 file, 23 +, 14 - | yes |
| mr-moqui | `2f64f7b4a` | 2026-12-12T12:25 | moqui-ml-helper serve: a group's cap bounds a keyed group too, at most half the pool | bounds | 3 files, 59 +, 20 - | yes |
| mr-moqui | `8e0d5c579` | 2026-12-12T12:24 | Merge remote-tracking branch 'origin/master' | origin | 3 files, 518 +, 458 - | yes |
| mr-moqui | `4be5f9d56` | 2026-12-12T12:20 | ML engine: candle's Vulkan in what a build has, and the engine a Vulkan session runs on | session | 8 files, 76 +, 23 - | yes |
| mr-moqui | `07ae39b1d` | 2026-12-12T12:17 | Ml-Helper: the serve mode's share of the pool, its real bound, and how streams end | bound | 1 file, 17 +, 12 - | yes |
| mr-moqui | `07e8396f5` | 2026-12-12T11:44 | Ml-Helper: the serve mode's connections, no-key checks, limits and confinement as reviewed | limits | 2 files, 32 +, 14 - | yes |
| mr-moqui | `22c98f26f` | 2026-12-12T11:25 | moqui-ml-helper serve: a chunked body past the limit is refused too | limit, refused | 1 file, 8 + | yes |
| mr-moqui | `ed8d87af0` | 2026-12-12T11:18 | Ml-Helper: the serve mode's routes, keys, TLS, limits and sandbox | limits, sandbox, tls | 3 files, 71 +, 6 - | yes |
| mr-moqui | `6a866e0a8` | 2026-12-12T11:04 | Merge remote-tracking branch 'origin/master' | origin | 16 files, 8028 + | yes |
| mr-moqui | `6ba103b8b` | 2026-12-12T10:57 | moqui-ml-api: NaN rerank scores keep the request's order, embeddings bounded before any copy, the tree check catches any moqui crate | bounded | 4 files, 21 +, 5 - | yes |
| mr-moqui | `0c5029f87` | 2026-12-12T10:53 | Docs: a refused files location, the admin's directory, protocol version 3 | refused | 3 files, 49 +, 29 - | yes |
| mr-moqui | `d2f6751ea` | 2026-12-12T10:53 | Files location review: a refused one leaves no files, the admin's directory kept | refused | 19 files, 814 +, 232 - | yes |
| mr-moqui | `4a72c8047` | 2026-12-12T10:50 | moqui-ml-api: read_transcription checks its own fields, and bounds the prompt | bounds | 2 files, 41 +, 17 - | yes |
| mr-moqui | `6e761b7f8` | 2026-12-12T10:50 | moqui-ml-api: embeddings size bounds the built-in engine's alone, token lists counted | bounds, token | 4 files, 83 +, 41 - | yes |
| mr-moqui | `ffd03ca2f` | 2026-12-12T10:40 | moqui-ml-api: rerank's query bounded on its own, its scores checked and made finite | bounded | 2 files, 69 +, 19 - | yes |
| mr-moqui | `6b7454405` | 2026-12-12T10:40 | moqui-ml-api: bounds no caller can skip, embeddings inputs bounded, neutral wording | bounded, bounds | 8 files, 149 +, 61 - | yes |
| mr-moqui | `052954291` | 2026-12-12T10:23 | Merge remote-tracking branch 'origin/master' | origin | 14 files, 282 +, 53 - | yes |
| mr-moqui | `7a8248698` | 2026-12-12T04:41 | Merge remote-tracking branch 'origin/master' | origin | 11 files, 128 +, 14 - | yes |
| mr-moqui | `fad2ac64e` | 2026-12-12T04:30 | Account screens: a factor by text is offered when the system can text, and the current session is always in its list | session | 6 files, 44 +, 7 - | yes |
| mr-moqui | `5560df537` | 2026-12-12T02:00 | Qwen4: the sampled path's top-k on the GPU, two drafts 120 to 143 tok/s and 143 to 171 (plans/Qwen4-Local.md S4) | path | 8 files, 263 +, 44 - | yes |
| mr-moqui | `170def6c2` | 2026-12-12T01:51 | A refusal an entity ECA rule throws reaches the caller as thrown, its kind with it; the rule is named in the log only | refusal | 3 files, 62 +, 4 - | yes |
| mr-moqui | `481d4040a` | 2026-12-11T18:45 | A link to a transition that answers no screen is the browser's, refused choices say why, wiki paths encode spaces for a URL, and the terminal edits click-to-edit rows | refused | 40 files, 317 +, 77 - | yes |
| mr-moqui | `5b78fe5d2` | 2026-12-11T10:14 | candle fork: Q8_0 back on the x86 repack path with Q8_0 activations (plans/Qwen4-Local.md S3 step 4) | path | 5 files, 25 +, 9 - | yes |
| mr-moqui | `805e86b6a` | 2026-12-11T10:06 | TUI: a dashboard opens its sections only when it has one; the palette's key row says it takes a path | path | 2 files, 8 +, 2 - | yes |
| mr-moqui | `062ba009a` | 2026-12-11T09:41 | TUI: dashboard cards from a section-iterate flow in rows, cards are named by title, a typed path goes once | path | 6 files, 100 +, 11 - | yes |
| mr-moqui | `ac4de8cfd` | 2026-12-11T08:45 | Plans: Qwen4-Local S3 step 3 measured (CUDA graphs would recover about 1.6 ms a token) and the floors for this split | token | 1 file, 15 +, 1 deletion(-) | yes |
| mr-moqui | `d3790c286` | 2026-12-11T08:03 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 9 +, 3 - | yes |
| mr-moqui | `9f92c00ce` | 2026-12-11T06:15 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 1 insertion(+) | yes |
| mr-moqui | `f4ed9c7d3` | 2026-12-11T06:11 | Merge remote-tracking branch 'origin/master' | origin | 17 files, 311 +, 62 - | yes |
| mr-moqui | `ab97068b9` | 2026-12-11T04:50 | MCP prompts: bounded filling, no learned skills, read again on get (MP1 review) | bounded | 5 files, 155 +, 67 - | yes |
| mr-moqui | `5952bcf6c` | 2026-12-11T00:51 | Remote members: a reply past the turn's cap is refused before it is counted | refused | 1 file, 5 +, 2 - | yes |
| mr-moqui | `60b6867b9` | 2026-12-10T23:30 | MCP OAuth: a grant write that fails ends the token made for it | token | 1 file, 4 +, 1 deletion(-) | yes |
| mr-moqui | `d8ff7c124` | 2026-12-10T23:17 | MCP OAuth consent: a stale sign-in can confirm, and the second review's fixes | sign-in | 9 files, 488 +, 80 - | yes |
| mr-moqui | `d17605ee7` | 2026-12-10T23:02 | MCP OAuth: the review's fixes to revocation, refresh, redirects and consent | redirects | 20 files, 977 +, 210 - | yes |
| mr-moqui | `2826a1976` | 2026-12-10T22:25 | Presenter: an MCP client's hold on a presenter session, the host's side | host, session | 5 files, 588 +, 6 - | yes |
| mr-moqui | `4ec5576f3` | 2026-12-10T21:02 | Merge remote-tracking branch 'origin/master' | origin | 28 files, 1437 +, 66 - | yes |
| mr-moqui | `040d49aa2` | 2026-12-10T20:42 | Merge remote-tracking branch 'origin/master' | origin | 43 files, 630 +, 84 - | yes |
| mr-moqui | `d6faabe3c` | 2026-12-10T18:55 | Merge remote-tracking branch 'origin/master' | origin | 2 files, 5 +, 3 - | yes |
| mr-moqui | `75fb13615` | 2026-12-10T17:47 | Merge remote-tracking branch 'origin/master' | origin | 8 files, 160 +, 15 - | yes |
| mr-moqui | `c92d4aae2` | 2026-12-10T16:51 | Merge remote-tracking branch 'origin/master' | origin | 4 files, 111 +, 22 - | yes |
| mr-moqui | `a11b2ea36` | 2026-12-10T16:33 | Dev AIDE commits: the signed-in user is the author only on a shared dev server | signed | 3 files, 108 +, 22 - | yes |
| mr-moqui | `71288e074` | 2026-12-10T14:45 | Merge remote-tracking branch 'origin/master' | origin | 13 files, 435 +, 15 - | yes |
| mr-moqui | `41b75422c` | 2026-12-10T14:03 | Agent Code socket: a permission check that fails is a server error (1011), not a refusal | permission, refusal | 2 files, 23 +, 6 - | yes |
| mr-moqui | `7c619c95d` | 2026-12-10T12:56 | Merge remote-tracking branch 'origin/master' | origin | 61 files, 1556 +, 89 - | yes |
| mr-moqui | `189cbf48a` | 2026-12-10T12:29 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 6 +, 3 - | yes |
| mr-moqui | `5145b9f48` | 2026-12-10T12:07 | Merge remote-tracking branch 'origin/master' | origin | 73 files, 6532 +, 217 - | yes |
| mr-moqui | `12eb07b4d` | 2026-12-10T11:26 | Merge remote-tracking branch 'origin/master' | origin | 10 files, 30 +, 24 - | yes |
| mr-moqui | `41afc6c70` | 2026-12-10T10:51 | Merge remote-tracking branch 'origin/master' | origin | 16 files, 200 +, 84 - | yes |
| mr-moqui | `9a27c3560` | 2026-12-10T10:51 | Dependency updates for the release audit's advisories: lettre 0.11.26, p521 0.14.1, serde_json 1.0.157, and the yanked ecdsa, pin-project-lite and serde 1.0.229 crates | audit | 3 files, 61 +, 58 - | yes |
| mr-moqui | `53a8ef5fe` | 2026-12-10T10:40 | Merge remote-tracking branch 'origin/master' | origin | 39 files, 6130 +, 35 - | yes |
| mr-moqui | `b9bb57259` | 2026-12-10T09:42 | Release tools: ./moq release-audit, release-test, release-version and release-tag | audit | 38 files, 6111 +, 34 - | yes |
| mr-moqui | `695717b8e` | 2026-12-10T09:22 | dev-aide agent tasks: two wording checks that refused right answers | refused | 1 file, 4 +, 3 - | yes |
| mr-moqui | `d113ced86` | 2026-12-10T08:06 | Merge remote-tracking branch 'origin/master' | origin | 137 files, 922 +, 543 - | yes |
| mr-moqui | `cf29295f0` | 2026-12-10T08:04 | moqui-ml on candle's Metal: empty tensors and i32 through the host as on CUDA, a real copy, a contiguous convolution kernel, no f64; Metal's working set checked | host | 17 files, 336 +, 148 - | yes |
| mr-moqui | `cdf428c4a` | 2026-12-10T04:26 | MR-Upgrade-Framework archived: F1 to F5 and F7, rounds 2 and 3 built; its leftovers in Future-Plans (the qvt web client, the terminal client), its known limits in its status | limits | 41 files, 103 +, 73 - | yes |
| mr-moqui | `110df9b70` | 2026-12-10T04:10 | Merge ML-Helper H-7: each session on its device's engine (ml@engine auto), the 1.7B Qwen3 speech models as the families' GPU variants with keeps_up_on, protocol 2, CUDA in PCI order in the helper | session | 55 files, 1883 +, 327 - | yes |
| mr-moqui | `e9d79e1be` | 2026-12-10T03:49 | Recent records: no transaction held by a listing, a cut-short check kept, the organization in the key, the transition tested | organization | 3 files, 42 +, 8 - | yes |
| mr-moqui | `6fdb78cff` | 2026-12-10T03:49 | ec.screen.pathLocation: through a no-sub-path wrapper, a failure logged | path | 7 files, 36 +, 16 - | yes |
| mr-moqui | `8116d2276` | 2026-12-10T03:27 | ec.screen.pathLocation: the location of the screen a path names | path | 4 files, 38 + | yes |
| mr-moqui | `787cd6acb` | 2026-12-10T03:17 | ML-Helper H-7: each session on its device's engine (H7), the 1.7B speech variants for a GPU, Qwen3-TTS kept off Burn's Vulkan by catalog data | session | 47 files, 1273 +, 235 - | yes |
| mr-moqui | `fa77ccee4` | 2026-12-10T02:19 | Merge origin/master: Marble round 2 browser check fixes (r2bfw) | origin | 35 files, 947 +, 101 - | yes |
| mr-moqui | `7998c4893` | 2026-12-10T02:00 | Plans: ML-Helper H-6 done; H3 measured; H7, one helper runs each session on its device's engine (Vulkan's TTS on candle's CPU) | session | 1 file, 3 +, 2 - | yes |
| mr-moqui | `6e1682e80` | 2026-12-10T01:58 | Merge ML-Helper H-6: GPU memory in admission (read at admission), catalog families with a CPU fallback, auto legs and session threads, a bounded per-call event channel, candle CUDA's missing kernels on the host | bounded, host, session | 59 files, 3804 +, 262 - | yes |
| mr-moqui | `ffa34774f` | 2026-12-09T20:12 | ML engine admission: the free memory read at admission, idle sessions unloaded only when that makes room, the host cap host-only, and a Burn GPU's fit says what its figure misses | host, sessions | 11 files, 402 +, 134 - | yes |
| mr-moqui | `9427b1e2f` | 2026-12-09T19:19 | Host integration test: the built-in engine's test runs on this workspace's ML helper | host | 1 file, 10 + | yes |
| mr-moqui | `6045b807e` | 2026-12-09T19:01 | Docs: GPU admission, the files' dtype rules, families and their fallback, auto legs and session threads, and the helper's ask_place and bounded stream (plans/ML-Helper.md H-6) | bounded, session | 5 files, 79 +, 19 - | yes |
| mr-moqui | `0019b8544` | 2026-12-09T19:01 | Built-in models: families resolved per session with a CPU fallback, the GPU budget on the fit mark, and auto legs and session threads | session | 16 files, 978 +, 72 - | yes |
| mr-moqui | `99e1f4f86` | 2026-12-09T18:42 | ML engine: GPU memory in admission, the dtype a file loads at on a GPU, catalog families, and a bounded event channel | bounded | 22 files, 1577 +, 87 - | yes |
| mr-moqui | `359be3243` | 2026-12-09T18:36 | moqui-ml on candle's CUDA: the operations it has no kernel for (i32 and i16 reductions, fills, index selects, casts) and those over no elements run on candle's CPU over host copies and move back, and a CUDA tensor declares its whole storage buffer | host | 8 files, 253 +, 2 - | yes |
| mr-moqui | `a2ca44aed` | 2026-12-09T18:23 | Merge remote-tracking branch 'origin/master' | origin | 75 files, 7129 +, 399 - | yes |
| mr-moqui | `a303cd051` | 2026-12-09T18:08 | moq: the ML helper beside the binary packaged (--nobuild takes the debug one's, builds none, refuses a missing one); run, test and desktop dev build it; older helpers named | refuses | 4 files, 220 +, 45 - | yes |
| mr-moqui | `d2d07b30b` | 2026-12-09T17:01 | Workspace: libc a shared workspace dependency (moqui-host and the ML helper), as cargo deny's bans want | bans, deny, host | 3 files, 3 +, 2 - | yes |
| mr-moqui | `9beb557bf` | 2026-12-09T16:59 | Merge ML-Helper H-4: the built-in engine in a helper process (moqui-ml-helper, sandboxed by Landlock and seccomp) supervised by the server's RemoteEngine; the server links no candle or Burn | sandboxed | 58 files, 6201 +, 347 - | yes |
| mr-moqui | `219a6f6f4` | 2026-12-09T16:53 | Docs: the ML helper's exact reach, its choice, its errors, a session's stop and the idle exit (ML-Helper H-4) | session | 2 files, 80 +, 37 - | yes |
| mr-moqui | `ac232f1d9` | 2026-12-09T16:53 | ML helper's integration test: passed over without a built helper, refused for another version, the sandbox's reach and a GPU run (ML-Helper H-4) | refused, sandbox | 1 file, 166 +, 13 - | yes |
| mr-moqui | `8cf38eefb` | 2026-12-09T16:53 | ML helper: held to its own reach and no new socket; its control answers ahead of the data; a cancel stops the session's calls before it (ML-Helper H-4) | session | 9 files, 538 +, 85 - | yes |
| mr-moqui | `a1ce71770` | 2026-12-09T14:46 | Merge remote-tracking branch 'origin/master' | origin | 54 files, 5845 +, 1822 - | yes |
| mr-moqui | `df1d9e266` | 2026-12-09T14:30 | Home: bounded, idle-expired caches for the pins and recent records; UserRecentRecord's section | bounded | 2 files, 18 +, 11 - | yes |
| mr-moqui | `5aaeb1e6a` | 2026-12-09T14:30 | Home: a recent record is shown while its screen shows it to the user; bounded pin counts | bounded | 14 files, 298 +, 100 - | yes |
| mr-moqui | `597736769` | 2026-12-09T14:05 | CSS: a record's band (m-record-band) and action rows (m-action-row) | band | 1 file, 13 + | yes |
| mr-moqui | `8a988faa1` | 2026-12-09T13:22 | Boxes: remembered by the screen that holds them, not the leaf's path | path | 13 files, 97 +, 15 - | yes |
| mr-moqui | `62875b43d` | 2026-12-09T11:29 | Merge the gateway's chat for models on the built-in engine: /chat/completions and /responses, a key/value cache per conversation, refusals logged with their status | refusals | 18 files, 3391 +, 101 - | yes |
| mr-moqui | `a55979a35` | 2026-12-09T11:29 | LLM gateway, built-in chat: the cache per conversation, refusals logged as such, the forced call's prompt | refusals | 8 files, 604 +, 109 - | yes |
| mr-moqui | `800e9cae7` | 2026-12-09T10:58 | Calls: the terminal's call screen has a kept transcript's notice and the host's Transcript menu | host | 3 files, 211 +, 16 - | yes |
| mr-moqui | `fcbc26f87` | 2026-12-09T10:20 | Merge origin/master: test-clients' phone APK expectation, the connection check lookup, the Burn spike crate removed | origin | 10 files, 18 +, 8835 - | yes |
| mr-moqui | `a50766498` | 2026-12-09T09:28 | Merge origin/master: moqui-ml's i64 index kernels on candle's CUDA, and the Machine-Learning plan through M11 | origin | 3 files, 54 +, 11 - | yes |
| mr-moqui | `45408897f` | 2026-12-09T09:03 | Merge origin/master: ML M11 (small chat models on the built-in engine) | origin | 55 files, 8826 +, 145 - | yes |
| mr-moqui | `e9d10e88c` | 2026-12-09T08:22 | Merge origin/master: the Marble work's framework follow-ups | origin | 16 files, 619 +, 11 - | yes |
| mr-moqui | `1006c0027` | 2026-12-09T08:12 | Merge mru/fw5: a screen's always-actions or actions refusal stops the implicit actions transition, tree nodes and scanResolve; a full-key find applies the condition map written beside the key | refusal | 16 files, 619 +, 11 - | yes |
| mr-moqui | `177ef315a` | 2026-12-09T08:12 | Merge origin/master: ML M7, M8 and M9's desktop half (Assist in calls, call transcripts, desktop speech) | origin | 120 files, 13095 +, 345 - | yes |
| mr-moqui | `d504b0ce6` | 2026-12-09T08:11 | M11 review fixes (engine): the kept caches bounded in bytes, added tokens neutralized, the grammar's limits, affinity per conversation | bounded, limits, tokens | 20 files, 924 +, 112 - | yes |
| mr-moqui | `95582ede5` | 2026-12-09T08:11 | fw5 review: one refusal helper, tree nodes, getGroupList, the qvt client, docs; find one keeps a written map's conditions | refusal | 15 files, 386 +, 64 - | yes |
| mr-moqui | `6611485ea` | 2026-12-09T07:48 | Merge origin/master: MR Upgrade framework work (the views, entry and qvt client) | origin | 73 files, 2439 +, 271 - | yes |
| mr-moqui | `acfee81c3` | 2026-12-09T07:37 | Always-actions errors refuse the implicit actions transition, as they stop the render | refuse | 6 files, 286 + | yes |
| mr-moqui | `5736bc7d5` | 2026-12-09T04:42 | Merge origin/master: the ML speech and Burn updates (D35, D38, BE6 to BE9) | origin | 44 files, 1173 +, 233 - | yes |
| mr-moqui | `6ff4509cc` | 2026-12-09T04:27 | Merge origin/master: MR Upgrade F1, F2, F4 and F5 (screen shortcuts, go-to chords, fields as text, next and previous record) | origin | 75 files, 3009 +, 290 - | yes |
| mr-moqui | `60e6d69a9` | 2026-12-09T00:27 | The media sweep's tests compile on unix only, and the link test's path is made inside its unix block | block, path | 2 files, 3 +, 2 - | yes |
| mr-moqui | `ac2a59157` | 2026-12-09T00:27 | Merge pull request #284 from moqui/fix-windows-lint: the tokenizer symlink test runs on unix only | tokenizer | 1 file, 1 insertion(+) | yes |
| mr-moqui | `32da72554` | 2026-12-09T00:03 | Merge origin/master: the built-in engine's shutdown and Burn's build options (BE5), the bundled screens' HEIC rendition | origin | 17 files, 310 +, 42 - | yes |
| mr-moqui | `862512b46` | 2026-12-08T21:17 | Phone audio: convert an upload in its own transaction, which holds the file | upload | 6 files, 79 +, 57 - | yes |
| mr-moqui | `956a8d819` | 2026-12-08T21:04 | Media M3 review: refused WAVs go to the helper, no chat media left in the media cache, no helper work inside an upload | refused, upload | 24 files, 897 +, 219 - | yes |
| mr-moqui | `8e30d6cab` | 2026-12-08T20:15 | Merge origin/master: Media M0 to M3 groundwork (the media helper, HEIC images, chat renditions, media peaks) | origin | 100 files, 13342 +, 1234 - | yes |
| mr-moqui | `fac0f948a` | 2026-12-08T19:42 | The built-in engine's shutdown waits for its session threads; Burn's backends are build options (BE5) | session | 17 files, 310 +, 42 - | yes |
| mr-moqui | `49f870b51` | 2026-12-08T18:54 | Merge remote-tracking branch 'origin/master' | origin | 26 files, 379 +, 137 - | yes |
| mr-moqui | `4364b234b` | 2026-12-08T16:35 | Run the tokenizer symlink test on unix only | tokenizer | 1 file, 1 insertion(+) | yes |
| mr-moqui | `d1c6a4717` | 2026-12-07T23:49 | The tokenizer symlink test runs on Unix only, so the Windows cargo lint builds moqui-ml's tests | tokenizer | 1 file, 2 + | yes |
| mr-moqui | `15f14fea7` | 2026-12-07T12:55 | check-packages holds Burn's deserializers where the lock guard allows them; the models location is the server's alone | guard | 4 files, 31 +, 1 deletion(-) | yes |
| mr-moqui | `519dd54f1` | 2026-12-07T12:48 | The deserializer guard passes ciborium when only Burn's crates name it | guard | 2 files, 17 +, 15 - | yes |
| mr-moqui | `e94a911b8` | 2026-12-07T12:46 | The deserializer guard passes rmp-serde when only burn-remote names it (never built) | guard | 2 files, 31 +, 7 - | yes |
| mr-moqui | `3ab0b454e` | 2026-12-07T10:31 | B3: the fused blocks and the weights on Burn, checked on Flex and Metal | blocks | 33 files, 518 +, 180 - | yes |
| mr-moqui | `02c95aea2` | 2026-12-07T10:06 | B2 finished on Burn's Metal (B2m): the zero-element guard checked on a fusion GPU, burn-metal | guard | 21 files, 296 +, 59 - | yes |
| mr-moqui | `c49b5933d` | 2026-12-07T08:07 | One-element fills uploaded past Burn's fusion bug, powf's NaN and over-range exponents, where_cond's dtype order | uploaded | 6 files, 101 +, 22 - | yes |
| mr-moqui | `4f8ed8ad5` | 2026-12-07T07:36 | The Burn arm refuses a dtype on its way to a device that lacks it, casts scalars as candle does, and gives candle's edge cases | refuses | 5 files, 152 +, 21 - | yes |
| mr-moqui | `09690aac0` | 2026-12-07T03:21 | moq archive: the seal goes in only with the embedded database it keeps the keys of | seal | 4 files, 44 +, 5 - | yes |
| mr-moqui | `b2a63ec04` | 2026-12-07T02:41 | Seal: a stop says why with every file read, moqui operator works on the files, and a boot at a terminal asks | seal | 18 files, 1575 +, 93 - | yes |
| mr-moqui | `24b3231d6` | 2026-12-06T22:44 | Desktop README: a Windows sidecar node and its seal | seal | 2 files, 9 +, 1 deletion(-) | yes |
| mr-moqui | `7a553175f` | 2026-12-06T22:44 | Desktop seal: off the dev seal when Developer tools go off, and a new passphrase after the recovery shares | seal | 8 files, 299 +, 36 - | yes |
| mr-moqui | `d4aedea63` | 2026-12-06T22:33 | rekey by the current passphrase, and off the dev seal: a production server waits for it instead of exiting | seal | 8 files, 392 +, 39 - | yes |
| mr-moqui | `40f9770b8` | 2026-12-06T22:27 | Seal file MAC: seal.json is refused when something other than the keeper changed it | refused, seal | 10 files, 321 +, 34 - | yes |
| mr-moqui | `85f45959d` | 2026-12-06T21:19 | Merge remote-tracking branch 'origin/master' | origin | 116 files, 6906 +, 472 - | yes |
| mr-moqui | `9ad0e28d8` | 2026-12-06T21:19 | Desktop on X11: the browser view takes the keyboard from GTK's focus proxy | proxy | 4 files, 64 + | yes |
| mr-moqui | `496682354` | 2026-12-06T21:14 | Desktop node seal on every OS: the app keeps a generated passphrase in the OS wallet | seal | 22 files, 1747 +, 77 - | yes |
| mr-moqui | `2a58851f2` | 2026-12-06T20:24 | Embedded cluster: a failed adoption leaves the postmaster serving; a closed seal no longer makes a stray pgpass | seal | 4 files, 86 +, 31 - | yes |
| mr-moqui | `608e68f6b` | 2026-12-06T20:22 | Embedded Postgres without a C compiler on the host: the libxml2 shim is linked at build time | host | 12 files, 225 +, 185 - | yes |
| mr-moqui | `8acb17d6b` | 2026-12-06T10:57 | Merge remote-tracking branch 'origin/master' | origin | 18 files, 494 +, 29 - | yes |
| mr-moqui | `afec19748` | 2026-12-06T10:11 | Merge ML weight sharing: a session holds the weights it loaded | session | 11 files, 282 +, 48 - | yes |
| mr-moqui | `b2401385d` | 2026-12-06T10:11 | ML weight hold: review follow-ups (the replaced copy, docs, the dedup test, the cache module private) | private | 6 files, 26 +, 13 - | yes |
| mr-moqui | `352eb6814` | 2026-12-06T10:05 | ML: a session's runtime holds the weights it loaded, so sessions share them after the collector runs | session, sessions | 11 files, 267 +, 46 - | yes |
| mr-moqui | `d89d47e42` | 2026-12-06T08:37 | Merge remote-tracking branch 'origin/master' | origin | 27 files, 744 +, 81 - | yes |
| mr-moqui | `3d12a638a` | 2026-12-06T08:17 | Dev AIDE Repositories: "(site)" from the root's ownership, not its tracking branch (DEVW-UI-005) | ownership | 5 files, 24 +, 10 - | yes |
| mr-moqui | `5077fe9b9` | 2026-12-06T04:54 | moqui-ml audio libraries after review: bounded stream positions, transactional pushes, a fixture past one chunk | bounded | 7 files, 236 +, 84 - | yes |
| mr-moqui | `18226da00` | 2026-12-06T04:24 | Merge remote-tracking branch 'origin/master' | origin | 20 files, 1038 +, 186 - | yes |
| mr-moqui | `9f0eb1467` | 2026-12-06T03:45 | Merge moqui-ml sessions, catalog, store and hardware detection | sessions | 24 files, 6877 +, 1 deletion(-) | yes |
| mr-moqui | `1a960e982` | 2026-12-06T03:16 | moqui-ml: a session's heap cap is the floor and the working memory; binding panics are script errors | session | 4 files, 44 +, 11 - | yes |
| mr-moqui | `416620b5f` | 2026-12-06T03:14 | moqui-ml: sessions and the store after review: no unsafe, bounded releases, checked scripts and files | bounded, sessions, unsafe | 15 files, 1077 +, 341 - | yes |
| mr-moqui | `d1606fc72` | 2026-12-06T02:53 | moqui-ml: sessions, the engine, the model catalog and store, hardware detection | sessions | 25 files, 6206 +, 1 deletion(-) | yes |
| mr-moqui | `a9891d799` | 2026-12-06T02:19 | Script engine: quickjs-oxide a93acb6a, host objects declare their external bytes | host | 2 files, 4 +, 4 - | yes |
| mr-moqui | `5405ce0e1` | 2026-12-05T23:12 | Edge front ports test: the 127.0.0.2 client checks are skipped where the host does not route it | host | 1 file, 29 + | yes |
| mr-moqui | `223ecc7ac` | 2026-12-05T22:19 | Screens: an empty widgets element is not a subscreens placeholder, so a redirect in its actions runs (MKT-UI-004) | redirect | 3 files, 39 +, 11 - | yes |
| mr-moqui | `d452f4f59` | 2026-12-05T18:13 | Merge remote-tracking branch 'origin/master' | origin | 44 files, 1381 +, 260 - | yes |
| mr-moqui | `cc69afd22` | 2026-12-05T18:02 | Merge Dev HEMP follow-ups: sentence joins, Data Mapping verifiability, phase-page counts, board and Overview fixes, the agent's Publish activities | verifiability | 45 files, 596 +, 149 - | yes |
| mr-moqui | `afa096805` | 2026-12-05T17:53 | Dev AIDE guide and dev skill: phase counts, unverifiable mappings, Publish's activities | verifiable | 2 files, 6 +, 3 - | yes |
| mr-moqui | `71319d2c8` | 2026-12-05T17:53 | Data Mapping: a field of a package not loaded is not verifiable, not missing | verifiable | 4 files, 123 +, 10 - | yes |
| mr-moqui | `21208cbe8` | 2026-12-05T16:26 | Dev HEMP H21 review: Publish stages after its message is checked, the offer's bounds, the commits' cache | bounds | 8 files, 255 +, 55 - | yes |
| mr-moqui | `b3d4efe83` | 2026-12-05T16:12 | Merge Dev HEMP: Dev AIDE's own set for P0 to P4, a docs audit, the plan's status, and fixes from a visual review | audit | 57 files, 473 +, 46 - | yes |
| mr-moqui | `c31ba7b99` | 2026-12-05T15:17 | HEMP P4 attached wireframes: an upload creates its file exclusively | upload | 3 files, 47 +, 8 - | yes |
| mr-moqui | `e9a1c6afa` | 2026-12-05T15:17 | HEMP P4 Create screen remakes a missing screen at its old path | path | 2 files, 71 +, 3 - | yes |
| mr-moqui | `470902b26` | 2026-12-05T15:17 | HEMP P4 Screen Flow screen: the space between the transitions list's attributes that xmllint refuses without | refuses | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `b4a65ed66` | 2026-12-05T15:09 | HempOps: a delete refused by a board and a tag at once names both; a story title's match may come with a summary's | refused | 1 file, 4 +, 2 - | yes |
| mr-moqui | `cc985ca9e` | 2026-12-05T14:37 | HEMP Boards: previews outside the repository, upload limits, a link allowlist, the whiteboard's public API | limits, upload | 13 files, 294 +, 201 - | yes |
| mr-moqui | `e61464aeb` | 2026-12-05T14:37 | m-whiteboard: ready and link-selected events, placeFrame, addElements and preview options for a host | host | 2 files, 85 +, 21 - | yes |
| mr-moqui | `89aa5ecaf` | 2026-12-05T13:28 | HEMP derived state: the visited set is the path, and each story's least state is kept | path | 2 files, 126 +, 16 - | yes |
| mr-moqui | `69c1f254e` | 2026-12-05T13:11 | Dev AIDE Business Case: Add section refuses a title it has, Rename keeps the text | refuses | 1 file, 38 +, 7 - | yes |
| mr-moqui | `4a0675dd0` | 2026-12-05T12:16 | Merge remote-tracking branch 'origin/master' | origin | 4 files, 31 +, 6 - | yes |
| mr-moqui | `16ed3ec19` | 2026-12-05T12:09 | Merge remote-tracking branch 'origin/master' | origin | 12 files, 143 +, 67 - | yes |
| mr-moqui | `57289cc33` | 2026-12-05T11:30 | BasicComms: record actions only where an app files mail on records; Comms docs and access texts corrected | access | 15 files, 266 +, 208 - | yes |
| mr-moqui | `08ee9c519` | 2026-12-05T10:59 | Keep Unix test databases under the selected runtime and bound socket paths | bound | 9 files, 132 +, 65 - | yes |
| mr-moqui | `ecda11aac` | 2026-12-05T10:33 | HEMP trace: broken or not verifiable by the check's owner rule | owner, verifiable | 1 file, 5 +, 5 - | yes |
| mr-moqui | `4c78dbcd0` | 2026-12-05T10:24 | Docs: a detail loop refuses the save; Dev AIDE's writable rule on the command line | refuses | 1 file, 19 +, 10 - | yes |
| mr-moqui | `4e83687b0` | 2026-12-05T10:24 | moqui check --hemp: a bad path is an error, and the HEMP schema applies inside a component's hemp/ | path | 5 files, 103 +, 29 - | yes |
| mr-moqui | `ab5874239` | 2026-12-05T10:18 | moqui refs --hemp --server: a --limit over the server's 2000 is refused, not cut quietly | limit, refused | 3 files, 11 +, 1 deletion(-) | yes |
| mr-moqui | `6c73e5649` | 2026-12-05T10:18 | get#HempTrace: no componentDirs, components refused with a project, and files as locations | refused | 5 files, 67 +, 72 - | yes |
| mr-moqui | `14e08c424` | 2026-12-05T10:17 | Merge remote-tracking branch 'origin/master' | origin | 21 files, 288 +, 69 - | yes |
| mr-moqui | `f02d41adc` | 2026-12-05T10:15 | Dev AIDE: a save that would make a loop of detailed stories is refused | refused | 3 files, 96 +, 22 - | yes |
| mr-moqui | `7876affe1` | 2026-12-05T10:09 | HEMP check: one owner rule, bounded lookups on a save, one warning per owner | bounded, owner | 7 files, 680 +, 246 - | yes |
| mr-moqui | `ca27a14f5` | 2026-12-05T10:04 | Merge Dev HEMP P1: Dev AIDE's menu by the HEMP process, Home's panels moved, every old path renamed | path | 84 files, 1522 +, 530 - | yes |
| mr-moqui | `1daf1cf82` | 2026-12-05T09:45 | Screen help: the menu data lists each level's documents with its path, so a screen's show on its subscreens | path | 9 files, 145 +, 31 - | yes |
| mr-moqui | `2ca789f2d` | 2026-12-05T08:59 | Preserve the parent row scope in static Material dialogs | scope | 4 files, 29 +, 5 - | yes |
| mr-moqui | `36b2d538e` | 2026-12-05T08:38 | Dev AIDE: the Book spec checks that each XML block of the appendix is a part of its hemp/ file | block | 1 file, 28 + | yes |
| mr-moqui | `f25bbd98b` | 2026-12-05T05:31 | Merge remote-tracking branch 'origin/master' | origin | 72 files, 1259 +, 222 - | yes |
| mr-moqui | `6631c70f0` | 2026-12-05T05:27 | secret_log tests: each test's log is not the current one, so other tests' secret-handle uses do not count in it | secret, secret_log | 2 files, 10 +, 2 - | yes |
| mr-moqui | `a60bc5a07` | 2026-12-05T04:27 | System links: a mount's plain route to this server's screens is a screen link, so Protocols' owner links stay in the shell (BOSS UI review) | owner | 4 files, 15 +, 3 - | yes |
| mr-moqui | `5c817fa92` | 2026-12-05T04:25 | /qapps: a GET of a path that ends in a transition goes to /apps, so a PDF or download link opened in a new tab runs it (BOSS UI review) | path | 4 files, 56 +, 16 - | yes |
| mr-moqui | `a0f157878` | 2026-12-05T03:54 | Practices-App-Dev: a conditional-default reads only parameters and permissions (BOSS CS-UI-003) | permissions | 1 file, 3 + | yes |
| mr-moqui | `d4b683e35` | 2026-12-05T03:52 | Merge the BOSS UI review's report-delivery follow-up: a mail refused before the transport is not sent, never not known (INS-UI-001) | refused | 14 files, 512 +, 144 - | yes |
| mr-moqui | `68c29baee` | 2026-12-05T03:29 | Business alerts: an alert mail refused before it is sent is recorded as failed, checked (BOSS INS-UI-001) | refused | 1 file, 43 + | yes |
| mr-moqui | `1a1741692` | 2026-12-05T02:33 | Screen lint: plain-screen-link lists a plain url that is a screen path (BOSS PPL-UI-001) | path | 3 files, 93 + | yes |
| mr-moqui | `306766586` | 2026-12-05T02:25 | Revert "Screen menu: the menu data chooses a conditional default with the path's always-actions run (CS-UI-003)" | path | 2 files, 25 +, 127 - | yes |
| mr-moqui | `83dc781fb` | 2026-12-05T02:24 | Report delivery: a message the mail settings refuse is a failure, never not known (BOSS INS-UI-001) | refuse | 2 files, 63 +, 1 deletion(-) | yes |
| mr-moqui | `3230235f9` | 2026-12-05T02:15 | qvt links: record the target and /qapps redirect differences from Java, and say why a body-parameter form ignores its target (BOSS MNT-UI-001) | redirect | 2 files, 6 +, 1 deletion(-) | yes |
| mr-moqui | `625a490b1` | 2026-12-05T00:38 | Screen menu: the menu data chooses a conditional default with the path's always-actions run (CS-UI-003) | path | 2 files, 127 +, 25 - | yes |
| mr-moqui | `bae11e13a` | 2026-12-04T13:55 | Merge origin/master: async queue fixes (#274, #275 typing status text), JS library updates | origin | 25 files, 1192 +, 771 - | yes |
| mr-moqui | `52cc734d5` | 2026-12-04T11:52 | Remaining-Work: the batch of Dec 4 done (refusal kinds, revision expressions, html menu groups and sparklines, exponential histograms on /metrics, mail capture, POP3 window, account purge, showAlert, ack sendNow) | refusal | 1 file, 7 +, 10 - | yes |
| mr-moqui | `4f08506b9` | 2026-12-04T11:52 | Tests: the job token's refusal text DG13 renamed, and an account's purge run before its server is checked gone | refusal, token | 2 files, 14 +, 7 - | yes |
| mr-moqui | `59296ae71` | 2026-12-04T10:56 | moqui-git: the job-token test expects the fetch refusal's current wording | refusal, token | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `476a9683a` | 2026-12-04T10:46 | Removed mail accounts: one being deleted says so, an ownerless one has its remover, and no scheduled send goes | ownerless | 6 files, 74 +, 8 - | yes |
| mr-moqui | `4a6dbbde2` | 2026-12-04T09:35 | Async queue: a paused or run-kept queued call no longer blocks the queue | blocks | 2 files, 38 +, 1 deletion(-) | yes |
| mr-moqui | `36fe40ac0` | 2026-12-04T10:32 | Merge Remaining-Work batch A: git and LLM refusals by kind, revision expressions | refusals | 18 files, 679 +, 151 - | yes |
| mr-moqui | `fe2b5ffaa` | 2026-12-04T10:31 | moqui-llm: only a model a caller names is refused by its kind | refused | 2 files, 38 +, 47 - | yes |
| mr-moqui | `c4dee1fee` | 2026-12-04T10:18 | moqui-git: refusals carry their kind, so a service answers them with a 400 | refusals | 11 files, 300 +, 121 - | yes |
| mr-moqui | `62e6c2cef` | 2026-12-04T10:16 | moqui-llm: a model that cannot take a call is refused by its kind | refused | 3 files, 117 +, 22 - | yes |
| mr-moqui | `f879f4c04` | 2026-12-04T10:14 | Mail capture: a send with no EmailServer is captured as one through a server with no host | host | 3 files, 158 +, 14 - | yes |
| mr-moqui | `da7a75725` | 2026-12-04T09:49 | Merge remote-tracking branch 'origin/master' | origin | 19 files, 486 +, 36 - | yes |
| mr-moqui | `75c3b4034` | 2026-12-04T09:40 | Android vault: every session locks on SCREEN_ON too, as Android 14+ may deliver only it to a cached process | session | 4 files, 54 +, 12 - | yes |
| mr-moqui | `5ecb33cae` | 2026-12-04T09:25 | Dogfood: DG9 H's rehearsals deferred to a Linux host | host | 2 files, 7 +, 4 - | yes |
| mr-moqui | `f111565ce` | 2026-12-04T09:06 | Merge remote-tracking branch 'origin/master' | origin | 25 files, 849 +, 69 - | yes |
| mr-moqui | `e4d5fb643` | 2026-12-04T09:00 | Secret access renders: its date helper is a local of the actions, not a function set in the context (SYS-UI-005) | access, secret | 6 files, 25 +, 5 - | yes |
| mr-moqui | `b0989c892` | 2026-12-04T08:42 | moqui-client-tauri: its lock names the passkey crates moqui-vault gained in AT8 (p256, ecdsa and their family) | passkey | 1 file, 136 + | yes |
| mr-moqui | `15bbf82d5` | 2026-12-04T08:42 | Merge the Android vault session's locking in OS-started processes and its refresh, after five review rounds | session | 13 files, 595 +, 61 - | yes |
| mr-moqui | `6e92a520f` | 2026-12-04T08:39 | Autofill-Tools AT7/AT8 review 5: a sleep the sweep finds locks every session again | session | 4 files, 21 +, 121 - | yes |
| mr-moqui | `2b556d47c` | 2026-12-04T08:01 | Merge remote-tracking branch 'origin/master' | origin | 165 files, 7532 +, 556 - | yes |
| mr-moqui | `18093ce85` | 2026-12-04T07:58 | Merge remote-tracking branch 'origin/master' | origin | 206 files, 8098 +, 700 - | yes |
| mr-moqui | `bf748d24a` | 2026-12-04T07:40 | Desktop web tab: a page that does not open names a sign-in it asked for among the causes | sign-in | 1 file, 6 +, 3 - | yes |
| mr-moqui | `49fc7fa3f` | 2026-12-04T07:35 | scripts/android-autofill.sh: the Android autofill, share target and Credential Manager provider walk (AT7, AT8) | credential | 2 files, 1090 + | yes |
| mr-moqui | `c2994f33e` | 2026-12-04T07:31 | Dogfood DG13: an owner's environment serves a repository's deployments when the application names the owner | owner | 5 files, 103 +, 6 - | yes |
| mr-moqui | `a3e2becd8` | 2026-12-04T07:18 | Dogfood DG13: a tag's or an older commit deploys, and a private repository, through the deploy step's fetch token | private, token | 15 files, 777 +, 117 - | yes |
| mr-moqui | `5760a0982` | 2026-12-04T07:04 | Dogfood DG13: the git guards that were per node hold across a cluster | guards | 11 files, 219 +, 33 - | yes |
| mr-moqui | `64d05c269` | 2026-12-04T06:44 | Merge remote-tracking branch 'origin/master' | origin | 89 files, 1721 +, 385 - | yes |
| mr-moqui | `b1739881a` | 2026-12-04T06:43 | Merge Autofill-Tools AT7 and AT8: the Android app as a Credential Manager provider for passwords and passkeys | credential, passkeys, passwords | 125 files, 4199 +, 416 - | yes |
| mr-moqui | `006b9f35e` | 2026-12-04T06:41 | Merge remote-tracking branch 'origin/master' | origin | 34 files, 114 +, 2 - | yes |
| mr-moqui | `eac8eb6aa` | 2026-12-04T06:40 | Autofill-Tools Credential Manager review 2: the prompt over its own activity, unlock says what it opened, held answers, an app's passkey names the app | credential, passkey | 12 files, 115 +, 46 - | yes |
| mr-moqui | `ac4373cdb` | 2026-12-04T06:19 | Dogfood DG12 built but syntax highlighting; merged origin's commits first | origin | 2 files, 28 +, 26 - | yes |
| mr-moqui | `a9e486a89` | 2026-12-04T06:14 | moqui-mobile: the shared file limit checked at compile time (clippy's assertions_on_constants) | limit | 1 file, 3 +, 1 deletion(-) | yes |
| mr-moqui | `394c06de7` | 2026-12-04T05:56 | Merge remote-tracking branch 'origin/master' | origin | 133 files, 2887 +, 602 - | yes |
| mr-moqui | `d10e15417` | 2026-12-04T05:53 | Logo cleanup, original logo restored in some places, transparent background used; made with Astra | original | 34 files, 114 +, 2 - | yes |
| mr-moqui | `b3054aaa5` | 2026-12-04T05:45 | Merge Autofill-Tools AT7: the Android Kotlin compiled, saving a sign-in when the OS asks, files and images shared | sign-in | 34 files, 2465 +, 247 - | yes |
| mr-moqui | `14189aa45` | 2026-12-04T05:44 | Autofill-Tools AT7 review 3: a tab in a password saved, a save's error kept over a remake, an Error still answered | password | 6 files, 69 +, 41 - | yes |
| mr-moqui | `e69e6122d` | 2026-12-04T05:44 | Maps and location: the geo retire paged, jemalloc's background threads on Linux, readiness follow-ups, chat links, an XMPP session's last positions | session | 16 files, 360 +, 82 - | yes |
| mr-moqui | `cf8c712f9` | 2026-12-04T05:39 | Autofill-Tools AT7 review 2: a save's password read before its worker, its answer to the activity shown now | password | 8 files, 143 +, 33 - | yes |
| mr-moqui | `84b58811a` | 2026-12-04T05:29 | Linux desktop: no chrome-sandbox beside a build's binary, the occlusion switch on Linux only | sandbox | 3 files, 78 +, 29 - | yes |
| mr-moqui | `80088f4fc` | 2026-12-04T05:17 | Merge Phase 2: the framework's denial carried across scripts, caught errors recorded by kind | denial | 56 files, 554 +, 197 - | yes |
| mr-moqui | `e61b18bac` | 2026-12-04T05:17 | Autofill-Tools on Linux: a covered app page stays visible, a dev run keeps Chromium's sandbox, the walk takes a sidecar | sandbox | 4 files, 50 +, 2 - | yes |
| mr-moqui | `0a46fd3f6` | 2026-12-04T04:55 | MD5-5: the framework's own authorization failure is told by its denied artifact, carried across scripts | authorization, denied | 20 files, 197 +, 41 - | yes |
| mr-moqui | `e29d23af9` | 2026-12-04T03:18 | Autofill-Tools: the leftovers of AT3 to AT6, AT7's Rust and Kotlin, AT8's passkeys in the vault and web tabs | passkeys | 116 files, 7733 +, 289 - | yes |
| mr-moqui | `ada81b2f7` | 2026-12-04T02:08 | Merge remote-tracking branch 'origin/master' | origin | 203 files, 2060 +, 835 - | yes |
| mr-moqui | `4bc1bd087` | 2026-12-04T01:53 | Merge Comms-Messaging2 close-out C: the iMessage owner's own edits and unsends from the iPhone, and a phone's company and title over CardDAV (no ETag when stored otherwise) | owner | 9 files, 512 +, 99 - | yes |
| mr-moqui | `4657e40c0` | 2026-12-04T00:55 | iMessage: the owner's edit and unsend made on the iPhone or the Mac come in as theirs | owner | 6 files, 279 +, 75 - | yes |
| mr-moqui | `023b09955` | 2026-12-04T00:39 | EdgeVoice.spec.js: the refusals of SipDevices.js while phones are off at the edge | refusals | 1 file, 48 + | yes |
| mr-moqui | `1e7f92dba` | 2026-12-04T00:39 | The edge setup's TURN check probes a TLS-only TURN over turns: | tls | 6 files, 217 +, 45 - | yes |
| mr-moqui | `4b8aae6e2` | 2026-12-04T00:38 | An all-in-one node refuses a chat file of a bridge both it and a paired node have, with 409 | refuses | 6 files, 106 +, 11 - | yes |
| mr-moqui | `4e77e736d` | 2026-12-03T21:03 | Test runs hash passwords at argon2's minimum cost, so the specs stay within their budget | passwords | 1 file, 6 +, 1 deletion(-) | yes |
| mr-moqui | `d093ea243` | 2026-12-03T20:31 | Remaining-Work: a seal test flake under load | seal | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `6728d5736` | 2026-12-03T20:11 | QZ Tray: print jobs are signed with SHA512withRSA, not SHA-1 | signed | 4 files, 51 +, 12 - | yes |
| mr-moqui | `86cbbeac3` | 2026-12-03T20:11 | Password hashes: the argon2 cost is a conf setting, 64 MiB and 3 passes, and a cheaper stored hash is made again | password | 8 files, 130 +, 10 - | yes |
| mr-moqui | `64882dacc` | 2026-12-03T20:11 | TLS: prefer the hybrid post-quantum key exchange, and a setting that refuses TLS 1.2 | refuses, tls | 7 files, 98 +, 6 - | yes |
| mr-moqui | `4a772a8f9` | 2026-12-03T19:49 | push/web@allow-loopback: refused on a production instance, localhost to 127.0.0.1 with no proxy, [::1] with no port | proxy, refused | 7 files, 87 +, 30 - | yes |
| mr-moqui | `e47328a2d` | 2026-12-03T17:26 | Merge origin/master: MD5-5 refusals and follow-up, the Android Comms walk (A3), calls and compose fixes | origin, refusals | 127 files, 8612 +, 494 - | yes |
| mr-moqui | `48e88540d` | 2026-12-03T17:21 | Tools: a page kept from the desktop by any signed-in user, not only ADMIN | signed | 4 files, 49 +, 5 - | yes |
| mr-moqui | `a4d562d81` | 2026-12-03T16:16 | MD5-5 third review: authorization refusals pass ignore-error; holds, retries and rows | authorization, refusals | 25 files, 431 +, 114 - | yes |
| mr-moqui | `fd7960a47` | 2026-12-03T16:08 | Merge origin/master: desktop fill, save a sign-in and keep a page (Autofill-Tools AT4-AT6), the vault's item use and parts, capture#WikiPage | origin, sign-in | 50 files, 3574 +, 54 - | yes |
| mr-moqui | `2a74ac89c` | 2026-12-03T15:05 | MD5-5 review: a thread that always faults ends; a permission refusal fails, a sign-in holds | permission, refusal, sign-in | 14 files, 354 +, 57 - | yes |
| mr-moqui | `2efb86988` | 2026-12-03T14:37 | Desktop: fill your details or a card, save a sign-in, generate a password (Autofill-Tools AT6) | password, sign-in | 16 files, 561 +, 20 - | yes |
| mr-moqui | `aa9ee153f` | 2026-12-03T14:37 | Vault client: save a sign-in from a form, change its password, generate one | password, sign-in | 2 files, 202 +, 9 - | yes |
| mr-moqui | `00ad1f0f7` | 2026-12-03T14:13 | Calls: a banner on the full-screen call keeps its height in the column that no longer wraps | banner | 2 files, 3 + | yes |
| mr-moqui | `dedd04923` | 2026-12-03T14:02 | Calls: the phone's full-screen call keeps one column and its banners show their text | banners | 3 files, 14 +, 1 deletion(-) | yes |
| mr-moqui | `54492b118` | 2026-12-03T14:02 | Android: the site sign-in's and the storage reset's WebViews survive the renderer's end too | sign-in | 3 files, 68 +, 7 - | yes |
| mr-moqui | `81524978f` | 2026-12-03T13:59 | Merge MD5-5: a refused request is answered 4xx, a fault stays 500 | refused | 63 files, 1200 +, 266 - | yes |
| mr-moqui | `3d135264d` | 2026-12-03T13:51 | Vault client: the host transport takes PUT, and the tools' other REST | host | 1 file, 34 +, 4 - | yes |
| mr-moqui | `d548b2b19` | 2026-12-03T13:47 | MD5-5 second review: refusals keep their class across scripts and helpers | refusals | 29 files, 419 +, 109 - | yes |
| mr-moqui | `7db79d145` | 2026-12-03T12:25 | Merge origin/master: the desktop web tabs and tools (Autofill-Tools AT2, AT3), the vault fill rules, the Bevy-Game proposal | origin | 63 files, 23887 +, 141 - | yes |
| mr-moqui | `859b98dbc` | 2026-12-03T12:07 | Desktop: fill a sign-in into a web tab (Autofill-Tools AT4) | sign-in | 21 files, 1002 +, 12 - | yes |
| mr-moqui | `bc348c473` | 2026-12-03T12:07 | Vault client: the host session knows which vaults others hold, records their use, adds a site to an item | host, session | 2 files, 224 +, 18 - | yes |
| mr-moqui | `7df6fd00d` | 2026-12-03T11:42 | Remaining-Work: MD5-5's refusal is fixed in the framework; left is check 5 again on the emulator or a phone | refusal | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `d8663acc1` | 2026-12-03T11:26 | Compose: a send under way is waited for, not skipped: made, nothing beside it; refused, the edit saved | refused | 3 files, 179 +, 36 - | yes |
| mr-moqui | `b6f113b1b` | 2026-12-03T11:04 | TUI: its client has a 10 s connect timeout, so a host that drops packets is told as not reached | host | 2 files, 40 +, 9 - | yes |
| mr-moqui | `6e6415ab4` | 2026-12-03T10:49 | android-md6: the walk refuses a device that is not an emulator by itself; mr-mantle checked; bash 4.3 | refuses | 2 files, 6 +, 1 deletion(-) | yes |
| mr-moqui | `744fbd0ea` | 2026-12-03T10:41 | Sign-in: an untrusted certificate and an answer that does not come say so, not "could not be reached" | certificate, sign-in, untrusted | 3 files, 89 +, 9 - | yes |
| mr-moqui | `a5b87e835` | 2026-12-03T10:40 | Android: the calls' question never stacks two dialogs from a resume and a sign-in | sign-in | 2 files, 23 + | yes |
| mr-moqui | `4823517c7` | 2026-12-03T09:57 | Android: notifications and the microphone are asked right after the first sign-in | sign-in | 5 files, 53 +, 1 deletion(-) | yes |
| mr-moqui | `6dcc91858` | 2026-12-03T09:56 | Android: the app's own end kills its process, so a swipe no longer ends in a native crash | kills | 3 files, 48 + | yes |
| mr-moqui | `b509e0802` | 2026-12-03T09:56 | Sign-in: a server that cannot be reached says so, not the transport's error | sign-in | 2 files, 49 +, 3 - | yes |
| mr-moqui | `81ca4b56b` | 2026-12-03T09:15 | Merge remote-tracking branch 'origin/master' | origin | 24 files, 2098 +, 54 - | yes |
| mr-moqui | `c0bbe8c3a` | 2026-12-03T09:15 | Vault client: the host's own vault session (moqui_client::vault::host) | host, session | 5 files, 798 +, 23 - | yes |
| mr-moqui | `686397f42` | 2026-12-03T08:13 | Merge origin/master: the Mac desktop checks, the desktop capabilities by webview, Autofill-Tools AT0 | origin | 13 files, 227 +, 54 - | yes |
| mr-moqui | `55c9ffe13` | 2026-12-03T07:37 | android-vault.sh: refuse a device that is not an emulator unless MOQUI_VAULT_ANY_DEVICE=1 | refuse | 1 file, 13 +, 6 - | yes |
| mr-moqui | `2f9040894` | 2026-12-03T07:35 | Vault in the apps: the app, not the page's client, says it locked a page's session | session | 5 files, 128 +, 35 - | yes |
| mr-moqui | `f1da37da2` | 2026-12-03T06:04 | Merge remote-tracking branch 'origin/master' | origin | 26 files, 1225 +, 240 - | yes |
| mr-moqui | `41b473bff` | 2026-12-03T05:07 | Merge origin/master: the desktop checks on a Mac and the vault screen's own loads | origin | 8 files, 153 +, 24 - | yes |
| mr-moqui | `ea81c3032` | 2026-12-03T05:01 | Merge remote-tracking branch 'origin/master' | origin | 61 files, 2318 +, 241 - | yes |
| mr-moqui | `5a737598f` | 2026-12-03T04:18 | Scripts: ec.entity.checkTables writes the DbaTableCheck audit row check#Tables does | audit | 4 files, 74 +, 23 - | yes |
| mr-moqui | `02767b61a` | 2026-12-03T04:13 | Notifications: WebServletError has an audience; Tools says who receives a private topic's every message | private | 5 files, 26 +, 4 - | yes |
| mr-moqui | `680c8ab0d` | 2026-12-03T04:06 | Vault device memory dialog: bounded wait, a sweep that skips a busy memory, a plain account name, a monotonic pause | bounded | 9 files, 182 +, 63 - | yes |
| mr-moqui | `f955e07bf` | 2026-12-03T03:37 | Webroot: menuData and extItems answer 401 without a user before reading the path | path | 5 files, 25 +, 10 - | yes |
| mr-moqui | `895d42a77` | 2026-12-03T03:29 | Notifications: every message of a private topic goes only to its registered audience | private | 3 files, 74 +, 5 - | yes |
| mr-moqui | `f82fad8c5` | 2026-12-03T03:25 | Maps savePlace: a refused write of the places file answers NOT_SAVED, not a 500 | refused | 3 files, 66 +, 29 - | yes |
| mr-moqui | `24ba79a1c` | 2026-12-03T03:09 | Desktop checks: Comms-Messaging2 row 11 (a request to verify, in the shell) passes after its fix; its Remaining-Work line removed | verify | 2 files, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `4e481915a` | 2026-12-03T03:07 | Merge remote-tracking branch 'origin/master' | origin | 250 files, 758 +, 558 - | yes |
| mr-moqui | `6e4057137` | 2026-12-03T03:07 | Chat crypto: a request to verify reaches a browser whose store is not open yet | verify | 5 files, 68 +, 2 - | yes |
| mr-moqui | `d49d904c2` | 2026-12-03T01:47 | Sealed-Secrets archived: S0 to S15 built; what is left in Remaining-Work, Future-Plans and Testing-Needed | sealed, secrets | 244 files, 549 +, 528 - | yes |
| mr-moqui | `53410d317` | 2026-12-03T01:31 | Sealed-Secrets close-out: the decrypt-rate alert, the blind index across a rotation, and the stale proofs | sealed, secrets | 18 files, 212 +, 33 - | yes |
| mr-moqui | `24094a6f9` | 2026-12-03T01:03 | Merge origin/master: the Tauri glue's lock, the shell's permission list counting client_lan, the Maps test's openWindow (theirs kept) | origin, permission | 2 files, 6 +, 3 - | yes |
| mr-moqui | `1bd5f796f` | 2026-12-03T00:59 | Merge origin/master: Chat-Mesh archived, the mesh walk, server-static form lists, the LAN multicast lock; the same audit fixes as ours, theirs kept | audit, origin | 220 files, 1725 +, 741 - | yes |
| mr-moqui | `ff7016fe0` | 2026-12-03T00:46 | Desktop: the shell's permission list counts client_lan | permission | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `1bbfc09bf` | 2026-12-02T23:39 | Android: a multicast lock for the LAN path's DNS-SD browse | path | 8 files, 141 +, 7 - | yes |
| mr-moqui | `90d6685ba` | 2026-12-02T23:01 | sim-dialer review fixes: every emergency number reaches the carrier check, the emergency dialer when Android refuses, the callback always rings | refuses | 19 files, 547 +, 106 - | yes |
| mr-moqui | `8c6b664f0` | 2026-12-02T23:01 | SIM: a group room takes its members from any item of the room, so a refused first item leaves the rest a room | refused | 1 file, 2 +, 1 deletion(-) | yes |
| mr-moqui | `75e4d72ec` | 2026-12-02T22:58 | Merge M1 review fixes: no send without its mark on disk; a bad item left out alone; members on every group item; the Reply's thread in its immutable URI; no role check on delivery; bounded MMS parts and downloads | bounded | 11 files, 312 +, 40 - | yes |
| mr-moqui | `9fab86f1a` | 2026-12-02T22:58 | sim-sms review: no send without its mark on the disk; each item checked as the server checks it, a lost date made now, and a refused operation retried text by text | refused | 5 files, 279 +, 29 - | yes |
| mr-moqui | `bb14ffd40` | 2026-12-02T22:39 | android_settings: the SIM texts' role components with their system permissions, the role asked only after the RCS warning, and the classes the sim-sms Rust names kept | permissions | 1 file, 293 + | yes |
| mr-moqui | `1227ad35e` | 2026-12-02T22:39 | sim-sms: every command answers an object (a refusal as {reasonCode}), sim_lines as {simList}, and the Blocked list's 6-hour refresh | blocked, refusal | 4 files, 68 +, 27 - | yes |
| mr-moqui | `52f604ce7` | 2026-12-02T22:39 | Merge MG11 review fixes: simIn answers per item under one set of item rules; an import neither floods the room list nor the unread counts; personal bridges refuse store#RoomBridge; upload files cleaned and not reused; not connected after two minutes | refuse, upload | 15 files, 562 +, 143 - | yes |
| mr-moqui | `24cfc4c7e` | 2026-12-02T22:34 | Dialer: the phone APK's lines, Call through the host and merged Recents; the shell's carrier call bar | host | 5 files, 239 +, 17 - | yes |
| mr-moqui | `a49fbdfb4` | 2026-12-02T22:30 | Merge MG7c review fixes: an edit during a contacts sync stays dirty and goes up with the card's href and etag; a refetched card guarded by its VERSION; the photo's own dirty mark cleared | guarded | 5 files, 322 +, 34 - | yes |
| mr-moqui | `6d9bf50d8` | 2026-12-02T22:30 | Contacts sync: a card fetched back after its upload is written only where VERSION is unchanged | upload | 3 files, 172 +, 6 - | yes |
| mr-moqui | `043e5672c` | 2026-12-02T22:26 | Contacts sync: an upload's href and etag kept through an edit made during the sync; a photo's own dirty mark cleared | upload | 5 files, 151 +, 29 - | yes |
| mr-moqui | `8a0c10cb1` | 2026-12-02T22:06 | Merge origin/master: SIM texts on the server and the phone APK, iMessage through BlueBubbles, the contacts sync on CardDAV (Comms-Messaging2), the data feed's id text | origin | 175 files, 22247 +, 621 - | yes |
| mr-moqui | `486b39c49` | 2026-12-02T21:35 | moqui-mobile: the phone APK's sim_* commands, its plugins' host, their pushes and the Blocked list's copy | blocked, host | 15 files, 1622 +, 13 - | yes |
| mr-moqui | `ee20c39de` | 2026-12-02T21:29 | RestClient no_proxy: the iMessage LAN client uses no proxy from the environment, in place of refusing a LAN Mac while one is set | proxy, refusing | 5 files, 22 +, 79 - | yes |
| mr-moqui | `8f59ade27` | 2026-12-02T21:20 | Merge MG8 review fixes: the kept password only for the same Mac, a recent sign-in to connect, no webhook secret in the edge queue, a failing message passed after three rounds, an uncertain send's echo | password, secret, sign-in | 12 files, 552 +, 49 - | yes |
| mr-moqui | `dfeaea902` | 2026-12-02T21:19 | iMessage: review fixes (kept password, failing messages, uncertain echoes, proxies) | password | 7 files, 410 +, 29 - | yes |
| mr-moqui | `0416e5bef` | 2026-12-02T21:19 | Chat bridges: a CoreQuery webhook's secret is never kept in the edge queue | secret | 5 files, 142 +, 20 - | yes |
| mr-moqui | `b6fd50b9f` | 2026-12-02T21:16 | docs: SIM.md, the phone's SIM texts on the server; Chat-Bridges' backfill and sim:upload; the two settings | upload | 4 files, 180 +, 2 - | yes |
| mr-moqui | `a758d20cd` | 2026-12-02T21:04 | Merge MG7a review fixes: the contacts transitions revoke only this device's carddav password; docs; a carddav password on another user's books | password | 4 files, 71 +, 22 - | yes |
| mr-moqui | `6ab9c0397` | 2026-12-02T21:04 | Contacts transitions revoke only this device's carddav password; docs say authorization off | authorization, password | 4 files, 71 +, 22 - | yes |
| mr-moqui | `37619b199` | 2026-12-02T20:48 | Assist-Presenter: uploads refused, the workers' readiness check, settings nothing read | refused, uploads | 9 files, 154 +, 7 - | yes |
| mr-moqui | `c2807eafe` | 2026-12-02T20:40 | Assist-Presenter: the host's panel settings and taking the stage back | host | 12 files, 502 +, 26 - | yes |
| mr-moqui | `cf4b710e4` | 2026-12-02T20:36 | Contacts app password: no grant of create#UserAppPassword to every user; the transition checks the recent sign-in itself | password, sign-in | 3 files, 5 +, 12 - | yes |
| mr-moqui | `692dc5562` | 2026-12-02T20:32 | Assist-Presenter: a session's work at the node of its browser | session | 9 files, 288 +, 9 - | yes |
| mr-moqui | `bd0e1b086` | 2026-12-02T20:26 | Merge MG7a: vCard in moqui_lib::pim with PHOTO, device-bound carddav app passwords, the contacts flag and transitions, the push fields, moqui-client's CardDAV sync | bound, passwords | 45 files, 4348 +, 269 - | yes |
| mr-moqui | `2bee188d3` | 2026-12-02T20:26 | Chat bridges: CoreQuery webhooks, a reply's remote id, adapterMap, owner-echo reactions | owner | 12 files, 310 +, 32 - | yes |
| mr-moqui | `14c6a9617` | 2026-12-02T20:25 | moqui-client carddav: an href is resolved on the home's own origin alone | origin | 2 files, 23 +, 2 - | yes |
| mr-moqui | `b22ae5699` | 2026-12-02T20:25 | Device-bound app passwords, the carddav scope and the contacts transitions | bound, passwords, scope | 13 files, 588 +, 23 - | yes |
| mr-moqui | `863613274` | 2026-12-02T19:55 | RCS only: a retry that may fall back drops its first try's RCS only note; the schedule spec refuses a sender through the request's roots | refuses | 4 files, 54 +, 3 - | yes |
| mr-moqui | `1aeeaced5` | 2026-12-02T19:15 | Merge MG6: acceptance walks of invite links, Add by phone number and Spam & blocked; key forwarding to a verified device with no backup | blocked, verified | 7 files, 832 +, 7 - | yes |
| mr-moqui | `6fff06a78` | 2026-12-02T19:13 | Chat-Keys: EncryptedChatFlow is an acceptance walk, and it checks key forwarding with no backup | encryptedchatflow | 1 file, 6 +, 3 - | yes |
| mr-moqui | `183b906c1` | 2026-12-02T19:13 | basic-comms acceptance: browser walks of invite links, Add by phone number and Spam & blocked | blocked | 5 files, 745 +, 3 - | yes |
| mr-moqui | `3e3f02ff1` | 2026-12-02T19:06 | Merge origin/master: request log and production script recheck as conf settings, menuData group fields | origin | 12 files, 173 +, 25 - | yes |
| mr-moqui | `74fbbcef8` | 2026-12-02T18:57 | EncryptedChatFlow: a new device of a user with no key backup reads an older message by key forwarding | encryptedchatflow | 1 file, 81 +, 1 deletion(-) | yes |
| mr-moqui | `8316cd5bb` | 2026-12-02T18:32 | Android: the phone numbers permission counts as asked only once Android's question is | permission | 2 files, 5 +, 2 - | yes |
| mr-moqui | `86dde2e9e` | 2026-12-02T18:21 | Comms-Messaging2 MG3: the bundled screens rewritten; the guides' threads, mail line, verification requests and shell palette; row 6 to Future-Plans | verification | 4 files, 232 +, 19 - | yes |
| mr-moqui | `4c51bf20a` | 2026-12-02T18:19 | Merge MG3: a direct-path move, the shell palette's finds, the mail line per person, verification requests in Chat and the shell, the calling account's disabled row, GroupMe people | path, verification | 14 files, 590 +, 59 - | yes |
| mr-moqui | `5e3d17199` | 2026-12-02T18:18 | ShellSync: its header names the palette's and the verification request's checks | verification | 1 file, 4 +, 2 - | yes |
| mr-moqui | `9aac62063` | 2026-12-02T18:18 | Calls: Move to this device stays on the direct path | path | 5 files, 170 +, 14 - | yes |
| mr-moqui | `b76605e85` | 2026-12-02T18:11 | Another person's request to verify shows in Chat outside an encrypted room and in the shell | encrypted, verify | 4 files, 164 +, 2 - | yes |
| mr-moqui | `7596bb2e9` | 2026-12-02T17:49 | menuData: a path entry's group is its subscreens item's, never a panic | path | 3 files, 82 +, 7 - | yes |
| mr-moqui | `5ce6ba89b` | 2026-12-02T17:47 | Merge PR #273: group field on the path entries of menuData | path | 2 files, 8 +, 8 - | yes |
| mr-moqui | `f8689ca63` | 2026-12-02T12:32 | Merge origin/master: Assist-Presenter AP2 and AP3 | origin | 61 files, 3855 +, 267 - | yes |
| mr-moqui | `1ac94bea7` | 2026-12-02T12:32 | Chat Mesh: no new unsafe for the helper's group kill (rustix's kill_process_group); the clock services in the registry list | kill, kill_process_group, unsafe | 4 files, 15 +, 11 - | yes |
| mr-moqui | `da659fc76` | 2026-12-02T12:24 | Merge origin/master: Chat Mesh CM11b and CM13 to CM16, JMP-Chat2 JC0 to JC2 | origin | 200 files, 14627 +, 1124 - | yes |
| mr-moqui | `aac96af51` | 2026-12-02T11:49 | Chat Mesh CM15 and CM16: the server's addresses unasked, which path is down, the clock; positions out, a channel's label, poll stubs, per-radio gauges | path | 61 files, 2602 +, 107 - | yes |
| mr-moqui | `ced5ce3bb` | 2026-12-02T11:12 | Merge origin/master: JMP-Chat done (JMP-Chat2 JC0 to JC2) | origin | 92 files, 2801 +, 435 - | yes |
| mr-moqui | `d3a55d6e6` | 2026-12-02T10:56 | Merge origin/master: Assist-Presenter AP0 and AP1, Chat Mesh CM13 | origin | 102 files, 10553 +, 725 - | yes |
| mr-moqui | `a3200f054` | 2026-12-02T10:44 | JMP-Chat2 JC2: Jingle calls over a JMP account's own session | session | 21 files, 1093 +, 137 - | yes |
| mr-moqui | `8b2c8be8f` | 2026-12-02T10:02 | Merge origin/master: Assist-Presenter AP0 and AP1, JMP-Chat J7 | origin | 80 files, 7594 +, 303 - | yes |
| mr-moqui | `ed8acdc32` | 2026-12-02T09:54 | JMP-Chat2 JC1: the J6 path ready for a live account | path | 23 files, 1472 +, 193 - | yes |
| mr-moqui | `c6707a833` | 2026-12-02T09:36 | Assist-Presenter AP1: the worker test reads the password field by its role | password | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-moqui | `d8831483b` | 2026-12-02T09:36 | Assist-Presenter AP1: presenter sessions, the read-only sign-in and the browser tool (node side) | sessions, sign-in | 36 files, 2620 +, 14 - | yes |
| mr-moqui | `f4fb8e5c9` | 2026-12-02T08:45 | Assist-Presenter AP0: headless Chromium captures the content tab by title, across browser contexts, under the sandbox | sandbox | 1 file, 32 +, 12 - | yes |
| mr-moqui | `66e2b11da` | 2026-12-02T07:24 | Merge remote-tracking branch 'origin/master' | origin | 80 files, 3444 +, 315 - | yes |
| mr-moqui | `c7013c8dd` | 2026-12-02T05:46 | AS27: Vue SFC refused for an agent that reads content other people wrote | refused | 6 files, 129 +, 16 - | yes |
| mr-moqui | `fd705baa8` | 2026-12-02T05:39 | Merge remote-tracking branch 'origin/master' | origin | 166 files, 14208 +, 385 - | yes |
| mr-moqui | `5e7065f21` | 2026-12-02T05:28 | Chat Mesh CM9: the desktop app's own radio, a path to the server when IP cannot reach it | path | 57 files, 6304 +, 91 - | yes |
| mr-moqui | `00d633c24` | 2026-12-02T05:16 | moqui-mobile: a type for the sign-in waiting slot (clippy type_complexity on Android) | sign-in | 1 file, 4 +, 1 deletion(-) | yes |
| mr-moqui | `b70c3bd57` | 2026-12-02T04:34 | ChatEntities: a stray merge marker left between the mesh admin and airtime blocks | blocks | 1 file, 1 deletion(-) | yes |
| mr-moqui | `f6dc0497f` | 2026-12-02T04:26 | Merge origin/master: LLM-A2A-Assist2 AS13 to AS21 | origin | 55 files, 2454 +, 169 - | yes |
| mr-moqui | `5bd7e4226` | 2026-12-02T04:22 | Merge origin/master: JMP-Chat J3 sms-jmp bridge, XMPP number JIDs and files, Chat Mesh CM3 and CM7, dev reload watching in one batch | origin | 93 files, 11422 +, 318 - | yes |
| mr-moqui | `843e79a10` | 2026-12-02T04:11 | Merge origin/master: JMP-Chat J3, the sms-jmp bridge | origin | 26 files, 1977 +, 15 - | yes |
| mr-moqui | `ca121dc51` | 2026-12-02T03:15 | Merge origin/master: XMPP federation J2d and J2e, dev reload, bundled screens | origin | 24 files, 1110 +, 128 - | yes |
| mr-moqui | `ae1d00656` | 2026-12-02T02:24 | Assist canvas in Chromium 156: an opaque origin's no-cors loads are not refused by the origin check (AS15) | origin, refused | 4 files, 50 +, 4 - | yes |
| mr-moqui | `7e590356a` | 2026-12-02T01:39 | Chat-Mesh: the EU sub-bands' limits and the 1% default budget; a mesh run cannot widen its own access | access, bands, limits | 1 file, 8 +, 2 - | yes |
| mr-moqui | `f6d673823` | 2026-12-02T01:11 | Merge origin/master: Chat Mesh CM3 and CM7 | origin | 58 files, 8307 +, 181 - | yes |
| mr-moqui | `66772f308` | 2026-12-02T00:00 | Merge origin/master: Chat Mesh CM0 to CM5 | origin | 123 files, 14167 +, 367 - | yes |
| mr-moqui | `bfb97b25e` | 2026-12-01T23:55 | Chat-Mesh: a TCP radio's senders count as verified only over a trusted link | verified | 1 file, 4 +, 1 deletion(-) | yes |
| mr-moqui | `7f6c78101` | 2026-12-01T23:54 | Chat Mesh CM7: rooms across several networks name the sender's network and carry an origin mark | origin | 15 files, 1502 +, 28 - | yes |
| mr-moqui | `70a292666` | 2026-12-01T22:56 | Merge origin/master: XMPP federation on the host and remote users in chat (JMP-Chat J2b, J2c) | host, origin | 45 files, 3049 +, 96 - | yes |
| mr-moqui | `68b67cb2e` | 2026-12-01T21:15 | Merge origin/master: dev certificates' leaf key a file, Chat-Mesh decisions | certificates, origin | 6 files, 153 +, 109 - | yes |
| mr-moqui | `07ccf6bdc` | 2026-12-01T20:44 | XMPP federation on the host (JMP-Chat J2b, C3b): the s2s port, SRV, guarded streams and the XmppLink hook | guarded, host | 31 files, 1507 +, 81 - | yes |
| mr-moqui | `9f0f69830` | 2026-12-01T19:29 | Merge origin/master: Themes P1-P7 | origin | 37 files, 2221 +, 51 - | yes |
| mr-moqui | `713bf925e` | 2026-12-01T19:29 | Dev certificates: the leaves' key is a file in runtime/cert, never a secret of the seal | certificates, seal, secret | 5 files, 120 +, 97 - | yes |
| mr-moqui | `1a0a3dc06` | 2026-12-01T19:26 | XMPP s2s protocol (JMP-Chat J2a, C3b): streams, SASL EXTERNAL, dialback, pool and limits | limits | 22 files, 2930 +, 8 - | yes |
| mr-moqui | `2b40c0526` | 2026-12-01T18:37 | Themes P7: Qvt-Client Appearance and Themes for the new tokens, schemes, contrast check, themes, Kiosk policy and Themes screen | tokens | 1 file, 38 +, 5 - | yes |
| mr-moqui | `ec6ac6f3a` | 2026-12-01T18:20 | Themes P1: selection and drawer-path shape tokens, a scheme contrast check, a client guard on locked preferences, Orbitron and Barlow | guard, path, tokens | 24 files, 802 +, 45 - | yes |
| mr-moqui | `1b1d526c1` | 2026-12-01T17:41 | Dev certificates: a key the seal holds is replaced when the leaves' record is gone | certificates, seal | 3 files, 55 +, 10 - | yes |
| mr-moqui | `27f33b129` | 2026-11-30T22:50 | Merge pull request #267 from moqui/shell-password-mask | password | 9 files, 403 +, 15 - | yes |
| mr-moqui | `8bde4d945` | 2026-11-30T17:40 | Merge pull request #266 from moqui/feat/mobile-site-sign-in | sign-in | 12 files, 442 +, 1 deletion(-) | yes |
| mr-moqui | `3ec8b9008` | 2026-11-30T17:23 | Keep the site sign-in screen clear of the system bars | sign-in | 1 file, 17 +, 1 deletion(-) | yes |
| mr-moqui | `f858419af` | 2026-11-30T17:12 | Shell sign-in: the password leaves the field once sent | password, sign-in | 2 files, 33 +, 12 - | yes |
| mr-moqui | `bb2ad3690` | 2026-11-30T17:10 | mobile: sign in to a known web site in the app's own screen | sign in | 12 files, 426 +, 1 deletion(-) | yes |
| mr-moqui | `9691d8587` | 2026-11-30T10:33 | Merge branch 'sealed-fix-b' | sealed | 4 files, 46 +, 3 - | yes |
| mr-moqui | `dddaac0a3` | 2026-11-30T10:12 | Maps packages: a locked owner's build waits before it signs in, as the scheduler passes it by | owner | 1 file, 5 +, 3 - | yes |
| mr-moqui | `760f21c10` | 2026-11-30T10:00 | Sealed-Secrets S1 review: a row that gives no encrypted value writes with no field key | encrypted, sealed, secrets | 3 files, 41 + | yes |
| mr-moqui | `7238ee632` | 2026-11-30T10:00 | Sealed-Secrets S2 follow-up: the V7 session id proof reads the id as the cookie's first part | cookie, sealed, secrets, session | 1 file, 2 +, 1 deletion(-) | yes |
| mr-moqui | `9a7fad990` | 2026-11-30T09:48 | Merge remote-tracking branch 'origin/master' | origin | 65 files, 3079 +, 300 - | yes |
| mr-moqui | `53b60fb40` | 2026-11-30T09:21 | Sealed-Secrets: status after the build, the choices it made as decisions, and the open points settled | sealed, secrets | 1 file, 22 +, 11 - | yes |
| mr-moqui | `3fa6bc0f0` | 2026-11-30T09:21 | Sealed-Secrets S14 review: roll#DkimKey declares reasonCode and is granted beside rotate#Key | sealed, secrets | 3 files, 113 +, 1 deletion(-) | yes |
| mr-moqui | `338b47793` | 2026-11-30T09:15 | Merge remote-tracking branch 'origin/master' | origin | 109 files, 6081 +, 341 - | yes |
| mr-moqui | `f1f7e66e8` | 2026-11-30T09:00 | Merge branch 'sealed-fix-w1' | sealed | 10 files, 284 +, 54 - | yes |
| mr-moqui | `1d1b1a34c` | 2026-11-30T08:59 | Merge branch 'sealed-fix-w2' | sealed | 20 files, 366 +, 36 - | yes |
| mr-moqui | `03093bb33` | 2026-11-30T08:59 | Sealed-Secrets S3 review: rotate-root fails closed when the cluster's members cannot be read | sealed, secrets | 6 files, 89 +, 28 - | yes |
| mr-moqui | `42533fbfe` | 2026-11-30T08:47 | Sealed-Secrets S7c review: an agent run and carried work keep a narrow credential's scope | credential, scope, sealed, secrets | 20 files, 295 +, 36 - | yes |
| mr-moqui | `42008fa11` | 2026-11-30T08:47 | Sealed-Secrets S7c review: a local sign-in round trip keeps the request's narrow scope | scope, sealed, secrets, sign-in | 2 files, 71 + | yes |
| mr-moqui | `2a4744e82` | 2026-11-30T08:42 | Sealed-Secrets S8a review: a repository left at its old relative localPath is refused, naming both places | refused, sealed, secrets | 3 files, 90 +, 3 - | yes |
| mr-moqui | `a207f0db6` | 2026-11-30T08:39 | Merge the dev-aide live eval fixes: the site component named, a bounded check of untrusted text, outcome-based specs | bounded, untrusted | 45 files, 2113 +, 232 - | yes |
| mr-moqui | `c378562eb` | 2026-11-30T08:39 | Untrusted checks: services files' units checked as given, a file's checks bounded in time, MAX_DEPTH 1,000 | bounded, untrusted | 3 files, 304 +, 37 - | yes |
| mr-moqui | `ae2cf386a` | 2026-11-30T08:38 | Sealed-Secrets S3 review: a rotation waits only on members whose build knows a pending one | sealed, secrets | 5 files, 88 +, 4 - | yes |
| mr-moqui | `0e08fd070` | 2026-11-30T08:38 | Sealed-Secrets S3 review: a version promoted late keeps the one before verifying, and a promotion that did nothing is not announced | sealed, secrets, verifying | 2 files, 107 +, 22 - | yes |
| mr-moqui | `595ba0eb1` | 2026-11-30T08:31 | Plans: Sealed-Secrets' open work to Future-Plans, its checks to Testing-Needed, and Remaining-Work's row to what is left | sealed, secrets | 3 files, 50 +, 2 - | yes |
| mr-moqui | `412542482` | 2026-11-30T08:20 | Merge branch 'sealed-b6-w1' | sealed | 15 files, 875 +, 82 - | yes |
| mr-moqui | `23fcee909` | 2026-11-30T08:20 | Merge branch 'sealed-b6-w2' | sealed | 32 files, 729 +, 92 - | yes |
| mr-moqui | `86cc20688` | 2026-11-30T08:18 | Sealed-Secrets S7: the SignInPaths acceptance matrix | sealed, secrets | 3 files, 161 +, 9 - | yes |
| mr-moqui | `7c5f15dc4` | 2026-11-30T08:18 | Sealed-Secrets S8a: a repository's localPath is a name under runtime/git or a path under a listed root | path, sealed, secrets | 14 files, 174 +, 28 - | yes |
| mr-moqui | `6b58ddd6d` | 2026-11-30T08:17 | Sealed-Secrets S14 review: media_token's doc comment is back on media_token | sealed, secrets, token | 1 file, 2 +, 2 - | yes |
| mr-moqui | `ebbcb9b80` | 2026-11-30T08:17 | Sealed-Secrets S13 review: the authorization history is kept under a load's ECA switch, with the deletes of memberships and grants | authorization, sealed, secrets | 10 files, 134 +, 23 - | yes |
| mr-moqui | `ee5369c5c` | 2026-11-30T08:10 | Sealed-Secrets S7c: each password path reads its factor row, and machine peers sign in through the core | password, path, sealed, secrets, sign in | 16 files, 394 +, 55 - | yes |
| mr-moqui | `fcdc276fe` | 2026-11-30T08:10 | Untrusted checks: a turn is waited for at most 5 s, deep valid text is an error, files are sized by their units | untrusted | 6 files, 535 +, 116 - | yes |
| mr-moqui | `ea7883d71` | 2026-11-30T08:05 | Sealed-Secrets S14 review: an SSH host key roll reads the key as the listener does | host, sealed, secrets | 7 files, 109 +, 37 - | yes |
| mr-moqui | `a2ca1e76e` | 2026-11-30T08:03 | Sealed-Secrets S3: rotate-root is refused on a member of a live cluster unless forced | refused, sealed, secrets | 7 files, 65 +, 5 - | yes |
| mr-moqui | `bb91c9d04` | 2026-11-30T07:59 | Sealed-Secrets S7c review: a narrow credential holds only its own scope's sealed permissions, and its work carries the scope | credential, permissions, scope, sealed, secrets | 8 files, 151 +, 12 - | yes |
| mr-moqui | `aab1e4c31` | 2026-11-30T07:57 | Sealed-Secrets S3: a cluster's key rotation waits for every live member, and an emergency reaches them at once | sealed, secrets | 13 files, 810 +, 77 - | yes |
| mr-moqui | `b25495c4a` | 2026-11-30T07:45 | Sealed-Secrets S14 review: a DKIM roll needs KEY_ROTATE and a recent sign-in, and is audited | audited, sealed, secrets, sign-in | 6 files, 148 +, 11 - | yes |
| mr-moqui | `159c407e5` | 2026-11-30T07:39 | Sealed-Secrets: status after batches 4 and 5 | sealed, secrets | 1 file, 9 +, 7 - | yes |
| mr-moqui | `ac0422124` | 2026-11-30T07:32 | Dev agent eval: cleanup restores changed kept files whether or not verify ran | verify | 1 file, 18 +, 10 - | yes |
| mr-moqui | `a5bc83ba0` | 2026-11-30T07:32 | One bounded entry point for checks of untrusted text: moqui_core::script::untrusted | bounded, untrusted | 12 files, 642 +, 174 - | yes |
| mr-moqui | `a9ea17d60` | 2026-11-30T07:23 | Sealed-Secrets S13: AuthzHistory is an audit entity, so no generic read or write reaches it | audit, sealed, secrets | 1 file, 3 + | yes |
| mr-moqui | `cdc21ffe7` | 2026-11-30T07:23 | Agent tools, second review: search's other forms, bounds' own side, a say-back that fails open, per-record keys | bounds | 6 files, 147 +, 56 - | yes |
| mr-moqui | `fcd7dd0ba` | 2026-11-30T07:21 | Merge branch 'sealed-b5-w1' | sealed | 32 files, 1372 +, 134 - | yes |
| mr-moqui | `b46c2cf37` | 2026-11-30T07:21 | Sealed-Secrets S13: who can read a secret as of a date, the authorization history and the Access report | access, authorization, sealed, secret, secrets | 17 files, 802 +, 34 - | yes |
| mr-moqui | `f5e659d2e` | 2026-11-30T07:13 | Merge branch 'sealed-b5-w2' | sealed | 24 files, 804 +, 101 - | yes |
| mr-moqui | `4b5e7700d` | 2026-11-30T07:13 | Sealed-Secrets S14: the DKIM key is rolled under a second selector | sealed, secrets | 12 files, 321 +, 13 - | yes |
| mr-moqui | `7d8fa96d6` | 2026-11-30T07:11 | Sealed-Secrets S7c: one sign-in core, a lock that stops only guesses, and credential scope | credential, scope, sealed, secrets, sign-in | 17 files, 654 +, 102 - | yes |
| mr-moqui | `185f2f3e9` | 2026-11-30T07:02 | Sealed-Secrets S14: the SSH host key is rolled in two steps | host, sealed, secrets | 7 files, 122 +, 2 - | yes |
| mr-moqui | `9a3791e95` | 2026-11-30T07:00 | Sealed-Secrets S5 review: with field encryption off, a whole v2 envelope is refused on write | encryption, refused, sealed, secrets | 3 files, 35 +, 1 deletion(-) | yes |
| mr-moqui | `94c715a7a` | 2026-11-30T06:59 | Dev Assist names only loaded site components; try_service refusals tested; eval cleanup writes back only its own files | refusals | 4 files, 282 +, 73 - | yes |
| mr-moqui | `2559d861b` | 2026-11-30T06:59 | Sealed-Secrets S13 review: the decrypt log is written by its own thread, never the reader's | sealed, secrets | 15 files, 535 +, 99 - | yes |
| mr-moqui | `9a96f1120` | 2026-11-30T06:59 | Dev Assist's JavaScript check reads a spec as the harness does, and its parse is bounded | bounded | 6 files, 146 +, 13 - | yes |
| mr-moqui | `e5eceedb0` | 2026-11-30T06:55 | Sealed-Secrets S14 review: an emergency revokes the upload addresses, counts land on their own key, and only a session emergency ends sessions | sealed, secrets, session, sessions, upload | 12 files, 361 +, 86 - | yes |
| mr-moqui | `314724db2` | 2026-11-30T06:53 | Agent data and approvals, review: a bound's phrase judged by its key, saved values quoted as JSON strings | bound | 2 files, 38 +, 5 - | yes |
| mr-moqui | `9acf4886b` | 2026-11-30T06:52 | Sealed-Secrets S7b review: no write sets an account's canonical form but its rule | sealed, secrets | 9 files, 98 +, 3 - | yes |
| mr-moqui | `4d3f10a6b` | 2026-11-30T06:25 | Agent evals: checks of the outcome, not of one path, where a live Haiku run reached it another way | path | 2 files, 12 +, 8 - | yes |
| mr-moqui | `c2b3d050f` | 2026-11-30T06:24 | Merge branch 'sealed-b4-w1' | sealed | 34 files, 1403 +, 143 - | yes |
| mr-moqui | `8c9b7d2f5` | 2026-11-30T06:24 | Merge branch 'sealed-b4-w2' | sealed | 18 files, 450 +, 16 - | yes |
| mr-moqui | `528076d07` | 2026-11-30T06:23 | Sealed-Secrets S13: the decrypt log and the use log of secrets | sealed, secrets | 32 files, 1119 +, 14 - | yes |
| mr-moqui | `4144a1520` | 2026-11-30T06:20 | System › Access › Groups: the find's text field is labelled "Name or ID", as it matches both | access | 1 file, 2 +, 2 - | yes |
| mr-moqui | `a7372d2e6` | 2026-11-30T06:19 | Agent data: a where key that is a range bound's find parameter (fromDate_from) bounds its field | bound, bounds | 1 file, 53 + | yes |
| mr-moqui | `b428893f5` | 2026-11-30T06:15 | Sealed-Secrets S14: keys rotated by the keyring, the Keys screen, and an emergency that ends every session | sealed, secrets, session | 33 files, 1171 +, 71 - | yes |
| mr-moqui | `e200cdd42` | 2026-11-30T05:57 | Assist live round 1: an authorization off is that one grant, said where it shows; the user's groups in the summary | authorization | 7 files, 204 +, 22 - | yes |
| mr-moqui | `4d230cb76` | 2026-11-30T05:56 | Sealed-Secrets S6: zones fixed in seal.json, an outer node takes no inner seal, and a PASS client secret kept as its digest | seal, sealed, secret, secrets | 12 files, 292 +, 6 - | yes |
| mr-moqui | `79911c3ae` | 2026-11-30T05:53 | Sealed-Secrets S5 review: carried ciphertext is checked on every load path, and a backup carries its keyring first | path, sealed, secrets | 11 files, 261 +, 74 - | yes |
| mr-moqui | `b803184af` | 2026-11-30T05:44 | Sealed-Secrets S15 review: revoke#AllAccess ends each kind in a transaction of its own | sealed, secrets | 2 files, 18 +, 5 - | yes |
| mr-moqui | `800ec5b37` | 2026-11-30T05:43 | Sealed-Secrets S7b review: a username write claims a form only when it gives the username | sealed, secrets | 5 files, 140 +, 5 - | yes |
| mr-moqui | `9385d4030` | 2026-11-30T05:37 | Sealed-Secrets S2 review: a signing purpose's floor, so a refused or expired key stays refused | refused, sealed, secrets | 6 files, 232 +, 72 - | yes |
| mr-moqui | `ee268c431` | 2026-11-30T05:29 | Sealed-Secrets: status after batches 2 and 3 (S1, S2, S4, S5, S7b, S15) | sealed, secrets | 1 file, 7 +, 5 - | yes |
| mr-moqui | `746837764` | 2026-11-30T05:29 | Merge remote-tracking branch 'origin/master' | origin | 94 files, 9999 +, 286 - | yes |
| mr-moqui | `ee7969bbc` | 2026-11-30T04:59 | Sealed-Secrets S5: an EntityValue keeps its opened fields in one lazy box | sealed, secrets | 2 files, 17 +, 6 - | yes |
| mr-moqui | `607896a04` | 2026-11-30T04:56 | Merge branch 'sealed-b3-w1' | sealed | 39 files, 1402 +, 201 - | yes |
| mr-moqui | `d4780fd90` | 2026-11-30T04:56 | Sealed-Secrets S5.3: bulk paths carry no plaintext of an encrypted field, and decrypt none | encrypted, sealed, secrets | 13 files, 341 +, 18 - | yes |
| mr-moqui | `8f376ceca` | 2026-11-30T04:55 | Merge remote-tracking branch 'origin/master' | origin | 175 files, 10564 +, 999 - | yes |
| mr-moqui | `eb87340a7` | 2026-11-30T04:36 | Sealed-Secrets S5.1: a test that sets another crypt pass copies the config, which now clears its pass on drop | sealed, secrets | 1 file, 3 +, 7 - | yes |
| mr-moqui | `857e879eb` | 2026-11-30T04:34 | Merge branch 'master' into sealed-b3-w1 | sealed | 43 files, 1888 +, 131 - | yes |
| mr-moqui | `ee9a66186` | 2026-11-30T04:34 | Sealed-Secrets S5.1: a seal drains, ends a busy process, and the keys leave no copy behind | seal, sealed, secrets | 20 files, 392 +, 19 - | yes |
| mr-moqui | `58b9c232e` | 2026-11-30T04:30 | Merge branch 'sealed-b3-w2' | sealed | 38 files, 1366 +, 57 - | yes |
| mr-moqui | `82bf4bac7` | 2026-11-30T04:27 | Sealed-Secrets S7b: the username collision services in the admin access artifact group | access, sealed, secrets | 1 file, 6 + | yes |
| mr-moqui | `03fc161d1` | 2026-11-30T04:24 | Sealed-Secrets S1/S8a review: a rewrap row under its own savepoint, and no link out of the export roots | sealed, secrets | 7 files, 138 +, 17 - | yes |
| mr-moqui | `365776901` | 2026-11-30T04:20 | Sealed-Secrets S5: an encrypted field is decrypted when it is read, and the entity cache keeps ciphertext | encrypted, sealed, secrets | 6 files, 475 +, 72 - | yes |
| mr-moqui | `7c4223ca3` | 2026-11-30T04:16 | Sealed-Secrets S7b: one canonical form of a username for every sign-in | sealed, secrets, sign-in | 25 files, 652 +, 51 - | yes |
| mr-moqui | `8850e3d58` | 2026-11-30T04:09 | Sealed-Secrets S2 review: the keyring's record is never lowered, and a row put back verifies no longer than the newest binds | sealed, secrets, verifies | 7 files, 529 +, 141 - | yes |
| mr-moqui | `2e20fda4c` | 2026-11-30T03:52 | Sealed-Secrets S1 review: a count by a blind index's value checks the decrypted rows as a list does | sealed, secrets | 4 files, 47 +, 2 - | yes |
| mr-moqui | `a6f548ebc` | 2026-11-30T03:52 | Assist discovery review 2: a policy runs writes only for a background agent, deny records named, the tool turned off named | deny | 12 files, 308 +, 98 - | yes |
| mr-moqui | `6b0fb5516` | 2026-11-30T03:50 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 979 +, 1 deletion(-) | yes |
| mr-moqui | `493b31e88` | 2026-11-30T03:40 | Assist discovery review: asked and not used, the tool that would use a result, user-group items, deny and inherit | deny | 11 files, 752 +, 181 - | yes |
| mr-moqui | `6a2530771` | 2026-11-30T03:32 | Sealed-Secrets S1/S2: rotate field starts the rewrap, and an accepted keyring reset clears the v2-only marks | sealed, secrets | 3 files, 16 + | yes |
| mr-moqui | `cb07a2b2a` | 2026-11-30T03:29 | Merge branch 'sealed-b2-w1' | sealed | 38 files, 2361 +, 485 - | yes |
| mr-moqui | `f121356c3` | 2026-11-30T03:28 | Sealed-Secrets S1.5: the rewrap of encrypted fields, and entities marked v2 only | encrypted, sealed, secrets | 23 files, 1186 +, 210 - | yes |
| mr-moqui | `ac6a0d89c` | 2026-11-30T03:20 | Sealed-Secrets S1: the mail OAuth tests read a stored token back through the facade | sealed, secrets, token | 1 file, 4 +, 2 - | yes |
| mr-moqui | `ba0686aef` | 2026-11-30T03:16 | Assist discovery: the discover tool, and refusals that name what grants them or what the user turned off | refusals | 13 files, 1783 +, 56 - | yes |
| mr-moqui | `1541bd28a` | 2026-11-30T03:15 | Merge branch 'sealed-b2-w2' | sealed | 37 files, 448 +, 110 - | yes |
| mr-moqui | `309620f94` | 2026-11-30T03:14 | Sealed-Secrets S4: secrets read by their handles, the attestation secret from the seal's store | seal, sealed, secret, secrets | 25 files, 260 +, 85 - | yes |
| mr-moqui | `a2f173160` | 2026-11-30T03:14 | Sealed-Secrets S7a/S8a review fixes: script writers only under export, a SIP phone's own check, the surface report goes on | sealed, secrets | 13 files, 188 +, 25 - | yes |
| mr-moqui | `4e549ba19` | 2026-11-30T03:10 | Sealed-Secrets S1.4: an audit copy is bound to its own audit row, and a ciphertext is never clipped | audit, bound, sealed, secrets | 5 files, 232 +, 33 - | yes |
| mr-moqui | `aeaa28ad2` | 2026-11-30T03:10 | Sealed-Secrets S2: sessions and the other signatures under the keyring's versioned purpose keys | sealed, secrets, sessions, signatures | 17 files, 365 +, 119 - | yes |
| mr-moqui | `2f18a6375` | 2026-11-30T02:56 | Sealed-Secrets S2: the keyring keeps every purpose's versions, moqui operator rotate adds one, and machine access moves onto it | access, sealed, secrets | 10 files, 920 +, 52 - | yes |
| mr-moqui | `9be4da24f` | 2026-11-30T02:50 | Sealed-Secrets S1.3: a field found by value is v2 with a blind index; other comparisons are refused | refused, sealed, secrets | 18 files, 944 +, 243 - | yes |
| mr-moqui | `f52bd94c7` | 2026-11-30T02:44 | Assist withholding: an origin narrows only with frames checked and something withheld, and an unreadable stored call is paused | origin | 5 files, 118 +, 19 - | yes |
| mr-moqui | `e8a10c84a` | 2026-11-30T02:42 | Sealed-Secrets S1 review: the keyring's record moves only with rows that open, and a clean database makes its key again | sealed, secrets | 9 files, 475 +, 52 - | yes |
| mr-moqui | `5798e219f` | 2026-11-30T02:34 | Assist withholding: one call narrows a run, the narrowing travels without an origin, and a shadow-only deny still counts | deny, origin | 11 files, 626 +, 127 - | yes |
| mr-moqui | `6bcd2b776` | 2026-11-30T02:31 | Sealed-Secrets: status after batch 1 (S0, S1.1-S1.2, S7a, S8a, S9, S10 packet, S12) | sealed, secrets | 1 file, 6 +, 3 - | yes |
| mr-moqui | `5a19ffd18` | 2026-11-30T02:19 | Sealed-Secrets S1.2: an encrypted field is read with the key it is bound to | bound, encrypted, sealed, secrets | 5 files, 117 +, 2 - | yes |
| mr-moqui | `1c77128d3` | 2026-11-30T02:19 | Sealed-Secrets S1.1: the v2 field format and the keyring | sealed, secrets | 30 files, 1731 +, 208 - | yes |
| mr-moqui | `86e1c1327` | 2026-11-30T01:50 | Assist withholding, core: a user's turned-off authorizations and permissions narrow every check of a narrowed session | authorization, permissions, session | 14 files, 1391 +, 72 - | yes |
| mr-moqui | `3a32567b7` | 2026-11-30T01:45 | Sealed-Secrets S10: a review packet for an outside reviewer of the stored secrets | sealed, secrets | 2 files, 56 + | yes |
| mr-moqui | `11ee18d0d` | 2026-11-30T01:45 | Sealed-Secrets S0: the secret inventory, and the plan's stale facts of §2.1 and §3.3 | sealed, secret, secrets | 2 files, 79 +, 27 - | yes |
| mr-moqui | `9816b4aa4` | 2026-11-30T01:45 | Sealed-Secrets S8a: a backup's and an export's place is a name under a fixed root | sealed, secrets | 14 files, 222 +, 50 - | yes |
| mr-moqui | `846b5797d` | 2026-11-30T01:29 | Sealed-Secrets S12: moqui operator surface reports the node's role surface | sealed, secrets | 16 files, 472 +, 15 - | yes |
| mr-moqui | `f9cd6828f` | 2026-11-30T01:09 | Sealed-Secrets S9: unsafe production starts are refused | refused, sealed, secrets, unsafe | 13 files, 344 +, 16 - | yes |
| mr-moqui | `58a23b392` | 2026-11-30T00:26 | Calls: a stage change's revision reaches the call's view, so Add person and the other call actions are not refused as stale | refused | 2 files, 22 + | yes |
| mr-moqui | `0e6b22014` | 2026-11-29T23:07 | mobile: an answer cut part way names its cause and the host (follow-up to PR #260) | host | 3 files, 94 +, 8 - | yes |
| mr-moqui | `0d900ac61` | 2026-11-29T19:50 | mobile: a web request that fails names its cause and the host | host | 3 files, 169 +, 3 - | yes |
| mr-moqui | `5bc9364b3` | 2026-11-29T04:41 | fix(rtc): keep bandwidth probes ready for video | bandwidth | 2 files, 53 +, 6 - | yes |
| mr-moqui | `a485a4b81` | 2026-11-29T05:05 | Android: an account's removal blocks its pages before they close; the screen share walk in the Tests list (follow-up to PRs #250, #245) | blocks | 5 files, 32 +, 25 - | yes |
| mr-moqui | `b4a092348` | 2026-11-29T03:51 | qvt shell drawer: width dragged at its right border, to the rail under 140px and back; the rail shows the open path three levels deep | path | 6 files, 226 +, 29 - | yes |
| mr-moqui | `bde9ee276` | 2026-11-29T03:50 | LLM audit lists: statuses by description and dates formatted, not status ids and epoch milliseconds (AI-UI-007) | audit | 3 files, 37 +, 16 - | yes |
| mr-moqui | `9fe5bfec0` | 2026-11-28T19:13 | Merge remote-tracking branch 'origin/master' | origin | 13 files, 357 +, 78 - | yes |
| mr-moqui | `42e3998f5` | 2026-11-28T17:55 | Merge remote-tracking branch 'origin/master' | origin | 8 files, 277 +, 29 - | yes |
| mr-moqui | `919135fe1` | 2026-11-28T17:44 | AS9: CORS for /a2a, for the origins llm-facade/a2a@allow-origins lists | origins | 9 files, 190 +, 9 - | yes |
| mr-moqui | `7c5c5e2d5` | 2026-11-28T17:20 | AS5: the screen tool answers a path that names no screen with the nearest screens of the user's menus | path | 5 files, 71 +, 19 - | yes |
| mr-moqui | `4eda68b72` | 2026-11-28T14:04 | Merge remote-tracking branch 'origin/master' | origin | 68 files, 921 +, 220 - | yes |
| mr-moqui | `affcb1b2e` | 2026-11-28T10:41 | Terminal TF6 run live: sudo runs only a binary root alone can change, and a session ends with its program | session | 13 files, 446 +, 61 - | yes |
| mr-moqui | `a9622644c` | 2026-11-28T10:17 | Terminal tool: a test of its approval asked once per session in a run, and the dev agent may end a session | session | 3 files, 258 +, 1 deletion(-) | yes |
| mr-moqui | `cb50ae744` | 2026-11-28T10:09 | Merge remote-tracking branch 'origin/master' | origin | 59 files, 2217 +, 286 - | yes |
| mr-moqui | `4baf85c39` | 2026-11-28T08:57 | Merge remote-tracking branch 'origin/master' | origin | 136 files, 5929 +, 1112 - | yes |
| mr-moqui | `02197c0c1` | 2026-11-28T08:51 | Merge remote-tracking branch 'origin/master' | origin | 4 files, 26 +, 19 - | yes |
| mr-moqui | `eaea9cffe` | 2026-11-28T08:24 | Merge remote-tracking branch 'origin/master' | origin | 356 files, 16314 +, 1484 - | yes |
| mr-moqui | `147a4a927` | 2026-11-28T07:21 | Agent Code: cloudSpeechCredentials out of the settings schema until secret sources | credentials, secret | 3 files, 14 +, 6 - | yes |
| mr-moqui | `20ef7fa25` | 2026-11-28T07:08 | Merge remote-tracking branch 'origin/master' | origin | 251 files, 5813 +, 1137 - | yes |
| mr-moqui | `af6e39766` | 2026-11-28T06:48 | mobile: register_or_retry without a return clippy calls needless on the desktop host | host | 1 file, 5 +, 6 - | yes |
| mr-moqui | `7240c49d9` | 2026-11-28T06:33 | Merge remote-tracking branch 'origin/master' | origin | 52 files, 7804 +, 409 - | yes |
| mr-moqui | `ee43ff4ea` | 2026-11-28T06:09 | CalcGrid: a dataset scopes its rows by its definition, not by the filter one caller gets | scopes | 4 files, 45 +, 12 - | yes |
| mr-moqui | `2bf6eadca` | 2026-11-28T05:57 | CalcGrid dataset sheets: stable columns, a cut read kept, no unfiltered dataset under a scoped profile | scoped | 7 files, 207 +, 44 - | yes |
| mr-moqui | `8bab26696` | 2026-11-28T04:06 | moqui-host: allow the terminal's unix-only helpers to go unused on Windows | host | 3 files, 3 +, 1 deletion(-) | yes |
| mr-moqui | `68e8fe5d4` | 2026-11-28T04:55 | CalcGrid CG3.2 review: the cell typed into fixed, snap scrolls, boxes bounded | bounded | 5 files, 210 +, 24 - | yes |
| mr-moqui | `e707e41e4` | 2026-11-28T03:19 | mobile: a media relay that asks the host for bounded ranges | bounded, host | 4 files, 173 +, 1 deletion(-) | yes |
| mr-moqui | `aeca5d94d` | 2026-11-28T03:19 | mobile: web_request on a blocking thread | blocking | 1 file, 9 +, 3 - | yes |
| mr-moqui | `ca48e60bc` | 2026-11-28T03:19 | Mobile: a server page's web request through the app, with a host allow-list | host | 9 files, 342 +, 3 - | yes |
| mr-moqui | `829f77d67` | 2026-11-28T04:15 | Merge CG4: CalcGrid in dashboards (dataset parameters in the panel editors, a document's chart as a panel, a workbook uploaded under a profile, a saved overlay checked at open) | uploaded | 33 files, 2762 +, 255 - | yes |
| mr-moqui | `b4c04892a` | 2026-11-28T04:08 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 29 +, 2 - | yes |
| mr-moqui | `4326a45b8` | 2026-11-28T04:08 | Runtime-Config RC7 part 1: a self-signed certificate while HTTPS has none of its own | certificate, signed | 21 files, 1363 +, 308 - | yes |
| mr-moqui | `99a756962` | 2026-11-28T04:07 | CalcGrid CG4 final check: sound number formats, a rename always free, sizes bounded both ways | bounded | 6 files, 214 +, 34 - | yes |
| mr-moqui | `d6bbd1c0e` | 2026-11-28T04:04 | CalcGrid: undo steps held to the rule bounds, refused steps passed by, sheets by id | bounds, refused | 4 files, 215 +, 18 - | yes |
| mr-moqui | `c6a72e865` | 2026-11-28T03:45 | Merge remote-tracking branch 'origin/master' | origin | 29 files, 1769 +, 236 - | yes |
| mr-moqui | `e8b83b82c` | 2026-11-28T03:43 | moqui-host: the in-process terminal link builds without axum again | host | 1 file, 29 +, 2 - | yes |
| mr-moqui | `ea3429218` | 2026-11-28T03:03 | CalcGrid CG4 review: a saved overlay held at open, choices by own grant, upload hardening | upload | 14 files, 510 +, 142 - | yes |
| mr-moqui | `8a689606e` | 2026-11-28T02:57 | CalcGrid sheet: rules named by what they are, ratings held, references escaped | escaped | 3 files, 65 +, 13 - | yes |
| mr-moqui | `19cf136f7` | 2026-11-28T02:56 | CalcGrid: conditional formats and merges bounded, and rule undo by what it touched | bounded | 7 files, 937 +, 297 - | yes |
| mr-moqui | `7bf8fca43` | 2026-11-28T02:46 | Merge remote-tracking branch 'origin/master' | origin | 76 files, 6358 +, 313 - | yes |
| mr-moqui | `6e13319f8` | 2026-11-28T02:29 | CalcGrid: limits on unmerge and on a sheet's conditional formats | limits | 3 files, 74 +, 6 - | yes |
| mr-moqui | `11cd69276` | 2026-11-28T02:24 | CalcGrid CG4.4: a workbook uploaded under a profile, over an offered entity | uploaded | 11 files, 518 +, 25 - | yes |
| mr-moqui | `1a86dde37` | 2026-11-28T01:53 | Merge remote-tracking branch 'origin/master' | origin | 127 files, 7698 +, 492 - | yes |
| mr-moqui | `50807f913` | 2026-11-28T01:45 | SSH attach test: the browser's window watches on when SSH takes the session (Terminal-Fancy2 D7) | session | 1 file, 7 +, 3 - | yes |
| mr-moqui | `93fe83c4f` | 2026-11-28T01:23 | Merge remote-tracking branch 'origin/master' | origin | 61 files, 5337 +, 171 - | yes |
| mr-moqui | `7cecf961c` | 2026-11-28T01:12 | Terminal TF7: the thread kind, a host session of an agent conversation under a crate's policy | host, session | 25 files, 1133 +, 44 - | yes |
| mr-moqui | `53b25bb0b` | 2026-11-28T01:12 | Terminal CG3: a link's own room frames pass its rate bound, and its thread is tried once | bound | 5 files, 117 +, 64 - | yes |
| mr-moqui | `3671a7cfb` | 2026-11-28T00:47 | Terminal TF6: host sessions as people's own OS accounts, by a sudo-gated term-exec | host, sessions | 22 files, 1176 +, 13 - | yes |
| mr-moqui | `ca90b7dde` | 2026-11-28T00:25 | Terminal TF5: recording a session's output, history mode, and the holder's protocol 2 | session | 28 files, 1839 +, 57 - | yes |
| mr-moqui | `9b6fdf554` | 2026-11-28T00:00 | Terminal TF4: windows that watch a session, and sharing it with other users | session | 22 files, 1210 +, 93 - | yes |
| mr-moqui | `3d18d3c5c` | 2026-11-27T23:57 | Merge remote-tracking branch 'origin/master' | origin | 55 files, 3130 +, 163 - | yes |
| mr-moqui | `df1238112` | 2026-11-27T23:55 | Runtime-Config RC4: ListenerServices, LISTENER_CONTROL, the guards and the operator socket commands | guards | 46 files, 3937 +, 91 - | yes |
| mr-moqui | `22784091e` | 2026-11-27T23:40 | Terminal TF2 and TF3: a session's screen as text, and sessions driven by a program | session, sessions | 46 files, 2728 +, 47 - | yes |
| mr-moqui | `9bfc6b467` | 2026-11-27T21:41 | Merge remote-tracking branch 'origin/master' | origin | 79 files, 728 +, 309 - | yes |
| mr-moqui | `93d2c99df` | 2026-11-27T15:24 | Merge remote-tracking branch 'origin/master' | origin | 370 files, 4984 +, 983 - | yes |
| mr-moqui | `206e699dc` | 2026-11-27T13:33 | Merge remote-tracking branch 'origin/master' | origin | 91 files, 6758 +, 574 - | yes |
| mr-moqui | `23808e37b` | 2026-11-27T11:45 | Desktop build: Ubuntu needs no cmake or ninja; a tool install renames onto its path, never into it | path | 3 files, 5 +, 5 - | yes |
| mr-moqui | `6060fb7b6` | 2026-11-27T11:43 | Agent Code plan: P0's REST and MCP refuse while /agentws is off; the socket handler's path | path, refuse | 3 files, 12 +, 12 - | yes |
| mr-moqui | `bc4e350d2` | 2026-11-27T11:26 | ec.llm.embed: a tested answer, the call path's refusal, typed items, no late request | path, refusal | 4 files, 178 +, 29 - | yes |
| mr-moqui | `a423617a2` | 2026-11-27T11:19 | Agent Code plan: settings as conf attributes, O9 open, key scopes and the /agentws gate | scopes | 12 files, 119 +, 47 - | yes |
| mr-moqui | `f7a737845` | 2026-11-27T11:18 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 2 +, 2 - | yes |
| mr-moqui | `49c61ee82` | 2026-11-27T11:07 | Merge PR #215: Let ec.user.loginUserKey sign in a scoped key | login, scoped, sign in | 4 files, 13 +, 8 - | yes |
| mr-moqui | `06dc8b949` | 2026-11-27T11:07 | dev-aide: the scratch runtime's run path is read only by the unix tests | path | 1 file, 2 +, 1 deletion(-) | yes |
| mr-moqui | `9efbf257f` | 2026-11-27T10:16 | Acceptance: an added or changed test runs alone; a component's whole suite only with the user's permission | permission | 6 files, 15 +, 11 - | yes |
| mr-moqui | `af1b6d7d0` | 2026-11-27T10:12 | Merge origin/master: Maps-Offline and Location-Sharing finished and archived | origin | 188 files, 11971 +, 742 - | yes |
| mr-moqui | `1b83977b5` | 2026-11-27T08:43 | Location-Sharing LL7 follow-up: the apps' blocking commands on the shared helper, the walk's cleanup, the script route | blocking | 10 files, 175 +, 59 - | yes |
| mr-moqui | `64973a05a` | 2026-11-27T07:53 | Locks: cookie 0.18.3 and url 2.5.9 (RUSTSEC-2026-0594, RUSTSEC-2026-0592) in the root and app locks | cookie | 4 files, 18 +, 19 - | yes |
| mr-moqui | `39d2ea1d6` | 2026-11-27T06:39 | Location-Sharing LL5: owner-only opt-in proven, the opt-in's ends tested, the caller's change reason kept | owner | 6 files, 102 +, 54 - | yes |
| mr-moqui | `5feaf4b30` | 2026-11-27T06:37 | Location-Sharing LL6 second review: the tab's secret cleared on an ended link, one render of the guest page | secret | 6 files, 42 +, 15 - | yes |
| mr-moqui | `05447e2e3` | 2026-11-27T06:08 | Location-Sharing LL4 review minors: revokes after commit, ChatLiveShare cleaned, owner-checked | owner | 16 files, 107 +, 28 - | yes |
| mr-moqui | `46e9d6320` | 2026-11-27T05:51 | Location-Sharing LL5 review: the XMPP app's location feeds a share only by the owner's opt-in, to its XMPP contacts only | owner | 12 files, 448 +, 194 - | yes |
| mr-moqui | `fc6754bf5` | 2026-11-27T05:50 | Location-Sharing LL5 review: the XMPP session ends a share at its time, and answers a publish as taken or not-allowed | session | 5 files, 180 +, 31 - | yes |
| mr-moqui | `c1efa8368` | 2026-11-27T05:48 | Location-Sharing LL4 review: a lost sign-in stops the sender, the room's removals and blocks narrow its live shares | blocks, sign-in | 18 files, 531 +, 129 - | yes |
| mr-moqui | `90c1636a2` | 2026-11-27T05:39 | Location-Sharing LL6: guest links, the public page Maps/SharedLocation at /location/<selector>#<secret> | secret | 18 files, 716 +, 33 - | yes |
| mr-moqui | `c463c955a` | 2026-11-27T04:28 | Maps-Offline: OF4 built; a UserLoginHistory key clash in Remaining-Work | login | 2 files, 3 +, 2 - | yes |
| mr-moqui | `45f72685c` | 2026-11-27T04:10 | Merge remote-tracking branch 'origin/master' | origin | 37 files, 1523 +, 149 - | yes |
| mr-moqui | `8a51afe53` | 2026-11-27T03:55 | Location-Sharing LL3 fourth review: the phone sends its confirmed audience version, a paused share is kept, the dialog's focus guard | guard | 14 files, 342 +, 218 - | yes |
| mr-moqui | `4a16eb2bb` | 2026-11-27T03:55 | Location-Sharing LL3 fourth review: an audience version the device's reports must carry, refused before anything is written | refused | 12 files, 172 +, 73 - | yes |
| mr-moqui | `75d82547e` | 2026-11-27T03:42 | Mail Setup names a refused sign-in instead of a dead port (COM-UI-040) | refused, sign-in | 7 files, 345 +, 46 - | yes |
| mr-moqui | `bd52c8fbe` | 2026-11-27T03:26 | Location-Sharing LL3 third review: the dialog guards the audience too, and resists tapjacking | guards | 16 files, 502 +, 83 - | yes |
| mr-moqui | `426272900` | 2026-11-27T03:22 | Offline Maps in the apps: savePlace's services throw, and only their own refusal is an error | refusal | 3 files, 40 +, 31 - | yes |
| mr-moqui | `b8435c98c` | 2026-11-27T02:21 | Location-Sharing LL3 review: a report posts within 15 s, a proxy's 408 or 429 waits, a renewal retries | proxy | 3 files, 218 +, 2 - | yes |
| mr-moqui | `b38ea3eef` | 2026-11-27T01:50 | Offline Maps in the apps: address search in the host and places through the outbox | host | 22 files, 659 +, 21 - | yes |
| mr-moqui | `c6b829f09` | 2026-11-27T01:47 | Location sharing LL2 fourth review: Open in Maps shows, a failed read said, the session's hash kept current | session | 8 files, 73 +, 18 - | yes |
| mr-moqui | `812192402` | 2026-11-27T01:36 | Merge remote-tracking branch 'origin/master' | origin | 11 files, 237 +, 24 - | yes |
| mr-moqui | `c182c585c` | 2026-11-27T01:29 | Location sharing LL2 third review: a closed Browse starts no watch, a failed read said, the session's hash | session | 4 files, 79 +, 22 - | yes |
| mr-moqui | `8d9e57e83` | 2026-11-27T01:13 | Location sharing LL2 second review: failed reads hide nothing, no send after close, the chip for every owner | owner | 21 files, 241 +, 76 - | yes |
| mr-moqui | `23c7d9962` | 2026-11-27T00:59 | Map packages in the apps: the scheme path, the commands and PackageDownloadWorker | path | 29 files, 1045 +, 21 - | yes |
| mr-moqui | `55f249397` | 2026-11-27T00:25 | Location sharing LL2 review: Browse's sending, its banners and storage, Directions, the docs and tests | banners | 9 files, 290 +, 118 - | yes |
| mr-moqui | `051056c7c` | 2026-11-26T23:39 | Map packages: a locked-out owner's build waits, a queued run is not stalled, the spec waits for the run's end | owner | 4 files, 124 +, 46 - | yes |
| mr-moqui | `ff1fb2ec1` | 2026-11-26T23:23 | Location sharing LL1 fourth review: a per-owner lock row, the cap on the snapshot, the dropped told, the gap stated | owner | 8 files, 187 +, 132 - | yes |
| mr-moqui | `584072af6` | 2026-11-26T23:18 | Map packages: a dead or refused build never holds the queue; one scheduler, after the commit | refused | 4 files, 224 +, 70 - | yes |
| mr-moqui | `7fe1c8d6f` | 2026-11-26T22:57 | Maps extract: one zoom at a time, bounded memory, a run that is no longer the package's stops | bounded | 4 files, 336 +, 157 - | yes |
| mr-moqui | `750761be4` | 2026-11-26T22:46 | Location sharing LL1 second review: one fixed grid, memberships written after the entry, the re-add audited and named | audited | 5 files, 260 +, 121 - | yes |
| mr-moqui | `6ca971038` | 2026-11-26T22:28 | Location sharing LL1 review: group audiences by membership at the add, a secret-offset grid, limits, bounded clean | bounded, limits, secret | 7 files, 495 +, 211 - | yes |
| mr-moqui | `4238ea536` | 2026-11-26T22:26 | Agent data tool: refuse the entities the generic tools keep from a request | refuse | 2 files, 19 +, 1 deletion(-) | yes |
| mr-moqui | `d0b00e85c` | 2026-11-26T22:26 | Merge remote-tracking branch 'origin/master' | origin | 39 files, 1383 +, 510 - | yes |
| mr-moqui | `27bb2c6f1` | 2026-11-26T21:45 | XMPP PEP: one trim on both sides, and a services refusal is forbidden | refusal | 6 files, 69 +, 22 - | yes |
| mr-moqui | `6d06646e5` | 2026-11-26T21:12 | XMPP PEP: the geoloc refusal at the services too | refusal | 5 files, 87 +, 9 - | yes |
| mr-moqui | `ac378bf7b` | 2026-11-26T21:03 | Maps providers: a COG host is tested by a range read of a COG | host | 6 files, 188 +, 66 - | yes |
| mr-moqui | `eb2914c93` | 2026-11-26T20:50 | XMPP PEP: refuse the geoloc node until live location sharing maps it | refuse | 4 files, 103 +, 2 - | yes |
| mr-mantle | `496a3284` | 2026-12-20T14:47 | A new store gets its organization's currency; a call's invitations go out | organization | 2 files, 20 +, 10 - | no |
| mr-mantle | `196c5538` | 2026-12-20T14:47 | A signed-in buyer's approved Shop order is fulfilled again | signed | 2 files, 10 +, 10 - | no |
| mr-mantle | `839cde5b` | 2026-12-19T15:06 | Batch catalog readiness across authorized organizations | organization | 5 files, 201 +, 40 - | yes |
| mr-mantle | `de2e7c43` | 2026-12-19T07:31 | Permission checks ask Access.has(), so an administrator is not shut out | access, permission | 4 files, 6 +, 6 - | yes |
| mr-mantle | `25573a8d` | 2026-12-18T22:06 | Merge remote-tracking branch 'origin/master' | origin | 277 files, 3461 +, 1031 - | yes |
| mr-mantle | `2c664628` | 2026-12-18T21:29 | Merge origin/master to align relationship keys and stable references with authorization filters | authorization, origin | 58 files, 1650 +, 227 - | yes |
| mr-mantle | `7afebef2` | 2026-12-18T20:50 | Keep Smithy internal lookups within the checked project and review scope | scope | 5 files, 61 +, 26 - | yes |
| mr-mantle | `d0d9e0df` | 2026-12-18T20:26 | Preserve scoped business operations and queued work with nested authorization enabled | authorization, scoped | 61 files, 482 +, 194 - | yes |
| mr-mantle | `9bb44189` | 2026-12-18T14:44 | Keep internal shell counts scoped and check mail and device work under its real actor | scoped | 6 files, 57 +, 8 - | yes |
| mr-mantle | `795482eb` | 2026-12-18T14:26 | Apply assignment, organization and audience filters to business reads and nested operations | organization | 70 files, 606 +, 209 - | yes |
| mr-mantle | `d555480b` | 2026-12-18T14:23 | Resolve the working organization once for scoped accounting operations and payment runs | organization, scoped | 21 files, 154 +, 102 - | yes |
| mr-mantle | `5c7b9eda` | 2026-12-18T14:13 | Resolve inherited facility owners for inventory requests and shipment loads | owners | 6 files, 63 +, 25 - | yes |
| mr-mantle | `a7d9b0fb` | 2026-12-18T14:07 | Scope purchase and return policies by member and selected organization | organization, scope | 2 files, 18 + | yes |
| mr-mantle | `03a094f9` | 2026-12-18T13:36 | Filter store children by organization and scope owner-specific configuration | organization, owner, scope | 3 files, 103 +, 1 deletion(-) | yes |
| mr-mantle | `a8090156` | 2026-12-18T13:35 | Derive organization reach and exceptional rights from protected area grants | organization, protected | 103 files, 374 +, 363 - | yes |
| mr-mantle | `96b5a088` | 2026-12-18T13:32 | Check support queue ownership and team visibility on case reads and changes | ownership | 4 files, 70 +, 10 - | yes |
| mr-mantle | `edcac258` | 2026-12-18T13:21 | Enforce request audiences, employer and payroll privacy and ledger organization filters | organization, privacy | 12 files, 623 +, 2 - | yes |
| mr-mantle | `97fc615e` | 2026-12-18T13:21 | Identify area administrators by the effective protected root grant | protected | 2 files, 25 +, 4 - | yes |
| mr-mantle | `e555ebf3` | 2026-12-18T13:18 | Pin the selected organization for delegated work and rebuild current scopes | organization, scopes | 7 files, 95 +, 7 - | yes |
| mr-mantle | `0f129c54` | 2026-12-18T13:04 | Scope inventory and facility rows through their owners and required view members | owners, scope | 23 files, 393 +, 57 - | yes |
| mr-mantle | `1b0e22d6` | 2026-12-18T13:00 | Scope contact and payment views to their parties and filter journals by organization | organization, scope | 5 files, 76 +, 7 - | yes |
| mr-mantle | `ee1a2ae7` | 2026-12-18T08:53 | Merge remote-tracking branch 'origin/master' into assist2/lane3 | origin | 477 files, 6070 +, 4006 - | yes |
| mr-mantle | `e719b80a` | 2026-12-18T08:12 | Edit services refuse a save of a row changed since the form read it | refuse | 15 files, 389 +, 45 - | yes |
| mr-mantle | `ed780ea6` | 2026-12-18T06:52 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 51 +, 16 - | yes |
| mr-mantle | `0a1f43ab` | 2026-12-18T05:29 | Shapes: tokens and paths keyed by ids, the organization on the rows | organization, tokens | 19 files, 80 +, 31 - | yes |
| mr-mantle | `e94d2dde` | 2026-12-18T01:05 | Merge origin/master: WorkRequirementFulfillment restored, with its services and status rule, and OrderProcureToPayBasicFlow in UTC | origin | 8 files, 1151 +, 20 - | yes |
| mr-mantle | `131d5ef3` | 2026-12-17T22:20 | Orders: release#OrderHold refuses a person a Credit hold, which only release#CreditHold releases, checks a Payment hold's organization, and release#PersonOrderHold releases a person's hold alone (Big-Reviews1 B-4, review) | organization, refuses | 2 files, 92 +, 7 - | yes |
| mr-mantle | `3f7af61c` | 2026-12-17T22:12 | Work calendars: a resource administrator never sets the holidays of a party's own working-hours calendar (its business clock), even one a work center uses, and only of a calendar its work center's organization owns (Big-Reviews1 small faults 10, review) | organization | 3 files, 46 +, 22 - | yes |
| mr-mantle | `da2b3d02` | 2026-12-17T22:06 | search#Universal and search#MantleFiltered find a project, task, event or request by a party row only while the row is current (parties.partyThruDate empty or later than now): the scope clause of SearchScope.js is a child query of one row with the party and the date, now that the search backend compares a date in a child list, so a party whose time on a record ended no longer finds it by that row; the TODO goes | scope | 4 files, 72 +, 20 - | yes |
| mr-mantle | `290e2c12` | 2026-12-17T22:05 | Orders: approve#Order refuses a person an order of another organization than theirs, as hold# and release#OrderHold do, so an approver reached outside the order's screen meets the same scope (Big-Reviews1 B-4) | organization, refuses, scope | 3 files, 38 +, 3 - | yes |
| mr-mantle | `1d1941e4` | 2026-12-17T22:02 | Work calendars: store#CalendarHolidays takes Manufacturing's own resource right for a work center's production calendar: a holder of METHOD_RESOURCES whose organizations hold a work center on the calendar may set its People holiday calendar (Big-Reviews1 small faults 10, the owner's call on 3.8) | organization, owner | 3 files, 63 +, 2 - | yes |
| mr-mantle | `d80e4b63` | 2026-12-17T21:58 | Calendars: a projected calendar's owner may name the record an event shows (recordEntityName, recordId), so an app's calendar links its page; My work orders names each work order and the Campaign calendar each campaign (Big-Reviews1 small faults 7) | owner | 3 files, 12 +, 4 - | yes |
| mr-mantle | `ff21c318` | 2026-12-17T21:51 | Product copy drafts are ready only with an enabled model on an enabled endpoint, and send only the owner's catalog categories; a product image's sizes made again replace the earlier copies (Big-Reviews1 E:B-9, E:A2-05, review of r2-home) | owner | 2 files, 91 +, 11 - | yes |
| mr-mantle | `fef67444` | 2026-12-17T21:40 | Git review: a review comment on a merge request Smithy does not keep takes the same operation-key rule as Smithy's post: sent again with its key it is answered by the first and tells no one again, and the key with another comment is refused (Big-Reviews1 small faults 4) | refused | 2 files, 27 +, 6 - | yes |
| mr-mantle | `5b965637` | 2026-12-17T21:14 | Merge br/r1-wh: Big-Reviews1 remainder, warehouse and shipping joins; the rest of NEW-1 guarded | guarded | 20 files, 1019 +, 21 - | yes |
| mr-mantle | `2fc5cda6` | 2026-12-17T21:14 | Merge br/r1-acct: Big-Reviews1 remainder, accounting and banking joins; governed documents refused to non-Tools export and view | banking, refused | 22 files, 1421 +, 30 - | yes |
| mr-mantle | `46ef917c` | 2026-12-17T21:03 | Imports: the catalog, payroll exchange and attendance importers take a workbook's sheet through ec.resource.readSheet, bounded, as the framework's wizard does (Big-Reviews1 remainder, with 6.6) | bounded | 10 files, 298 +, 15 - | yes |
| mr-mantle | `58b2624a` | 2026-12-17T20:58 | Carrier address check: a person's validate#PostalAddress needs the right to an owner of the address and a gateway of their organizations (Big-Reviews1 E:C1-9, NEW-1) | organization, owner | 5 files, 118 +, 8 - | yes |
| mr-mantle | `8caeaeaf` | 2026-12-17T20:56 | Rates: say that the ECB fetch, which refuses internal addresses, goes direct and not through HTTPS_PROXY (Big-Reviews1 C1-11, review) | proxy, refuses | 2 files, 6 +, 2 - | yes |
| mr-mantle | `ad133e85` | 2026-12-17T20:56 | Bank files: a file's text needs its bank account named and checked before the file is looked up (Big-Reviews1 C1-10, review) | bank | 3 files, 16 +, 9 - | yes |
| mr-mantle | `fdf0f56d` | 2026-12-17T20:38 | queue#NoticeText says it is unwired on purpose: which notices go by text, and their throttling, are the owner's to decide (Big-Reviews1 6.11, D-11 review) | owner | 2 files, 3 +, 1 deletion(-) | yes |
| mr-mantle | `01b8db60` | 2026-12-17T20:38 | update#Case refuses a type the case's queue does not take (TYPE_NOT_OFFERED) and any move into or out of a warranty claim or a people case (TYPE_OWNED) (Big-Reviews1 6.11, B-8 review) | refuses | 2 files, 33 +, 3 - | yes |
| mr-mantle | `e6400d10` | 2026-12-17T19:37 | update#Case sets a case's type, one its organization service-enables (TYPE_UNAVAILABLE otherwise), so a suggested type can be confirmed (Big-Reviews1 6.11, B-8) | organization | 3 files, 21 +, 2 - | yes |
| mr-mantle | `7600ee24` | 2026-12-17T19:36 | Banking: a bank line that matches nothing recorded as a bank fee, interest or a receipt, at its own amount and day (Big-Reviews1 C1-3) | bank, banking | 3 files, 354 +, 1 deletion(-) | yes |
| mr-mantle | `1ceea55a` | 2026-12-17T19:23 | Bank files: a bank account's payment files listed, and one's text read, by a payment run approver of its organization (Big-Reviews1 C1-10) | bank, organization | 4 files, 164 +, 1 deletion(-) | yes |
| mr-mantle | `9b84eecf` | 2026-12-17T19:18 | Bank files: sending a payment file to the bank and cancelling one need payment run approval in its organization (Big-Reviews1 C1-10) | bank, organization | 2 files, 50 +, 11 - | yes |
| mr-mantle | `3abecc92` | 2026-12-17T16:32 | Merge origin/master: Assist-Upgrades2 | origin | 2 files, 214 +, 34 - | yes |
| mr-mantle | `b46345b8` | 2026-12-17T15:10 | A search that put its term through likeText into a like condition uses the contains operator, with the same case handling: contains escapes the term itself and writes ESCAPE for the database, so the copies that escaped it by hand go where nothing else calls them (Big-Reviews1 5.2, 4.2) | escape, escaped | 31 files, 43 +, 83 - | yes |
| mr-mantle | `479ce95d` | 2026-12-17T09:44 | Merge origin/master: Big-Reviews1 5.2's script library, 4.6, 4.8, 1.10, 6.6 and the sweeps' preparations | origin | 35 files, 308 +, 248 - | yes |
| mr-mantle | `3a886a1f` | 2026-12-17T07:41 | Merge origin/master: Big-Reviews1 batches b2 to b7 | origin | 143 files, 3726 +, 2833 - | yes |
| mr-mantle | `eb48690e` | 2026-12-17T07:32 | A retained content edit conflict takes a sequenced id; it is read only through its document's access check (Big-Reviews1 5.3, R:B1-15, review) | access | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-mantle | `be100f56` | 2026-12-17T07:32 | A sales contact's end and a membership's change go on with the row lockRevision locked and read, and refuse it as unavailable when it is gone (Big-Reviews1 5.3, R:B2-17, review) | refuse | 2 files, 14 +, 10 - | yes |
| mr-mantle | `ff505565` | 2026-12-17T07:32 | Smithy finds a redirect's old path by equals without case, not like with a limit, so an old path with _ or % does not miss its row (Big-Reviews1 5.3, R:B2-11, review) | limit, path, redirect | 2 files, 2 +, 2 - | yes |
| mr-mantle | `3f8a86df` | 2026-12-17T07:32 | An erased member's handle is former- and a random suffix, free on the site, not the data request's id, and storeProfile refuses a handle that starts with former- (Big-Reviews1 5.4, review) | refuses | 3 files, 30 +, 4 - | yes |
| mr-mantle | `67ec7f9e` | 2026-12-17T07:11 | Catalog content, label, catalog import and identifier services share their in-parameters through one interface a file and declare only the outs they answer; a content call's recordKind decides its kind and an id of the other kind is refused (Big-Reviews1 5.3, R:B1-10, G:B2-3) | refused | 7 files, 193 +, 1758 - | yes |
| mr-mantle | `295afdff` | 2026-12-17T07:01 | Listed links are read only from the user's kinds and organizations, with truncated; the spec checks All's other users (Big-Reviews1 6.10, review) | organization | 3 files, 75 +, 18 - | yes |
| mr-mantle | `d110d232` | 2026-12-17T06:59 | The Shop's and Smithy's redirect tables check each other: an old path of the site's own hosts that one holds, compared without case, is refused by the other's writer, so neither shadows the other (Big-Reviews1 5.3, R:B2-11) | path, redirect, refused | 5 files, 97 +, 4 - | yes |
| mr-mantle | `125b751e` | 2026-12-17T06:50 | EntityLib.lockRevision reads a row for update before it compares the revision a save names, and a sales contact's end and an organization membership's change use it, so of two people saving at once the second is refused (Big-Reviews1 5.3, R:B2-17) | organization, refused | 3 files, 29 +, 7 - | yes |
| mr-mantle | `ac7c8e68` | 2026-12-17T06:44 | Forum and Smithy give their internal records sequenced ids (ForumCore.js seqId); posts, attachments, polls, cursors and drafts keep random ids as public records, invitations, tokens and exports as secrets (Big-Reviews1 5.4) | secrets, tokens | 15 files, 81 +, 48 - | yes |
| mr-mantle | `745d0173` | 2026-12-17T04:43 | Contacts: a party's account email is skipped only when an administrator disabled the account, not when failed sign-ins locked it (Big-Reviews1 3.7, review) | sign-in | 2 files, 16 +, 4 - | yes |
| mr-mantle | `c64ec81c` | 2026-12-17T04:17 | Overdue reads only the statuses an invoice can be overdue in; the Receivables spec puts back the organization's own zone (Big-Reviews1 1.12, review) | organization | 5 files, 14 +, 5 - | yes |
| mr-mantle | `0362f777` | 2026-12-17T04:14 | Reorder rules: get#ReorderStates says whether rules are below minimum by the facility owner's available to promise, with on hand beside it (Big-Reviews1 3.5) | owner | 3 files, 138 +, 3 - | yes |
| mr-mantle | `4db83eaa` | 2026-12-17T02:49 | Overdue starts the day after the due day in the organization's zone and counts an instalment past due, in Receivables and Payables (Big-Reviews1 1.12) | organization | 5 files, 211 +, 7 - | yes |
| mr-mantle | `b9115e08` | 2026-12-17T02:49 | Order changes: a proposed substitute's "available" is what get#AvailableForOrder promises the order part, so another owner's stock or held units at the facility are not counted (Big-Reviews1 1.15) | owner | 2 files, 32 +, 11 - | yes |
| mr-mantle | `12b6def3` | 2026-12-17T02:40 | Catalog content: a multi-file upload over a document that changed reports the file kept as a draft, with conflict on its row and the result, rather than "Uploaded" (Big-Reviews1 1.15) | upload, uploaded | 3 files, 38 +, 11 - | yes |
| mr-mantle | `372f586a` | 2026-12-17T02:20 | Catalog: end#CatalogAssignment ends a product's category or feature in effect and refuses one without it, and ensure#CatalogAssignment gives a new row its thruDate (Big-Reviews1 1.6) | refuses | 3 files, 89 +, 2 - | yes |
| mr-mantle | `b8aaf5ad` | 2026-12-17T02:15 | Aging counts an invoice whose party is another user's private contact, named by its ID, and an instalment's detail row ages by its oldest open portion (Big-Reviews1 1.13) | private | 2 files, 55 +, 5 - | yes |
| mr-mantle | `6cd676f6` | 2026-12-17T01:47 | Tests: SalesForecasts writes its 2,001 rows past the row limit in one bulk create (Big-Reviews1, budget room, Q3) | limit | 1 file, 14 +, 9 - | yes |
| mr-mantle | `d03a475d` | 2026-12-16T23:15 | AccountingBudgets: the payment that approves its bill is a system administrator's; a cashier's is refused by the payment rule (Big-Reviews1 2.1, review) | refused | 1 file, 6 +, 3 - | yes |
| mr-mantle | `35c0eb62` | 2026-12-16T20:57 | Work approvals, internal organizations, marketing forms, event check-in and saved replies name a party by EntityLib; a saved reply names its own customer (Big-Reviews1 R:B1-1, R:B2-15, review) | organization | 7 files, 48 +, 35 - | yes |
| mr-mantle | `b7a0e9cc` | 2026-12-16T20:23 | Time rules' lines: a manager employed by no one is no line of an employed report; a policy organization's lines only (Big-Reviews1 2.9, review) | organization | 4 files, 47 +, 28 - | yes |
| mr-mantle | `6de80709` | 2026-12-16T20:23 | Record visibility's two authorization reads follow the framework's rule: always-allow over deny, isPermittedOwn, systemAdmin (Big-Reviews1 2.4) | authorization, deny | 2 files, 66 +, 14 - | yes |
| mr-mantle | `2e4d7b95` | 2026-12-16T20:23 | EntityLib reads the call stack for Mantle: InvoiceWorkflow, PostingGuard and WorkAccess ask it (Big-Reviews1 2.7) | guard | 6 files, 65 +, 39 - | yes |
| mr-mantle | `67e84802` | 2026-12-16T20:21 | A bank line's deposit from a sister organization is recorded; the seller's side of an internal sale is its staff's to settle (Big-Reviews1 2.1, review) | bank, organization | 4 files, 44 +, 7 - | yes |
| mr-mantle | `72193b32` | 2026-12-16T20:10 | The payment rule: a payment from the organization starts promised, by its own staff; bill-to and bank-line methods (Big-Reviews1 2.1, review) | bank, organization | 8 files, 152 +, 35 - | yes |
| mr-mantle | `e6fb220b` | 2026-12-16T19:49 | A reply takes only an internal root's writer's organization; the NoteWriter filters are seed (Big-Reviews1 2.6, review) | organization | 6 files, 58 +, 24 - | yes |
| mr-mantle | `d62b81b7` | 2026-12-16T19:44 | Another organization's internal note is not changed, deleted, copied or answered into view (Big-Reviews1 2.6, review) | organization | 5 files, 128 +, 7 - | yes |
| mr-mantle | `27862b81` | 2026-12-16T19:44 | A person's create#Payment starts proposed or promised and pays only the payee's own bank (Big-Reviews1 2.1, review) | bank | 5 files, 102 +, 4 - | yes |
| mr-mantle | `1777b99c` | 2026-12-16T19:44 | An internal note on a shared invoice, payment or order is its writer's organization's (Big-Reviews1 2.6) | organization | 9 files, 348 +, 4 - | yes |
| mr-mantle | `9d061e09` | 2026-12-16T19:35 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 76 +, 17 - | yes |
| mr-mantle | `5f0d294a` | 2026-12-16T19:04 | Mantle's unmarked PERMISSION_DENIED throws are EntityLib refusals, a 4xx in place of a 500 (Big-Reviews1 2.5) | permission_denied, refusals | 5 files, 35 +, 15 - | yes |
| mr-mantle | `5d688031` | 2026-12-16T18:25 | systemAdmin()'s reach is read from the effective sealed list, and the spec signs in by a real access token (Big-Reviews1 1.5, review) | access, sealed, token | 2 files, 68 +, 45 - | yes |
| mr-mantle | `7c4d9cbf` | 2026-12-16T18:12 | Access.js managesMoney(): check#Money's rule, read inline in place of a service call each time (Big-Reviews1 2.3, review) | access | 6 files, 20 +, 15 - | yes |
| mr-mantle | `b1631eda` | 2026-12-16T17:49 | Permissions in place of the ADMIN group in Mantle's work and forum checks (Big-Reviews1 2.2) | permissions | 18 files, 161 +, 28 - | yes |
| mr-mantle | `fab97588` | 2026-12-16T17:49 | A permission an administrator turned off for agents is not held in Mantle's checks either (Big-Reviews1 1.5) | permission | 4 files, 122 +, 47 - | yes |
| mr-mantle | `3df8da3f` | 2026-12-16T17:48 | A contact admin changes another user's contact; an unshipped shipment's parties change (the owner's calls, Big-Reviews1 2.1) | owner | 3 files, 90 +, 36 - | yes |
| mr-mantle | `2c7abb3b` | 2026-12-16T17:19 | Merge origin/master | origin | 2 files, 2 +, 2 - | yes |
| mr-mantle | `b03997dc` | 2026-12-16T17:15 | Merge remote-tracking branch 'origin/master' | origin | 8 files, 187 +, 6 - | yes |
| mr-mantle | `e3d63c9f` | 2026-12-16T16:53 | Merge assist2/lane2: depreciation days are the owning organization's; a sign-in the server made is not the user's last | organization, sign-in | 5 files, 76 +, 17 - | yes |
| mr-mantle | `a4804e1d` | 2026-12-16T15:47 | Classify repositories and expose bounded card metadata through authorized reads | bounded | 8 files, 187 +, 6 - | yes |
| mr-mantle | `362ff6d5` | 2026-12-16T16:36 | setup#UserOrganizationInfo and setup#ClientProjectInfo say read-only (Big-Reviews1 B1-8) | organization | 2 files, 2 +, 2 - | yes |
| mr-mantle | `8e874d85` | 2026-12-16T15:33 | Depreciation days are the owning organization's, not the user's | organization | 2 files, 27 +, 15 - | yes |
| mr-mantle | `1047664f` | 2026-12-16T15:21 | A person's time file import records only the time of their organizations' people | organization | 3 files, 95 +, 6 - | yes |
| mr-mantle | `255ec0db` | 2026-12-16T14:56 | A new task's organization is read as OrganizationScope assigns it, its facility's included | organization | 3 files, 76 +, 14 - | yes |
| mr-mantle | `600ca187` | 2026-12-16T14:31 | A financial account's statement needs payment view in the account's organization | organization | 2 files, 58 + | yes |
| mr-mantle | `28fdbc64` | 2026-12-16T14:30 | A new task is in one of the user's organizations | organization | 2 files, 90 +, 12 - | yes |
| mr-mantle | `39248e1f` | 2026-12-16T14:17 | A receipt may name a supplier as the stock's owner (consignment); only another internal organization is refused (Big-Reviews1 1.4) | organization, owner, refused | 2 files, 24 +, 5 - | yes |
| mr-mantle | `21a01e63` | 2026-12-16T14:11 | LedgerWriteGuards: a child organization named closes its own books on its parent's period | guards, organization | 1 file, 10 +, 2 - | yes |
| mr-mantle | `49b051aa` | 2026-12-16T13:58 | A sign-in the server made as a user is not the user's last sign-in | sign-in | 3 files, 39 +, 8 - | yes |
| mr-mantle | `f4e5433c` | 2026-12-16T13:57 | WorkProjectMilestones asserts the refusal's text for an approval of another kind refused by its id | refusal, refused | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-mantle | `16f52c7f` | 2026-12-16T13:56 | Making kits at pack asks for the pack permission, or the receive one, in the work effort's facility (Big-Reviews1 1.4) | permission | 3 files, 62 +, 2 - | yes |
| mr-mantle | `94aeb85f` | 2026-12-16T13:56 | A person's period closing entries need GL posting and period close in the organization whose books close (Big-Reviews1 1.4) | organization | 2 files, 72 +, 37 - | yes |
| mr-mantle | `cdc8e96d` | 2026-12-16T13:35 | Packing by scan asks for the pack permission; a person's period closing entries need GL posting (Big-Reviews1 1.4) | permission | 5 files, 61 +, 1 deletion(-) | yes |
| mr-mantle | `67466a74` | 2026-12-16T13:35 | A forum find by a whole key keeps its site and owner; a milestone approval is one of its kind (Big-Reviews1 1.3) | owner | 5 files, 162 +, 10 - | yes |
| mr-mantle | `837ca865` | 2026-12-16T11:03 | The party merge spec's ids are PMRG_, apart from the Marketing pages fixture's PMP_ organization | organization | 1 file, 62 +, 62 - | yes |
| mr-mantle | `98a4676d` | 2026-12-14T16:21 | Keep a settlement between organizations out of trade credit, and its reversal to users of both | organization | 10 files, 147 +, 25 - | yes |
| mr-mantle | `99425f5a` | 2026-12-14T16:21 | Refuse an order's charge whose application the posting guard would refuse | guard, refuse | 4 files, 50 +, 6 - | yes |
| mr-mantle | `3eb6df51` | 2026-12-14T16:21 | Filter the children of orders, invoices and payments by organization | organization | 26 files, 729 +, 34 - | yes |
| mr-mantle | `b384a784` | 2026-12-14T16:21 | Settle what two organizations owe each other with one net payment, and report it | organization | 12 files, 1082 +, 10 - | yes |
| mr-mantle | `6a51f194` | 2026-12-14T16:21 | Keep one bank movement per capture of a shared payment | bank | 21 files, 404 +, 189 - | yes |
| mr-mantle | `4875aa4b` | 2026-12-14T16:18 | Project policy: the triage party is audited, as the party of the other merged rows is | audited | 2 files, 14 +, 3 - | yes |
| mr-mantle | `0bf10c8f` | 2026-12-14T16:18 | Project settings: a client reads none of the organization's intake defaults | organization | 1 file, 9 +, 4 - | yes |
| mr-mantle | `53c0fb9f` | 2026-12-14T16:18 | Plan schedules: an id of their own, so an organization can have one for each set of facilities | organization | 6 files, 291 +, 77 - | yes |
| mr-mantle | `6b89c352` | 2026-12-14T14:34 | Refuse a second bill's capture in one transaction at once, before its gateway | refuse | 3 files, 37 +, 3 - | yes |
| mr-mantle | `72dc3cdd` | 2026-12-14T14:34 | Check a payment's book day before its charge, and record money already taken under the posting guard | guard | 9 files, 356 +, 50 - | yes |
| mr-mantle | `0bc1b3e1` | 2026-12-14T14:34 | Lock an invoice for its approval and posting without blocking a payment's key check | blocking | 4 files, 4 +, 4 - | yes |
| mr-mantle | `f481066e` | 2026-12-14T14:34 | Ask a bill's approval where its money moves, on every path, and approve it as approve#Payable does | path | 13 files, 322 +, 81 - | yes |
| mr-mantle | `318ffb5d` | 2026-12-14T14:34 | Post a document dated before its organization's first rollup, with the settings it has now | organization | 8 files, 100 +, 40 - | yes |
| mr-mantle | `fbf96212` | 2026-12-14T14:34 | Show an organization its own sales of another organization's product | organization | 2 files, 9 +, 7 - | yes |
| mr-mantle | `3609ba58` | 2026-12-14T14:34 | Open the item, settlement and ledger summaries to the organization filters, and keep filter aliases out of their groups | organization | 10 files, 313 +, 210 - | yes |
| mr-mantle | `197695e8` | 2026-12-14T14:34 | Post with the product's categories and the organization's parents as of the transaction's date | organization | 22 files, 348 +, 163 - | yes |
| mr-mantle | `73a466bf` | 2026-12-14T14:34 | Record who approves a bill by paying it, and refuse it where approval is required | refuse | 10 files, 153 +, 24 - | yes |
| mr-mantle | `59eec8a2` | 2026-12-14T14:34 | Reconcile a payment in each organization's book, by the seller of each application | organization | 4 files, 146 +, 11 - | yes |
| mr-mantle | `f6a3f6d1` | 2026-12-14T14:34 | Authorize a shared payment's writes by a scoped token, not by the service call stack | scoped, token | 6 files, 136 +, 44 - | yes |
| mr-mantle | `a27ea521` | 2026-12-14T13:58 | EntityLib.oneWith: a missing owner, parent or type matches no row | owner | 2 files, 26 +, 2 - | yes |
| mr-mantle | `aac1fe6b` | 2026-12-14T13:31 | Check the owner, parent and type beside a whole key | owner | 42 files, 188 +, 78 - | yes |
| mr-mantle | `ea922684` | 2026-12-14T13:25 | Role periods by ID: hold requests and work to the organizations and rights of the user | organization | 8 files, 295 +, 18 - | yes |
| mr-mantle | `5790ab9a` | 2026-12-14T13:25 | Party merge: later changes of a merged past, own overlaps, the moved login, and marking two parties not duplicates | login | 10 files, 120 +, 35 - | yes |
| mr-mantle | `b43bc5b6` | 2026-12-14T12:39 | One overlap guard: PeriodGuard.guard serves the thirteen older period guards | guard, guards | 21 files, 332 +, 309 - | yes |
| mr-mantle | `bfc606df` | 2026-12-14T10:53 | Give the sales quote fixture's users their organizations, as an app root does | organization | 1 file, 6 + | yes |
| mr-mantle | `52f7950b` | 2026-12-14T10:15 | Give an order's request, such as an order change, its seller's organization | organization | 1 file, 4 +, 1 deletion(-) | yes |
| mr-mantle | `2c86bcbc` | 2026-12-14T09:57 | Restore summary views, scoped writes and specs broken by the ownership changes | ownership, scoped | 10 files, 47 +, 17 - | yes |
| mr-mantle | `0aee9c87` | 2026-12-14T07:59 | Release the rest of a shared authorization once every seller order is closed | authorization | 4 files, 51 +, 11 - | yes |
| mr-mantle | `93c84e55` | 2026-12-14T07:56 | Hold a shared payment's next capture when its bank leg is already reconciled | bank | 3 files, 27 + | yes |
| mr-mantle | `033a0f75` | 2026-12-14T07:53 | List a seller's book of a shared payment through its organization record | organization | 2 files, 43 +, 1 deletion(-) | yes |
| mr-mantle | `a9b23d41` | 2026-12-14T06:46 | Unify record notes and enforce audience at case, party, order and project boundaries | boundaries | 101 files, 1146 +, 524 - | yes |
| mr-mantle | `7e71f4a3` | 2026-12-14T06:33 | Scope tags to their owners and standardize posting, payroll, form and production references | owners, scope | 113 files, 1185 +, 624 - | yes |
| mr-mantle | `8a113406` | 2026-12-14T05:33 | Split seller orders and settle one shared payment across protected books | protected | 66 files, 2660 +, 159 - | yes |
| mr-mantle | `09740ebf` | 2026-12-14T05:14 | Separate payment books and bank legs while applying and reversing settlements once | bank | 45 files, 1724 +, 443 - | yes |
| mr-mantle | `6bac7962` | 2026-12-14T04:58 | Keep invoice approvals, settlements and posting state private to each book | private | 102 files, 1873 +, 819 - | yes |
| mr-mantle | `58a55586` | 2026-12-14T04:35 | Freeze document ownership and enforce organization access on transactions and children | access, organization, ownership | 148 files, 2325 +, 719 - | yes |
| mr-mantle | `f5297d65` | 2026-12-14T04:15 | Give settings and work policies stable identities and guard entire schedules under lock | guard | 75 files, 1451 +, 585 - | yes |
| mr-mantle | `94214f62` | 2026-12-14T03:48 | Keep business roles, request tags and tax registrations by ID and enforce assignment scope | scope | 59 files, 964 +, 230 - | yes |
| mr-mantle | `878f343e` | 2026-12-14T03:12 | Identify work links and audit sprint scope, separate recurrence and routing standards | audit, scope | 29 files, 693 +, 362 - | yes |
| mr-mantle | `c03b2a59` | 2026-12-14T01:22 | Claim receipts where a retry and a refusal keep their answers, and lock grant periods first | refusal | 9 files, 208 +, 94 - | yes |
| mr-mantle | `adbfb353` | 2026-12-13T20:08 | Track service limits and review refusals through scoped bucket counters | limits, refusals, scoped | 15 files, 108 +, 78 - | yes |
| mr-mantle | `8f49265e` | 2026-12-13T05:20 | Book days in the organization's zone, never the user's | organization | 46 files, 690 +, 322 - | yes |
| mr-mantle | `d578ff97` | 2026-12-13T05:20 | Organization and facility time zones: one resolver, an organization setting, and an event's home zone | organization | 13 files, 324 +, 36 - | yes |
| mr-mantle | `d52edea4` | 2026-12-13T02:12 | A payment reminder from an organization with no billing email is refused before it is sent | organization, refused | 3 files, 36 +, 1 deletion(-) | yes |
| mr-mantle | `8a3db203` | 2026-12-12T19:57 | Merge remote-tracking branch 'origin/master' | origin | 9 files, 28 +, 23 - | yes |
| mr-mantle | `148ad1e7` | 2026-12-12T14:04 | Forum mail shares the ledger's suppressions: a blocked address gets no forum email; three forum bounces block it | block, blocked | 2 files, 25 + | yes |
| mr-mantle | `6648f196` | 2026-12-12T03:13 | The order batch's Send emails a purchase order to its supplier, and an order verb says a refusal once (mr-marble BUY-UI-007, BUY-UI-008) | refusal | 3 files, 86 +, 13 - | yes |
| mr-mantle | `e2cc23b2` | 2026-12-12T02:08 | The party searches are held to the user's organizations by what their filters read, not by a filter set's id (mr-marble SET-UI-015) | organization | 4 files, 97 +, 32 - | yes |
| mr-mantle | `6f7c4eb2` | 2026-12-12T01:51 | Negative hours are refused as Mantle's other refusals are, so the person reads the reason alone (mr-marble MYA-UI-007) | refusals, refused | 2 files, 5 +, 2 - | yes |
| mr-mantle | `2e76aedc` | 2026-12-11T18:19 | A return's credit waits for its memo without saying it was not applied, and check#BankAccess says who may act on bank files (mr-marble MNY-UI-009, MNY-UI-012) | bank, bankaccess | 4 files, 23 +, 3 - | yes |
| mr-mantle | `013e85dc` | 2026-12-11T18:16 | A refused row of a bulk price change names its product, and authorizing a supplier return no longer says its responses failed (mr-marble SET-UI-007, BUY-UI-005) | refused | 4 files, 48 +, 10 - | yes |
| mr-mantle | `b4d9416c` | 2026-12-11T18:06 | UI review rounds 2 and 3: a supplier return ships with its date, entries sharing an account post together, configuration setup keeps what an organization has, orders out of scope stay out of lookups | organization, scope | 11 files, 171 +, 109 - | yes |
| mr-mantle | `0596ebec` | 2026-12-11T14:26 | SmithyGithubImport spec: no claim on joining races the checks of the sign-in rules | sign-in | 1 file, 4 + | yes |
| mr-mantle | `a208e5da` | 2026-12-11T05:48 | Payments: create#RefundPayment refuses an internal transfer (REFUND_UNAVAILABLE), as get#PaymentRefundSummary answers it | refuses | 2 files, 29 +, 1 deletion(-) | yes |
| mr-mantle | `84de817c` | 2026-12-11T05:44 | Returns: a receiver's new return is its facility's organization's; the customer's own writes only while the return is open | organization | 3 files, 112 +, 21 - | yes |
| mr-mantle | `8b352e8d` | 2026-12-10T23:14 | Catalog review fixes: standard features copied, find#VariantProduct's creation guarded, store values checked when changed | guarded | 7 files, 100 +, 37 - | yes |
| mr-mantle | `d09e7dc1` | 2026-12-10T22:46 | Stores: store#Store keeps the shipping labels, carrier method, insurance threshold, profile path, wiki space and remote | path | 3 files, 62 +, 5 - | yes |
| mr-mantle | `0c65adf8` | 2026-12-10T16:08 | Guard not-a-duplicate decisions: contact admins and the pair's Sales mergers only | guard | 3 files, 149 +, 7 - | yes |
| mr-mantle | `67d30522` | 2026-12-10T09:42 | AUTHORS.md: the Git History Authors section, joining commit addresses to signatures for the release audit | audit, signatures | 1 file, 46 + | yes |
| mr-mantle | `918b64cc` | 2026-12-10T02:23 | AccountingPaymentCorrections: the treasury actor's unreviewed reversal is refused for GL posting first now (post#ReverseAcctgTrans needs it for a person since round 2), either refusal leaving it unposted | refusal, refused | 1 file, 3 +, 1 deletion(-) | yes |
| mr-mantle | `64487766` | 2026-12-10T01:36 | Merge mru/r2bmar: browser check fixes (order actions and approve by side as Mantle decides, SALES_ORDER_APPROVE within the sales scope, Sell and Buy off ORDER_APPROVE; queues by share; pick rows; Find Shipment's open window; find headers; empty header fields; comments as clean HTML) | scope | 10 files, 249 +, 66 - | yes |
| mr-mantle | `04081101` | 2026-12-10T01:36 | Approval by side: parts sorted as their edit is; SALES_ORDER_APPROVE only in the seller's sales scope | scope | 6 files, 99 +, 43 - | yes |
| mr-mantle | `faeb1c29` | 2026-12-09T18:24 | Merge mru/r2valA: terminal validation of Sell, Buy and Stock (store-only order organization, returns by side with SUPPLIER_RETURN_AUTHORIZE split from RETURN_AUTHORIZE, cancel#Shipment and the legacy return services checked, Asset Pool through Mantle, Buy's Return screens; rows ticked TUI) | organization | 14 files, 714 +, 30 - | yes |
| mr-mantle | `32fd23d4` | 2026-12-09T18:07 | Merge mru/r2valB: terminal validation of Money, Make, Work, Setup, Catalog and My Account (isolation fixes in GL accounts and Org Settings, bank lines for Money with Mantle checks, gateways Full's, project list, BOM units, invoice item types; rows ticked TUI) | bank | 5 files, 89 +, 3 - | yes |
| mr-mantle | `bea9a5ca` | 2026-12-09T18:03 | SUPPLIER_RETURN_AUTHORIZE: a supplier return's authorization apart from a customer return's | authorization | 7 files, 83 +, 32 - | yes |
| mr-mantle | `582d036d` | 2026-12-09T18:03 | Bank lines after review: Auto Match and a line's New Payment checked for a person; an import checks once | bank | 4 files, 23 +, 21 - | yes |
| mr-mantle | `8dfd8489` | 2026-12-09T17:18 | A person's bank line needs bank reconciliation: create#/update#PaymentMethodTrans and the OFX and BAI uploads and imports | bank, uploads | 4 files, 84 + | yes |
| mr-mantle | `f0bf4cca` | 2026-12-09T17:11 | create#ReturnFromOrder: a person's call needs its side's return permission in the order's organization | organization, permission | 3 files, 166 +, 1 deletion(-) | yes |
| mr-mantle | `12d05307` | 2026-12-09T17:11 | cancel#Shipment: a person's call needs a warehouse permission, the shipment's facility, and SHIPMENT_UNSHIP once shipped | permission | 3 files, 139 +, 2 - | yes |
| mr-mantle | `729098bd` | 2026-12-09T16:48 | Demo data: the demo bank accounts in USD | bank | 1 file, 3 +, 3 - | yes |
| mr-mantle | `7bc8314f` | 2026-12-09T16:21 | Merge mru/r2stock: tier-B stock and production (selections on counts, picklists and runs; shipment lines and whole-return labels; run equipment and people through Mantle, legacy runs kept apart by get#RunKind; packing guarded; Money's bank files; the unbilled queues; side box ids) | bank, guarded | 8 files, 549 +, 20 - | yes |
| mr-mantle | `7cb7d5a4` | 2026-12-09T16:05 | change#ShipmentLoadStatus keeps a reason with the audited status | audited | 2 files, 6 +, 2 - | yes |
| mr-mantle | `35cf46c1` | 2026-12-09T16:05 | Production: the work order lifecycle refuses a legacy run; its equipment and people in its facility's organization | organization, refuses | 3 files, 204 +, 13 - | yes |
| mr-mantle | `27c1a13b` | 2026-12-09T15:14 | Party roles deny by default: each permission covers a listed set of roles, the rest are ADMIN's (MR Upgrade round 2 review) | deny, permission | 3 files, 74 +, 24 - | yes |
| mr-mantle | `ccf7fbc7` | 2026-12-09T15:14 | move#ProductStock keeps each row's planned source; move#Stock refuses an asset no longer there (MR Upgrade round 2 review) | refuses | 3 files, 81 +, 3 - | yes |
| mr-mantle | `0251b86b` | 2026-12-09T15:06 | Ledger review: REST wrappers checked, a person's stale guard required, close#Year reports its stop (MR Upgrade round 2 review) | guard | 10 files, 93 +, 17 - | yes |
| mr-mantle | `37a8563c` | 2026-12-09T15:06 | Merge mru/r2tierb: tier-B orders and money (approval rules, quotes guarded from the generic verbs, resend confirmation, shipments box, billing queue counts, bill hold and release, linked credit memos, invoice batch) | guarded | 12 files, 335 +, 12 - | yes |
| mr-mantle | `ffa80a4e` | 2026-12-09T14:29 | Warehouse setup writes guarded: change#ShipmentLoadStatus, stale guards on locations, box types and carrier methods (MR Upgrade round 2) | guarded, guards | 7 files, 174 +, 2 - | yes |
| mr-mantle | `b0ed1f92` | 2026-12-09T14:08 | Ledger writes checked in Mantle for a person's call: post#AcctgTrans, financial accounts, bank lines; close#Year; batch type (MR Upgrade round 2) | bank | 11 files, 431 +, 14 - | yes |
| mr-mantle | `7314fbc3` | 2026-12-09T13:48 | Merge mru/r2money: order notes and part parties, invoice and line edits guarded, payment status through the lifecycle, intercompany bill approval, bill quick create, settlement date (MR Upgrade round 2) | guarded | 10 files, 1122 +, 15 - | yes |
| mr-mantle | `f33fff8b` | 2026-12-09T13:29 | Review fixes: invoice edits checked and posted invoices refused, intercompany approval from Finalized, payment cancel rules, order notes scope (MR Upgrade round 2) | refused, scope | 6 files, 367 +, 123 - | yes |
| mr-mantle | `6e118e85` | 2026-12-09T13:08 | Invoice stale guard, guarded payment cancel with invoices, intercompany bills (MR Upgrade round 2) | guard, guarded | 5 files, 346 +, 18 - | yes |
| mr-mantle | `91a804b1` | 2026-12-09T07:03 | Merge mru/projects: task, project and billing access moved into Mantle (BOSS calls it), task writes checked in Mantle, project and rate visibility, timers, project billing, request triage, Find Task's views, My Account's task, time and expense ports, and the record pass on the work screens (MR Upgrade phase 5) | access | 13 files, 1091 +, 21 - | yes |
| mr-mantle | `c019904b` | 2026-12-09T06:46 | Merge mru/stock: assets scoped by owner or facility with stock status actions, shipping tier B (rates and labels, pack, picklist preview, pick faces), BOMs and production orders beside legacy runs, and the record pass on the asset, facility and run screens (MR Upgrade phase 5) | owner, scoped | 6 files, 549 +, 3 - | yes |
| mr-mantle | `07d8176f` | 2026-12-09T06:45 | ExpenseInvoiceSubmit spec: submit#ExpenseInvoice by its person, an empty one refused, another's not available, a submitted one locked | refused | 1 file, 100 + | yes |
| mr-mantle | `e0abc43d` | 2026-12-09T06:43 | Work access in Mantle: the task and project checks, project money and invoice moved from IronStone; the task writes check the user | access | 11 files, 875 +, 21 - | yes |
| mr-mantle | `471767a2` | 2026-12-09T06:12 | Merge mru/ledger: journal entries, periods, budgets, GL accounts, preferences and bank lines through Mantle's ledger services, the posted-ledger tools behind ACCOUNTING_POSTED_EDIT, and the record pass on the ledger screens (MR Upgrade phase 5) | bank | 6 files, 166 +, 3 - | yes |
| mr-mantle | `cdb79ff4` | 2026-12-09T06:11 | update#Budget refuses a wrong type and a move with sub period amounts; preferences check their payroll and tax values | refuses | 5 files, 71 +, 9 - | yes |
| mr-mantle | `a26956a1` | 2026-12-09T06:10 | Merge mru/parties: returns with ceilings, authorization and settlement, customer credit, the supplier profile and prices, the supplier duplicate find moved into Mantle (BOSS calls it), and the record pass on the return and party screens (MR Upgrade phase 5) | authorization | 6 files, 466 +, 7 - | yes |
| mr-mantle | `c3f971ad` | 2026-12-09T06:09 | Review of mru/parties: update#ReturnHeader checks only what changes and the organization first; more duplicate cases | organization | 3 files, 75 +, 5 - | yes |
| mr-mantle | `c07d616b` | 2026-12-09T06:07 | Product lifecycle after review: localized refusals, a draft an order line names is refused deletion | refusals, refused | 2 files, 63 +, 42 - | yes |
| mr-mantle | `669ce736` | 2026-12-09T05:52 | Merge mru/orders: orders through purpose-bound Mantle services, holds with a type and reason, prices with a reason and source, the generic order batch, the change proposal, and the record pass on Order Detail (MR Upgrade phase 3) | bound | 10 files, 869 +, 10 - | yes |
| mr-mantle | `e9735f09` | 2026-12-09T05:48 | Order batch after review: no Credit or Payment hold by a person, purpose-bound place and approve, a caller's price source | bound | 10 files, 267 +, 77 - | yes |
| mr-mantle | `424f7155` | 2026-12-09T05:47 | Returns: update#ReturnHeader, a return's header details at the page's revision within its organization | organization | 3 files, 185 +, 3 - | yes |
| mr-mantle | `e4862943` | 2026-12-09T05:05 | Invoices: change#InvoiceState cancelWithPayments and reinstate, the guarded cancel with payments and Uncancel | guarded | 3 files, 129 +, 2 - | yes |
| mr-mantle | `327d90b0` | 2026-12-09T02:53 | Merge mru/access: Marble's access groups by menu group with the user-org filter, compact by default, and the posted-ledger permission (MR Upgrade phase 0, D3 D7 D12) | access, permission | 7 files, 294 +, 1 deletion(-) | yes |
| mr-mantle | `7d46b804` | 2026-12-05T22:19 | Record notices: each recipient is checked under their own organization filter, in a spec (ACC-UI-044) | organization | 1 file, 32 + | yes |
| mr-mantle | `4d7d633a` | 2026-12-05T13:17 | Purchase approvals: a step with an amount band names its currency and fits only orders in it | band | 3 files, 25 +, 2 - | yes |
| mr-mantle | `45646775` | 2026-12-05T13:17 | Support cases: an agent changes only their own or an unassigned case, on every path; a manager any | path | 7 files, 328 +, 37 - | yes |
| mr-mantle | `1c7837b1` | 2026-12-05T11:48 | Initialize the recipient organization filter for record notifications | organization | 1 file, 4 + | yes |
| mr-mantle | `2f118392` | 2026-12-05T06:27 | Purchasing mail: a template's own From serves as the sender, and a close that asks for regret notices it cannot send is refused | refused | 12 files, 259 +, 50 - | yes |
| mr-mantle | `f9013562` | 2026-12-05T06:06 | DropShip: the gate organization has the address its purchase orders are sent from | organization | 1 file, 12 + | yes |
| mr-mantle | `eabda07b` | 2026-12-05T05:59 | Purchasing mail: an organization with no order or primary email is refused as the sender, never sent from "null" | organization, refused | 9 files, 57 +, 15 - | yes |
| mr-mantle | `6fa3d04d` | 2026-12-05T05:31 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 9 + | yes |
| mr-mantle | `f9cc60d6` | 2026-12-05T04:01 | Message delivery: a mail refused before it is sent is a failed delivery with its reason (BOSS INS-UI-001) | refused | 4 files, 75 +, 9 - | yes |
| mr-mantle | `088accc0` | 2026-12-04T13:00 | Preserve return ownership when a Shop guest claims their account | ownership | 3 files, 16 +, 3 - | yes |
| mr-mantle | `0e9ffa37` | 2026-12-04T11:36 | Limit kit reversal cost diagnostics to financial readers | limit | 2 files, 15 +, 9 - | yes |
| mr-mantle | `8bf3624c` | 2026-12-04T09:02 | A confidential issue's task stays its Owners' in the readers that go by a party row | owners | 7 files, 137 +, 12 - | yes |
| mr-mantle | `04c4213c` | 2026-12-04T08:01 | Merge remote-tracking branch 'origin/master' | origin | 2 files, 8 +, 6 - | yes |
| mr-mantle | `2e05f73c` | 2026-12-04T07:58 | Merge remote-tracking branch 'origin/master' | origin | 10 files, 141 +, 14 - | yes |
| mr-mantle | `f3bbccf0` | 2026-12-04T06:57 | EntityLibRefusals: a sign-in refusal's mark keeps its kind and carries no denied artifact | denied, refusal, refusals, sign-in | 2 files, 8 +, 6 - | yes |
| mr-mantle | `78e39bc2` | 2026-12-04T05:56 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 12 +, 4 - | yes |
| mr-mantle | `e4f98b40` | 2026-12-04T05:11 | Smithy ensure#Issue keeps no half-made issue when a refusal comes after fileIssue's first writes | refusal | 1 file, 12 +, 4 - | yes |
| mr-mantle | `94ceb8ff` | 2026-12-04T01:42 | CardDAV third review: a card stored otherwise than sent answers no ETag; naming an organization keeps its relationships | organization | 4 files, 53 +, 19 - | yes |
| mr-mantle | `5b078c7e` | 2026-12-04T01:30 | CardDAV second review: a card naming another of the person's organizations makes it the newest | organization | 3 files, 42 +, 26 - | yes |
| mr-mantle | `469bd9c2` | 2026-12-04T01:18 | CardDAV review: only the organization a card carried follows its ORG; a deleted share's rule runs after the delete | organization | 4 files, 119 +, 61 - | yes |
| mr-mantle | `fba00811` | 2026-12-03T16:16 | MD5-5 third review: ensureIssue logs every refusal; errorsError marks auth refusals a refusal | refusal, refusals | 4 files, 35 +, 12 - | yes |
| mr-mantle | `e060eb51` | 2026-12-03T15:05 | MD5-5 review: public catches give a sign-in or authorization refusal fixed words; ensureIssue rethrows them | authorization, refusal, sign-in | 4 files, 83 +, 11 - | yes |
| mr-mantle | `b90469b0` | 2026-12-03T14:23 | MD5-5 follow-up: refusals keep their class through Mantle's helpers and public catches | refusals | 15 files, 69 +, 22 - | yes |
| mr-mantle | `c346c385` | 2026-12-03T13:59 | Merge MD5-5 (mr-moqui): refusals answered 4xx, faults 500 | refusals | 2 files, 102 +, 4 - | yes |
| mr-mantle | `ea0d9580` | 2026-12-03T13:35 | EntityLib: denied() and errorsError() mark a refusal (moquiRefusal), with no kind of their own | denied, refusal | 2 files, 42 +, 15 - | yes |
| mr-mantle | `407b6f5d` | 2026-12-03T12:51 | EntityLib: call() and probe() rethrow refusals as a Conflict (mr-moqui MD5-5) | refusals | 2 files, 72 +, 3 - | yes |
| mr-mantle | `83e8f5fa` | 2026-12-03T12:12 | EntityLib.denied() throws a Conflict: a refusal, answered 4xx (mr-moqui MD5-5) | denied, refusal | 1 file, 3 +, 1 deletion(-) | yes |
| mr-mantle | `86f236bb` | 2026-12-03T01:33 | References to mr-moqui's Sealed-Secrets name its archived path | path, sealed, secrets | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-mantle | `ef4f1a14` | 2026-11-30T09:59 | Sealed-Secrets S8a follow-up: SmithyAgreement's mirror repositories are names under runtime/git | sealed, secrets | 1 file, 3 +, 3 - | yes |
| mr-mantle | `17fa9f84` | 2026-11-30T09:59 | Sealed-Secrets S1 follow-up: encrypted values are stored as v2, and the bank number migration skips them | bank, encrypted, sealed, secrets | 4 files, 8 +, 7 - | yes |
| mr-mantle | `9a3b53f0` | 2026-11-30T02:19 | Sealed-Secrets S1.2: four views alias the person's partyId | sealed, secrets | 3 files, 8 + | yes |
| mr-mantle | `f8dd409d` | 2026-11-30T02:19 | Sealed-Secrets S1.1: publishToken and idValue are fields found by value (index="blind") | sealed, secrets, token | 3 files, 3 +, 3 - | yes |
| mr-mantle | `e20d1570` | 2026-11-30T00:01 | Comments: mr-moqui's Comms-Messaging plan is archived, its path is plans/archive/Comms-Messaging.md | path | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-mantle | `5e7d94a6` | 2026-11-28T06:19 | Merge CG5 (mr-moqui IronCalc-DB2): accounting and marketing CalcGrid profiles, payrollOrigin on InvoiceSummary | origin | 7 files, 366 +, 4 - | yes |
| mr-mantle | `660cebd0` | 2026-11-28T05:56 | CalcGrid: no payroll-origin invoice or payment under the sales profile; InvoiceSummary stays offered | origin | 5 files, 73 +, 13 - | yes |
| mr-mantle | `c7e4e055` | 2026-11-28T05:12 | CalcGrid accounting and marketing access profiles (mr-moqui IronCalc-DB2 CG5.4) | access | 4 files, 302 + | yes |
| mr-mantle | `6582835a` | 2026-11-28T04:15 | Merge CG4 (mr-moqui IronCalc-DB2): an upload under the sales profile in CalcGridSales | upload | 1 file, 43 + | yes |
| mr-mantle | `3563910b` | 2026-11-28T02:24 | CalcGridSales: a workbook an author uploads over the orders reads her organization's rows only | organization, uploads | 1 file, 43 + | yes |
| mr-mantle | `ced4034d` | 2026-11-27T10:12 | Merge origin/master: Maps-Offline and Location-Sharing finished and archived | origin | 6 files, 777 + | yes |
| mr-mantle | `42710c4a` | 2026-11-27T07:42 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 324 +, 53 - | yes |
| mr-mantle | `7521058a` | 2026-11-27T06:19 | Location-Sharing LL6 review: the guest link mail from no-reply at this server's own host when the organization has no address | host, organization | 2 files, 5 +, 2 - | yes |
| mr-mantle | `d4d96788` | 2026-11-27T04:19 | Merge remote-tracking branch 'origin/master' | origin | 6 files, 6 +, 6 - | yes |
| mr-boss | `c4f90ecf` | 2026-12-20T14:47 | Acceptance specs follow the December authorization review | authorization | 9 files, 134 +, 55 - | no |
| mr-boss | `d8a2d1e4` | 2026-12-19T18:37 | Respect record panel access on shared screens and separate pick-face scan IDs | access | 4 files, 11 +, 9 - | yes |
| mr-boss | `d531c762` | 2026-12-19T15:08 | Skip organization-only Payables queries on the all-organizations Insights board | organization | 2 files, 22 +, 1 deletion(-) | yes |
| mr-boss | `df513002` | 2026-12-19T15:08 | Open running campaigns in scope and defer performance until the campaign starts | scope | 3 files, 7 +, 3 - | yes |
| mr-boss | `a621f47a` | 2026-12-19T07:31 | Nothing is kept from the administrator by a raw permission check, and two forms submit again | permission | 11 files, 46 +, 13 - | yes |
| mr-boss | `862f4f9d` | 2026-12-18T23:44 | Access walks follow the authorization review: refusals by grant, a product of the seller's own, the recovery seal lifted for the fixture | access, authorization, refusals, seal | 3 files, 26 +, 10 - | yes |
| mr-boss | `c3258ec1` | 2026-12-18T23:44 | Accounting readers open a report with options, review invoices and statements, and choose their organization | organization | 5 files, 22 +, 7 - | yes |
| mr-boss | `8ff67c8a` | 2026-12-18T21:29 | Merge origin/master for report and resource relationships and SalesOrders fixture cleanup | origin | 3 files, 19 +, 16 - | yes |
| mr-boss | `fce543b6` | 2026-12-18T20:26 | Match service grants and scoped views to authorized BOSS operations | scoped | 32 files, 213 +, 83 - | yes |
| mr-boss | `0da2c182` | 2026-12-18T14:44 | Exercise mail workers with their originating Comms screen grant | originating | 4 files, 23 +, 6 - | yes |
| mr-boss | `6ecb5806` | 2026-12-18T13:35 | Retire organization switches and respect scoped administrator grants and support queues | organization, scoped | 46 files, 126 +, 319 - | yes |
| mr-boss | `526e0490` | 2026-12-18T13:21 | Bind payroll and employer restrictions and preserve project client privacy | privacy | 10 files, 190 +, 2 - | yes |
| mr-boss | `ef438548` | 2026-12-18T13:21 | Name application authorization areas and test delegation boundaries | authorization, boundaries | 4 files, 28 +, 30 - | yes |
| mr-boss | `0a309870` | 2026-12-18T13:04 | Limit stock apps to facilities of the nearest owning organization | limit, organization | 7 files, 112 +, 6 - | yes |
| mr-boss | `35bb5a91` | 2026-12-18T08:53 | Merge remote-tracking branch 'origin/master' into assist2/lane3 | origin | 216 files, 868 +, 646 - | yes |
| mr-boss | `f9e61219` | 2026-12-18T08:12 | Purchasing, budget and rate forms send the stamp they read, so a save over another is refused | refused | 12 files, 193 +, 45 - | yes |
| mr-boss | `2de75442` | 2026-12-18T05:29 | Shapes: tokens and paths keyed by ids, the organization on the rows | organization, tokens | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `8362da3f` | 2026-12-18T00:13 | Projects: the client deny pattern covers the draft and invite verbs (draft#CaseReply, invite#BillingContact), and the warranty spec counts the ship day in Retail's zone, now its working-hours calendar's (Big-Reviews1 remainder, final run) | deny | 2 files, 6 +, 5 - | yes |
| mr-boss | `99644f5e` | 2026-12-17T22:28 | Demo: Retail keeps working hours of its own (BOSS_ZIRET_HOURS, Monday to Friday 9:00-17:00 Chicago), so line A's calendar is the line's and its holidays the resource administrator's (Big-Reviews1 small faults 10, owner's decision) | owner | 4 files, 23 +, 13 - | yes |
| mr-boss | `b9b2d782` | 2026-12-17T22:26 | Warehouse: the shipping manager may un-ship and un-deliver too (SHIPMENT_UNSHIP), by the owner's decision; a shipper alone is refused (Big-Reviews1 E:C1-6) | owner, refused | 3 files, 20 +, 17 - | yes |
| mr-boss | `249e8342` | 2026-12-17T22:12 | Manufacturing: Work calendars' Holidays is a resource administrator's only for a work center calendar its center's organization owns, never the organization's own working-hours calendar, as store#CalendarHolidays now checks (Big-Reviews1 small faults 10, review) | organization | 3 files, 17 +, 8 - | yes |
| mr-boss | `1c5ca1f3` | 2026-12-17T22:02 | Manufacturing: Settings › Work calendars enables Holidays for a resource administrator (METHOD_RESOURCES) on a calendar with a work center of their organizations, which store#CalendarHolidays now takes (Big-Reviews1 small faults 10) | organization | 4 files, 18 +, 5 - | yes |
| mr-boss | `b376c1b2` | 2026-12-17T21:59 | Terminal twins: RecordFilesTui offers all of a record's files as one zip and a picture's or a PDF's preview as download links, and CalendarTui lists the projected calendars the user has on as read-only rows, each opening its owner's page where it names one (Big-Reviews1 small faults 6) | owner | 4 files, 72 +, 6 - | yes |
| mr-boss | `6bc52685` | 2026-12-17T21:58 | Commons Calendar: a projected calendar's event links the page of the owner's record it names, through get#RecordLink, for a user who may open it, a campaign its Marketing page (Big-Reviews1 small faults 7) | owner | 2 files, 27 +, 4 - | yes |
| mr-boss | `13844aa4` | 2026-12-17T21:15 | Merge br/r1-wh: Big-Reviews1 remainder, warehouse and shipping joins; the rest of NEW-1 guarded | guarded | 27 files, 960 +, 16 - | yes |
| mr-boss | `68d629c5` | 2026-12-17T21:14 | Merge br/r1-acct: Big-Reviews1 remainder, accounting and banking joins; governed documents refused to non-Tools export and view | banking, refused | 19 files, 724 +, 23 - | yes |
| mr-boss | `2d5afe67` | 2026-12-17T20:56 | Bank files: Download is a POST, as a run's bank file download is (Big-Reviews1 C1-10, review) | bank | 1 file, 3 +, 2 - | yes |
| mr-boss | `3a06256a` | 2026-12-17T20:39 | AccountingReceivables: a Billing invitation for a party that is no customer of the organization is refused (RECORD_UNAVAILABLE) (Big-Reviews1 6.11, Billing invitations review) | organization, refused | 1 file, 6 +, 1 deletion(-) | yes |
| mr-boss | `5965a9f0` | 2026-12-17T20:39 | Sales Log call: a summary sent outside the organization's servers needs the form's notice flag, and a call's member who is not its host is refused its transcript (Big-Reviews1 6.11, B-7 review) | host, organization, refused | 4 files, 22 +, 6 - | yes |
| mr-boss | `027cf3a1` | 2026-12-17T20:39 | Customer Service review fixes: a suggested type only one the case may take, offered only with a model bound and shown only from the model; a tags save keeps a retired tag; a reply draft from the case organization's mailbox; a revoked case link stops (Big-Reviews1 6.11, B-8, C2-5, B-6, C2-11 review) | bound, organization | 4 files, 116 +, 7 - | yes |
| mr-boss | `bd8445d5` | 2026-12-17T20:39 | Accounting demo: an overdue receivable's due day is counted back from the organization's today, so Collections' days overdue hold in its evening (Big-Reviews1 1.12 follow-up) | organization | 1 file, 11 +, 3 - | yes |
| mr-boss | `6da15fe8` | 2026-12-17T19:46 | Bills: Read the bill on the three supplier bill uploads, offered only when a model is bound to read documents (Big-Reviews1 B-3) | bound, uploads | 6 files, 52 +, 3 - | yes |
| mr-boss | `8d6f7d22` | 2026-12-17T19:44 | Sales: Log call from a call starts with its number, direction, minutes and the caller's deal, and its host may file the call's transcript or its summary with it (Big-Reviews1 6.11, B-7) | host | 5 files, 232 +, 8 - | yes |
| mr-boss | `f18ab875` | 2026-12-17T19:36 | Accounting › Banking › Open lines: record a line that matches nothing as a bank fee, interest or a receipt, after a review (Big-Reviews1 C1-3) | bank, banking | 6 files, 206 +, 12 - | yes |
| mr-boss | `62d6147f` | 2026-12-17T19:28 | Customer Service › Settings › Case tags: add, rename and retire or restore the organization's case tags (Big-Reviews1 6.11, C2-5) | organization | 3 files, 146 + | yes |
| mr-boss | `d25cb17e` | 2026-12-17T19:24 | Accounting › Banking: a bank account's payment files, to send to the bank, cancel, download, and a Positive Pay file to make (Big-Reviews1 C1-10) | bank, banking | 4 files, 173 +, 7 - | yes |
| mr-boss | `add27e4b` | 2026-12-17T16:32 | Merge origin/master: Assist-Upgrades2 | origin | 26 files, 1447 +, 185 - | yes |
| mr-boss | `476608e1` | 2026-12-17T15:10 | A search that put its term through likeText into a like condition uses the contains operator, with the same case handling: contains escapes the term itself and writes ESCAPE for the database, so the copies that escaped it by hand go where nothing else calls them (Big-Reviews1 5.2, 4.2) | escape, escaped | 21 files, 90 +, 110 - | yes |
| mr-boss | `973f7d34` | 2026-12-17T09:44 | Merge origin/master: Big-Reviews1 5.2's script library, 4.6, 4.8, 1.10, 6.6 and the sweeps' preparations | origin | 31 files, 266 +, 115 - | yes |
| mr-boss | `4695acb4` | 2026-12-17T09:30 | Projects: a client contact may not snooze a reminder, as no other IronStone write; snooze is in the client deny pattern (Big-Reviews1 6.2, C2-4) | deny | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `b548efab` | 2026-12-17T07:41 | Merge origin/master: Big-Reviews1 batches b2 to b7 | origin | 216 files, 6125 +, 2290 - | yes |
| mr-boss | `05535251` | 2026-12-17T07:11 | Products' documents take the record's kind from Mantle's content config, which refuses ids of both kinds, in place of a guess of their own (Big-Reviews1 5.3, G:B2-3) | refuses | 1 file, 3 +, 5 - | yes |
| mr-boss | `755bd482` | 2026-12-17T07:06 | Commons: Home, Today and Notifications are lists in the terminal, and the Private banner a box (Big-Reviews1 5.3, R:C2-3) | banner, private | 8 files, 376 +, 198 - | yes |
| mr-boss | `2d482bfd` | 2026-12-17T07:06 | Screens: the .qvue scripts' localize guard is moqui.t (Big-Reviews1 5.3, R:A12) | guard | 21 files, 21 +, 21 - | yes |
| mr-boss | `d6ab27a0` | 2026-12-17T07:01 | Docs: Outside links' read is narrowed to the user's kinds and organizations before its limit (Big-Reviews1 6.10, review) | limit, organization | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `5a332ec3` | 2026-12-17T05:42 | Sales Summary with no base currency and no orders takes the currency of most of the organization's invoices (Big-Reviews1 3.4, review) | organization | 1 file, 10 +, 2 - | yes |
| mr-boss | `9d1d5798` | 2026-12-17T05:09 | Sales Summary takes the organization's base currency, else the currency of most of its orders, never an assumed USD (Big-Reviews1 3.4, R-C1-9) | organization | 1 file, 17 +, 5 - | yes |
| mr-boss | `28a13ade` | 2026-12-17T04:46 | Skills: procedures for the month close, bank reconciliation, payment runs, bills, receiving, picking, purchase orders, work orders, timesheets and catalog imports (Big-Reviews1 6.8, B-1) | bank | 14 files, 392 +, 3 - | yes |
| mr-boss | `cc2c172e` | 2026-12-17T04:44 | Purchasing: the rule list reads its products 500 ids a query, since a database may refuse a longer IN list (Big-Reviews1 3.5, review) | refuse | 1 file, 8 +, 8 - | yes |
| mr-boss | `475a6a05` | 2026-12-17T04:34 | Admin: declares the identity operator request and kiosk refusals topics, so its users can set them in Settings › Notifications (Big-Reviews1 6.2, D-9) | refusals | 1 file, 4 + | yes |
| mr-boss | `763c4985` | 2026-12-17T02:49 | Aging and Home read the organization's today, so a user east of it is no longer refused; Projects' overdue is Mantle's (Big-Reviews1 1.12) | organization, refused | 7 files, 67 +, 19 - | yes |
| mr-boss | `55e26437` | 2026-12-17T02:35 | Customer Service and Maintenance pickers put the typed term in the find, ignoring case, before the limit, so an order older than the customer's newest 30 is found by its number (Big-Reviews1 1.11) | limit | 4 files, 148 +, 42 - | yes |
| mr-boss | `b7ee81e8` | 2026-12-17T02:15 | Collections lists a customer that is another user's private contact, named by its ID (Big-Reviews1 1.13) | private | 1 file, 2 + | yes |
| mr-boss | `9a982d23` | 2026-12-17T00:16 | Merge remote-tracking branch 'origin/master' into assist2/lane1 | origin | 2 files, 64 +, 15 - | yes |
| mr-boss | `a5e595dc` | 2026-12-16T23:42 | Merge remote-tracking branch 'origin/master' | origin | 3 files, 31 +, 2 - | yes |
| mr-boss | `fe2890b6` | 2026-12-16T23:38 | Insights: Assist reads and changes dashboards, in the organization in scope | organization, scope | 5 files, 72 +, 15 - | yes |
| mr-boss | `6f6bd88c` | 2026-12-16T22:06 | Merge remote-tracking branch 'origin/master' into assist2/lane1 | origin | 9 files, 19 +, 64 - | yes |
| mr-boss | `7e970f8d` | 2026-12-16T21:44 | AppAccess reads the records the framework counts: a withheld artifact group's grants, and a record with an authorization service, are left out (5C follow-up) | authorization | 2 files, 64 +, 15 - | yes |
| mr-boss | `a298a928` | 2026-12-16T21:07 | Merge remote-tracking branch 'origin/master' into assist2/lane1 | origin | 92 files, 814 +, 700 - | yes |
| mr-boss | `0b98998d` | 2026-12-16T19:04 | BOSS's screen and service refusals are 403s: one guard per screen check, AppAccess.denied (Big-Reviews1 2.5) | denied, guard, refusals | 43 files, 186 +, 44 - | yes |
| mr-boss | `d1ccbc5d` | 2026-12-16T18:48 | One app access check for BOSS, shared/AppAccess.js, in place of 14 copies (Big-Reviews1 2.4) | access | 16 files, 392 +, 577 - | yes |
| mr-boss | `74b87fbf` | 2026-12-16T18:25 | Seal IronStone's every-organization permissions as Mantle's are (Big-Reviews1 1.5, review) | organization, permissions, seal | 1 file, 6 + | yes |
| mr-boss | `b98313cd` | 2026-12-16T18:12 | The UI flags ask what their services ask, and an internal organization's record is ADMIN_ALL_ORGANIZATIONS' (Big-Reviews1 1.5, 2.2, review) | organization | 4 files, 13 +, 8 - | yes |
| mr-boss | `ddb11461` | 2026-12-16T17:13 | Permissions in place of the ADMIN and contact admin groups in BOSS (Big-Reviews1 2.2) | permissions | 16 files, 71 +, 28 - | yes |
| mr-boss | `9ef88ae1` | 2026-12-16T14:40 | Consent chips escape a list's name, saved print documents are v-pre in qvt, and Search writes its snippet once escaped (mr-moqui Big-Reviews1 1.16) | escape, escaped | 11 files, 56 +, 15 - | yes |
| mr-boss | `19d5ed83` | 2026-12-15T22:30 | Merge origin/master: secrets a screen shows once are kept from AI | origin, secrets | 9 files, 56 +, 13 - | yes |
| mr-boss | `8888fb1d` | 2026-12-15T20:28 | Secrets a screen shows once are kept from AI: tokens, app passwords, codes, the authenticator key, vaults | passwords, secrets, tokens | 9 files, 56 +, 13 - | yes |
| mr-boss | `cd0f3677` | 2026-12-15T10:47 | Pricing spec: clear another spec's pricing setting with authorization off | authorization | 1 file, 1 insertion(+), 2 - | yes |
| mr-boss | `10e5445d` | 2026-12-14T16:21 | Let a settlement between organizations be reversed on another day | organization | 3 files, 14 +, 5 - | yes |
| mr-boss | `1ada5046` | 2026-12-14T16:21 | List the bill holds of the organization's own book, and document the child filters | organization | 2 files, 3 +, 3 - | yes |
| mr-boss | `929c3a6e` | 2026-12-14T16:21 | Add Accounting's report of what organizations owe each other, and its settlement | organization | 13 files, 733 +, 6 - | yes |
| mr-boss | `65603b76` | 2026-12-14T16:18 | Projects: check that a client reads no intake default of the organization | organization | 1 file, 12 +, 3 - | yes |
| mr-boss | `f8843dee` | 2026-12-14T16:18 | Plan schedule screens: the schedule of the facility shown, and the organization's others | organization | 5 files, 113 +, 19 - | yes |
| mr-boss | `3b5c0f5c` | 2026-12-14T13:31 | Check the owner, parent and type beside a whole key | owner | 8 files, 50 +, 19 - | yes |
| mr-boss | `9154b50f` | 2026-12-14T10:15 | Bring BOSS specs and the file name proof in line with the ownership and record file rules | ownership | 4 files, 9 +, 10 - | yes |
| mr-boss | `26e5a73d` | 2026-12-14T06:16 | Use typed record attachments for uploads, recovery, evidence and history | uploads | 43 files, 323 +, 222 - | yes |
| mr-boss | `68ebf142` | 2026-12-14T05:49 | Restore attachments through their owning record and serve verified invoice and expense files | verified | 32 files, 289 +, 131 - | yes |
| mr-boss | `8d52e80b` | 2026-12-14T05:33 | Scope customer service and demo orders by seller and shipment source | scope | 10 files, 154 +, 85 - | yes |
| mr-boss | `8d5a7c76` | 2026-12-14T05:14 | Scope payment and invoice details by book for accounting and project clients | scope | 9 files, 76 +, 11 - | yes |
| mr-boss | `8ff67b45` | 2026-12-14T04:35 | Scope business workflows, reporting and intake by the original organization | organization, original, scope | 28 files, 141 +, 175 - | yes |
| mr-boss | `f7978c8e` | 2026-12-14T03:12 | Carry work link identities and verify routing, sprint and recurrence history | verify | 14 files, 152 +, 102 - | yes |
| mr-boss | `7c43a596` | 2026-12-14T02:53 | Scope store, paid access and product edits to their selected periods | access, scope | 17 files, 136 +, 44 - | yes |
| mr-boss | `7c312617` | 2026-12-13T20:59 | Edit and verify access by grant period ID | access, verify | 31 files, 1171 +, 1161 - | yes |
| mr-boss | `9188d207` | 2026-12-13T20:56 | Check every relay page and scope the demo send report on a shared test database | scope | 2 files, 18 +, 4 - | yes |
| mr-boss | `c9e56716` | 2026-12-13T20:49 | Reopen a send receipt only after verifying every earlier message was undone or removed | verifying | 1 file, 19 +, 4 - | yes |
| mr-boss | `24e51b96` | 2026-12-13T19:27 | Carry invoice and payment edit versions and keep demo ownership explicit | ownership | 12 files, 86 +, 62 - | yes |
| mr-boss | `902b82ea` | 2026-12-13T05:20 | Organization and facility time zones in the apps: Admin's zone choice, warehouse days, accounting collections, Insights | organization | 20 files, 186 +, 112 - | yes |
| mr-boss | `008d2878` | 2026-12-13T02:12 | A row's action stays as a list narrows; Accounting's demo organization sends its reminders | organization | 6 files, 13 +, 4 - | yes |
| mr-boss | `135c158d` | 2026-12-13T00:48 | Merge remote-tracking branch 'origin/master' | origin | 8 files, 105 +, 27 - | yes |
| mr-boss | `8f6373a7` | 2026-12-12T19:57 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 39 +, 26 - | yes |
| mr-boss | `cad1a396` | 2026-12-11T19:19 | A refused choices request answers its reason now: the report periods' and the prototype names' specs read it | refused | 2 files, 16 +, 5 - | yes |
| mr-boss | `12ac0dea` | 2026-12-10T23:20 | Record panels on Marble: Marble-only panel screens, their own guard, and every anchor checked | guard | 6 files, 179 +, 27 - | yes |
| mr-boss | `ef47df9b` | 2026-12-10T12:07 | Merge remote-tracking branch 'origin/master' | origin | 2 files, 33 + | yes |
| mr-boss | `a4abe67d` | 2026-12-10T09:42 | AUTHORS.md: the Git History Authors section, joining commit addresses to signatures for the release audit | audit, signatures | 1 file, 14 + | yes |
| mr-boss | `61048388` | 2026-12-09T18:24 | Merge mru/r2valA: terminal validation of Sell, Buy and Stock (store-only order organization, returns by side with SUPPLIER_RETURN_AUTHORIZE split from RETURN_AUTHORIZE, cancel#Shipment and the legacy return services checked, Asset Pool through Mantle, Buy's Return screens; rows ticked TUI) | organization | 6 files, 10 +, 10 - | yes |
| mr-boss | `e3e83f44` | 2026-12-09T16:21 | Merge mru/r2stock: tier-B stock and production (selections on counts, picklists and runs; shipment lines and whole-return labels; run equipment and people through Mantle, legacy runs kept apart by get#RunKind; packing guarded; Money's bank files; the unbilled queues; side box ids) | bank, guarded | 1 file, 3 +, 3 - | yes |
| mr-boss | `e862e65c` | 2026-12-09T15:11 | Warehouse Locations, Box types and Carriers post the record's lastUpdatedStamp, Mantle's stale guard (MR Upgrade round 2 review) | guard | 6 files, 17 +, 6 - | yes |
| mr-boss | `010e2a8d` | 2026-12-09T13:48 | Merge mru/r2money: order notes and part parties, invoice and line edits guarded, payment status through the lifecycle, intercompany bill approval, bill quick create, settlement date (MR Upgrade round 2) | guarded | 1 file, 5 +, 1 deletion(-) | yes |
| mr-boss | `ae290e97` | 2026-12-09T13:47 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 17 +, 16 - | yes |
| mr-boss | `a986bea9` | 2026-12-09T09:03 | Merge origin/master: Files transcribes as a job on the server (M8 review fixes) | origin | 6 files, 464 +, 117 - | yes |
| mr-boss | `82bd4b3e` | 2026-12-09T08:20 | Merge origin/master: MR Upgrade's follow-ups | origin | 1 file, 13 + | yes |
| mr-boss | `7771cbed` | 2026-12-09T08:12 | Merge origin/master: Files transcribes an audio or video file (M8) | origin | 6 files, 347 +, 7 - | yes |
| mr-boss | `3021a044` | 2026-12-09T07:48 | Merge origin/master: MR Upgrade's BOSS work | origin | 38 files, 279 +, 519 - | yes |
| mr-boss | `7eeeae79` | 2026-12-09T07:03 | Merge mru/projects: task, project and billing access moved into Mantle (BOSS calls it), task writes checked in Mantle, project and rate visibility, timers, project billing, request triage, Find Task's views, My Account's task, time and expense ports, and the record pass on the work screens (MR Upgrade phase 5) | access | 38 files, 249 +, 511 - | yes |
| mr-boss | `d2006d98` | 2026-12-09T07:02 | Projects after review: a "blocks" link refused by name when the other item may not be changed; Add rate only for money | blocks, refused | 4 files, 52 +, 3 - | yes |
| mr-boss | `e2e46d9a` | 2026-12-09T06:45 | Projects and Commons call the task and project access checks, project money and the project invoice in Mantle | access | 37 files, 197 +, 508 - | yes |
| mr-boss | `79b3ba00` | 2026-12-09T06:10 | Merge mru/parties: returns with ceilings, authorization and settlement, customer credit, the supplier profile and prices, the supplier duplicate find moved into Mantle (BOSS calls it), and the record pass on the return and party screens (MR Upgrade phase 5) | authorization | 6 files, 19 +, 108 - | yes |
| mr-boss | `ee1d3211` | 2026-12-08T20:15 | Files plays media: a poster and duration for video, a waveform for audio, a playable variant when the browser can't play the original | original | 2 files, 122 +, 12 - | yes |
| mr-boss | `ccbfc319` | 2026-12-06T12:45 | FindDates refuses an impossible thru day; CS report periods say what is wrong | refuses | 3 files, 17 +, 9 - | yes |
| mr-boss | `6f139a1c` | 2026-12-06T12:28 | Purchasing: the legacy backfill refuses a bad bill day; Purchase history's year | refuses | 2 files, 16 +, 5 - | yes |
| mr-boss | `b0c8d525` | 2026-12-06T12:28 | Accounting: Legacy matches refuses Link bills on a bill day that does not read | refuses | 1 file, 9 +, 3 - | yes |
| mr-boss | `fc4a6689` | 2026-12-06T12:11 | Admin finds: the access log's and lifecycle operations' dates as one date-period field | access | 3 files, 39 +, 19 - | yes |
| mr-boss | `d7364dee` | 2026-12-05T22:19 | Marketing bookmarks: the redirect screens have empty widgets again, which the framework now renders (MKT-UI-004) | redirect | 2 files, 4 +, 8 - | yes |
| mr-boss | `9792b929` | 2026-12-05T11:48 | Record the fixes and live verification of eleven UI review findings | verification | 7 files, 27 +, 21 - | yes |
| mr-boss | `ad4eb03a` | 2026-12-05T11:48 | Return forbidden for Insights readers without Commons access | access | 3 files, 7 +, 7 - | yes |
| mr-boss | `88c26587` | 2026-12-05T10:56 | Record the remaining UI review branches and verified P1 results | verified | 15 files, 366 +, 40 - | yes |
| mr-boss | `56c030fe` | 2026-12-05T08:59 | Verify the Admin protocol links using their rendered webroot routes | verify | 2 files, 8 +, 4 - | yes |
| mr-boss | `76c2a828` | 2026-12-05T06:27 | AdminImports: the statement import's owner link is found by its own run, not as the first on the page | owner | 2 files, 7 +, 4 - | yes |
| mr-boss | `4f6b1d3f` | 2026-12-05T05:44 | Admin Exports and MailQueue specs: the owner links are checked from the webroot, where their screen links resolve | owner | 2 files, 13 +, 8 - | yes |
| mr-boss | `f5fa52ba` | 2026-12-05T05:31 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 75 +, 21 - | yes |
| mr-boss | `138950dd` | 2026-12-05T04:10 | Spec links: linkTo refuses a //-href and escapes its path; one webPage; renders that prove a sharedLinks link resolves (batch E review) | path, refuses | 7 files, 29 +, 31 - | yes |
| mr-boss | `8ccd10be` | 2026-12-05T03:49 | Marketing links: redirects, sending profile fixes and the mail queue are screen paths (PPL-UI-001 class) | redirects | 5 files, 8 +, 8 - | yes |
| mr-boss | `eb2453a3` | 2026-12-05T03:48 | Maintenance links: reports, owners' places and cross-app links are screen paths (PPL-UI-001, MNT-UI-001 class) | owners | 10 files, 42 +, 32 - | yes |
| mr-boss | `7548081a` | 2026-12-05T02:39 | Print links: the work order, traveler, pick sheet, labels, schedule snapshot and return authorization are screen links again (MNT-UI-001, MFG-UI-003, MFG-UI-006, PUR-UI-006) | authorization | 12 files, 96 +, 26 - | yes |
| mr-boss | `798ef5c5` | 2026-12-05T01:56 | People links: the screens still writing a sharedLinks path as a plain URL resolve it (PPL-UI-001 review, R8) | path | 7 files, 63 +, 12 - | yes |
| mr-boss | `5b7d8ce7` | 2026-12-05T01:25 | Commerce theme editor: the refused-preview check moves to the acceptance ThemeEditorWalk (COM-UI-005 review) | refused | 2 files, 27 +, 19 - | yes |
| mr-boss | `0711a507` | 2026-12-05T01:24 | Catalog documents: a refused read leaves no request value in the record, and one render of the removed state (COM-UI-004 review) | refused | 3 files, 78 +, 36 - | yes |
| mr-boss | `75f48751` | 2026-12-05T01:21 | Purchasing order detail: the progress strip reads the history's audit logs, newest first (PUR-UI-003 review) | audit | 1 file, 28 +, 25 - | yes |
| mr-boss | `d815221b` | 2026-12-05T01:03 | Commerce theme editor: a preview whose host refuses says so and offers Retry (COM-UI-005) | host, refuses | 2 files, 34 +, 8 - | yes |
| mr-boss | `60f8a312` | 2026-12-05T01:03 | UI review records: batch D1's findings fixed and verified, WH-UI-004 left to the framework | verified | 4 files, 9 +, 9 - | yes |
| mr-boss | `6f23f987` | 2026-12-05T00:31 | Manufacturing Disassembly: no stale refusal after a reversal, quantities in the user's locale (MFG-UI-004, MFG-UI-007) | refusal | 2 files, 158 +, 8 - | yes |
| mr-boss | `082cbc42` | 2026-12-04T13:01 | Complete remaining BOSS workflow reviews and repair confirmed blockers | blockers | 37 files, 718 +, 268 - | yes |
| mr-boss | `da9ca546` | 2026-12-04T11:12 | Record the BOSS workflow review and fix confirmed blockers | blockers | 54 files, 645 +, 337 - | yes |
| mr-boss | `b6275529` | 2026-12-04T03:18 | Vault: passkey items shown read only, never made from New item (mr-moqui Autofill-Tools AT8) | passkey | 2 files, 11 +, 5 - | yes |
| mr-boss | `ce26dea8` | 2026-12-03T18:52 | PhoneAndroidFixtures: a4.phone, its Blocked list and no SIM bridge on, for mr-moqui's phone APK walk (A4) | blocked | 1 file, 90 + | yes |
| mr-boss | `203ff9a4` | 2026-12-03T17:26 | Merge origin/master: MD5-5 refusals and follow-up, the Android Comms walk (A3), calls and compose fixes | origin, refusals | 28 files, 318 +, 70 - | yes |
| mr-boss | `2149aa03` | 2026-12-03T16:08 | Merge origin/master: the vault's fill matching and import parts, quick create from a web page | origin | 4 files, 103 +, 23 - | yes |
| mr-boss | `b5a3087a` | 2026-12-03T13:59 | Merge MD5-5 (mr-moqui): refusals answered 4xx, faults 500 | refusals | 19 files, 69 +, 63 - | yes |
| mr-boss | `feb55852` | 2026-12-03T13:35 | Helpers that clear the errors they throw keep a refusal a refusal (mr-moqui MD5-5) | refusal | 3 files, 9 +, 3 - | yes |
| mr-boss | `8182e4c8` | 2026-12-03T12:12 | Warehouse walks: a refused transition is answered 400 (mr-mantle denied() is a Conflict, MD5-5) | denied, refused | 4 files, 10 +, 10 - | yes |
| mr-boss | `c6950614` | 2026-12-03T11:41 | Specs: a refusal by ec.message.addError is answered 400 now (mr-moqui MD5-5) | refusal | 12 files, 50 +, 50 - | yes |
| mr-boss | `ad675b75` | 2026-12-03T09:15 | Merge remote-tracking branch 'origin/master' | origin | 2 files, 64 + | yes |
| mr-boss | `3bd8df44` | 2026-12-03T01:33 | References to mr-moqui's Sealed-Secrets name its archived path | path, sealed, secrets | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `fc7ca2ff` | 2026-12-02T21:29 | Contact and account photos get the card.png a CardDAV card carries; Sync names the carddav scope (mr-moqui Comms-Messaging2 §4, MG7b) | scope | 3 files, 20 +, 42 - | yes |
| mr-boss | `8059d3ff` | 2026-12-02T06:40 | References to mr-moqui's LLM-A2A-Assist2 name its archived path | path | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `b6629cd2` | 2026-11-30T08:18 | Access review: sealed grants are listed and marked, as mr-moqui's get#GrantReview now answers | access, sealed | 4 files, 13 +, 10 - | yes |
| mr-boss | `399a8121` | 2026-11-30T00:01 | Comments: mr-moqui's Comms-Messaging plan is archived, its path is plans/archive/Comms-Messaging.md | path | 4 files, 4 +, 4 - | yes |
| mr-boss | `802cfb47` | 2026-11-28T22:53 | Runtime-Config archived: its path in comments now names plans/archive/ | path | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-boss | `102a5189` | 2026-11-28T08:57 | Merge remote-tracking branch 'origin/master' | origin | 1 file, 3 +, 1 deletion(-) | yes |
| mr-boss | `bc279f3b` | 2026-11-28T07:05 | CalcGrid accounting and marketing profile grants carry MANTLE_PRIVATE_CONTACT, as every BOSS grant must (AppOrganizationFilters) | organization, private | 2 files, 6 + | yes |
| mr-boss | `71f8a800` | 2026-11-28T05:56 | CalcGrid sales profile: no payroll-origin invoice or payment (CALC_NO_PAYROLL) | origin | 2 files, 6 +, 2 - | yes |
| mr-boss | `75d0f9ad` | 2026-11-28T01:23 | InsightsCalcGrid spec: teardown in each feature's cleanup, and cleanupSpec guarded (mr-moqui IronCalc-DB2 CG1 second review) | guarded | 1 file, 40 +, 19 - | yes |
| mr-boss | `d65134e5` | 2026-11-27T10:16 | UI review plans: an added or changed acceptance test runs alone; the whole suites only with the user's permission | permission | 8 files, 37 +, 35 - | yes |
| mr-boss | `7e6ee2ed` | 2026-11-27T10:12 | Merge origin/master: Maps-Offline and Location-Sharing finished and archived | origin | 6 files, 514 +, 2 - | yes |
| mr-boss | `e9e1a383` | 2026-11-27T08:43 | Location-Sharing LL7 follow-up: ShareLocation's start refused by the app watches only a share still on | refused | 1 file, 5 +, 3 - | yes |
| mr-boss | `63d2a908` | 2026-11-27T07:42 | Merge remote-tracking branch 'origin/master' | origin | 8 files, 122 +, 25 - | yes |
| mr-boss | `84b46d3c` | 2026-11-27T07:19 | Location-Sharing LL6 fourth review: a share made while the page was left is stopped, its timer and secret the instance's | secret | 1 file, 79 +, 37 - | yes |
| mr-boss | `23cc8eff` | 2026-11-27T04:19 | Merge remote-tracking branch 'origin/master' | origin | 5 files, 7 +, 7 - | yes |
| mr-boss | `d46cabe2` | 2026-11-27T03:42 | MailAccounts: a dead port keeps the port hint and never the password hint (COM-UI-040) | password | 1 file, 4 +, 1 deletion(-) | yes |
| mr-pass | `bc2948f` | 2026-12-20T14:47 | Shop acceptance specs follow the December authorization review | authorization | 2 files, 18 +, 6 - | no |
| mr-pass | `d116d66` | 2026-12-20T13:37 | A site with no Account app shows no sign-in; the demo community's host | host, sign-in | 6 files, 50 +, 10 - | yes |
| mr-pass | `012c6ad` | 2026-12-16T20:22 | Forum Media and Import: the text rule refuses a NUL byte and bytes that are not UTF-8; an import's .png that is not one is octet-stream (Big-Reviews1 2.9, review) | refuses | 2 files, 51 +, 11 - | yes |
| mr-pass | `413629e` | 2026-12-16T19:48 | Forum Media: a file given as image/png whose bytes are not a PNG is refused; the avatar fixture is a real PNG (Big-Reviews1 2.9) | refused | 1 file, 76 +, 24 - | yes |
| mr-pass | `fd3f178` | 2026-12-16T17:36 | Keep GitHub sync controls available during status updates and protect queued imports | protect | 2 files, 78 +, 3 - | yes |
| mr-pass | `8d16941` | 2026-12-16T15:47 | Add repository cards, filtered discovery and bounded dataset previews | bounded | 12 files, 388 +, 21 - | yes |
| mr-pass | `82a6928` | 2026-12-16T15:47 | Clarify evaluation permissions, credential lifetime and staged delivery | credential, permissions | 3 files, 64 +, 21 - | yes |
| mr-pass | `948539c` | 2026-12-16T15:32 | Design repository metadata, verified downloads and evaluation workflows | verified | 2 files, 234 + | yes |
| mr-pass | `d888369` | 2026-12-16T14:40 | Add an opt-in confidential report inbox with bounded diagnostic evidence | bounded | 9 files, 480 + | yes |
| mr-pass | `c81401d` | 2026-12-16T14:49 | The brand CSS of the shop header is template text: the .html.fancy escape now writes { as a character reference (mr-moqui Big-Reviews1 1.16) | escape | 2 files, 6 +, 4 - | yes |
| mr-pass | `557e337` | 2026-12-15T20:47 | Forum specs: mail on the ledger, site-scoped stops and bounces by address | scoped | 5 files, 310 +, 81 - | yes |
| mr-pass | `864fc93` | 2026-12-14T06:16 | Serve retained return labels and verify support attachment isolation | verify | 2 files, 12 +, 5 - | yes |
| mr-pass | `c3170f4` | 2026-12-14T05:49 | Exercise billing portal access with retained invoice documents | access | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-pass | `555aff2` | 2026-12-14T04:35 | Build support and supplier fixtures with explicit document ownership | ownership | 2 files, 9 +, 19 - | yes |
| mr-pass | `72a7b2d` | 2026-12-13T16:47 | Use the crucible mark in Smithy navigation, sign-in and browser tabs | sign-in | 3 files, 5 +, 3 - | yes |
| mr-pass | `ea7274a` | 2026-12-13T16:47 | Simplify Smithy sign-in, repository navigation and code review | sign-in | 21 files, 672 +, 179 - | yes |
| mr-pass | `30e417a` | 2026-12-12T14:04 | Forum specs: a ledger-blocked address gets no forum email, and three forum bounces block it in the ledger | block, blocked | 2 files, 51 +, 2 - | yes |
| mr-pass | `60785cf` | 2026-12-10T09:42 | AUTHORS.md: the Git History Authors section, joining commit addresses to signatures for the release audit | audit, signatures | 1 file, 14 + | yes |
| mr-pass | `b12e524` | 2026-12-05T01:04 | Support RequestReturn: a refused return request comes back to the form with what was entered (CS-UI-001) | refused | 5 files, 207 +, 12 - | yes |
| mr-pass | `77e84b1` | 2026-12-04T09:02 | Smithy's walks: access, pipeline, site and deploy; the moderation pages rendered once | access | 9 files, 820 +, 7 - | yes |
| mr-pass | `42e348b` | 2026-12-04T09:02 | An old path of the site's table under the Smithy mount answers with its redirect | path, redirect | 3 files, 13 +, 1 deletion(-) | yes |
| mr-pass | `02466e4` | 2026-12-03T14:23 | Portal: a refusal with no kind of its own is a Conflict, not Unavailable (mr-moqui MD5-5) | refusal | 1 file, 2 +, 1 deletion(-) | yes |
| mr-pass | `b692cbb` | 2026-11-28T22:53 | Runtime-Config archived: its path in comments now names plans/archive/ | path | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-marble | `b5062b16` | 2026-12-19T07:31 | Payment, return and supplier pages ask Access.has(), so an administrator is offered their actions | access | 3 files, 4 +, 4 - | yes |
| mr-marble | `ef3b213a` | 2026-12-18T20:25 | Authorize label callbacks and test organization scoped access in Marble | access, organization, scoped | 5 files, 13 +, 2 - | yes |
| mr-marble | `ee389362` | 2026-12-18T14:07 | Apply the organization policy filters to purchasing and returns | organization | 1 file, 19 +, 15 - | yes |
| mr-marble | `9b51d65f` | 2026-12-18T13:35 | Separate administrative organization choices from member-scoped Marble records | organization, scoped | 9 files, 129 +, 77 - | yes |
| mr-marble | `57a1f8b5` | 2026-12-18T13:21 | Apply request, payroll and ledger boundaries to direct and related records | boundaries | 18 files, 435 +, 18 - | yes |
| mr-marble | `0aafd263` | 2026-12-18T13:21 | Mark member-scoped grants so a selection never confers administration | scoped | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-marble | `7aad5eb1` | 2026-12-18T13:04 | Protect asset and lot lookups and exercise filtered view aliases | protect | 7 files, 498 +, 25 - | yes |
| mr-marble | `9244fd25` | 2026-12-18T13:00 | Apply journal scope and check payment method access on direct screen lookups | access, scope | 6 files, 12 +, 5 - | yes |
| mr-marble | `33bc950e` | 2026-12-18T08:12 | Order, shipment, return, budget, rate and payment method forms send the stamp they read, so a save over another is refused | refused | 6 files, 11 +, 2 - | yes |
| mr-marble | `6a99cf00` | 2026-12-17T21:13 | Reports: the report viewer refuses a business dataset's document to a user without Tools and leaves it out of its list (Big-Reviews1 D-1, review) | refuses | 4 files, 119 +, 13 - | yes |
| mr-marble | `056811f8` | 2026-12-17T20:56 | Reports: a member is refused a business dataset's document through QuickViewReport's export, their group's too (Big-Reviews1 D-1, review) | refused | 1 file, 8 +, 5 - | yes |
| mr-marble | `34f08792` | 2026-12-17T19:18 | Bank files: the comment on Party's file actions says Mantle's send and cancel now check payment run approval themselves (Big-Reviews1 C1-10) | bank | 1 file, 2 +, 2 - | yes |
| mr-marble | `6d195131` | 2026-12-17T12:14 | Marble's period and organization find drop-downs keep no empty choice, and a check number stays left-aligned, under the new form defaults (Big-Reviews1 4.3, review) | organization | 3 files, 3 +, 3 - | yes |
| mr-marble | `5d9e0c6e` | 2026-12-17T03:25 | AR Aging Summary and Invoice Aging Detail are Mantle's run#Aging, with an organization choice; Find Invoice's page-only aging card is gone; Invoice/Aging is Quick Aging (Big-Reviews1 3.2) | organization | 8 files, 253 +, 540 - | yes |
| mr-marble | `e5a1139a` | 2026-12-16T23:14 | MarbleAccess: Full mirrors ADMIN's grants but the sealed ones (Big-Reviews1 2.2) | sealed | 1 file, 4 + | yes |
| mr-marble | `fcbba67f` | 2026-12-16T19:49 | MARBLE_USER_ORG's NoteWriter filter is seed, in ZmeMarbleErpSetupPermissionData.xml (Big-Reviews1 2.6, review) | permissiondata | 2 files, 6 +, 2 - | yes |
| mr-marble | `53a862f7` | 2026-12-16T18:43 | MARBLE_USER_ORG shows an internal note on a shared record to its writer's organization only (Big-Reviews1 2.6) | organization | 1 file, 2 + | yes |
| mr-marble | `fb60cc11` | 2026-12-16T18:12 | A bank account's documents in every organization are ACCOUNTING_ALL_ORGANIZATIONS', and a party's time asks the money rule once (Big-Reviews1 1.5, 2.3, review) | bank, organization | 2 files, 7 +, 3 - | yes |
| mr-marble | `aa6d3de0` | 2026-12-16T17:48 | ShipToAddresses: the customer and supplier are the organization's own (a shared party is a contact admin's) (Big-Reviews1 2.1) | organization | 1 file, 4 +, 3 - | yes |
| mr-marble | `aa7979d4` | 2026-12-16T16:36 | A Marble member downloads a report document of their group and is refused another (spec) | refused | 1 file, 67 + | yes |
| mr-marble | `3efb9a97` | 2026-12-16T16:36 | View Report's refusal says which report it is (Big-Reviews1 A2-9) | refusal | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-marble | `86868e83` | 2026-12-16T16:36 | A hidden project's repositories tab asked for by itself shows the refusal (spec) | refusal | 1 file, 26 + | yes |
| mr-marble | `ed6e50f7` | 2026-12-16T14:35 | ReportScope pins the organization scope of the aging, valuation and sales summary reports | organization, scope | 2 files, 270 +, 1 deletion(-) | yes |
| mr-marble | `e7d3a447` | 2026-12-16T14:11 | Shipment receipts pass the form's fields, not the request, and refuse a shipment the user does not see (Big-Reviews1 1.4) | refuse | 2 files, 16 +, 3 - | yes |
| mr-marble | `3c890025` | 2026-12-16T07:36 | Capability bundles name their filter sets as CapabilityBundleArtifactFilter rows, and the access spec reads them | access | 3 files, 179 +, 38 - | yes |
| mr-marble | `06a33f02` | 2026-12-16T05:11 | Marble's groups carry evidence retention and milestone approval filters and the evidence permissions; stock specs release a BOM by a second approver | permissions | 2 files, 37 +, 15 - | yes |
| mr-marble | `03630069` | 2026-12-15T22:30 | Merge origin/master: secrets a screen shows once are kept from AI | origin, secrets | 2 files, 2 +, 2 - | yes |
| mr-marble | `15c17a9a` | 2026-12-15T20:47 | Order approval rules and order detail run on mantle.approval, with its organization filters | organization | 6 files, 37 +, 21 - | yes |
| mr-marble | `6e693545` | 2026-12-15T20:44 | My Account: single-use codes and a new access token, shown once, are kept from AI | access, token | 2 files, 2 +, 2 - | yes |
| mr-marble | `89e9ce2b` | 2026-12-14T16:20 | Leave settlements between organizations out of a party's payment totals | organization | 1 file, 4 + | yes |
| mr-marble | `b89af94a` | 2026-12-14T15:21 | Show a package's earlier labels, and filter them by organization | organization | 4 files, 45 + | yes |
| mr-marble | `2f974289` | 2026-12-14T14:54 | Find the payments of a bank file by their movements | bank | 2 files, 12 +, 2 - | yes |
| mr-marble | `fcce373a` | 2026-12-14T13:26 | Check that a Marble user sees the organization's sales of another organization's product | organization | 1 file, 18 +, 1 deletion(-) | yes |
| mr-marble | `41d2a386` | 2026-12-14T12:55 | Keep the organization filters' aliases out of the groups of Marble's order summaries | organization | 1 file, 17 +, 17 - | yes |
| mr-marble | `e03c6ffa` | 2026-12-14T12:30 | Reconcile payments against each organization's own book | organization | 1 file, 4 +, 3 - | yes |
| mr-marble | `58fa3ada` | 2026-12-14T10:15 | Bring Marble's receipt and production specs in line with the stock owner and policy rules | owner | 2 files, 39 +, 27 - | yes |
| mr-marble | `a85f84f4` | 2026-12-14T08:41 | Reconcile invoices against each organization's own book | organization | 1 file, 4 +, 3 - | yes |
| mr-marble | `62482cc7` | 2026-12-14T08:11 | Keep a customer's request uploads visible to the customer | uploads | 3 files, 46 +, 4 - | yes |
| mr-marble | `19055273` | 2026-12-14T06:46 | Use linked notes and scope record threads to authorized viewers | scope | 19 files, 206 +, 134 - | yes |
| mr-marble | `f9f81d43` | 2026-12-14T06:33 | Apply organization filters to record tags | organization | 1 file, 4 + | yes |
| mr-marble | `fd0b0337` | 2026-12-14T06:16 | Scope record downloads and edits by attachment and parent | scope | 11 files, 133 +, 61 - | yes |
| mr-marble | `bc402cde` | 2026-12-14T05:33 | Expose seller payment and order references only in their permitted scopes | scopes | 2 files, 38 +, 3 - | yes |
| mr-marble | `ca0bc975` | 2026-12-14T05:14 | Limit payment screens, checks and reconciliation to the selected book | limit | 10 files, 236 +, 131 - | yes |
| mr-marble | `60fd5c64` | 2026-12-14T04:35 | Keep accounting and inventory views in the selected organization | organization | 4 files, 21 +, 13 - | yes |
| mr-marble | `8d3ebb96` | 2026-12-14T03:48 | Enforce request and work scope when editing roles and task links | scope | 8 files, 67 +, 14 - | yes |
| mr-marble | `bfc172aa` | 2026-12-14T03:26 | Scope work, resource and Git changes to the selected period | scope | 18 files, 122 +, 70 - | yes |
| mr-marble | `98ed582d` | 2026-12-14T03:03 | Scope association and category edits to the selected period | scope | 8 files, 141 +, 40 - | yes |
| mr-marble | `dcdc07c6` | 2026-12-14T02:53 | Scope feature edits and store role changes to the selected assignment | scope | 7 files, 125 +, 28 - | yes |
| mr-marble | `159a5fb7` | 2026-12-12T02:47 | UI review round 4: the refinement in the area ledgers, the steps refused before run on a disposable copy, and seven new findings, one of them fixed | refused | 9 files, 62 +, 30 - | yes |
| mr-marble | `ec088599` | 2026-12-12T02:08 | Find Picklist lists a picklist with no shipment yet, a picklist opens for its organizations only, and a package shows who received it (STK-UI-012, STK-UI-013) | organization | 7 files, 188 +, 14 - | yes |
| mr-marble | `db60e37c` | 2026-12-12T02:08 | Product and party lookups and the catalog search find the user's organizations' records and shared ones, not every organization's (SET-UI-015) | organization | 4 files, 102 +, 43 - | yes |
| mr-marble | `62b01c68` | 2026-12-12T01:49 | UI review round 4: labels replaced after a refund, Share for Marble's dashboards, the sales account's organization, a person's projects, and the fixes of its other findings | organization | 17 files, 195 +, 49 - | yes |
| mr-marble | `cf3aab82` | 2026-12-11T18:50 | Product audit log: dates in the user's zone, and a new price as one row (SET-UI-009, found in its live retest) | audit | 3 files, 36 +, 16 - | yes |
| mr-marble | `1bf4adab` | 2026-12-11T18:16 | UI review, Setup, Stock and Buy: an asset opens for its organization only, the product audit log with its prices, a subcontract dispatch's direct move, and dialogs that start with no reason | audit, organization | 16 files, 410 +, 65 - | yes |
| mr-marble | `c16f14ce` | 2026-12-11T18:06 | UI review rounds 2 and 3: the blockers' fixes, the same causes closed beside them, and the area ledgers | blockers | 41 files, 798 +, 205 - | yes |
| mr-marble | `2cd2bd55` | 2026-12-11T11:49 | UI review refinement: fresh queue counts after a write, read-only bank lines for readers, chosen owners and roles, legacy BOM units, receiving and picking, wiki, claims, transfers | bank, owners | 16 files, 201 +, 73 - | yes |
| mr-marble | `eff1e749` | 2026-12-11T11:24 | UI review fixes: record calendars on their own feeds, a credit's status bar by Mantle's side, End credit limit, quick create warehouses | limit | 19 files, 267 +, 91 - | yes |
| mr-marble | `7630ed35` | 2026-12-11T06:27 | Merge mru/d11trim: specs switch users through internalLoginUser, the suite from 22.5 s to 12 s of feature time with no check removed | login | 29 files, 344 +, 170 - | yes |
| mr-marble | `abb8fc13` | 2026-12-11T06:26 | Tests README: what the internal login skips, so a spec checking it signs in with login | login | 1 file, 5 +, 2 - | yes |
| mr-marble | `86e97acb` | 2026-12-11T06:20 | Tests: users switched through internalLoginUser, not the testkit's login (22.5 s of feature time to 11.4 s) | login | 29 files, 341 +, 170 - | yes |
| mr-marble | `d5c62682` | 2026-12-11T05:48 | Review fixes: POs to receive counts what is left as Mantle does; no Refund on an internal transfer; transfer accounts' refusal and currency; Received, not billed counted by its rows' key | refusal | 8 files, 263 +, 63 - | yes |
| mr-marble | `c2c90d63` | 2026-12-11T05:36 | Returns: Mantle refuses the side's writes; Add From Orders and Edit Return Items offer them to the side alone | refuses | 7 files, 59 +, 110 - | yes |
| mr-marble | `7c96b53b` | 2026-12-11T03:30 | Screen sweeps: r3reports' screens and BOSS's panels in the Marble sweep, rows from no active organization | organization | 4 files, 77 +, 17 - | yes |
| mr-marble | `b4595692` | 2026-12-11T03:06 | Merge mru/r3reports: the framework's report screens in Marble's menu (D8), wiki move, rename and restore, notifications and sessions in My Account (MR-Upgrade round 3, §6.13 C) | sessions | 18 files, 1050 +, 69 - | yes |
| mr-marble | `2adef16a` | 2026-12-10T22:57 | Plans: impl-r3-reports, round 3's reports batch (the report builder mount, wiki, notifications, sessions, the conversation and files); Move's parent list follows the chosen space | sessions | 2 files, 183 +, 1 deletion(-) | yes |
| mr-marble | `6435eac1` | 2026-12-10T22:50 | Work tier C: a refused backflush preview or claim read says why; the batch note (plan/impl-r3-work.md) | refused | 4 files, 153 +, 8 - | yes |
| mr-marble | `3b752e9f` | 2026-12-10T22:42 | My Account: the user's sessions with Sign out, through the framework's IdentityServices | sessions | 2 files, 86 +, 2 - | yes |
| mr-marble | `e0270ab8` | 2026-12-10T22:41 | My Account: notifications marked read by selection or all, approved and refused, through the framework's NotificationServices | refused | 2 files, 240 +, 60 - | yes |
| mr-marble | `1b498368` | 2026-12-10T22:16 | Ledger review fixes: GL Accounts' Add, Statements' refusal, the comparison period, mapping Add, review texts | refusal | 18 files, 263 +, 107 - | yes |
| mr-marble | `03886bea` | 2026-12-10T21:56 | Bank lines: a statement imported after its review, with the CSV's column mapping | bank | 4 files, 156 +, 24 - | yes |
| mr-marble | `2e61dbfc` | 2026-12-10T21:55 | Order Detail: Marble's own schedule is refused on a base of Sales' recurrence, and never offered there | refused | 3 files, 27 +, 3 - | yes |
| mr-marble | `ebfd3c8d` | 2026-12-10T09:42 | AUTHORS.md: the Git History Authors section, joining commit addresses to signatures for the release audit | audit, signatures | 1 file, 38 + | yes |
| mr-marble | `7f90ab91` | 2026-12-10T01:36 | Merge mru/r2bmar: browser check fixes (order actions and approve by side as Mantle decides, SALES_ORDER_APPROVE within the sales scope, Sell and Buy off ORDER_APPROVE; queues by share; pick rows; Find Shipment's open window; find headers; empty header fields; comments as clean HTML) | scope | 28 files, 610 +, 144 - | yes |
| mr-marble | `3e757d1d` | 2026-12-10T01:36 | Order Detail's Approve asks Mantle's mayApprovePart (the sales scope); MR-Upgrade notes approval by side | scope | 2 files, 10 +, 4 - | yes |
| mr-marble | `ecd64a2d` | 2026-12-09T18:24 | Merge mru/r2valA: terminal validation of Sell, Buy and Stock (store-only order organization, returns by side with SUPPLIER_RETURN_AUTHORIZE split from RETURN_AUTHORIZE, cancel#Shipment and the legacy return services checked, Asset Pool through Mantle, Buy's Return screens; rows ticked TUI) | organization | 27 files, 538 +, 224 - | yes |
| mr-marble | `055e10f7` | 2026-12-09T18:07 | Merge mru/r2valB: terminal validation of Money, Make, Work, Setup, Catalog and My Account (isolation fixes in GL accounts and Org Settings, bank lines for Money with Mantle checks, gateways Full's, project list, BOM units, invoice item types; rows ticked TUI) | bank | 32 files, 1194 +, 508 - | yes |
| mr-marble | `7ed7496e` | 2026-12-09T18:07 | r2valB after review: Org Settings stores only its own organization; Setup's gateway grant gone; specs trimmed | organization | 10 files, 79 +, 61 - | yes |
| mr-marble | `8cd814ed` | 2026-12-09T17:23 | FindWorkQueues: the shipments get a facility of their organization | organization | 1 file, 14 +, 1 deletion(-) | yes |
| mr-marble | `c2f7c98c` | 2026-12-09T17:22 | Bank lines under Accounting: Money's path to a bank's lines, one template with Party's, the home's link there | bank, path | 12 files, 578 +, 327 - | yes |
| mr-marble | `f5c2cdce` | 2026-12-09T17:17 | Small fixes from the terminal validation: the new PO's organizations and facilities, a customer return's RMA, a package's unit | organization | 5 files, 39 +, 9 - | yes |
| mr-marble | `2dd6860d` | 2026-12-09T17:14 | Gateways are Full's, not Setup's: a deny for Setup on the payment and shipping gateway screens | deny | 2 files, 68 + | yes |
| mr-marble | `0fa86795` | 2026-12-09T17:06 | Setup terminal validation (r2valB): Party, Organization and Gateway rows ticked | organization | 1 file, 32 +, 28 - | yes |
| mr-marble | `ab0f67a7` | 2026-12-09T16:48 | Money terminal validation (r2valB): another organization's GL assignments and Org Settings refused, invoice lines need a type, masked GL codes found | organization, refused | 8 files, 179 +, 51 - | yes |
| mr-marble | `4edb4561` | 2026-12-09T16:47 | Find Order's new sales order and quote sell as the store's organization when Vendor Org is empty | organization | 2 files, 37 +, 16 - | yes |
| mr-marble | `de410c6b` | 2026-12-09T16:21 | Merge mru/r2stock: tier-B stock and production (selections on counts, picklists and runs; shipment lines and whole-return labels; run equipment and people through Mantle, legacy runs kept apart by get#RunKind; packing guarded; Money's bank files; the unbilled queues; side box ids) | bank, guarded | 37 files, 1851 +, 488 - | yes |
| mr-marble | `50364fdf` | 2026-12-09T16:05 | Bank files: no file for a request with no bank account; the checks described as they run | bank | 3 files, 23 +, 13 - | yes |
| mr-marble | `e304cc0a` | 2026-12-09T16:05 | Stock and production review fixes: no owner for a legacy run; confirmed Complete; a reason to cancel a picklist | owner | 4 files, 97 +, 29 - | yes |
| mr-marble | `69964433` | 2026-12-09T15:46 | Plans: MR Upgrade round 2 batch r2stock (impl-r2-stock.md, §11 Left's stock, work and bank files) | bank | 2 files, 98 +, 9 - | yes |
| mr-marble | `6d7748cc` | 2026-12-09T15:46 | Money's path to a bank's payment files: Accounting › Payments › Bank Files | bank, path | 7 files, 309 +, 150 - | yes |
| mr-marble | `e4031b5c` | 2026-12-09T15:14 | Plans and docs: roles deny by default, a product move's planned source (MR Upgrade round 2 review) | deny | 2 files, 10 +, 6 - | yes |
| mr-marble | `1da63849` | 2026-12-09T15:06 | Merge mru/r2tierb: tier-B orders and money (approval rules, quotes guarded from the generic verbs, resend confirmation, shipments box, billing queue counts, bill hold and release, linked credit memos, invoice batch) | guarded | 16 files, 2017 +, 119 - | yes |
| mr-marble | `82aa4718` | 2026-12-09T15:06 | Order Detail: a quote's item close, promotion codes, billing and shipping info and part parties refused (MR Upgrade round 2 re-review) | refused | 2 files, 23 +, 14 - | yes |
| mr-marble | `743254e2` | 2026-12-09T14:52 | Tier B review fixes: quotes refused by the generic order verbs, Approve as Mantle decides it, exact billing counts (MR Upgrade round 2) | refused | 12 files, 402 +, 119 - | yes |
| mr-marble | `8b789768` | 2026-12-09T14:08 | Ledger screens through Mantle's guarded writes: journal batches, financial accounts, bank lines, Close year (MR Upgrade round 2) | bank, guarded | 8 files, 184 +, 20 - | yes |
| mr-marble | `2f689514` | 2026-12-09T13:48 | Merge mru/r2money: order notes and part parties, invoice and line edits guarded, payment status through the lifecycle, intercompany bill approval, bill quick create, settlement date (MR Upgrade round 2) | guarded | 19 files, 671 +, 110 - | yes |
| mr-marble | `796534d5` | 2026-12-09T13:47 | Edit Invoice's issued line edit takes the organization; buyer approval and review gaps in the plans (MR Upgrade round 2) | organization | 4 files, 52 +, 9 - | yes |
| mr-marble | `a554e94c` | 2026-12-09T13:36 | Edit Invoice's Add line and Delete line send the organization; plans updated (MR Upgrade round 2) | organization | 4 files, 16 +, 14 - | yes |
| mr-marble | `cf5fcad5` | 2026-12-09T13:29 | Review fixes: Edit Invoice editable by Mantle's capabilities and sends its organization, note test by the rendered link's key, plan notes (MR Upgrade round 2) | organization | 10 files, 93 +, 53 - | yes |
| mr-marble | `df98973b` | 2026-12-09T13:09 | Money: invoice stale guard, payment status through Mantle's lifecycle, bill quick create, settlement day (MR Upgrade round 2) | guard | 9 files, 385 +, 69 - | yes |
| mr-marble | `d80bb45a` | 2026-12-09T08:03 | Record content after review: a task's files are a task's, bank documents their organization's, mail sends and blog images scoped | bank, organization, scoped | 9 files, 145 +, 38 - | yes |
| mr-marble | `6f722ea0` | 2026-12-09T07:31 | RecordScreenScope: the milestone's project is a General project of the user's organization, so Project.xml's guard admits it | guard, organization | 1 file, 6 +, 2 - | yes |
| mr-marble | `85c8ac09` | 2026-12-09T07:26 | Bank payment files after review: the read check throws, the list's own request is guarded, fileOf tested | bank, guarded | 3 files, 71 +, 17 - | yes |
| mr-marble | `e9dc48a9` | 2026-12-09T07:11 | Plan: the status after the terminal and projects merges, and the bank files fix | bank | 3 files, 42 +, 23 - | yes |
| mr-marble | `f92f7753` | 2026-12-09T07:11 | Bank payment files: denied to Setup, checked against the bank's organization and payment run approval | bank, denied, organization | 5 files, 186 +, 13 - | yes |
| mr-marble | `3241a908` | 2026-12-09T07:03 | Merge mru/projects: task, project and billing access moved into Mantle (BOSS calls it), task writes checked in Mantle, project and rate visibility, timers, project billing, request triage, Find Task's views, My Account's task, time and expense ports, and the record pass on the work screens (MR Upgrade phase 5) | access | 26 files, 1785 +, 611 - | yes |
| mr-marble | `0c170997` | 2026-12-09T07:02 | Work screens after review: task and milestone guards, the grants in a seed file, check#Money for rates, a watcher of one's own | guards | 10 files, 64 +, 31 - | yes |
| mr-marble | `8f31ca59` | 2026-12-09T06:46 | Merge mru/stock: assets scoped by owner or facility with stock status actions, shipping tier B (rates and labels, pack, picklist preview, pick faces), BOMs and production orders beside legacy runs, and the record pass on the asset, facility and run screens (MR Upgrade phase 5) | owner, scoped | 35 files, 2515 +, 814 - | yes |
| mr-marble | `49025440` | 2026-12-09T06:45 | Stock batch after review: production orders refused by the legacy run screens, assets by owner or facility, label printing | owner, refused | 16 files, 269 +, 75 - | yes |
| mr-marble | `8c91a935` | 2026-12-09T06:28 | Stock and production screens after the browser check: New Run on Edit BOM, reasons left empty, refusals on one line | refusals | 4 files, 49 +, 32 - | yes |
| mr-marble | `02d84467` | 2026-12-09T06:18 | Assets by organization, their status through Warehouse, and the Asset record pass (MR Upgrade §6.1, §6.8 B, §5.4) | organization | 11 files, 551 +, 469 - | yes |
| mr-marble | `c69c16c7` | 2026-12-09T06:12 | Merge mru/ledger: journal entries, periods, budgets, GL accounts, preferences and bank lines through Mantle's ledger services, the posted-ledger tools behind ACCOUNTING_POSTED_EDIT, and the record pass on the ledger screens (MR Upgrade phase 5) | bank | 19 files, 1810 +, 739 - | yes |
| mr-marble | `af39c00d` | 2026-12-09T06:11 | Ledger records after review: each transition posts the record's organization; row saves keep product and asset | organization | 8 files, 195 +, 130 - | yes |
| mr-marble | `e4222a12` | 2026-12-09T06:10 | Merge mru/parties: returns with ceilings, authorization and settlement, customer credit, the supplier profile and prices, the supplier duplicate find moved into Mantle (BOSS calls it), and the record pass on the return and party screens (MR Upgrade phase 5) | authorization | 18 files, 1908 +, 385 - | yes |
| mr-marble | `737a76b4` | 2026-12-09T06:09 | Review of mru/parties: return lines chosen on the server, authorized lines refused, the organization's buyer, one price find | organization, refused | 8 files, 117 +, 87 - | yes |
| mr-marble | `0609cf43` | 2026-12-09T05:58 | Ledger records: journal entries, GL accounts, periods, budgets, preferences and bank lines through Mantle's services | bank | 19 files, 1745 +, 739 - | yes |
| mr-marble | `708ed2b4` | 2026-12-09T05:52 | Merge mru/orders: orders through purpose-bound Mantle services, holds with a type and reason, prices with a reason and source, the generic order batch, the change proposal, and the record pass on Order Detail (MR Upgrade phase 3) | bound | 23 files, 2291 +, 845 - | yes |
| mr-marble | `37b4e65e` | 2026-12-09T05:28 | Find Order: purpose-bound creates and the selection through apply#OrderBatch | bound | 6 files, 486 +, 58 - | yes |
| mr-marble | `603229e2` | 2026-12-09T03:47 | Merge mru/shell: Marble's shell — record codes, palette actions, quick create, go-to keys, the active organization chip, menu groups and home finds (MR Upgrade phase 1) | organization | 33 files, 2104 +, 177 - | yes |
| mr-marble | `4e83b031` | 2026-12-09T03:37 | Shell: record codes, palette actions, quick create, go-to keys, menu groups, the active organization and the home's finds | organization | 28 files, 1844 +, 185 - | yes |
| mr-marble | `e8106efd` | 2026-12-09T02:53 | Merge mru/access: Marble's access groups by menu group with the user-org filter, compact by default, and the posted-ledger permission (MR Upgrade phase 0, D3 D7 D12) | access, permission | 7 files, 1372 +, 9 - | yes |
| mr-marble | `2a054588` | 2026-12-09T02:53 | Access: MARBLE_USER_ORG carries MANTLE_USER_ORG's filters but Facility's | access | 3 files, 169 +, 32 - | yes |
| mr-marble | `b149eb0c` | 2026-12-09T02:42 | Access: the Marble groups scoped to the user's organizations; review fixes | access, organization, scoped | 4 files, 326 +, 120 - | yes |
| mr-marble | `e5ba89e9` | 2026-12-09T02:20 | Access: MarbleErpFull and one group per menu group, compact by default (MR-Upgrade D3, D7, D12) | access | 7 files, 1029 +, 9 - | yes |
| mr-marble | `e397c3e5` | 2026-12-04T09:02 | My Tasks and Task Detail leave out a confidential issue's task for a non-Owner | owner | 3 files, 53 +, 2 - | yes |
| mr-marble | `0f7a6e30` | 2026-12-02T06:40 | References to mr-moqui's LLM-A2A-Assist2 name its archived path | path | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-l10n | `bfa195d` | 2026-12-16T11:03 | Merge origin/master: Assist's Spanish and Chinese rows; auto translated as automático, and the Chinese order approval line as upstream's | origin | 5 files, 548 +, 2 - | yes |
| mr-l10n | `dbd4da7` | 2026-12-16T05:31 | Merge remote-tracking branch 'origin/master' | origin | 13 files, 201 +, 3 - | yes |
| mr-l10n | `3b2e9eb` | 2026-12-16T02:29 | Order approvals in Chinese: the placeholders in the order of the original | original | 1 file, 1 insertion(+), 1 deletion(-) | yes |
| mr-l10n | `9548dba` | 2026-12-16T01:26 | Merge remote-tracking branch 'origin/master' | origin | 14 files, 84 +, 2 - | yes |
| mr-l10n | `18fb2cb` | 2026-12-16T01:14 | Assist: no Spanish row that repeats its original | original | 1 file, 1 deletion(-) | yes |
| mr-l10n | `6838d8a` | 2026-12-15T22:31 | Merge origin/master: Assist's pointer, Edit in screen and Auto-approve in Spanish and Chinese | origin | 2 files, 36 + | yes |
| mr-l10n | `068ae14` | 2026-12-15T18:32 | Merge origin/master: Assist's modes and the plan's card in Spanish and Chinese | origin | 3 files, 69 +, 1 deletion(-) | yes |
| mr-l10n | `3585de6` | 2026-12-14T15:36 | Spanish and Chinese for the plan schedules, the registration offer's saves and the project profile's refusals | refusals | 8 files, 34 + | yes |
| mr-l10n | `0a85406` | 2026-12-13T05:21 | Insights: the Spanish and Chinese for the display zone that falls to the organization's | organization | 2 files, 2 +, 2 - | yes |
| mr-l10n | `7c09e9c` | 2026-12-10T12:07 | Merge remote-tracking branch 'origin/master' | origin | 2 files, 29 + | yes |
| mr-l10n | `bc16384` | 2026-12-10T09:42 | AUTHORS.md: the Git History Authors section, joining commit addresses to signatures for the release audit | audit, signatures | 1 file, 14 + | yes |
| mr-l10n | `b2a4e63` | 2026-11-28T08:23 | Runtime-Config RC7: Es and Zh for the open-SSH Needs attention item and the self-signed certificate rows | certificate, signed | 3 files, 5 +, 2 - | yes |
| mr-l10n | `df22c20` | 2026-11-28T04:08 | System › Certificates and Needs attention: the self-signed certificate's texts in Spanish and Chinese (mr-moqui Runtime-Config RC7) | certificate, certificates, signed | 2 files, 24 + | yes |
| mr-gpl-helper | `c60206b` | 2026-12-10T07:11 | Linux: SVT-AV1 built without LTO so the media helper links; a test of Landlock and the memory limit on Linux | limit | 2 files, 88 +, 1 deletion(-) | yes |
| mr-gpl-helper | `9009761` | 2026-12-02T09:23 | The meshtastic helper: review fixes (serial reconnect, mesh keys, backoff, secrets) | secrets | 13 files, 588 +, 32 - | yes |
