# L4 fixes: host, files, packaging, dev, PASS authority transport, clients (Low)

Branch `worktree-agent-a6e0878d3e1c55efd`, fast-forwarded to master fe5e37361 (L1 and L3 merged) before any change.
Commits are listed per finding.

## SEC-WEB-10. Dev conf: every origin is allowed with credentials
- **Status:** deferred.
- **Why:** both fixes change what developers get from the dev conf: a front-end dev server on another origin (Vite,
  a second app port) that reads responses with the session cookie, and the client specs that rely on `*`
  (`SecurityCors` and the proof tests say the dev conf allows every origin). The brief names this one as a decision.
- **Proposed fix:** in `MoquiDevConf.xml` set `webapp_allow_origins` to `http://localhost:8080,http://127.0.0.1:8080`
  (the server's own port, which is already allowed as its own origin, so the list only matters for other ports), and in
  `crates/moqui-core/src/web/mod.rs` send no `Access-Control-Allow-Credentials` (and no `X-CSRF-Token` in
  `Access-Control-Expose-Headers`) when the match was `*`, so `*` stays usable for credential-less reads.
- **Question:** may the dev conf drop `*` (a developer with a separate front-end server then lists its origin), and
  should `*` ever carry credentials?

## SEC-WEB-11. `/health` and `/metrics` trust a loopback TCP peer
- **Status:** fixed, b490313fb. L3's `local_peer` covered only the edge link; a local reverse proxy still made
  every forwarded client a loopback peer.
- **Fix:** `/health` and `/metrics` answer only when the peer passes `status_allowed` and, when a believed
  `client-ip-header` names another client (`ClientAddr`), that client is listed in `status-ips`; a loopback address a
  header names is not this machine (`http::status_request_allowed`). Test: host lib
  `http_tests::status_routes_check_the_client_a_proxy_names`.
- **Test, before/after:** the test names a new function; before, both routes called `status_allowed` with the TCP peer
  alone, so a loopback peer forwarding 198.51.100.7 was allowed (the second assert's case). Passes after.
- **Behaviour:** a monitor that probes `/health` or `/metrics` through a reverse proxy whose client header is believed
  must be listed in `webapp_status_ips` (Run-Deploy.md says so). A probe straight to the port is unchanged.
- **Map:** Routes.md Health row updated.

## SEC-TLS-17. The ingest routes do not count failed keys
- **Status:** partly fixed, d40982257: refused keys are counted; the key check before gRPC decoding is not done.
- **Fix:** a refused ingest key (401 with a key given) is recorded as `Event::AuthFailure` of its client for web
  protection on both transports (`monitor::receiver::note_refusal`, called from the HTTP `ingest` with `ClientAddr` and
  from `monitor::grpc` `Otlp::receive` with the call's `grpc_listen::Caller`, a new connect info of the gRPC listener's
  connections and an extension the HTTPS listener's HTTP/2 gRPC path inserts, carrying the peer, the client and the
  guard). Test: host lib `monitor::receiver::tests::a_refused_ingest_key_is_a_failed_sign_in_of_its_client`.
- **Test, before/after:** new function; before, neither route touched the guard on a refusal (read in the code).
  Passes after.
- **Not done:** checking the key in a tonic interceptor before the message is decoded. tonic's interceptors are
  synchronous and the key check reads the database on a blocking thread; doing it before decode needs an async tower
  layer in front of the three collector services (a `NamedService` wrapper) or a cache of known keys. Decoding stays
  bounded by `body-limit`, and a client banned through these failures is refused new connections by the guard.
  Proposal: a tower layer on the OTLP routes that authenticates the metadata's key (through `receiver::authorize`) and
  passes the `Authorized` to the service in the request's extensions.
- **Map:** Routes.md OTLP ingest row updated.

## SEC-FIL-07. Three `FileServices` parameters name a server path
- **Status:** fixed, 8f9411702 (the `localPath` part); the `export#Drive` parts were already fixed by G10 (`targetLocation` is
  held under `runtime/drive-export` with authorization on, `targetPath` under `runtime/git-export` with
  `underExportDir`, both in the service, Files.spec.js features "a folder drive's named export..." and "a git
  drive's viewer exports...").
- **Fix:** `FileServices.create#Drive` refuses a `localPath` (a git drive's repository on disk, used as given) from
  anyone but an administrator or a caller with authorization off, as it does an explicit `rootLocation` ("Only an
  administrator sets a drive location"). Test: `moqui-git`
  `service::files_tests::a_drive_is_reached_by_its_owner_and_members_by_permission_and_not_by_a_stranger` (alice's
  gitLocal drive at `/srv/other.git` refused).
- **Test, before/after:** run against master's FileServices.xml: fails, the service tried to make the repository at
  the path ("cannot create /srv/other.git: Permission denied", as a non-root user; as root it would have made it).
  Passes after.

## SEC-FIL-62. The admin shell's commands leave no audit record
- **Status:** fixed, b20d40a76.
- **Fix:** each `service`, `entity`, `cache` and `js` line that runs at the `moqui>` prompt (SSH exec, SSH shell, the
  browser terminal's command line) writes an INFO line and a `moqui.terminal.TerminalSession` row of kind `command`
  (user, client address, the command word with the service or entity name, for `js` a SHA-256 digest of the code, the
  exit status; never the code or a call's parameters) (`command::shell::record`, `audit_text`; `shell::run` and
  `command::interactive` take the client's address). Test: host it
  `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server` (rows for the js, entity and failing service lines, the js
  code and the entity's conditions not in them, none for `status`).
- **Test, before/after:** before, no `TerminalSession` row of kind `command` was written for these lines (the
  `line("js sha256:")` lookup panics). Passes after.
- **Map:** SSH.md line updated.

## SEC-DAT-06. Files with secrets are created with the process umask
- **Status:** fixed, fd405248d.
- **Fix:** a new `moqui_lib::private_fs` (`file_options` 0600, `create_dir_all` 0700 for directories it makes,
  `restrict`). The embedded superuser's `pgpass` is written 0600 by MR Moqui before the setup (which then leaves it), or
  made 0600 when it is there (`embedded::private_password_file`); data exports and snapshots (`data_writer::write_new`)
  are 0600 with their new directories 0700; the log files (`logging::Rolling`) are 0600 and a new log directory 0700;
  a `pg_dump` writes into a partial file made 0600 before it runs (`backup::private_partial`), and a new backup
  directory is 0700. Tests: `moqui-lib` `private_fs::tests::files_and_directories_are_this_user_s_alone`, `moqui-entity`
  `entity::data_writer::tests::an_export_file_and_its_new_directories_are_this_user_s_alone`, `moqui-drivers`
  `backup::tests::a_dump_s_partial_file_is_this_user_s_alone_before_pg_dump_writes_it`,
  `embedded::cluster::tests::the_password_file_is_this_user_s_alone`, host lib
  `logging::tests::a_file_rolls_by_size_and_keeps_the_newest` (mode asserts).
- **Test, before/after:** with the usual umask 002, before: the export file and log files were 0664 and the dump
  partial did not exist before pg_dump (the new functions did not exist; the log test's mode asserts fail on the old
  `OpenOptions::new()`). Pass after.
- **Behaviour:** new log files are 0600: a log shipper that reads `runtime/log` as another OS user needs a group or ACL
  now. Existing files keep their mode until they roll (the log) or are written again (pgpass is made 0600 at the next
  start).
- **Dependency note (for the lead only):** see the hand-back.

## SEC-OUT-05. The deploy token is in git's argument list
- **Status:** fixed, 62cf97db7.
- **Fix:** the deploy request's token reaches `git` as `GIT_CONFIG_COUNT`/`GIT_CONFIG_KEY_0`/`GIT_CONFIG_VALUE_0`
  (`http.extraHeader`) in the child's environment, never `-c` in its arguments (`deploy::git::git_process`). Test:
  `moqui-devkit` `deploy::git::tests::the_deploy_token_is_in_git_s_environment_not_its_arguments`.
- **Test, before/after:** new function; before, `git_command` added `-c http.extraHeader=Authorization: Basic ...` to
  the arguments (the args assert fails on the old body). Passes after.
- **Behaviour:** needs git 2.31 or newer (2021) for `GIT_CONFIG_COUNT`.

## SEC-OUT-06. The embedded Postgres socket directory under temp is used unchecked
- **Status:** fixed, fd405248d (with SEC-DAT-06).
- **Fix:** after creating a socket directory under temp (a data directory whose path is not shell safe), the start
  refuses one that is not a directory of this user (the owner of the password file it just wrote) with mode 0700
  (`embedded::socket_dir_private`). Test: `moqui-drivers`
  `embedded::cluster::tests::a_socket_dir_that_is_not_this_user_s_alone_is_refused` (0700 passes; 1777 and a symlink
  are refused; another owner cannot be made in a test without root).
- **Test, before/after:** new function; before, `launch` used whatever `DirBuilder::create` left (read in the code).
  Passes after.

## SEC-OUT-13. The systemd unit and the image leave the binary writable
- **Status:** deferred.
- **Why:** the brief names it as a decision: a narrower `ReadWritePaths` and the sandbox directives can stop existing
  installs (a deploy that writes components under `/opt/moqui`, the dev-aide or `moq` writing confs, a conf reload of
  edited files, the embedded Postgres's needs).
- **Proposed fix:** `ReadWritePaths=/opt/moqui/db /opt/moqui/log /opt/moqui/tmp /opt/moqui/txlog /opt/moqui/cert
  /opt/moqui/.env` (plus `components` when the instance deploys components), the binary and confs root-owned; add
  `UMask=0077`, `CapabilityBoundingSet=` (empty; `AmbientCapabilities=CAP_NET_BIND_SERVICE` only when binding below
  1024), `RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK`, `SystemCallFilter=@system-service`,
  `ProtectKernelTunables/Modules/Logs=true`, `ProtectControlGroups=true`, `PrivateDevices=true`,
  `ProtectProc=invisible`, `RestrictSUIDSGID=true`, `LockPersonality=true`; in the Containerfile own `/opt/moqui` by
  root and give `moqui` only the data directories. `MemoryDenyWriteExecute` must stay off (no JIT today, but check
  Chromium for print).
- **Question:** which directories must stay writable for deploys (`components/`, `conf/` for the dev-aide), and may the
  unit break installs that write elsewhere under `/opt/moqui`?

## SEC-DEV-04. The dev-aide deny list
- **Status:** fixed, 75de1a115, with one part left: git views.
- **Fix:** `confine::DENIED_RUNTIME` adds `save`, `sftp`, `install` and `opensearch`, and a name at the top of the
  runtime that starts with `.env` (a copy) is refused (`confine::env_copy`); `Context::resolve` refuses
  `runtime/conf` below the full tier (`confine::hidden_below_full`), and `search#Files` leaves out the `git grep` lines
  an open would refuse; `store#Root` of a location outside the runtime and the current roots needs `ADMIN`
  (`confine::root_location_open`). Tests: dev-aide `confine::tests::a_runtime_root_does_not_reach_the_denied_directories`
  (new names), `confine::tests::conf_files_are_the_full_tier_s_and_a_non_admin_s_root_stays_near`.
- **Test, before/after:** before, `save/copy/db`, `.env.bak` and the rest resolved (the loop's assert fails), and the
  two new functions did not exist. Pass after.
- **Not done:** a View-tier user can still see `runtime/conf` files' changes in the git views (Changes' diff, Commits'
  show, blame) of a repository that tracks them; those read through git, not `resolve`. Proposal: filter the diff and
  show answers by `resolve` of each path below the full tier.
- **Behaviour:** View and Extend tier users no longer open or search `runtime/conf`; a non-admin full-tier user adds
  only roots in the runtime or in a current root.
- **Map:** Dev.md lines on confine and store#Root updated.

## SEC-CLU-05 with SEC-PSA-04. The PASS authority's wrong-secret limit
- **Status:** fixed, d40982257 (with SEC-TLS-17).
- **Fix:** wrong secrets count by source (`moqui_lib::source_guard::source_key` of the client: the peer, or the client
  a believed `client-ip-header` names, `Authority::client_ip`), in a table of at most 10,000 sources; a source past its
  10 in 10 minutes (or a new one while the table is full) is no longer refused unchecked: its calls are checked one at
  a time across all such sources, waiting at most 5 seconds before `RESOURCE_EXHAUSTED`, so a right secret from the
  same address gets in and a guesser's cost stays bounded (`Authority::admit`, `held_checks`). Tests: host lib
  `pass_authority::tests::wrong_secrets_from_one_source_hold_it_until_the_window_ends` (/64 and mapped keys),
  `the_wrong_secret_table_is_bounded`, `a_right_secret_gets_in_from_a_source_past_its_wrong_secrets`.
- **Test, before/after:** before, `checked` returned `RESOURCE_EXHAUSTED` for a throttled address before the check (the
  right-secret assert fails on the old logic), the key was the full address, and the table had no cap. Pass after.
- **Map:** Routes.md PASS authority gRPC row updated.

## SEC-PSA-02. Failed logins by others end a PASS delegation
- **Status:** fixed, b6619e448.
- **Fix:** `public/Account.js` `authenticateDelegation`, `completeSso` and `exchangeSso` refuse only a closed account
  (gone, disabled with no `disabledDateTime`, or past its `terminateDate`, the framework's own test), not a tarpit lock
  (`closed`). Test: `framework` `PassDelegationLock.spec.js`.
- **Test, before/after:** run against master's Account.js (`--nobuild`): fails on `locked.held` (the tarpit-locked
  account's delegation answered "Session expired"). Passes after (0.02 s; framework budget unchanged).

## SEC-PSA-09. `returnKey` is not a secret name for the request log
- **Status:** fixed, e5eb4bae2.
- **Fix:** `returnkey` is a whole secret name in `context::identity` (`SECRET_PARAMETER_NAMES`), so the request log's
  `url.query`, request details and telemetry leave it out. Test: `moqui-core`
  `context::tests::generated_secrets_are_32_random_bytes_and_secret_names_are_known`.
- **Test, before/after:** before, `secret_parameter("returnKey")` was false. Passes after.

## SEC-CLI-03, SEC-CLI-04, SEC-CLI-05. The desktop and Tauri clients
- **Status:** deferred, all three.
- **Why:** `crates/moqui-desktop` and `crates/moqui-client-tauri` are outside the workspace and need
  `target/moqui-app` (made by `./moq desktop`) and the CEF runtime; neither has been built on this machine, so no change
  could be compiled or tested here. Each fix also changes what the apps do: CLI-03 which navigations the main window
  takes (a `blob:` or `data:` frame, a PDF view), CLI-04 the policy every server page runs under in the apps, CLI-05
  a new authenticated route on the sidecar.
- **Proposed fixes:**
  - CLI-03: `is_external`/`stays_in_app` (lib.rs) allow only the splash origin, the node's origin and `about:blank`;
    `mailto:`, `tel:`, `sip:` and foreign `http(s)` open outside; every other scheme is refused (no navigation, no
    open), as the client windows' `goes` answers `Nowhere`. Test in `splash_tests.rs` (`file:`, `data:`, `blob:`,
    `chrome:` refused).
  - CLI-04: in `moqui_client_tauri::scheme` pass the server's CSP through when it has no script directive, appending
    only the script directive the runtime needs, or give server pages a fixed `form-action 'self'; frame-ancestors
    'none'` when the server sends none.
  - CLI-05: take the comms root from the node: the in-process node's conf through the host, the sidecar's from an
    authenticated route the host calls; `set_comms_root` then goes, and `comms-root` is written only from that answer.
- **Question:** build the desktop app on a machine with CEF to make these, or leave them for the desktop work?

## Test results
- Touched tests: host lib (26 incl. status routes, pass_authority, monitor, logging, command), host it
  `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server`, moqui-lib, moqui-entity, moqui-drivers (with
  `embedded-postgres`: the new tests and three cluster-start tests, one with its socket in temp), moqui-devkit (with
  `git`), moqui-core, moqui-git files test, dev-aide confine tests, framework `PassDelegationLock` spec: all pass.
- `cargo lint` and `cargo lint-min`: clean.
- `./moq test-framework` (once, debug cargo tests + release binary): all seven suites passed; framework specs
  647/647 (framework 16.4 s of 21), demo 11/11, webroot offline 475/475, dev-aide offline 49/49, served client
  159/159. No flake. No budget raise needed.

## New (not fixed)
- None found beyond the "not done" parts above.
