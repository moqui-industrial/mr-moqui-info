# Slice 8: files (DAV, SFTP, drives, the resource facade, elFinder) and SSH with the terminal

The slice was narrowed part way through, on the coordinator's instruction, to its highest-exposure parts: public
shares and the drive services' access checks, the DAV path and account checks, and SSH sign-in with what gates each
channel. Everything else is listed under "Read" and "D" as not reached. Paths are relative to
`<mr-moqui>`.

## Read

Read whole:
- Map lines 1-18, 375, 396, 448, 553, 720-743, 773-792 of the frozen copy.
- `runtime/components/base/framework/service/org/moqui/resource/FileServices.xml`: `get#DriveAccess`,
  `check#RecordPaths`, `ensure#PersonalDrive`, `create#Drive`, `update#Drive`, `archive#Drive`, `find#OwnedDrives`,
  `transfer#DriveOwner`, `export#Drive`, `upload#Resource`, `share#Resource`, `revoke#Share`, `accept#Share`,
  `decline#Share`, `get#Tags`, `extract#DriveFileText`, and the five public-share services (lines 2629-2871).
- `runtime/components/addon/mr-boss/screen/PublicShare.xml` (transitions), `ElFinderServices.xml`,
  `runtime/components/base/webroot/screen/webroot.xml` lines 244-275 (`resources`).
- `crates/moqui-dav/src/elfinder.rs` (all but its tests), `crates/moqui-dav/src/dav/xml.rs` lines 14-120,
  `crates/moqui-host/src/dav_http.rs`.
- `runtime/components/base/basic-comms/service/org/moqui/comms/FilePickerServices.xml`,
  `template/FilePickerTransitions.xml`, `template/UploadTransitions.xml`, `ClientSyncServices.upload#Chunk`.
- `runtime/components/base/framework/data/SftpDemoData.xml`, `SecurityTypeData.xml` lines 25-75 and the `SSH_*` rows.

Sampled:
- `FileServices.xml`, every other service: only the lines that call `get#DriveAccess`, `disableAuthz`, or test `..`
  (an `awk` pass over lines 586-2620). The bodies of `list#Folder`, `find#Resources`, `move#Resource`,
  `copy#Resource`, `trash#Resource`, the trash and version services, `download#Zip`, `get#Preview`,
  `clean#DriveTempFiles`, `index#DriveFiles` were not read.
- `crates/moqui-dav/src/dav/mod.rs` lines 14-330 (`serve`, `login`, the root), `dav/files.rs` lines 100-145, 255-345,
  385-760 (drives, GET, PUT, DELETE, MKCOL, MOVE and COPY).
- `crates/moqui-core/src/context/resource.rs` lines 455-560 and 1000-1100 (schemes, `write_bytes`, the `runtime` and
  `component` references).
- `crates/moqui-core/src/web/mod.rs` lines 1375-1545 (`send_resource_response`, `file_headers`).
- `crates/moqui-core/src/screen/render.rs` lines 1700-1760, 2060-2100, 2660-2720 (the session token and URL-parameter
  rules), `screen/definition.rs` lines 420-460.
- `crates/moqui-host/src/ssh/server.rs` lines 676-694, 740-830, 895-1300 (the three auth methods, `accept`,
  `subsystem_request`, `exec_request`, `shell_request`), and a `grep` of its function names and conf attributes.
- `crates/moqui-core/src/user/login.rs` lines 670-760 (`check_app_password`), `user/factor.rs` `random_string`,
  `script/host/files.rs` `make_grant` and `check_grant`.

Not reached (nothing below is claimed about these):
- DAV: `dav/pim.rs`, `dav/locks.rs`, `service.rs`, `lib.rs`, all of `crates/moqui-dav/src/pim/` (vCard, iCalendar,
  rrule, zones), CalDAV, CardDAV, scheduling and iTIP, free-busy, PROPFIND depth, LOCK limits, projected address books.
- SFTP server (`ssh/sftp_fs.rs`) and the SFTP client (`crates/moqui-core/src/sftp.rs`, host key pinning).
- SSH: the first 640 lines of `server.rs` except by `grep` (session limits, the host key, algorithms, the pre-auth
  timer), `ssh/agent.rs`, `ssh/cluster.rs`, `ssh/git.rs`, `ssh/client.rs`, the edge tunnel.
- The admin shell (`command/shell.rs`), all of `crates/moqui-host/src/term/`, `termws.rs`, `crates/moqui-tui/`
  (escape sequences from application data), `tui_remote.rs`, the login dialog's first-administrator mode,
  `TerminalServices`, the TerminalSessions screen, the `term-hold` socket.
- `service/images.rs`, `script/host/archive.rs`, `context/locate.rs` (`file:` resolution), the mr-boss Files screens.
- Map lines 375, 396, 783 (terminal), 785 (cluster channel) and 787-791 (SFTP) were read but not checked against code.

## A. Missing from the map

### A1. Public share services  [ANON]
Draft: Public shares are five services of `org.moqui.resource.FileServices`, each `authenticate="anonymous-all"`:
`check#PublicShareToken`, `open#PublicShare`, `list#PublicShare`, `download#PublicShare`, `upload#PublicShare`. mr-boss
serves them at `/s/<token>` through `PublicShare.xml` transitions `open`, `files`, `download` and `upload`. A link is a
`moqui.resource.ResourceShare` row with `isLink` `Y`, made by `share#Resource`, which needs edit level on the path. The
token is `ec.user.randomString(32)`: 32 characters of URL-safe Base64 from 32 random bytes. Only
`singleUseCodeHash(token)` is stored, in `linkTokenHash`. A token must match `^[A-Za-z0-9_-]{16,64}$`. A revoked or
expired link is not valid. A link's password is stored as a password hash and checked by `open#PublicShare`, which
returns a grant: `<expiry millis>.<HMAC-SHA256>` keyed by the link's token hash and password hash, valid 3600 seconds,
compared in constant time. `list#`, `download#` and `upload#PublicShare` ask for the grant only when the link has a
password. A path with a `..` segment is "Not found", and a link to a whole drive does not reach `.trash`.
`download#PublicShare` sends a file itself with `ec.web.sendResourceResponse`; inline is asked only for PNG, JPEG, GIF,
WebP, BMP and PDF, and a folder is zipped to `runtime://tmp/drive-zip/<16 random characters>.zip` (at most 20000
entries, depth 32). `upload#PublicShare` takes files on a folder link with `RspUpload` or `RspEdit`, and calls
`upload#Resource` with authorization off and `asInternal` true, `conflictPolicy` `keepBoth`. The only size limit in the
service is the drive's `quotaBytes`, which is empty unless set. The uploader's name (100 characters) goes into the
version note. No type or content scan is done.
Evidence: `FileServices.xml:2629` `<service verb="check" noun="PublicShareToken" authenticate="anonymous-all">`
Evidence: `FileServices.xml:1903` `linkToken = ec.user.randomString(32)`; `crates/moqui-core/src/user/factor.rs:160-166` `let mut bytes = vec![0_u8; length]; getrandom::fill(&mut bytes)... URL_SAFE.encode(bytes); text.truncate(length)`
Evidence: `FileServices.xml:2649` `if (!/^[A-Za-z0-9_-]{16,64}$/.test(String(token))) return`
Evidence: `FileServices.xml:2653` `if (share == null || share.revokedDate != null) return`
Evidence: `FileServices.xml:2698` `grant = ec.resource.makeGrant(`${row.linkTokenHash}\n${row.passwordHash || ''}`, `share:${row.shareId}`, 3600)`
Evidence: `crates/moqui-core/src/script/host/files.rs:780` `pub(crate) fn check_grant(...)` ... `.fold(0u8, |diff, (left, right)| diff | (left ^ right)) == 0`
Evidence: `FileServices.xml:2866` `fileList: fileList ?? null, file: file ?? null, conflictPolicy: 'keepBoth', asInternal: true,` ... `.disableAuthz().call()`
Evidence: `FileServices.xml:1250` `if (drive.quotaBytes != null && written.length) {`
Evidence: `runtime/components/addon/mr-boss/screen/PublicShare.xml:28` `<transition name="open" require-session-token="false">`, `:56` `<transition name="upload" require-session-token="false">`
Goes in: Files (a new "Drives and public shares" section; the token-route row `s` points to it)

### A2. Drive services and the `DriveDeviceServices` grant  [USER]
Draft: `org.moqui.resource.FileServices` serves drives (`moqui.resource.ResourceDrive`) over the resource facade. The
`DriveDeviceServices` artifact group grants `get#UserDrives`, `list#Folder`, `get#ResourceInfo`, `upload#Resource`,
`create#Folder`, `rename#Resource`, `move#Resource`, `copy#Resource` and `trash#Resource` to `ALL_USERS`,
`AUTHZT_ALWAYS`, with `inheritAuthz` `Y`. The other services are reached through an application's screens. Each service
calls `get#DriveAccess`: the owner is level 3, a current `ResourceDriveMember` row of the user or one of their groups
gives its level, and a `ResourceShare` to the user, a group or their party gives view or edit on its path and below.
Another user's access is answered only with authorization off. A path with a `..` segment is level 0. A mirror and an
archived drive are read only. On a records drive a user below manage level reaches only mapped folders of records the
visibility hook admits, and a user with `EXTERNAL_USER` reaches none. `create#Drive` refuses `mirror` storage, a
records drive and an explicit `rootLocation` unless the caller is in `ADMIN` or authorization is off.
`transfer#DriveOwner` and `find#OwnedDrives` are `allow-remote="false"` and need the owner or `DRIVE_OWNER_CHANGE`.
Evidence: `runtime/components/base/framework/data/SecurityTypeData.xml:59` `artifactName="org\.moqui\.resource\.FileServices\.(get#UserDrives|list#Folder|get#ResourceInfo|upload#Resource|create#Folder|rename#Resource|move#Resource|copy#Resource|trash#Resource)"` and `:60` `userGroupId="ALL_USERS" artifactGroupId="DriveDeviceServices"`
Evidence: `FileServices.xml:86` `if (userId && userId !== currentUserId && !authzOff) { ec.message.addError(`The drives of user ${userId} are not yours to see`); return }`
Evidence: `FileServices.xml:87` `if (path != null && String(path).split('/').includes('..')) return`
Evidence: `FileServices.xml:329` `if ((driveKindEnumId === 'RdkRecords' || rootLocation) && !isAdmin) { ec.message.addError('Only an administrator sets a drive location'); return }`
Evidence: `FileServices.xml:459` `<service verb="transfer" noun="DriveOwner" allow-remote="false">`
Goes in: Files (the same new section)

### A3. Chunked uploads  [USER]
Draft: `org.moqui.edge.ClientSyncServices.upload#Chunk` (`allow-remote="false"`, the `uploadChunk` transition that
Compose and Chat include) takes one chunk of a file of the signed-in user. `uploadId` must match
`^[A-Za-z0-9_.:-]{1,64}$`. A file is at most 25 MB. A chunk other than the last is at least
`client_upload_min_chunk_bytes` (262144). A user holds at most `client_upload_max_count` (20) unfinished uploads and
`client_upload_max_mb` (100) MB in all. Chunks are stored under `dbresource://upload/<userId>/<token>` and rows are
found by `userId` and `uploadId`.
Evidence: `runtime/components/base/framework/service/org/moqui/edge/ClientSyncServices.xml:140` `<service verb="upload" noun="Chunk" allow-remote="false">`
Evidence: same file, in that service: `const limit = Math.min(Number(maxBytes || 26214400), 26214400)`; `const maxCount = property('client_upload_max_count', 20)`; `storeLocation: `dbresource://upload/${userId}/${token}``
Goes in: Files

### A4. The drive picker  [USER]
Draft: `org.moqui.comms.FilePickerServices` (`get#PickerData`, `list#PickerFolder`, `find#PickerFiles`) lists drives,
a folder and search results for Compose and the Inbox through the `pickerData`, `pickerFolder` and `pickerSearch`
transitions (GET, `read-only`). Every read goes through `FileServices.get#UserDrives`, `list#Folder`, `find#Recent`
and `find#Resources` as the user. `pickerData` without `checkOnly` makes the user's personal drive.
Evidence: `runtime/components/base/basic-comms/service/org/moqui/comms/FilePickerServices.xml` `get#PickerData`: `ec.service.sync().name('org.moqui.resource.FileServices.get#UserDrives').parameter('includeUsage', false).call()`
Evidence: `runtime/components/base/basic-comms/template/FilePickerTransitions.xml` `<transition name="pickerFolder" method="get" read-only="true">`
Goes in: Files

### A5. DAV request handling before and after login  [ANON]
Draft: The host reads the whole request body into memory, up to `max-file`, within `webapp_body_timeout`, before
`moqui_dav::dav::serve` checks credentials. A declared `Content-Length` over the limit is 413 before the body is read.
A failed login is recorded for web protection (`Event::AuthFailure`). After login, a path segment that decodes to `.`,
`..` or holds `/` is 400. The request body is parsed as XML for every method but PUT; the reader refuses a DOCTYPE
(stated in `dav/xml.rs`' module comment; `moqui_lib::node` was not read). A drive is named by its folder name (case
ignored) or its `driveId`, from the list `FileServices.get#UserDrives` returns for the user. GET of a file sends
`Content-Type` by the file's name with `ETag`, `Accept-Ranges` and `Last-Modified`, and no `Content-Disposition`. GET of
a folder is an HTML list of escaped names. PUT calls `upload#Resource` with `conflictPolicy` `replace`. DELETE calls
`trash#Resource`. COPY and MOVE take a `Destination` under `/dav/files/<the same user>/`, else 502, and call
`copy#Resource` or `move#Resource`. File content is opened with authorization off after `get#ResourceInfo` admitted the
path.
Evidence: `crates/moqui-host/src/dav_http.rs:56-59` `let body = match read_body(&state, body, limit).await {` (before `serve` at `:89`)
Evidence: `crates/moqui-host/src/http.rs:1286` `let read = axum::body::to_bytes(body, limit.saturating_add(1));`
Evidence: `crates/moqui-host/src/dav_http.rs:90-92` `if moqui_core::web::take_auth_failure() { guard.record(client, Event::AuthFailure); }`
Evidence: `crates/moqui-dav/src/dav/mod.rs:217` `.any(|part| part == "." || part == ".." || part.contains('/'))` then `return DavResponse::status(400);`
Evidence: `crates/moqui-dav/src/dav/files.rs:460-465` `headers: vec![("Content-Type".into(), content_type), ("ETag".into(), etag), ("Accept-Ranges".into(), "bytes".into())],`
Evidence: `crates/moqui-dav/src/dav/files.rs:656` `return DavResponse::text(502, "the destination is not in your files");`
Evidence: `crates/moqui-dav/src/dav/files.rs:264` `let _authz = ec.disable_authz();` (in `open_file`)
Goes in: Files (DAV)

### A6. elFinder commands and path rules  [ADMIN]
Draft: `ElFinderServices.run#Command` implements `file`, `open`, `tree`, `parents`, `ls`, `get`, `mkdir`, `mkfile`,
`rm`, `rename`, `upload` and `put`. `resourceRoot` and `volumeId` come from the request; with no `resourceRoot` the
transition uses the `mantle.content.root` preference, else `dbresource://mantle/content`. A target is the volume id (3
characters) and the URL-safe Base64 of the path under the root. A path with a `..` segment or a segment holding `:` is
`errFileNotFound`. `rm`, `rename` and `put` refuse the root. `rm` of a folder removes everything under it. In
production (`instance_purpose` `production`) the write commands answer "Write not allowed for this resource root"
unless the root starts with `dbresource://`, `content://` or `git://`; the read commands are not restricted.
`/resources` runs the same commands for GET and POST.
Evidence: `crates/moqui-dav/src/elfinder.rs:157` `if part == ".." || part.contains(':') {`
Evidence: `crates/moqui-dav/src/elfinder.rs:781-786` `fn writes_restricted(production: bool, resource_root: &str) -> bool { production && !(resource_root.starts_with("dbresource://") || resource_root.starts_with("content://") || resource_root.starts_with("git://")) }`
Evidence: `crates/moqui-dav/src/elfinder.rs:760` `"put" => 'put: {` ... `self.put_bytes(&entry, other_text("content").as_bytes())?;`
Evidence: `runtime/components/base/webroot/screen/webroot.xml:257` `<transition name="resources" read-only="true">` and `const root = resourceRoot || ec.user.getPreference('mantle.content.root') || 'dbresource://mantle/content'`
Goes in: Files (the `/resources` row)

### A7. Resource facade schemes  [ADMIN]
Draft: `ResourceFacade::get` serves `dbresource`, `file`, `runtime`, `component`, `classpath`, `http` and `https`, and
any scheme a provider registered (`git`, and the CI artifact scheme of `moqui-git`). `content` is an error unless a
provider is installed for it. `write_bytes` writes `dbresource` rows, provider locations, and files under `file`,
`runtime` and `component`; other schemes are not writable. The facade does not reject `..`: `runtime://` and
`component://` join the given path onto their directory. Callers check paths.
Evidence: `crates/moqui-core/src/context/resource.rs:496-518` `match scheme { "content" => Err(Error::new(format!("content resource is not available: {location}"))), "http" | "https" => ..., "dbresource" => ..., "file" => ..., "runtime" => ..., "component" => ..., "classpath" => ...`
Evidence: `crates/moqui-core/src/context/resource.rs:1008` `"file" | "runtime" | "component" => {` (in `writable_path`), else `scheme {other} is not writable`
Evidence: `crates/moqui-core/src/context/resource.rs:1065-1069` `let path = if relative.is_empty() { self.runtime_dir.clone() } else { self.runtime_dir.join(relative) };`
Goes in: Files

### A8. SSH channels: what is not served, and when permissions are read  [USER]
Draft: The SSH handler implements session channels only. It has no handler for `direct-tcpip`, `tcpip-forward`, X11 or
agent forwarding. `SSH_SFTP`, `SSH_SHELL` and `SSH_GIT` are read once, when the password or key login succeeds, and
kept for the connection. A password login tries an app password first when the secret has that shape, and a login by
app password gets the same permissions as a login by account password. The `sftp` subsystem is the only subsystem. An
exec request is, in order: `cluster <topic>` for the cluster user, a git or git-lfs command, `agent-apps`, `apps`, and
otherwise one admin shell line for a user with `SSH_SHELL`. A failed login is answered after 500 ms.
Evidence: `grep -c -E 'direct_tcpip|tcpip_forward|forwarded_tcpip|channel_open_x11|agent_request|streamlocal' crates/moqui-host/src/ssh/server.rs` is 0 (russh's default for an unimplemented handler was not read)
Evidence: `crates/moqui-host/src/ssh/server.rs:686-692` `fn ssh_permissions() ... sftp: has_permission("SSH_SFTP")?, shell: has_permission("SSH_SHELL")?, git: has_permission("SSH_GIT")?`
Evidence: `crates/moqui-host/src/ssh/server.rs:757-761` `self.by_password = by_password; self.can_sftp = sftp; self.can_shell = shell; self.can_git = git;`
Evidence: `crates/moqui-host/src/ssh/server.rs:910-925` `let by_app_password = moqui_core::user::looks_like_app_password(&secret) && ... login_app_password(&username, &secret) ...` then `ssh_permissions()` and `Ok(permissions) => Ok(self.accept(user, permissions, true))`
Evidence: `crates/moqui-host/src/ssh/server.rs:1069` `let Some(username) = self.username.clone().filter(|_| name == "sftp" && !self.cluster) else { return session.channel_failure(channel); };`
Evidence: `crates/moqui-host/src/ssh/server.rs:266` `auth_rejection_time: Duration::from_millis(500),`
Goes in: SSH

## B. Stale or wrong in the map

### B1. A `content://` root for `/resources`
Map says (old line 448): "in production only `dbresource://`, `content://` and `git://` roots take writes"
Code says: `crates/moqui-core/src/context/resource.rs:498` `"content" => Err(Error::new(format!("content resource is not available: {location}"))),` and `crates/moqui-dav/src/elfinder.rs:17-19` `Any other scheme, `content://` included, is an error that names the location.` (module comment). Provider installs found by `grep`: `crates/moqui-git/src/lib.rs:108` (the CI scheme) and `:118` `install_provider("git", ...)`.
Corrected text: In production only `dbresource://` and `git://` roots take writes. The write rule also names `content://`, but a `content://` root is an error unless a component installs a provider for that scheme.

### B2. `enabled="false"` on the DAV server
Map says (old line 726): "`enabled` | true | `false` is 404 `the DAV server is off`"
Code says: `crates/moqui-dav/src/dav/mod.rs:186-201` the `/.well-known/` 301 (`:187`) and `if method == "OPTIONS" { return options(); }` (`:196`) come before `if !factory.conf_flag("dav-server", "enabled", true) { return DavResponse::text(404, "the DAV server is off"); }` (`:199`). The body is also read before any of this (`crates/moqui-host/src/dav_http.rs:56`).
Corrected text: `false` is 404 `the DAV server is off` for every method but OPTIONS; OPTIONS and the `/.well-known/` redirects still answer, and the request body is still read up to `max-file`.

### B3. What an app password opens over SSH
Map says (old line 781): "A login with `SSH_SHELL` gets the admin shell" and (old line 779) "An account that needs a second factor is refused at the SSH password step. An app password is tried first when the secret has that shape."
Code says: `crates/moqui-host/src/ssh/server.rs:910-925` an app password login is followed by `ssh_permissions()` and `self.accept(user, permissions, true)`, the same as an account password; the second-factor refusal at `:918-920` (`a second factor is required, which SSH does not take`) is reached only when no user is set, which an app password login does not cause.
Corrected text: An app password is tried first when the secret has that shape, and it logs in an account that needs a second factor. A login by app password gets the same channels as one by account password: the admin shell with `SSH_SHELL`, the SFTP root with `SSH_SFTP`, and git only with `git-password-auth`.

## C. Suspected weaknesses

### C1. `/resources` runs elFinder write commands on a GET with no session token  severity: Medium  confidence: confirmed in code
Where: `runtime/components/base/webroot/screen/webroot.xml:257`; `crates/moqui-core/src/screen/render.rs:2670`; `crates/moqui-dav/src/elfinder.rs:671,760`
Reached by: a member of `ADMIN` with a cookie session who follows a link on another site to `GET /resources?resourceRoot=...&cmd=rm&targets[]=<hash>` (or `cmd=put&target=<hash>&content=...`, `mkdir`, `mkfile`, `rename`).
What happens: The transition is `read-only`, so URL parameters are accepted, and the session token is checked only for POST, PUT, PATCH and DELETE. The session cookie is `SameSite=Lax`, which a top-level cross-site GET carries. A target hash is the volume id and the Base64 of a path, so it is computed, not guessed. `rm` of a folder deletes everything under it; in production this covers `dbresource://` (the drives live under `dbresource://drive`) and `git://` roots, and on a non-production instance also `file:`, `runtime://` and `component://`, where `put` writes code.
Evidence: `webroot.xml:257` `<transition name="resources" read-only="true">`; `render.rs:2667-2672` `if !matches!(job.method.to_ascii_lowercase().as_str(), "post" | "put" | "patch" | "delete") { return Ok(false); }` (in `csrf_rejected`); `render.rs:2076` `if transition.read_only || !runs_actions(transition) { return None; }` (in `insecure_transition`); `crates/moqui-core/src/user/session.rs:3002` `"; HttpOnly; SameSite=Lax; Path=/"`; `elfinder.rs:671` `"rm" => 'rm: {` and `:760` `"put" => 'put: {`.
Not confirmed: Not tried against a server. No `Sec-Fetch-Site` check was found by `grep -i 'sec-fetch'` in `crates/moqui-core/src` and `crates/moqui-host/src`; the web protection layer in front of the screen dispatch was not read.
Suggested fix: Refuse the write commands (`mkdir`, `mkfile`, `rm`, `rename`, `upload`, `put`) unless the request is a POST that carried the session token, or split them into a transition that is not `read-only`.

### C2. An app password opens the admin shell and the SFTP root over SSH, past the second factor  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-host/src/ssh/server.rs:905-925`, `:746-763`
Reached by: anyone holding an app password of a user with `SSH_SHELL` (seeded on `ADMIN_ADV`) or `SSH_SFTP` (seeded on `ADMIN`), over the SSH listener.
What happens: `auth_password` tries the secret as an app password and, on success, reads the user's SSH permissions and accepts the login exactly as for the account password. An app password is described as a device credential for CalDAV, CardDAV, WebDAV and SFTP to the drives, has no scope field, and is not subject to the second factor. So a secret stored in a sync client opens `moqui>` (`service`, `entity`, `js`) and the `sftp-root` for an account whose own password SSH refuses because it needs a second factor.
Evidence: `server.rs:910-913` `let by_app_password = moqui_core::user::looks_like_app_password(&secret) && moqui_core::user::with_client_ip(&client_ip, || { moqui_core::user::login_app_password(&username, &secret) }).is_ok();`; `:921` `ssh_permissions()`; `:925` `Ok(permissions) => Ok(self.accept(user, permissions, true)),`; `:760` `self.can_shell = shell;`; `runtime/components/base/framework/entity/SecurityEntities.xml:449-451` `A password for one device or app of a user: the CalDAV, CardDAV and WebDAV servers and the SFTP drives take it ... so an account with a second factor can sync`.
Not confirmed: `command/shell.rs` was not read, so a second check inside the shell (beyond the Tools-app authorization the map names) is not ruled out. Whether `login_app_password` applies the account's `ipAllowed` and lockout was not traced.
Suggested fix: Record on the connection that the login was by app password and give such a login the drives SFTP backend only (no admin shell, no `sftp-root`, no `agent-apps`); or give `UserAppPassword` a scope and check it per channel.

### C3. DAV sends a user's HTML or SVG file inline from the application's origin  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-dav/src/dav/files.rs:415-490`
Reached by: a user whose browser holds Basic credentials for `/dav` (the folder listing page exists "for a browser that opens a DAV address") and who opens a file another member put in a shared drive, at `/dav/files/<user>/<drive>/<name>.html`.
What happens: The file is sent with the content type of its name and no `Content-Disposition`, `X-Content-Type-Options` or `Content-Security-Policy: sandbox`. The screen download path applies all three to a user's file (`file_headers`), and sends active types as attachments; the DAV path does not share that rule. Script in the file runs in the application's origin, where the same browser's session cookie applies.
Evidence: `files.rs:460-465` `headers: vec![("Content-Type".into(), content_type), ("ETag".into(), etag), ("Accept-Ranges".into(), "bytes".into())],`; compare `crates/moqui-core/src/web/mod.rs:1533-1536` `headers.push(("X-Content-Type-Options".to_string(), "nosniff".to_string())); if inline && content_type != "application/pdf" { headers.push(("Content-Security-Policy".to_string(), "sandbox".to_string())); }`; `grep -i 'nosniff|content-security-policy'` over `dav_http.rs` and `crates/moqui-dav/src/dav/*.rs` finds nothing.
Not confirmed: Whether a header layer in `http.rs` adds headers to host routes (the grep there found none). CalDAV and CardDAV GET were not read.
Suggested fix: Send DAV file content with `Content-Disposition: attachment` for active types, and `nosniff` plus `Content-Security-Policy: sandbox` on every file, by reusing `user_file_inline` and `file_headers`.

### C4. DAV buffers up to 256 MiB per request before it checks credentials  severity: Medium  confidence: likely
Where: `crates/moqui-host/src/dav_http.rs:47-59,79`; `crates/moqui-host/src/http.rs:1286`
Reached by: anyone who can reach the HTTP listener, with any method on `/dav/...` or `/.well-known/caldav` and a large body.
What happens: The handler reads the body whole into memory up to `max-file` (256 MiB), copies it into the `DavRequest` (`body.to_vec()`), and only then calls `serve`, which checks `enabled` and the login. A PUT clones it again into the uploaded file. A few concurrent anonymous requests hold gigabytes; `enabled="false"` does not stop the read.
Evidence: `dav_http.rs:56` `let body = match read_body(&state, body, limit).await {`; `:79` `body: body.to_vec(),`; `http.rs:1286` `let read = axum::body::to_bytes(body, limit.saturating_add(1));`; `crates/moqui-dav/src/dav/files.rs:561` `UploadedFile::in_memory("file", &name, &content_type, context.request.body.clone())`.
Not confirmed: The web protection's per-address connection and rate limits, and the admission queue, were not read; they may bound the number of such requests.
Suggested fix: Check `enabled` and the credentials from the headers before reading the body, cap the body of methods other than PUT at a small size, and spool a PUT to disk.

### C5. No attempt limit on a public link's password  severity: Low  confidence: to check
Where: `runtime/components/base/framework/service/org/moqui/resource/FileServices.xml:2669-2702`
Reached by: an anonymous visitor who holds a link's URL, through `/s/<token>/open`.
What happens: `open#PublicShare` checks the password with an argon2 comparison on every call and keeps no count of failures; a wrong password adds an error and nothing else. A holder of the link can guess passwords at the server's speed, and each guess costs the server an argon2 computation.
Evidence: `FileServices.xml:2692-2694` `if (!password || !ec.user.passwordsMatch(String(password), row.passwordHash, 'argon2')) { if (password) ec.message.addError(ec.l10n.localize('The password is not right')); return }`.
Not confirmed: A rate limit on token routes or on anonymous transitions. `grep -i 'rate|limit|tarpit|lockout|attempt'` in `crates/moqui-core/src/screen/token_route.rs` finds none; the web guard's path rules were not read.
Suggested fix: Count failed openings per share and per address, and refuse for a time after a few.

### C6. Anonymous file drop has no size, count or type limit of its own  severity: Low  confidence: likely
Where: `FileServices.xml:2834-2870`, `:1250`
Reached by: an anonymous visitor with an `RspUpload` or `RspEdit` link, through `/s/<token>/upload`.
What happens: `upload#PublicShare` passes the files to `upload#Resource` with authorization off. The only bound is the drive's `quotaBytes`, which is null unless an owner sets it, so uploads are limited only by the request body limit, per request, with no limit on the number of requests. A file's own name may hold folders, so an upload-only link writes into new subfolders, and on a whole-drive link a name starting `.trash/` is not refused (only the `path` parameter is checked). Nothing scans the content.
Evidence: `:2860` `if (relative && row.permissionEnumId === 'RspUpload') { ... 'Not found' ...}` checks `path` only; `:1216-1217` `const given = relativePathList && relativePathList[index] ? relativePathList[index] : (upload && (upload.fileName || upload.name)); const relative = clean(given)`; `:1250` `if (drive.quotaBytes != null && written.length) {`.
Not confirmed: The multipart size limit of the screen path and how an uploaded file's `fileName` is cleaned by the multipart reader (it may already strip folders).
Suggested fix: Give link uploads a per-request and per-link byte and file cap, require a quota on a drive before it takes an upload link, and use only the last segment of an anonymous file name.

### C7. Three `FileServices` parameters name a server path and are not checked in the service  severity: Low  confidence: confirmed in code
Where: `FileServices.xml:307,341`; `:680-681,695-696,719`
Reached by: today only a caller authorized for `FileServices.create#Drive` or `export#Drive` directly (an administrator's tools); the mr-boss wrappers (`DriveServices.create#SharedDrive`, `DriveSettings.xml:62,74`) do not pass these parameters.
What happens: `create#Drive` refuses an explicit `rootLocation` to a non-administrator but takes `localPath` from anyone and stores it on the `GitRepository` row, where an absolute path or one with `..` is used as given. `export#Drive` writes a zip to any `targetLocation`, and passes `targetPath` to `GitServices.export#GitRepository`, for any drive manager. The check lives in the wrapper's parameter list, not in the service, so any new caller that forwards its parameters exposes a path write and a drive over any bare repository on disk.
Evidence: `:329` `if ((driveKindEnumId === 'RdkRecords' || rootLocation) && !isAdmin) {` (no `localPath`); `:341` `repo.setFields({repositoryId: repositoryId, description: driveName, branch: branch || 'main', localPath: localPath || null,`; `crates/moqui-git/src/lib.rs:475-479` `Some(path) if Path::new(&path).is_absolute() => PathBuf::from(path), Some(path) => self.inner.runtime_dir.join(path),`; `:719` `exportLocation = targetLocation || `runtime://tmp/drive-export/${driveId}-${Date.now()}.zip``; compare `crates/moqui-git/src/service/review.rs:86-87` `if local_path.is_some() && !authz_disabled() { add_error("localPath is given only with authorization disabled");`.
Not confirmed: Whether `GitServices.init#GitRepository` or `export#GitRepository` checks the path itself (not read).
Suggested fix: In `create#Drive` and `export#Drive`, take `localPath`, `targetPath` and `targetLocation` only from `ADMIN` or with authorization off, as `rootLocation` is.

### C8. `/resources` lets `ADMIN` read any file the server's user can read, in production too  severity: Medium  confidence: to check
Where: `webroot.xml:257-272`; `crates/moqui-dav/src/elfinder.rs:756-759`
Reached by: a member of `ADMIN`, `GET /resources?resourceRoot=file:/<dir>&cmd=get&target=<hash>` or `cmd=file`.
What happens: `resourceRoot` is a request parameter and the production rule restricts write commands only. With a `file:` or `runtime://` root, `get` and `file` return file content, which includes `runtime/.env` (the host key, cluster and encryption keys, database passwords). The map treats conf editing as needing the sealed `CONF_EDIT` because the conf is that sensitive; this route gives `ADMIN` the secrets without it.
Evidence: `webroot.xml:258` `<parameter name="resourceRoot"/>`; `elfinder.rs:756-759` `"get" => { let entry = self.entry(&location)?; response.insert("content".to_string(), Value::string(self.read_text(&entry)?)); }` with no `write_refused` call; `elfinder.rs:781` `writes_restricted` is the only production rule.
Not confirmed: `context/locate.rs` `file_path` was not read, so whether a `file:` location may be absolute or leave the runtime directory is not confirmed. The map already says the route "reads and writes the `resourceRoot` it is given (`component://`, `file:` included)".
Suggested fix: In production accept only `dbresource://` and `git://` roots for every command, or require a sealed permission for `file:`, `runtime://` and `component://` roots.

### C9. `PublicShare.xml` `open` and `upload` name no method  severity: Info  confidence: confirmed in code
Where: `runtime/components/addon/mr-boss/screen/PublicShare.xml:28,56`
Reached by: an anonymous visitor.
What happens: Both transitions have `require-session-token="false"` and no `method="post"`. The visitor has no session, so the token is not what protects them; the link token and the grant are. A GET with `?password=` would put the password in a logged URL, but the framework's rule for a transition with actions that is not `read-only` refuses URL parameters.
Evidence: `PublicShare.xml:28` `<transition name="open" require-session-token="false">`; `crates/moqui-core/src/screen/render.rs:2091-2095` `if query || !inline_parameters.is_empty() { return Some("Cannot run screen transition with actions with URL parameters; ...") }`.
Not confirmed: Whether the token-route dispatch (`token_route.rs`) runs `insecure_transition`; not traced.
Suggested fix: Add `method="post"` to both so the rule is stated on the transition.

### C10. A link or share stays valid after its maker loses access  severity: Info  confidence: confirmed in code
Where: `FileServices.xml:2649-2655`
Reached by: a former member or former owner of a drive, through a link they made earlier.
What happens: `check#PublicShareToken` tests only `revokedDate` and `expireDate`. Nothing ends a link when `remove#DriveMember` or `transfer#DriveOwner` takes away the access of `createdByUserId` (`transfer#DriveOwner` ends only the new owner's member row). The map says "the former owner keeps no access of their own"; a link the former owner made still serves the files.
Evidence: `:2653-2654` `if (share == null || share.revokedDate != null) return` / `if (share.expireDate != null && toMillis(share.expireDate) <= Number(ec.user.nowTimestamp)) return`.
Not confirmed: `remove#DriveMember` was not read; it may revoke the member's shares.
Suggested fix: On member removal and owner transfer, revoke the shares that user made on the drive, or list them for the manager.

### C11. SSH permissions are fixed for the life of a connection  severity: Info  confidence: confirmed in code
Where: `crates/moqui-host/src/ssh/server.rs:746-763`, `:1073`, `:1196`
Reached by: a user whose `SSH_SHELL`, `SSH_SFTP` or `SSH_GIT` is taken away while a connection is open.
What happens: The three flags are read at login and stored on the connection; a later `subsystem_request`, `exec_request` or `shell_request` reads the stored flags. A revoked permission keeps working on an open connection until it ends.
Evidence: `:760` `self.can_shell = shell;`; `:1073` `let backend = if self.can_sftp {`; `:1196` `let (Some(username), true) = (self.username.clone(), self.can_shell) else {`.
Not confirmed: Whether an account being disabled or its sessions revoked closes its SSH connections (the first 640 lines of `server.rs` and `shell.rs` were not read).
Suggested fix: Re-read the permission when a channel request arrives.

## D. Not settled

- `DriveDeviceServices` is `AUTHZT_ALWAYS` with `inheritAuthz` `Y` for `ALL_USERS`. Inside those services the nested
  calls (`get#DriveAccess`, `check#RecordPaths`, `ChatServices.check#RecordVisible`, and the application's
  `STRT_RECORD_VISIBLE_SERVICE` hook) and entity finds run under the inherited grant. Whether the hook's finds then
  lose entity filters the user's own application grant would carry was not traced. Stopped at
  `FileServices.xml:215` (the call to `check#RecordVisible`).
- Seed "demo `sftp_user` with an empty password": in `SftpDemoData.xml:25-26` it is a `SystemMessageRemote`
  (`sendUrl="localhost:22" username="sftp_user" password=""`), the outbound client's remote, in a `type="demo"` file
  with its poll job `paused="Y"`. No `UserAccount` named `sftp_user` was found by `grep` in `runtime/components`
  (the other hits are Mantle `SystemMessageRemote` rows). It is not a server account as far as the data shows.
- Whether `login_app_password` counts toward lockout, checks `ipAllowed`, or a disabled account: stopped at
  `crates/moqui-core/src/user/login.rs:721` (`recorded_login`).
- Whether token routes are rate limited (C5, C6): `token_route.rs` was only searched.
- `file:` resolution (`context/locate.rs`), needed for C8.
- russh's behavior for the forwarding requests the handler does not implement (A8): the crate was not read.
- Everything in the "Not reached" list under Read, notably: SFTP path handling and the SFTP client's host key
  pinning; CalDAV scheduling (can a user make the server send invitations to arbitrary addresses), free-busy, PROPFIND
  depth, LOCK limits, vCard and iCalendar parser limits; the admin shell's `js` executor and audit; the terminal
  (`/termws`, kept sessions, `term-hold` socket path and mode, host sessions); terminal escape sequences from record
  data (OSC 52, titles, hyperlinks); `moqui tui --server` and the first-administrator dialog; image decoding limits;
  the script tar extractor; `get#Preview` and `clean#DriveTempFiles`; the bodies of `move#`, `copy#`, `trash#Resource`.

## E. For other slices

- Screens/CSRF: the session token is checked only for POST, PUT, PATCH and DELETE (`render.rs:2670`), so every `read-only="true"` transition whose actions write is reachable by a cross-site GET; `/resources` is one, others were not searched.
- Authentication: `UserAppPassword` has no scope; A2A, the LLM gateway, DAV and SSH each accept it (map lines 647, 659, 728, 779). See C2.
- Wiki: `WikiServices.xml:789, 861, 991` take a `localPath` parameter for a `GitRepository`; the guard was not read (same pattern as C7).
- Git: `GitServices.export#GitRepository` `targetPath` (`GitServices.xml:169`, "Relative to the runtime directory unless absolute") is reached from `FileServices.export#Drive` by a drive manager; its own check was not read.
- Token routes: no rate or attempt limit was found in `token_route.rs` by search; `open#PublicShare` relies on one for its password.
- Web protection: whether the per-address limits bound the pre-login 256 MiB body read on `/dav` (C4).
- Tools: `Tools/Data/Snapshots.xml:39`, `Grid.xml:164-170` and `Export.xml:80-89` build `runtime://` locations from request input; each has a segment or prefix check (read, looked sound).
- `ClientSyncServices.upload#Chunk` names its store with `Math.random()` (`storeLocation` token); rows are found by `userId` and `uploadId`, so it is not a capability, but `clean#ClientRequests` and `clean#ClientUploads` are `authenticate="anonymous-all"` and were not read.
