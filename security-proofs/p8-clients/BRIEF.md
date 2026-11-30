# Brief: the clients against OWASP MASVS, phase P8a

You are one reader of phase P8 of the security proof plan (`plans/Proofs-Initial.md`, read it whole, with its P8
bullet: the owner's decisions and the steps). For each MASVS v2.1.0 control in your groups, decide the status of the
**mobile app** and of the **desktop app**, name the evidence, and note what you find that is wrong. Repository root:
`<mr-moqui>`.

Read only. Do not build, run, test or start anything. Write only your fragment file.

## The subject

- `crates/moqui-mobile`: the Android app (Tauri on Android's WebView): `src/` (Rust) and `gen/android/` (Kotlin, the
  manifest, the Gradle build), with [docs/ui/Mobile-Client.md](https://github.com/moqui/mr-moqui/blob/master/docs/ui/Mobile-Client.md).
- `crates/moqui-desktop`: the desktop app (Tauri on CEF), its node modes and its client mode, its updater, its shell
  (`crates/moqui-desktop/shell`), with [docs/ui/Desktop-Client.md](https://github.com/moqui/mr-moqui/blob/master/docs/ui/Desktop-Client.md).
- `crates/moqui-client` (the shared client: accounts, device keys, sign-in, the request proxy, the offline store, the
  TLS check) and `crates/moqui-client-tauri` (the schemes and the shell's commands), which both apps use.
- What is known: `docs/security/Attack-Surface-Clients.md` and the register's `SEC-CLI` entries
  (`plans/Security-Review.md`, area "Clients", with the Medium and Low entries in `plans/Security-Review-Medium.md` and
  `plans/Security-Review-Low.md`). The review read the clients on a small budget and never reached the mobile Kotlin
  code, the updater's signature check or parts of `moqui-client`: read those in full where your controls touch them.

## The standard

OWASP MASVS v2.1.0 (CC BY-SA 4.0): the controls at https://mas.owasp.org/MASVS/ (each control's page, for example
https://mas.owasp.org/MASVS/controls/MASVS-STORAGE-1/), and the weaknesses each control lists (OWASP MASWE,
https://mas.owasp.org/MASWE/, each with its MAS profiles L1, L2, R, P). Read them with WebFetch for your understanding;
**never copy their wording** into your fragment: ids, names and links only, and your own words.

The owner decided: the profiles covered are L1, L2 and P; a weakness only of profile R (resilience against reverse
engineering: tampering, root and debugger detection, obfuscation) is N/A by decision, as the apps are open source and
CC0. The mobile app is held to MASVS as written; the desktop app by analogy, and where a control has no meaning on a
desktop, say N/A and why.

## Statuses (each app)

| Status | Use when |
| --- | --- |
| App | The client's own code meets it. Name the file and function. |
| Platform | Met by the OS, Android's WebView, CEF or Tauri as configured, with nothing for the client to do. Name the setting or default. |
| Configuration | Met only by a build, signing, store or deployment setting. Name it. |
| Gap | Not met today. Name the register id, or what you saw (a new finding goes in NOTES). |
| N/A | Does not apply (the profile R decision, or no such thing on that platform). Say why. |

A control met only in part takes the status of the part not met, and the evidence says what is met. Read the code
before you write App: a map sentence you did not check is marked `(map)`.

## Fragment

Write `security-proofs/p8-clients/<your groups>.md` (for example `STORAGE-CRYPTO.md`) with:

```
## MATRIX
| Control | Topic | Weaknesses | Mobile | Mobile evidence | Desktop | Desktop evidence | Proof |
| --- | --- | --- | --- | --- | --- | --- | --- |
| MASVS-STORAGE-1 | <the control in our words, at most 10 words> | MASWE-0001, MASWE-0002 (the ones you weighed, L1/L2/P) | App | ... | Gap | ... | ... |
## NOTES
(each weakness you weighed and how; hard calls; new findings with file and line and a guessed severity; what you
could not read)
```

The Proof column: an existing test that shows the claim (a test name and file), or `to write: Rust` (a test in the
crate can show it), `to write: Android static` (a check of the manifest or Gradle settings), `to write: device` (only
an emulator or a device can), or `-`.

## What you send back

Your final message: the fragment path, the status counts for each app, and the new findings with a guessed severity.
Nothing else.
