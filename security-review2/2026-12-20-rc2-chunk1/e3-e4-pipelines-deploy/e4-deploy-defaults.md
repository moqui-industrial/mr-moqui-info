# E4: deployment files and default conf (static part)

mr-moqui at `v0.1.0-rc2` (23d8178a6), read only; nothing was started. Scope: `podman/quadlet/*`, `podman/*compose*.yml`,
`podman/env.example`, `systemd/*` with its drop-ins, `runtime/components/base/framework/conf/MoquiDefaultConf.xml`
(below "Default conf") and the production conf of `./moq run-production` / `load-production`. Leads, not verdicts.

`systemd-analyze security --offline=yes` ran here (systemd 255.4, Ubuntu): `moqui.service` **8.3 EXPOSED**,
`moqui-browser-worker.service` **8.3 EXPOSED**. Most of the points are capability-bounding-set lines, which matter
little for a non-root `User=` with `NoNewPrivileges=true`. The exposures that count are in E4-14.

## High candidates

None. Medium-looking leads, in order:

1. **Per-client web protection is off by default on a server with no proxy** (E4-20): the login rate limit, the
   auth-failure ban, the scanner rules and `max-per-client` follow `trusted-proxies`, empty by default. The quadlet and
   compose files publish 8443 on every address and set neither `trusted-proxies` nor `web-protection@enabled`. The
   threat model takes every listener as facing the internet. What is left is the per-account lock (3 failures, 5
   minutes) and the artifact tarpit. SSH gets the per-client rules by default.
2. **The browser worker quadlet listens on every host address over plain `ws://`** (E4-03): `--listen 0.0.0.0:9480`
   with `PublishPort=9480:9480`, and the bearer token goes in the clear. The systemd unit binds a private address
   instead.
3. **Demo admin data ships in every production archive** (E4-24, E4-25): `john.doe`, with `ADMIN` and `ADMIN_ADV` and
   the well-known demo password stored as an unsalted SHA-1 hash, is `type="demo"` data in the base set
   (`base/webroot/data`), which the archive keeps. The production defaults never load it. It loads from one setting
   (`empty-db-load=all`, `types=all`, or `./moq load`, which defaults to `all`).
4. **Under systemd the helper programs are the server user's to replace** (E4-15): `ReadOnlyPaths` names the binary and
   the conf, but not `moqui-ml-helper` or `moqui-gpl-helper` beside it. Run-Deploy's `chown -R moqui:moqui /opt/moqui`
   gives them, and the directory, to `moqui`. A compromised server can swap programs it runs later, which is the
   persistence SEC-OUT-13 aims to stop. The container image does it right (E3-22).

## Facts: Podman quadlet

| # | Where | What the file says | Note |
|---|---|---|---|
| E4-01 | `podman/quadlet/moqui.container:16-17` | `PublishPort=8443:8443`, `PublishPort=2222:2222`, so every host address. | Expected (Threat-Model.md:9). |
| E4-02 | `moqui.container:13-26` | No `User=` (the entrypoint starts as root and drops with `setpriv`), no `DropCapability`, `NoNewPrivileges`, `ReadOnly`, `SeccompProfile` or `Tmpfs`; Podman's default caps and seccomp. `Environment=moqui_conf__instance__purpose=production`. | Lead (hardening). The server process runs as uid 1000 with no caps after `setpriv`, but without `no-new-privileges` it can still exec the base image's setuid programs. `NoNewPrivileges=true`, `DropCapability=ALL` plus the few the entrypoint needs (CHOWN, SETUID, SETGID, FOWNER, DAC_OVERRIDE) and `ReadOnly=true` with the volume and a tmpfs look feasible. |
| E4-03 | `podman/quadlet/moqui-browser-worker.container:17-18` | `Exec=browser-worker --listen 0.0.0.0:9480 --token-file ... --max-sessions 2`; `PublishPort=9480:9480`. The comment says the node dials `ws://<host>:9480`. `crates/moqui-host/src/browser_worker/mod.rs:6-7`: `ws://`, `Authorization: Bearer`, compared in constant time. | **Medium-looking lead.** Every address of the host, no TLS: anyone on the path takes the token, and with it can start Chromium sessions on the worker. The systemd unit uses `10.0.0.2` "on a private network" (`systemd/moqui-browser-worker.service:2-3`, `:18`). Suggest `PublishPort=<private-ip>:9480:9480` or a loopback default. |
| E4-04 | `moqui-browser-worker.container:16`, `:20-23` | `User=1000:1000`, `DropCapability=ALL`, `AddCapability=SYS_CHROOT`, `NoNewPrivileges=true`, `SeccompProfile=%h/.config/containers/chromium-seccomp.json`. | Expected (Chromium's sandbox recipe). `%h` is root's home in a rootful install under `/etc/containers/systemd/`. |
| E4-05 | `moqui-browser-worker.container:3-4`, `:14`; `podman/Containerfile:10`; `podman/build.sh:13-14` | `Image=localhost/moqui:latest`, and the comment says that image needs Chromium (`podman/build.sh --chromium`). The server image has no Chromium, and `--chromium` adds it to moqui-build only. | Lead (functional). As shipped, the worker's sandbox probe fails and every `start` is refused. Not a security hole, but the documented recipe does not work. |
| E4-06 | `podman/quadlet/moqui-data.volume:1-3` | A named volume with no options. | Expected. |

## Facts: compose files and env.example

| # | Where | What the file says | Note |
|---|---|---|---|
| E4-07 | `moqui-compose.yml:19-21`, and the same lines in the three others | `"8443:8443"`, `"2222:2222"`: every host address. No `user:`, `cap_drop`, `read_only` or `security_opt` on `moqui`. | Expected / lead, as E4-01 and E4-02. |
| E4-08 | `moqui-postgres-compose.yml:49-51`, `moqui-postgres-opensearch-compose.yml:52-54`, `moqui-mysql-opensearch-compose.yml:51-53` | Database ports are not published; the commented example is `127.0.0.1:` only. | Expected. |
| E4-09 | `moqui-*-opensearch-compose.yml` `opensearch` (`:75-79` / `:77-81`) | `DISABLE_SECURITY_PLUGIN: "true"`, `plugins.security.disabled: "true"`, `network.host: 0.0.0.0`; 9200 not published; moqui reaches `http://opensearch:9200`. | Lead, Low. Stated in the header (`moqui-postgres-opensearch-compose.yml:5-7`): no TLS, no auth on the compose network. Any container joined to that network, or a compromised moqui, reads and writes every index. |
| E4-10 | `moqui-*-opensearch-compose.yml` `opensearch-init` (`:62-68` / `:64-70`) | `debian:13-slim`, `user: "0:0"`, `chown -R 1000:1000 /data`, run once. | Expected. Root only for the chown of its own volume. |
| E4-11 | `moqui-postgres*.yml:33`, `moqui-mysql-opensearch-compose.yml:31` | `sslmode: disable` to the database container, on the compose network. | Expected (header `moqui-postgres-compose.yml:6-8` says a TLS server should use `verify-full`). |
| E4-12 | `moqui-postgres*.yml:32`, `:45`; `moqui-mysql-opensearch-compose.yml:30`, `:47-48`; `podman/env.example:6-11`, `:19-22` | `${MOQUI_DB_PASSWORD:?...}`, `${MOQUI_DB_ROOT_PASSWORD:?...}`: they refuse to start when unset; env.example leaves both empty; `MOQUI_CRYPT_PASS` defaults empty, so the first start generates one into the volume's env file. | Expected. No default password anywhere. |
| E4-13 | `moqui-mysql-opensearch-compose.yml:55`; image tags `mysql:9.5`, `postgres:18`, `opensearch:3.4.0`, `debian:13-slim` | The MySQL healthcheck runs `mysqladmin ... -p"$MYSQL_ROOT_PASSWORD"` (root password on a command line inside the container). Images by tag, none by digest. | Lead, Low. The password is visible to processes in that container only. Floating major tags (`postgres:18`) change under a pull. |

## Facts: systemd

`moqui.service` exposures that matter (score 8.3): no `PrivateDevices`, `ProtectKernelTunables/Modules/Logs`,
`ProtectControlGroups`, `ProtectClock`, `ProtectHostname`, `ProtectProc`, `RestrictAddressFamilies`,
`RestrictNamespaces`, `RestrictSUIDSGID`, `LockPersonality`, `MemoryDenyWriteExecute`, `SystemCallFilter`,
`SystemCallArchitectures`, `CapabilityBoundingSet=` or `UMask`. Present: `NoNewPrivileges`, `PrivateTmp`,
`ProtectSystem=strict`, `ProtectHome`, `ReadWritePaths`/`ReadOnlyPaths`, `LimitCORE=0`, `NotifyAccess=main`.

| # | Where | What the file says | Note |
|---|---|---|---|
| E4-14 | `systemd/moqui.service:13-48` | As above: `User=moqui`, `Type=notify`, `NoNewPrivileges=true`, `PrivateTmp=true`, `ProtectSystem=strict`, `ProtectHome=true`, `ReadWritePaths=/opt/moqui /opt/moqui/components`, `ReadOnlyPaths=/opt/moqui/moqui -/opt/moqui/MoquiConf.xml -/opt/moqui/conf`, `LimitCORE=0`. | Lead, Low. Cheap additions: `CapabilityBoundingSet=` (empty), `PrivateDevices`, the `Protect*` kernel set, `RestrictSUIDSGID`, `LockPersonality`, `SystemCallArchitectures=native`, `RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6 AF_NETLINK`, `UMask=0077`. `MemoryDenyWriteExecute` and `SystemCallFilter` need testing (JS engine JIT, embedded Postgres, the helpers). |
| E4-15 | `moqui.service:41-48`; `docs/Run-Deploy.md:72-73`, `:2036-2037` | Only the binary and the conf are read-only. Run-Deploy chowns all of `/opt/moqui` to `moqui`, then only `moqui`, `MoquiConf.xml` and `conf` back to root. `moqui-ml-helper` and `moqui-gpl-helper` (archived beside the binary: `scripts/moq/archive.sh:793-807`) stay moqui's, in a directory moqui owns. | **Medium-looking lead.** The server user can replace a helper that the server later runs (as itself), against SEC-OUT-13's own words ("cannot replace what runs at its next start"). Gain: persistence, after code execution as the server. Fix: add the helpers to `ReadOnlyPaths` (with `-`) and chown them to root in Run-Deploy. The components stay writable by design (component deploy). |
| E4-16 | `moqui.service:26`; `:23-25` | `EnvironmentFile=-/etc/moqui/environment`; the binary reads `/opt/moqui/.env` itself, which is writable (generated secrets). | Lead for a reader. A `.env` the server writes can set `moqui_conf__*` for the next start. That is by design, but it is a second way for a compromised server to change its next start (compare E4-15). |
| E4-17 | `systemd/moqui-operator.socket:11-16`; `systemd/moqui.sysusers:3-8` | `/run/moqui-operator/moqui.sock`, `SocketUser=root`, `SocketGroup=moqui-operator`, `SocketMode=0660`, `DirectoryMode=0755`; sysusers makes `moqui` (nologin, home `/opt/moqui`), the group `moqui-operator`, and `moqui-browser`. | Expected. The directory is root's, so the server cannot replace the socket. |
| E4-18 | `systemd/moqui-browser-worker.service:16-29` | `User=moqui-browser`, `NoNewPrivileges`, `PrivateTmp`, `ProtectSystem=strict`, `ProtectHome`, `InaccessiblePaths=-/opt/moqui/runtime -/opt/moqui/conf -/opt/moqui/.env -/var/lib/moqui -/etc/moqui`, `ReadWritePaths=/var/tmp`, `LimitCORE=0`, `--listen 10.0.0.2:9480`. Score 8.3. | Expected. `RestrictNamespaces` must stay off for Chromium's user-namespace sandbox. The `InaccessiblePaths` list misses `/opt/moqui/MoquiConf.xml`, `/opt/moqui/db` and `/opt/moqui/components` of an archive install, where the runtime is `/opt/moqui` itself, not `/opt/moqui/runtime` (Low). |
| E4-19 | `systemd/drop-in/mysql.conf:6-8`, `postgres.conf:6-8` | Ordering only (`After=`, `Wants=`); "Example, not installed by default". | Expected. |

## Facts: default and production conf

`./moq run-production` and `load-production` use `PRODUCTION_CONF=conf/MoquiProductionConf.xml` (`moq:143`;
`scripts/moq/run.sh:13-18`, `:60-61`). That file (`runtime/conf/MoquiProductionConf.xml:6-12`) sets only
`entity-facade query-stats="true"`, so production is the default conf. The image (`podman/build.sh:246`) and
`./moq archive` (`scripts/moq/archive.sh:574`) ship the same file as `MoquiConf.xml`.

| # | Where | What the file says | Note |
|---|---|---|---|
| E4-20 | Default conf `:752-754`, `:907`, `:924-939`; `crates/moqui-host/src/guard_conf.rs:434-441`; `docs/Run-Deploy.md:1620-1621` | `web-protection enabled=""` follows `trusted-proxies` (empty): per-client `rate-limit` `all` (50/s) and `login` (10 a minute on `/Login/**`, `/rest/login`, OTP and PASS sign-in), bans `auth-failure` (20 in 10 minutes), `abuse`, the scanner path and user-agent rules, and `max-per-client` are **off** for HTTP; on for SSH unless `enabled="false"` (`guard_conf.rs:434`). Connection, request-size and overload limits always apply. | **Medium-looking lead.** Run-Deploy documents the switch, but neither the quadlet nor the compose files set it, and Threat-Model.md:9 counts a server with no proxy as part of the intended deployment. Left: `login max-failures="3" disable-minutes="5"` (`:978`), which is per account (it allows spraying across accounts and lets an outsider lock any known account), and the `ALL_SCREENS` tarpit. Suggest `enabled="true"` when `trusted-proxies` is empty and the listener is not loopback, or a startup warning. |
| E4-21 | Default conf `:752-754`; `:1594-1598`; `:249-250`; `:290`, `:325`, `:445`, `:1790` | HTTPS on 8443, `http-bind=""` (every address); HTTP 8080 off; gRPC 4317 off. SSH `enabled="true" port="2222" host="0.0.0.0" access="open"` (a peer with no key or password gets the login dialog, `:1577-1579`), with `tui`, `sftp`, `git` and `shell` on. Cluster `bind-address=""` (every interface) with `listen="auto"`. XMPP off (`host="0.0.0.0"` when on). SIP, media and SMTP off and on 127.0.0.1. | Expected, matches Threat-Model.md:9. SSH `access="open"` puts an unauthenticated dialog on the internet by default, limited by `max-dialog-sessions` 4 and 2 per source. |
| E4-22 | Default conf `:715-719`, `:752-754` | With no certificate a production server makes a self-signed one, so 8443 answers at once; `tls12="true"`; `https-enabled="false"` (generated URLs follow the listeners); `allowed-hosts=""` (any Host); `require-session-token="true"`; `handle-cors="true"`, `allow-origins=""`; ACME `account-key="CHANGEME"` (generated). | Expected. A self-signed start invites click-through on first use (operator matter). |
| E4-23 | Default conf `:18`; `runtime/conf/MoquiDevConf.xml:8`, `:15` | `instance purpose="production"` is the default; only the dev conf sets `dev` and `empty-db-load="all"`. | Expected: fail safe. |
| E4-24 | Default conf `:492`; `run.sh:60-61`, `:137-141`; `crates/moqui-host/src/lib.rs:1655`; `crates/moqui-devkit/src/deploy/load.rs:40` | `empty-db-load="seed,seed-initial,install"`; `load-production` passes no types, so the binary's default `seed, seed-initial, install`. Neither loads `demo`. `./moq load` (dev conf) defaults to `all` (`run.sh:56-57`). | Expected for the production paths. |
| E4-25 | `runtime/components/base/webroot/data/WebrootSecurityDemoData.xml:19-25` (`type="demo"`) | The only data file that makes `john.doe` (`EX_JOHN_DOE`): the well-known demo password as an unsalted `SHA` hash, groups `ADMIN` and `ADMIN_ADV`. No `seed`, `seed-initial` or `install` file makes an account with a password: `_agent_assist_`, `_node_` and `_edge_` have none (`base/framework/data/AgentTypeData.xml:468`, `ChatCommandData.xml:20`, `EdgeSetupData.xml:50`). | **Medium-looking lead.** The file is in the base set, which a production archive keeps (`archive.sh:722-747` leaves out only `test/`, `plan/`, `plans/` and the test and dev sets), so one `types=all` or `empty-db-load=all` on a production server makes a full administrator with a public password. A load guard that refuses `demo` on `purpose=production` without an explicit flag, or moving the file to the dev set, would close it. |
| E4-26 | `runtime/conf/MoquiDemoConf.xml:8-27`; `runtime/components/dev/demo/README.md`; `crates/moqui-core/src/context/component.rs:124-131`, `:416-428` | The public-demo conf keeps `purpose` production, sets `empty-db-load="all"` and `ssh-server enabled="false"`, and names `components/dev/demo`, which drops `ADMIN_ADV` from John Doe and makes ADMIN VIEW-only on the sharp tools. A conf-named component that is missing stops the start ("Could not find component directory"). | Expected. On a production archive (no dev set) the demo conf fails closed instead of loading `john.doe` without the lock-down. The README lists what stays open to every visitor (Data Grid and Browse of every entity, `/termws`). |
| E4-27 | Default conf `:964-978` | `initial-admin-enabled="false"`; when turned on, `initial-admin-local="loopback"` makes the first admin with no secret only from a loopback peer through no proxy, else it needs `initial-admin-secret`, which, when empty, is generated and **written to the startup log**. | Expected / lead, Low. Whoever reads the startup log during set-up (log shipping, a shared journal) can make the first admin. Worth a line in Run-Deploy. |
| E4-28 | Default conf `:965-966` | `password encrypt-hash-type="SHA-256"` beside `argon2-memory-kib` and `argon2-passes`; G3 says passwords are argon2id. | Lead for a reader (P6/G3): which the attribute governs for new passwords, and whether a legacy `SHA` hash such as E4-25's is upgraded at sign-in. |
| E4-29 | Default conf `:40`, `:19-33` | `seal method=""`: "on a production instance's first start an automatic one (tpm, kms, transit) makes the seal by itself; empty for none". | Lead for a reader. Threat-Model.md:9 says a production server starts sealed; with `method=""`, a container or systemd first start with no terminal asks nothing (`docs/Run-Deploy.md:1698-1702`). What it does then (stop, or run unsealed with a dev seal) decides whether that statement holds for the shipped units. |

Facts: 29.

## Checked and nothing to add

- No compose or quadlet file sets `user: 0` for the server; the only root container is `opensearch-init` (E4-10).
- No default password or token is in any deployment file; every generated secret's conf default is `CHANGEME`, filled
  into `runtime/.env` on first start (default conf `:56`, `:168`, `:189`, `:249`, `:830`, `:1594`).
- `env.example` names only `MOQUI_DB_*` and `MOQUI_CRYPT_PASS`, all empty.
