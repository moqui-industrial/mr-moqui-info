# Slice 21: outbound requests, child processes, local sockets, build features and packaging

## Read
Read in full or near it: `crates/moqui-lib/src/net.rs`; the guard, transport and redirect parts of `crates/moqui-lib/src/http.rs` and its tests; `crates/moqui-core/src/outbound.rs` (the request struct and both send paths); `service/remote.rs`, `context/resource.rs` `http_get`, `script/host/tools.rs` `rest_send` and `run_command_first_line`; `service/chat_link.rs` (`previewable`, `fetch_link_page`, `fetch`); `moqui-mail/src/discover.rs` (autoconfig and its guard), `mx.rs` `hosts`, `implementation.rs` `smtp_transport`; the client builders of scrape, alert, recovery, EntitySync, system messages, LLM provider, A2A/MCP, A2A push, AI task, Telnyx, git webhooks/mirrors/deploy, SSO, IPP, OTLP, OpenSearch, S3, CI Docker driver, MySQL TLS. One `grep` of every `Command::new` and a short read of Chromium, OpenSearch, Postgres tools, the libxml shim, the external agent bridge, the token command, terminal exec and hold, the CI step shell, deploy `git`, restart and detach, `lsof`. The cargo features of `crates/moqui-host` and `crates/moqui`, the package lines of `moq`, the properties of every conf under `runtime/conf`, all of `podman/` and `systemd/` except `build.sh` and `Containerfile.build`, and the three test hooks.
Sampled only (one or two lines): the per-row `allowPrivateNetwork` checks, `protocol_admin.rs`, the `moq` downloads, file modes (by `grep` of `0o600`/`0o700`).
Not reached: IMAP/POP, rspamd, SIP trunks, ACME, cluster/edge/PASS gRPC clients, SFTP client and SFTP mirrors, external databases (`moqui-tools/src/ext.rs`), the desktop app (updater, sidecar, single-instance socket), `moqui-client`, `remote_login.rs`, the CI runner's host side and `ci/builtin.rs`, log contents and modes, the notify socket and signals, proxy environment handling of reqwest, who can supply an `http://` resource location, callers and rate limits of `fetch#LinkPage` and `discover#EmailServer`.

## C. Suspected weaknesses
### C1. SMTP credentials go out without TLS when the server offers no STARTTLS, or when neither TLS flag is set  severity: Medium  confidence: confirmed in code
Where: crates/moqui-mail/src/implementation.rs:1916
Reached by: a network attacker between the server and an `EmailServer` whose `smtpStartTls` is `Y` (strips STARTTLS), or any observer when both flags are empty
What happens: `smtpStartTls` builds `Tls::Opportunistic`, so the session continues in cleartext when the EHLO answer has no STARTTLS, and the password or XOAUTH2 token is then sent. With neither flag `builder_dangerous` keeps no TLS at all.
Evidence: `builder = builder.tls(Tls::Opportunistic(smtp_tls(&host)?));` ... `SmtpAuth::Password(user, password) => builder.credentials(Credentials::new(user.clone(), password.clone()))`
Not confirmed: whether lettre refuses AUTH on a cleartext session (not read); whether the UI forces one of the flags.
Suggested fix: Use `Tls::Required` when the row has credentials (keep opportunistic only for unauthenticated relays), and refuse credentials on a session without TLS unless the host is loopback.

### C2. The address guard fails open on stored rows: it applies only when `allowPrivateNetwork` is exactly `N`  severity: Medium  confidence: confirmed in code
Where: crates/moqui-core/src/service/sso.rs:237
Reached by: whoever can create or edit an `AuthFlow`, `SystemMessageRemote`, printer or `EmailServer` row by a path other than the admin Configuration services (a data file, an entity REST write, an older row)
What happens: A row with an empty `allowPrivateNetwork` is sent to loopback, private addresses and `169.254.169.254`. Only `ConfigurationProviders.js`/`ConfigurationConnections.js` set `N`, and only when `instance_purpose` is `production`. Remote agent and MCP rows fail closed (guard on unless `Y`), so the two families disagree.
Evidence: `let deny_internal = field(&flow, "allowPrivateNetwork") == "N";` and `deny_internal: field(&remote, "allowPrivateNetwork") == "N",` (system_sync/message.rs:173); `deny_internal: map_text(printer, "allowPrivateNetwork") == "N",` (service/tools.rs:295)
Not confirmed: which other services write these rows and with what authorization; whether an entity default sets `N`.
Suggested fix: Treat anything but `Y` as deny on a production instance, as `moqui-llm/src/remote.rs` does.

### C3. Scrape targets, synthetic checks, EntitySync, `remote-rest` and resource locations never use the guard  severity: Medium  confidence: likely
Where: crates/moqui-core/src/telemetry/scrape.rs:557
Reached by: a user who can create a scrape target or synthetic check row (a monitoring administrator per the comment), or who can supply a resource location or `remote-rest` parameter
What happens: The request goes to any address, internal included. A scrape stores the body's metrics and sends the row's bearer token; a synthetic check reports status and whether the body contains `expectBodyContains`, which reads an internal page one guess at a time.
Evidence: `// Targets are set by a monitoring administrator, and an exporter on this host or network is the usual case.` `deny_internal: false,` (scrape.rs:557 and :712); `deny_internal: false,` (remote.rs:70, resource.rs:82, entity_sync.rs:502)
Not confirmed: who is authorized to write the target and check rows; whether any request path passes a caller's text as a resource location.
Suggested fix: Give these rows the same `allowPrivateNetwork` field, default deny on production, and refuse `169.254.0.0/16` always.

### C4. MX delivery connects to any address a recipient domain's DNS names, internal ones included  severity: Low  confidence: confirmed in code
Where: crates/moqui-mail/src/mx.rs:978
Reached by: anyone who can make the node send mail to a domain they control (a signed-in mail user; any flow that mails a typed address), on a node with `edge_mail_mta=moqui`
What happens: `hosts` takes the MX hosts (or the domain's own address) and their addresses as resolved, with no internal-address check, and the node opens SMTP to port 25 there and delivers the message. An internal mail server that trusts the node's address accepts it, and the reply text comes back in the delivery report.
Evidence: `match super::dns::ips(&host) { Ok(ips) if !ips.is_empty() => hosts.push((host, ips, SMTP_PORT)),` ; `grep internal_address|is_loopback|is_private` finds nothing in `mx.rs` or `dns.rs`
Not confirmed: `session`/`deliver_domain` connect lines were not read for a later check.
Suggested fix: Drop internal addresses from an MX host's list unless the domain is in `mail_mx_override`.

### C5. The deploy token is in the `git` child's argument list  severity: Low  confidence: confirmed in code
Where: crates/moqui-devkit/src/deploy/git.rs:1506
Reached by: a local user of the server's host (`ps`, `/proc/<pid>/cmdline`) during a component deploy or update
What happens: The request's user and token are passed as `-c http.extraHeader=Authorization: Basic <base64>`, so any local user can read and decode them while `git` runs.
Evidence: `command.args(["-c", &format!("http.extraHeader=Authorization: Basic {basic}")]);`
Not confirmed: whether `/proc` is mounted `hidepid` in the packaged deployments (the systemd unit does not set `ProtectProc`).
Suggested fix: Pass it through the environment (`GIT_CONFIG_COUNT`, `GIT_CONFIG_KEY_0`, `GIT_CONFIG_VALUE_0`) or an askpass helper.

### C6. The embedded Postgres socket directory under the temp directory is used without checking its owner or mode  severity: Low  confidence: confirmed in code
Where: crates/moqui-drivers/src/embedded.rs:596
Reached by: a local user who creates `moqui-pg-<hash>` under the temp directory first (the hash is FNV-1a of the data directory path), when the data path has a space or other shell-unsafe character
What happens: `DirBuilder::recursive(true).mode(0o700).create` succeeds on an existing directory and leaves its owner and mode. The owner of the directory can then replace the socket file and receive the server's connections, or reach the postmaster's socket.
Evidence: `// A socket directory under temp (socket_dir_for) is this user's alone` ... `std::fs::DirBuilder::new().recursive(true).mode(0o700).create(socket_dir)`
Not confirmed: the systemd unit's `PrivateTmp=true` and a per-user temp directory (macOS) remove the case; whether the driver verifies the server it connects to.
Suggested fix: After creating, check the directory is owned by this user with mode 0700 and refuse to start otherwise.

### C7. Compose files default the database password to `moqui` with TLS off and the port published on the host  severity: Medium  confidence: confirmed in code
Where: podman/moqui-postgres-compose.yml:32
Reached by: a local user of the container host, or anything that can reach `127.0.0.1:5432`/`3306` there, when the administrator did not write `podman/.env`
What happens: `${MOQUI_DB_PASSWORD:-moqui}` gives the server and the database the password `moqui` (root `moquiroot` for MySQL) on an instance marked `instance_purpose: production`, with `entity_ds_sslmode: disable`. The OpenSearch containers run as `0:0` with the security plugin off.
Evidence: `entity_ds_password: ${MOQUI_DB_PASSWORD:-moqui}`, `POSTGRES_PASSWORD: ${MOQUI_DB_PASSWORD:-moqui}`, `- "127.0.0.1:5432:5432"`, `DISABLE_SECURITY_PLUGIN: "true"`
Not confirmed: whether port 9200 is published; `podman/README.md` warnings were not read.
Suggested fix: Use `${MOQUI_DB_PASSWORD:?set it in .env}` so a start without a password fails, and do not publish the database port by default.

### C8. A stored field is run as a program: `runTokenCommand(instanceImage.authTokenCmd)`; the Docker API defaults to plain HTTP on 2375  severity: Medium  confidence: to check
Where: runtime/components/base/framework/service/org/moqui/dev/InstanceServices.xml:447
Reached by: whoever can write an `InstanceImage` or instance host row and call `init#InstanceDocker`
What happens: The field's text is split on whitespace and run as the server user with the server's environment; only the fence effect `Process` stands in front. The same services call `hostProtocol || "http"` on port 2375 and send `X-Registry-Auth` there, so the registry token and full control of that Docker host cross the network in cleartext.
Evidence: `authTokenPass = ec.resource.runTokenCommand(instanceImage.authTokenCmd)`; `restClient.uri().protocol(instanceHost.hostProtocol || "http").host(String(instanceHost.hostAddress)).port(instanceHost.adminPort ? parseInt(instanceHost.adminPort, 10) : 2375)`
Not confirmed: who is authorized for these services and for writes to `InstanceImage`; whether the fence refuses `Process` outside a sandboxed context only.
Suggested fix: Take the token command from the conf, not a row, and require `https` or `unix` for a host that is not loopback.

### C9. Child processes inherit the server's whole environment  severity: Low  confidence: confirmed in code
Where: crates/moqui-host/src/pdf.rs:684
Reached by: code running in a child (Chromium rendering a page for PDF, OpenSearch, the token command, the external agent) and local users who can read the child's `/proc/<pid>/environ`
What happens: Chromium is started with only `NOTIFY_SOCKET` removed; OpenSearch, `term-hold`, the token command and the external agent get the environment unchanged. Secrets given to the server as environment variables (`/etc/moqui/environment`, the compose `entity_ds_password`) are in each child.
Evidence: `command.args(ISOLATION_ARGS).args(launch_args())....env_remove("NOTIFY_SOCKET")`; `Command::new(program).args(words).stdin(Stdio::null())` (tools.rs:2615); host terminal sessions do `env_clear()` (term/exec.rs:188), these do not
Not confirmed: whether the server removes secret variables from its own environment after reading them.
Suggested fix: `env_clear()` and pass a short allowlist (`PATH`, `HOME`, `LANG`, `TZ`) to Chromium, OpenSearch and the command children.

### C10. Mail capture has no test-run gate  severity: Low  confidence: confirmed in code
Where: crates/moqui-core/src/service/mail_capture.rs:86
Reached by: any script on any instance (the `MailCapture` tool), or the property `mail_capture_sends=true`
What happens: With capture on every send is kept in memory (500 messages) and not sent, and the tool returns the bodies, which hold password-reset and sign-in links. `HttpFixtures` refuses to turn on outside `moqui test`; this does not.
Evidence: `pub fn set_enabled(&self, enabled: Option<bool>) { *lock(&self.enabled) = enabled; }` against `if enabled && !allowed() { return Err(Error::new("HttpFixtures can be enabled only in a moqui test run` (http_fixtures.rs:141)
Not confirmed: whether the tool's registration (mail_capture.rs:180) is limited to a test run or to a dev instance.
Suggested fix: Gate `set_enabled(Some(true))` and the property on the same `allow()` the test runner sets, or refuse on `instance_purpose=production`.

### C11. The LLM endpoint check reads only an address written in the URL  severity: Low  confidence: confirmed in code
Where: crates/moqui-llm/src/provider/mod.rs:1669
Reached by: whoever can write an LLM endpoint row or conf
What happens: `check_address` returns `Ok` for any host name without a lookup, and always allows loopback, so a name that resolves to a private or metadata address is called with the endpoint's key and prompt content.
Evidence: `let Some(mut address) = moqui_lib::http::host_address(&endpoint.url) else { return Ok(()); };` ... `if private && !address.is_loopback() {`
Not confirmed: who may write endpoint rows (`registry.rs`); the request client's redirect setting.
Suggested fix: Build the provider client with `deny_internal_addresses(true)` unless `allow-private-network` or `local`.

### C12. `internal_address` leaves out some non-public ranges; proxy variables may take names past the guard  severity: Low  confidence: to check
Where: crates/moqui-lib/src/net.rs:42
Reached by: any caller of a guarded request (a chat link, a webhook URL)
What happens: `192.0.0.0/24`, `198.18.0.0/15`, 6to4 `2002::/16` and Teredo addresses that embed an internal IPv4, and `fec0::/10` are treated as public. Separately `RestClient::transport` never calls `no_proxy()`, so with `HTTPS_PROXY` set the proxy resolves the target name and `PublicOnly` sees only the proxy's.
Evidence: the `match` in `internal_address` (net.rs:42-74) names no such range; `grep no_proxy crates` finds nothing
Not confirmed: reqwest's default proxy handling in this build; whether any deployment routes 6to4.
Suggested fix: Add the ranges, and call `.no_proxy()` on a client that denies internal addresses (or check the proxy case explicitly).

### C13. The systemd unit and the image leave the binary and confs writable by the service user  severity: Low  confidence: confirmed in code
Where: systemd/moqui.service:23
Reached by: code execution as the `moqui` user (any bug that writes a file under the runtime)
What happens: `ReadWritePaths=/opt/moqui` covers `/opt/moqui/moqui` and the confs, and the Containerfile gives the directory `/opt/moqui` to `moqui`, so a file write becomes a persistent replacement of the binary or conf. The unit sets no `CapabilityBoundingSet`, `RestrictAddressFamilies`, `SystemCallFilter`, `ProtectKernel*`, `PrivateDevices`, `ProtectProc` or `UMask`.
Evidence: `ProtectSystem=strict` `ProtectHome=true` `ReadWritePaths=/opt/moqui`; `chown moqui:moqui /opt/moqui`
Not confirmed: the install layout docs may put data elsewhere; file ownership of the installed binary.
Suggested fix: Make only the data directories writable (`db`, `log`, `tmp`, `cert`, `txlog`, `.env`) and add the missing sandbox directives.

### C14. The default release build carries `devtools`; `moq` downloads Chromium and add-on zips with no checksum  severity: Info  confidence: to check
Where: moq:1476
Reached by: an operator who deploys `target/release/moqui` from `./moq build`; a network or mirror attacker on a download
What happens: `release) echo maximal,devtools` puts the dev tools (file watcher, `dev-aide`, `example`) in the default production binary. `verify_published_sha512` is called only for OpenSearch, and that checksum comes from the same address as the archive.
Evidence: `release) echo maximal,devtools ;;`; `run_cmd curl -fL --progress-bar -o "$archive.part" "$url"` (moq:3195) with no verify call after it in the `grep`
Not confirmed: what `devtools` exposes on an instance with `instance_purpose=production`; the lines after moq:3195 and moq:4433 were not read.
Suggested fix: Build production images with `--enterprise` or without `devtools`; pin SHA-256 values for the Chromium revision in the script.

## E. For other slices
- Mail: who can call `EmailClientServices.discover#EmailServer` and at what rate; `EmailServer` rows with an empty `allowPrivateNetwork`; IMAP/POP clients and rspamd were not read here.
- Scripts: `ec.service.rest()` has the guard off unless `denyInternal: true`; `ec.resource.runTokenCommand` runs any program; the `MailCapture` tool has no gate; who can pass an `http://` location to the resource facade.
- Git: what starts `moqui ci-run` on the server host and with which environment; `ci/builtin.rs`; settings `webhook-private-network`, `deploy-private-network`.
- AI: `allow-hosts` of A2A push and where a push URL comes from; who supplies `webhookUrl` to `AiTaskServices`; LLM endpoint rows.
- Admin/Tools: authorization on scrape target and synthetic check rows (`bearerToken`, `expectBodyContains`). Alert contacts limit `headerProperties` and `urlProperty` to `MONITOR_WEBHOOK_*` / `monitor.webhook.*` properties at save (`crates/moqui-report/src/alert.rs` 350-370, seen by grep only); whether recovery adapter rows (`urlProperty`, `headerPropertiesJson`, `recovery/execute.rs` 45-49) have the same limit was not read, and without it a row could send any conf property to its URL.
- Dev: `devtools` is in the default `./moq build` release binary.
- Cluster-Edge and Clients: gRPC clients, `moqui-client`, `remote_login.rs`, the desktop updater were not read.
- Web: chat link previews make the server fetch any public URL a chat user posts; rate limit was not traced.
