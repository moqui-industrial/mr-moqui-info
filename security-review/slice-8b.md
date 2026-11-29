# Slice 8b: files, DAV, SSH and the terminal (continued)

Paths are relative to `<mr-moqui>`. About 49 tool calls.

## Read

Applied from the first report (`slice-8.md`), trusting its quotes: A1 to A7 and B1, B2 into `docs/security/Attack-Surface-Files.md`; A8 and B3 into `docs/security/Attack-Surface-SSH.md`. Its C items are in the map only as the plain facts they rest on (C1, C5, C6, C7, C8, C9, C10). `allow-remote` is not written as a control anywhere.

Read in this round:
- Terminal: `crates/moqui-host/src/term/access.rs` (whole, less comments), `term/services.rs` lines 46-60, 199-300, 358-500, 552-587, `term/registry.rs` (`ticket`, `ticket_holds`, `new_id`, function list), `term/hold.rs` lines 128-152, 186-203, 229-250, 307-345 and a `grep` for modes and peer credentials, `termws.rs` lines 99-176, 240-262, 315-350, `command/attach.rs` lines 84-126, `command/host.rs` lines 160-200, `term/host.rs` `available`, `runtime/components/base/framework/data/TerminalTypeData.xml`.
- Escape sequences: `crates/moqui-tui/src/ui/encode.rs` lines 60-190, `ui/paint.rs` `put`, `link_text`, `safe_link`, `ui/draw.rs` lines 1395-1432, `model.rs` `clean_text`, `is_unsafe`, `clean_value` and their callers by `grep`.
- Admin shell: `crates/moqui-host/src/command/shell.rs` whole; `ssh/server.rs` lines 1010-1025, 1064-1092, 1190-1222, 1249-1283. The shell's own check confirms the first report's C2: the only gate is `can_shell` and a username (`server.rs:1196`, `:1262`), with no test of how the user logged in.
- SFTP: `ssh/sftp_fs.rs` lines 44-160, 204-260, 328-342 and its function list.
- `crates/moqui-core/src/script/host/archive.rs` lines 186-290; `service/images.rs` by `grep` of its limits only.
- CalDAV and CardDAV: `crates/moqui-dav/src/dav/pim.rs` lines 44-142, 515-540 and the PUT and DELETE branches by `grep`; `dav/mod.rs` `call`; mr-mantle `CalendarDavServices.xml` lines 16-28, 225-242, 359-440 and the service calls of lines 268-330, 440-612 by `awk`; `ContactDavServices.xml` by `grep` and lines 50-58, 199-203, 254-258, 351-354; `crates/moqui-dav/src/pim` searched for limits only.

Not reached (nothing is claimed about these): the interactive prompt (`command/mod.rs`, `line.rs`) and its history; `Registry::open_command`, `open_apps`, `open_host`; `term/session.rs`, `term/host.rs` `Launch` and the program environment, `term/exec.rs` past `env_clear()`; `term/notice.rs`, `attention.rs`, `audit.rs`; the TUI components that take JSON outside a screen model; `tui_remote.rs`; the first 640 lines of `ssh/server.rs`, `ssh/agent.rs`, `cluster.rs`, `git.rs`, `client.rs`; `moqui_dav::dav::files::tree`; the SFTP client; the `image` crate's defaults; `dav/locks.rs`, PROPFIND depth, free-busy, REPORT; `store#CalendarFeedEvents` and `check#ResourceBookings`; the bodies of the `pim` parsers; russh itself.

## C. Suspected weaknesses

### C61. SFTP holds up to `sftp-max-file` in memory per channel, and the handler does not count channels  severity: Medium  confidence: likely
Where: crates/moqui-host/src/ssh/server.rs:1010 ; crates/moqui-host/src/ssh/sftp_fs.rs:216
Reached by: any account that can log in over SSH (key, password or app password) while the SSH listener is on; `dav-server` `sftp-drives` is true by default, so no permission is needed.
What happens: A file opened for writing is kept in memory until it is closed, capped at `sftp-max-file` (256 MiB) per channel. `channel_open_session` accepts every session channel of a logged-in connection and each may start the `sftp` subsystem, so one connection can hold many times 256 MiB, and a user has 4 connections. The server's memory is the limit.
Evidence: `server.rs:1016-1021` `if !self.let_in() { reply.reject(...) } self.channels.insert(channel.id(), channel); reply.accept().await;` (no count); `sftp_fs.rs:216-218` `fn room(&self) -> usize { self.max_file.saturating_sub(self.held) }`; `sftp_fs.rs:50-53` `Write { location: String, bytes: Vec<u8> }`
Not confirmed: Whether russh limits channels per connection by itself (the crate was not read); `grep` for `channels.len()` and `MAX_CHANNELS` in `server.rs` found nothing. The write path (lines 462-535, 557-578) was read only by its messages.
Suggested fix: Cap session channels per connection (a handful) and count write buffers per user or per process instead of per channel, or spool a write to a temporary file.

### C62. The admin shell's `service`, `entity`, `cache` and `js` commands leave no audit record  severity: Low  confidence: confirmed in code
Where: crates/moqui-host/src/command/shell.rs:87 ; crates/moqui-host/src/ssh/server.rs:1208
Reached by: a user with `SSH_SHELL` (seeded on `ADMIN_ADV`), by key, account password or app password (first report's C2), in production too.
What happens: `js <code>` runs any JavaScript with `ec`, and `service <name>` any service, as that user under the Tools screen. Neither `shell.rs` nor the exec path in `server.rs` writes a log line or an audit row for the line that ran; only the login is logged. `sh` and `attach` are logged and `sh` has a `TerminalSession` audit row, so the stronger command (`js`) is the one without a trace.
Evidence: `server.rs:1208` `let outcome = shell::run(&factory, &username, &line).await;` with no `tracing` before or after; `grep -n "tracing::\|audit" command/*.rs` finds lines only in `host.rs`, `attach.rs` and `mod.rs:176` (`the command history was not kept`); `server.rs:756` `tracing::info!("SSH login of {username} from {}", self.peer);`
Not confirmed: Whether the service facade or the script runner logs each call on its own, and what the prompt's command history keeps and where (`command/mod.rs` was not read).
Suggested fix: Log each shell line's command word and service or entity name at INFO, and write an audit row (who, from where, a digest of the `js` text) as `sh` does.

### C63. Admin shell error text and C1 controls reach the administrator's terminal unescaped  severity: Low  confidence: likely
Where: crates/moqui-host/src/command/shell.rs:185 ; crates/moqui-host/src/command/mod.rs:130
Reached by: a user who can put text into a record or a service error message; the victim is an `SSH_SHELL` user who runs `service` or `entity` over it at a real terminal.
What happens: A failed `service` or `js` prints the message facade's errors as plain text; `with_newlines` only changes `\n`. An error that quotes stored text carrying ESC sequences (a title change, an OSC 52 clipboard write) is written to the terminal as is. Values are printed with `serde_json::to_string_pretty`, which escapes U+0000 to U+001F but not DEL or the C1 controls (U+0080 to U+009F).
Evidence: `shell.rs:185` `Ok(_) => Ok(Outcome::failed(errors)),`; `mod.rs:130-135` `pub(crate) fn with_newlines(text: &str, newline: &str) -> String { if newline == "\n" { text.to_string() } else { text.replace('\n', newline) } }`; `server.rs:1209-1211` `let text = with_newlines(&outcome.text, newline); ... stream.write_all(text.as_bytes())`
Not confirmed: Which services put stored text into an error message; whether the interactive prompt (`command/mod.rs`) filters output (not read); which terminals act on C1 controls in UTF-8. The TUI itself was checked and is guarded (`model.rs` `clean_value`, `encode.rs:145`).
Suggested fix: Pass shell output through the TUI's `clean_text` (keeping tab and newline) before it is written to a pty channel.

### C64. A terminal ticket is reusable for 300 seconds and travels in the `/termws` query string  severity: Info  confidence: confirmed in code
Where: crates/moqui-host/src/term/registry.rs:96 ; crates/moqui-host/src/termws.rs:169
Reached by: a device-key client (Desktop or Mobile host) opening a command line or host session from a remote place with `terminal` `remote` on.
What happens: `confirm#TerminalUser` answers a ticket that stands for a recent sign-in. `ticket_holds` does not remove it, so it is good for every open and attach of that user for 300 seconds, and `/termws` takes it from the URL, where an access log or a proxy can record it. It is bound to the username, and a socket still needs that user's login key or session.
Evidence: `registry.rs:96-102` `!ticket.is_empty() && lock(&self.tickets).get(ticket).is_some_and(|(owner, given)| owner == username && given.elapsed() < life)`; `termws.rs:167-170` `ticket: query.as_deref().and_then(|query| query_value(query, "ticket")).unwrap_or_default(),`
Not confirmed: Whether the access log writes query strings (not read).
Suggested fix: Use a ticket up on its first successful attach or open, or send it in the first socket message instead of the URL.

### C65. `terminal` `command-line` and `host-sessions` are on in production for any value but `dev` or `false`  severity: Info  confidence: confirmed in code
Where: crates/moqui-host/src/term/access.rs:247
Reached by: an administrator who sets `host-sessions="true"` (or any other text) in a production conf of a build with `devtools`; then a user with `TERMINAL_HOST` gets an OS shell there.
What happens: The map and the docs describe both as dev-only. The switch reads unset and `dev` as "dev instances only" and every other value except `false` as on, so a typo or `true` opens the command line or host sessions whatever `instance_purpose` is. The permission, origin and place checks still apply.
Evidence: `access.rs:247-252` `match factory.conf_setting_if_set("terminal", name).as_deref().map(str::trim) { None | Some("dev") => moqui_core::devtools::is_dev_instance(), Some("false") => false, Some(_) => true, }`
Not confirmed: Whether a start-up warning covers this case (only the `remote` warning in `services.rs:61-70` was seen).
Suggested fix: Accept only `dev`, `true` and `false`, treat anything else as off with an error, and log a WARN at start when either is `true` on a production instance.

### C66. The `term-hold` socket checks file modes only; a connection starts any program  severity: Info  confidence: confirmed in code
Where: crates/moqui-host/src/term/hold.rs:139 ; crates/moqui-host/src/term/hold.rs:283
Reached by: a local process of the server's OS user (or root) on a dev instance where a host session was opened.
What happens: The directory is `0700` and the socket `0600`; the holder reads no peer credential. One JSON line with `op` `open` starts the `argv` and `env` it names through a `helper` it names, and other operations list and attach to held sessions. This gives nothing the same OS user lacks, but the holder outlives the server, so the socket stays after a stop.
Evidence: `hold.rs:148-149` `let listener = UnixListener::bind(&path)?; std::fs::set_permissions(&path, std::fs::Permissions::from_mode(0o600))?;`; `hold.rs:320-322` `let argv = strings("argv"); let helper = strings("helper");`; `grep -n "peer_cred\|uid" term/hold.rs term/held.rs` finds nothing
Not confirmed: How long an idle holder stays (`idle_since`, `TICK` were seen, not read); whether `runtime/tmp` can be on a shared file system.
Suggested fix: Check `SO_PEERCRED` against the holder's own uid on accept, as a second check behind the modes.

### C67. Calendar and contact objects have no parser limit of their own; the bound is the 256 MiB DAV body  severity: Low  confidence: to check
Where: crates/moqui-dav/src/pim/rrule.rs:35 ; runtime/components/addon/mr-mantle/service/mantle/work/CalendarDavServices.xml:359
Reached by: any signed-in DAV user (app password) with edit on one calendar or an own personal address book, `PUT /dav/calendars/...` or `/dav/addressbooks/...`.
What happens: The only limits found in `crates/moqui-dav/src/pim` are the recurrence counts (100000 instances, 2000000 periods). An object of up to `max-file` is held as a string, passed to `put#DavObject` (`data`, `allow-html="any"`) and parsed whole, with every event or card in it. One request can cost memory and time well past the body size.
Evidence: `rrule.rs:35-38` `pub(crate) const MAX_INSTANCES: usize = 100_000; const MAX_PERIODS: usize = 2_000_000; pub(crate) const OPEN_ENDED_INSTANCES: usize = 1_000;`; `grep -n "const \|MAX_\|limit\|too many\|too long" pim/line.rs pim/ics.rs pim/vcard.rs` finds no size or count limit; `CalendarDavServices.xml` `const parsed = tool.parse(String(data))`
Not confirmed: The parsers were searched, not read: a limit written without those words would be missed. Whether `dav/pim.rs` caps the body of a calendar PUT below `max-file` was not read.
Suggested fix: Cap a calendar or contact object (1 MiB is generous) in `dav/pim.rs` before the adapter is called, and cap components per object in the parser.

## E. For other slices

- Scripts: `resource_extract_archive` defaults to 4 GiB expanded and 1,000,000 entries when a script gives no limits, and its `skipped` list has no cap; its callers were not traced. Path handling is sound (regular files only, `Normal` components only).
- Scripts: `js` at the admin shell is `moqui_core::script::eval_value` as the SSH user under the Tools screen frame (`shell.rs:247`); what host functions that reaches (files, process, `disableAuthz`) decides what `SSH_SHELL` is worth.
- Apps (Mantle): `CalendarServices.store#CalendarFeedEvents` and `EventServices.check#ResourceBookings` are called from CalDAV PUT and were not read: whether either mails or notifies an address taken from the client's object (the header comment says attendees and organizer are not carried).
- Apps (Mantle): `ContactDavServices.get#ContactObjectTags` finds `mantle.party.Party` by a `partyIdList` parameter with authorization off (`ContactDavServices.xml:56-57`); who can call it with a list of their own was not traced.
- Web: `/termws` takes a `ticket` in the query string (C64); check what the access log keeps.
- Files or Scripts: `service/images.rs` admits a 30000 by 30000 input and otherwise uses the `image` crate's `Limits::default()`; the crate's allocation limit and the `image_slot` concurrency limit were not read.
- Data: on-disk symbolic links under a `file:`, `runtime://` or `component://` SFTP root: whether the resource facade follows them was not read (the SFTP handler cannot make one).
- Process: the first report's C2 stands as written; the shell's own check adds nothing to it.
