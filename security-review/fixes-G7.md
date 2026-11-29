# G7 fixes: host request limits, DAV, SSH and realtime

Branch: `worktree-agent-ab09e4463de360cdd` (worktree `.claude/worktrees/agent-ab09e4463de360cdd`), master merged first.
Commits, oldest first: 8a79f1675 (FIL-03), 03caeda90 (FIL-08), 0954b2b5e (FIL-02, FIL-61), 62fba8ae1 (COM-13, COM-17),
9e1b0028d (clippy in the FIL-08 test), db2088175 (COM-25, COM-28), b822c4055 (RTE-07, PSA-07, FIL-04, FIL-67),
e66450995 (RTE-07 follow-up: the signed session cookie; the admission tests' DAV request; docs/interfaces/Sync.md).

## SEC-RTE-07. A multipart body is spooled to disk before any check

- **Status:** fixed, b822c4055 and e66450995.
- **Fix:** An upload that may pass `webapp_max_body` (declared larger, or no Content-Length) is held to
  `webapp_max_body` unless the request names a user before its body is read: a signed session cookie (`verify_session_cookie`) of a signed-in session
  (`notws::user_of`), or an `api_key`, `login_key` or Basic credential that holds, checked without a login or history
  (`moqui_core::user::credential_user`; host `http.rs` `upload_has_user`, on the request pool through the admission;
  a wrong credential counts for web protection). Paths that take uploads with no user are `web-protection` `requests`
  `anonymous-upload-paths` (`webapp_anonymous_upload_paths`, default `/s/`, the public share's file drop; a path with
  `..` or `%2e` never matches; `web::anonymous_upload_limit`). The spool files of all requests hold at most
  `webapp_max_spool` (4 GiB; `Spool::max_total`), past which an upload is 503; a refused or cut-short upload leaves no
  file (`SpoolWriting`, counted in `SPOOLED`). Tests: `moqui-core`
  `web::tests::an_anonymous_upload_stops_at_the_body_limit_but_on_the_open_paths`,
  `user::login::tests::credentials_name_their_user_without_a_login`,
  `web::multipart::tests::the_spool_holds_at_most_its_total_and_a_body_spools_as_a_part_does`; host
  `web_streaming::large_files_stream_with_ranges_and_validators` (the 27 MiB `/resources` upload with Basic is taken,
  the same with no or a wrong password is 413 before it is read, a signed-in session's is read).
- **Checked (Not confirmed in the finding):** spooled files of a refused request are removed: a body cut short or
  refused drops the `MultipartReader`, whose part in progress is removed (now `SpoolWriting`'s Drop) and whose finished
  parts' `SpoolFile`s are released with the last reference; an admission refusal drops the job closure and the parsed
  body with it.
- **Map:** the request-limits row: "an anonymous multipart body stops at `max-body`; `anonymous-upload-paths` (`/s/`)
  take `max-upload` with no user; the upload spool holds at most `webapp_max_spool`".
- **Test:** the host assertions fail on the old code (the anonymous upload is read and answered by the screen, not
  413); not re-run against the old code (a host rebuild), by reading.
- **Lead must know:** the double check costs one session lookup (or one key lookup / one password hash for Basic with
  the account password) for an upload over `webapp_max_body`; the screen then logs in as before, so a Basic upload over
  10 MiB with the account password hashes the password twice.
- **Question:** are there other paths that take large uploads with no user? Searched: mr-boss `PublicShare.xml`
  (`/s/<token>/upload`), mr-pass Support (a guest's attachments, small), the PASS servlet (bearer, see PSA-07). Only
  `/s/` is listed.

## SEC-PSA-07 (Low). A multipart POST to the PASS servlet may be 2 GiB

- **Status:** partly fixed, b822c4055 (framework side). The anonymous rule above already holds the PASS servlet's
  requests without a session or a framework credential to `webapp_max_body` (10 MiB).
- **Fix:** A `servlet` may say `max-upload` (`web/servlet.rs` `max_upload_for`, `moqui-conf-3.xsd`), which
  `body_limit_for` takes in place of the webapp's for a multipart body. Test: the servlet test's `max-upload="10m"`.
- **Left for the lead (G9's repo):** add `max-upload="10m"` to the `PassApi` servlet in
  `runtime/components/addon/mr-mantle/MoquiConf.xml` (the worktree has no addon components).

## SEC-FIL-04. DAV buffers up to 256 MiB per request before it checks credentials

- **Status:** fixed, b822c4055.
- **Fix:** What the head answers is answered before the body is read (`moqui_dav::dav::answer_before_body`: a path
  outside the server, OPTIONS, `enabled="false"`, no credentials, credentials over plain HTTP; `serve` calls it too). A
  PUT's credentials are checked first without a login (`credentials_hold`, an app password, or the account password
  with `account-password="true"`). A PUT's body is spooled as an upload's file part (`BodySpool`, host
  `read_to_spool`) and handed to the drive without a copy (`DavRequest::upload`, `put_file`); any other method's body
  stops at 1 MiB (`MAX_XML_BODY`). Tests: `moqui-dav`
  `dav::tests::the_head_is_answered_before_the_body_and_a_put_takes_its_spooled_file`; host
  `collab::dav_routes_and_coediting_over_the_socket` (a PUT with a wrong app password and a 100 MB Content-Length is
  401 with no body sent; a 300 KB PUT is stored and read back; a 2 MB PROPFIND is 413).
- **Map:** DAV row: "the head is checked before the body (enabled, credentials, and for a PUT that they hold); a PUT
  is spooled to `runtime/tmp/upload` up to `max-file`; other bodies at most 1 MiB".
- **Test:** the host assertions fail on the old code (it waits for the body); by reading.

## SEC-FIL-67 (Low). Calendar and contact objects have no parser limit of their own

- **Status:** fixed, b822c4055.
- **Fix:** A calendar or contact object a client PUTs is at most 1 MiB (`dav/pim.rs` `MAX_OBJECT`, `object_text`), 413
  before the adapter parses it. A cap of components per object in the parser is not added (the 1 MiB bound covers it).
  Test: `dav::pim::tests::an_object_past_its_limit_is_refused_before_it_is_parsed`.

## SEC-FIL-61. SFTP holds up to `sftp-max-file` in memory per channel

- **Status:** fixed, 0954b2b5e.
- **Fix:** The bytes open SFTP files hold (writes in memory, read windows) are counted per user over all of the
  user's channels and connections (`ssh/sftp_fs.rs` `Held`, a process-wide map by lower-cased username), so one user
  holds at most `sftp-max-file`; one connection holds at most 8 session channels waiting for a request or running
  `sftp` (`MAX_SESSION_CHANNELS`, `OpenChannel`; one more is refused with resource-shortage). Tests:
  `ssh::sftp_fs::tests::the_bytes_held_are_capped_per_user_over_every_channel`; host
  `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server` (a ninth session channel refused).
- **Map:** SSH row: "open SFTP files hold at most `sftp-max-file` per user; 8 session channels a connection".
- **Not done:** spooling a write to a temporary file (the per-user bound was the smaller change). Exec channels (shell
  commands, `apps`) are not counted in the 8 once their request is taken; they hold no file buffers.

## SEC-FIL-02. An app password opens the admin shell and the SFTP root over SSH

- **Status:** fixed, 0954b2b5e.
- **Fix:** `auth_password` records a login by app password (`LoginBy::AppPassword`, `Connection::by_app_password`):
  such a login gets the drives backend over SFTP (`dav-server` `sftp-drives`) and nothing else; the admin shell,
  `sftp-root` and git are not granted, and `apps` and `agent-apps` answer "an app password opens the drives over SFTP
  only". Test: host `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server` (john.doe, with SSH_SHELL and SSH_SFTP:
  `status` by app password refused, `agent-apps` refused, SFTP lists the drives, not the sftp-root).
- **Map:** SSH row: "an app password: SFTP to the drives only".
- **Lead must know:** git over SSH by app password is refused too (it needed `git-password-auth` before). The TUI
  `apps` is refused for an app password, since it is the application as the user past the second factor.

## SEC-FIL-03. DAV sends a user's HTML or SVG file inline

- **Status:** fixed, 8a79f1675.
- **Fix:** The WebDAV file GET (`dav/files.rs` `get`) and the CalDAV/CardDAV object GET (`dav/pim.rs` `object`) add
  `moqui_core::web::user_file_guard_headers`, the rule of `user_file_inline` and `file_headers` for a transport that
  sets its own type: `X-Content-Type-Options: nosniff`, `Content-Security-Policy: sandbox` (not for a PDF shown inline)
  and `Content-Disposition: attachment` for a type that can run script (HTML, SVG, XML, JavaScript). Test: `moqui-dav`
  `dav::tests::a_users_html_file_is_an_attachment_and_every_file_is_sandboxed`.
- **Map:** DAV row: a file's content is sent as a screen download sends a user's file (nosniff, sandboxed, active types
  as attachments); calendar and contact objects likewise.
- **Test:** failed before the fix (the header line disabled and the test run: panicked at the Content-Disposition
  assertion), passes after.

## SEC-FIL-08. `/resources` lets `ADMIN` read any file the server's user can read

- **Status:** fixed, 03caeda90 (and 9e1b0028d, a clippy fix in its test).
- **Fix:** On a production instance the elFinder connector refuses every command, reads (`get`, `file`, `open`)
  included, on a root other than `dbresource://`, `content://` and `git://` ("This resource root is not served on a
  production instance"; `Connector::root_refused`, checked before the command runs; the write-only checks it replaces
  are gone). A dev instance is unchanged. Test: `moqui-dav`
  `elfinder::tests::a_file_root_is_not_served_in_production_and_a_data_root_is` (`get` and `file` of a `.env` under a
  `file:` root refused in production, served on dev).
- **Why this rule:** the simplest correct one. Nothing in the product uses `/resources` with a file root in production
  (the elFinder client was removed; Dev-AIDE replaces it; the host tests use `dbresource://` and `git://` roots). A
  sealed-permission exception (`CONF_EDIT`) would keep a second path to the conf secrets beside the conf screens and
  need a `.env` and conf-directory rule of its own; refusing the roots outright covers both without one.
- **Map:** `/resources` "reads and writes the `resourceRoot` it is given" becomes: in production only `dbresource://`,
  `content://` and `git://` roots, for every command; `file:`, `runtime://`, `component://` and `classpath://` roots on
  a dev or test instance only.
- **Test:** failed before the fix (the check disabled: panicked at the refusal assertion of `get`), passes after.

## SEC-COM-13. TURN keeps every username from unauthenticated requests

- **Status:** fixed, 62fba8ae1.
- **Fix:** `admit_message` gives the servers a username only when the request's MESSAGE-INTEGRITY holds for the name's
  password (`Message::validate_integrity` with `LongTermKeyCredentials` of the username, the realm and the derived
  password), which only a client that knows the password sends (its answer to the 401); a request that does not prove
  it gets the server's 401, as for an unknown name. Test:
  `moqui-rtc` `turn::tests::a_username_is_kept_only_for_a_request_that_proves_its_password`.
- **Why not "expire the table":** turn-server-proto 0.8 has no `remove_user` (`TurnServerApi` and stun-proto's
  `LongTermServerAuth` add only), so a name given to the server cannot be dropped. Honest names still accumulate for
  the life of the process, bounded by how many credentials the services issue (signed-in users, legs).
- **Map:** TURN row: "a username is taken only from a request whose MESSAGE-INTEGRITY holds".
- **Test:** failed with the integrity check disabled (run), passes after.

## SEC-COM-17 (Low). TURN allocation quotas are per username

- **Status:** fixed, 62fba8ae1.
- **Fix:** The two-allocation quota counts the allocations of the request's leg, not of its username. Test:
  `turn::tests::a_leg_holds_its_quota_over_all_of_its_usernames` (failed with the old count, run).

## SEC-COM-25. A forged-source digest failure blocks a trunk's or a phone's address

- **Status:** fixed, db2088175.
- **Fix:** The nonce MAC covers the address the challenge was sent to (`NonceBook::nonce`, `challenges`, `verify`,
  `verify_ha1`, `verify_checked`, `answers_ours` take the source; IPv4-mapped IPv6 is the same address); an answer with
  a nonce not issued to its own source is `Verdict::Foreign`, challenged again and not counted, so only a source that
  received the challenge counts failures against itself. A failed answer from a trunk's target or listed inbound
  address is refused (403) but never counted (`authenticate`, `trunk_by_address`). Tests: `moqui-sip`
  `digest::tests::a_nonce_answers_only_from_the_source_it_was_issued_to`,
  `ua::phones::tests::failed_answers_from_a_trunks_address_never_block_it`; the forged-nonce phones test now expects a
  401 challenge, not a counted 403.
- **Map:** SIP row: "a digest failure counts only for a nonce issued to its source; a trunk's address is never
  blocked by failures".
- **Lead must know:** a phone whose address changes between the challenge and its answer (rare) is challenged again
  instead of verified. A block set by an operator (`set_block`) or reloaded from `VoiceAuthFailure` still applies to a
  trunk address.

## SEC-COM-28 (Low). The digest answer's `uri` is not compared with the request

- **Status:** fixed, db2088175.
- **Fix:** An answer whose `uri` is not the Request-URI (same text in any case, or equal once parsed: `uri_matches`) is
  refused with 403 and not counted (a client that writes the URI another way is no attacker). Test:
  `ua::tests::failed_digests_block_the_source_and_never_the_trunk` (a moved answer refused before the guesses).

## SEC-COM-26 (Low). Unauthenticated connections can hold every SIP TCP/TLS slot

- **Status:** deferred. It needs a design beyond a small change: the stream connections are rsipstack's, and closing
  one that has not completed an authenticated REGISTER (and is not a trunk's) within a deadline needs a per-connection
  state the UA does not keep today (which connection carried which authenticated request), plus a lower per-source cap
  for sources with no binding. Question for the lead: a deadline value (30 s?) and whether a trunk's TLS connection is
  told by its address alone.

## New (not fixed)
- TURN: stun-proto's `LongTermServerAuth` keeps a nonce per client address (`LongTermNonce.nonces`, keyed by
  `SocketAddr`) and never removes one, so UDP requests from many (forged) source addresses grow it without bound, as
  COM-13 did for usernames. A fix needs the fork (a removal or an expiry sweep) or rebuilding the `TurnServer`s now and
  then; a per-source UDP rate does not help against forged sources.
- Clippy on master (not this group's, allowed to reach this code): `moqui-entity/src/entity/sensitive.rs:358`
  (manual_contains), `moqui-core/src/telemetry/scrape.rs:558,714` (needless_borrow), `moqui-host/src/tui.rs:216`
  (large_enum_variant).

## Budgets
- No budget raised: the new tests are Rust tests (unit tests and assertions added to existing host integration tests).

## Test results
- `./moq test-framework --debug` (worktree, target/sec-runs/test-framework.log): scripts/moq-test.sh, moqui test
  (framework), moqui test demo and the three test-client runs passed; `cargo test --workspace` failed on three
  `http::admission` tests whose DAV request was OPTIONS, now answered before the queue: fixed in e66450995 (the test
  sends a PROPFIND with credentials). Then `cargo test --workspace --no-fail-fast`: all 76 test binaries passed
  (target/sec-runs/cargo-test.log). The framework spec time line "framework: 27.3s, over its budget of 21s" is a debug
  build against a release budget (as G1 saw); no spec was added.
- Docs: `docs/interfaces/Sync.md` updated for FIL-02, FIL-03, FIL-04, FIL-61, FIL-67 (not docs/security).
- `cargo test -p moqui-dav` 51 passed; `cargo test -p moqui-sip` 73 passed; `cargo test -p moqui-rtc --lib turn::` 15
  passed; `cargo test -p moqui-core --lib` for `web::multipart`, `web::servlet`, `web::tests`, `screen::tests::forms`,
  `user::login::tests::credentials_name` passed; `cargo test -p moqui-host --lib ssh::` 17 passed; host `--test it`
  `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server`, `collab::dav_routes_and_coediting_over_the_socket`,
  `web_streaming::large_files_stream_with_ranges_and_validators` passed.
- `cargo clippy -p moqui-core -p moqui-dav -p moqui-rtc -p moqui-host -p moqui-sip --all-targets -D warnings` and the
  `lint-min` set: clean with the three pre-existing lints above allowed.
