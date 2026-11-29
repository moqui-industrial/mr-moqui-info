You are a reviewer in a security review of MR Moqui, second round. First read the brief, which has the budget, the rules, the map style and the report format: `<mr-moqui>/plans/security-review-evidence/BRIEF2.md`. Follow it exactly: about 60 tool calls, no sub-agents.

**Slice 8, files, DAV, SSH and the terminal (continued).** Your map files: `docs/security/Attack-Surface-Files.md` and `docs/security/Attack-Surface-SSH.md` (keep the two subjects apart: DAV, drives, public shares, the resource facade, `/resources`, SFTP in Files; the SSH listener, the admin shell, the terminal in SSH).

This slice was started in the first round and cut short. The first reviewer's report is `<mr-moqui>/plans/security-review-evidence/slice-8.md`: read its "Read" section (what was and was not reached) and its A and B lists (`grep -n "^## \|^### " ` it first, then read those parts). Nothing from it is in the map yet. Your job has two parts, in this order:

1. **Apply the first report to the map.** Write its A items (what the map lacks) into your map file and make its B corrections, in the map's style. The first reviewer quoted the code for each; trust a quote that is specific, and re-read the code only where an item is vague or you doubt it. Do not copy its C items into the map as weaknesses; state only the plain fact each rests on.
2. **Cover what was not reached**, in the priority order below, writing each area into the map as you finish it and listing suspected weaknesses in your report.

Your report file: `<mr-moqui>/plans/security-review-evidence/slice-8b.md`. Number your C items from C61 (the first report's numbers stay).

Not reached in the first round, in priority order:
1. The terminal: `/termws` and SSH app sessions (`crates/moqui-host/src/term/`, `termws.rs`): session limits, kept sessions and `attach` (another user's session?), host sessions on a dev instance (`TERMINAL_HOST`, `term/exec.rs`, the pty) and the `term-hold` Unix socket (`term/hold.rs`: its path and mode, who can connect and what a connection can do), `TerminalServices` granted to `ALL_USERS` (`runtime/components/base/framework/data/TerminalTypeData.xml`). Terminal escape sequences: does text from a record reach a user's real terminal unescaped (title changes, OSC 52 clipboard writes, hyperlinks)? Find where `crates/moqui-tui` writes cell text and whether control characters are stripped.
2. The admin shell (`crates/moqui-host/src/command/shell.rs`): what `SSH_SHELL` gives (the JavaScript executor: as which user, with what authorization), the audit, and whether an app-password sign-in reaches it (the first report's C2 says so; read the shell's own check).
3. SFTP server (`crates/moqui-host/src/ssh/` sftp parts): the root a user sees under `SSH_SFTP`, path handling (`..`, symlinks, absolute paths), which resource schemes are writable.
4. The script tar extractor (`crates/moqui-core/src/script/host/archive.rs`) and image decoding limits (`crates/moqui-core/src/service/images.rs`): traversal, sizes, counts.
5. CalDAV and CardDAV: sharing (whose calendars and address books a user reaches), scheduling (can a user make the server mail invitations to arbitrary addresses), parser limits (`crates/moqui-dav/src/pim`).

If the budget runs out, 4 and 5 are the ones to leave.
