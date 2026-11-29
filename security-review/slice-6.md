# Slice 6: git hosting and pipelines (the framework layer)

Paths are relative to the repository root. `GitServices.xml`, `GitReviewServices.xml`, `GitRestServices.xml` and
`GitCiServices.xml` are in `runtime/components/base/framework/service/org/moqui/git/`. Nothing was run; every item is
from reading code.

## Read

The slice was read by me and by three sub-reviews I started (pack and storage; the service layer and REST; outbound).
Their items were merged here; the ones I rate High or Medium I re-read at the quoted lines.

- **Whole, by me:** `crates/moqui-host/src/git_http.rs`, `git_bridge.rs`, `ci_run.rs`, `ssh/git.rs`;
  `crates/moqui-git/src/server/mod.rs`, `server/lfs.rs`, `server/job_fetch.rs`, `server/smart_http.rs`;
  `ci/mod.rs`, `ci/builtin.rs`, `ci/builtin-component.sh`, `ci/token.rs`, `ci/trust.rs`, `ci/runner_http.rs`,
  `ci/driver/mod.rs`, `ci/driver/docker.rs`, `ci/runner/archive.rs`; the `ssh-server`, `git-server` and `git-ci`
  elements of `MoquiDefaultConf.xml`; `Git.gitecas.xml`, `GitCi.secas.xml`; the run services of
  `org/moqui/dev/InstanceServices.xml`.
- **Most, by me:** `ci/engine.rs` (36-680), `ci/queue.rs` (40-300, 455-620), `ci/service/mod.rs` (113-222, 316-492,
  660-1238), `ci/service/pools.rs` (114-208), `ci/service/secrets.rs` (44-76, 160-232), `ci/deploy.rs` (640-826),
  `ci/log.rs` (15-290), `ci/artifact.rs` (15-330), `ci/registered.rs` (196-322), `ci/runner/mod.rs` (265-350,
  458-530), `ci/runner/http.rs` (158-212), `server/upload.rs` (request parsing, 100-128, 200-250, 404-470, 536-690),
  `browse.rs` (100-200), the webhook, job and merge request services written in XML (`GitServices.xml` 468-505,
  1087-1275; `GitReviewServices.xml` 594-636, 879-1000).
- **Whole, by the sub-reviews:** `server/pack_in.rs`, `server/receive.rs`, `server/push.rs`, `server/pktline.rs`,
  `server/path.rs`, `server/plan.rs`, `server/review.rs`, `delta.rs`, `storage.rs`, `fs.rs`, `checkout.rs`,
  `mirror.rs`, `service/mirror.rs`, `fetch_refs.rs`, `hosting.rs`, `browse.rs`, `service/{mod,rest,repository,commit,
  review,hosting}.rs`, `crates/moqui-lib/src/net.rs`, the three git service XML files, the git and hosting resources
  of `runtime/components/base/tools/service/moqui.rest.xml` (266-357).
- **Sampled:** `lib.rs`, `db.rs`, `store.rs`, `fork.rs`, `archive.rs`, `blame.rs`, `shared.rs`, `rules.rs`,
  `gc/local.rs`, `lfs_files.rs`, `reach.rs`, `ci/file.rs`, `ci/plan.rs`, `ci/status.rs`, `ci/location.rs`,
  `ci/attest.rs`, `crates/moqui-host/src/guard.rs` (the CI token parts), `ssh/server.rs` (the git dispatch),
  `ssh/client.rs`, `crates/moqui-lib/src/http.rs`, gix-pack 0.77.0 (`alloc_limit_bytes`, `decode_header`),
  `docs/interfaces/Pipelines.md` (registered runners, `moqui ci-run`), `docs/interfaces/Git-Hosting.md` (758-892).
- **Not reached:** `gc.rs`, `lease.rs`, `events.rs` (the gitECA dispatch), `merge.rs`, `diff.rs`, `revwalk.rs`,
  `ops.rs`, `index.rs`, `file_commit.rs`, `server/pack_out.rs`, `ci/service/deploys.rs`, `ci/file.rs` (the parser
  body), `ci/junit.rs` (the parser body), `GitCiServices.xml` (definitions only grepped for `authenticate`), the gix
  transports (redirects, `ssh` and `file` URLs), `moqui_core::user::internal_login_user`, the web protection path
  checks for git at a page URL (old line 688), the two imported-merge-request sentences of old line 694, most of
  `docs/interfaces/Git-Hosting.md`.

## A. Missing from the map

### A1. The Git LFS endpoint and its token  [ANON]
Draft: Git LFS is `/git/<path>.git/info/lfs/` on the git pool: `POST objects/batch`, `GET` and `PUT objects/<oid>`, `POST verify`, and the locks API (`locks`, `locks/verify`, `locks/<id>/unlock`). A JSON body is at most 1 MiB, a batch at most 1000 objects, an object at most `git-server` `lfs-max-object-size`. A repository has an object only once it was uploaded to it (`GitLfsObject`), so an oid does not reach another repository's file. An action of a batch answered to a signed-in user carries `Authorization: MoquiLfs v1.<payload>.<signature>`: the username, the repository id, the operation, an expiry and a nonce, signed with HMAC-SHA256 under `git_lfs_token_key` (`git-server` `lfs-token-key`), read also under `git_lfs_token_key_previous`. A batch token lasts 15 minutes. `git-lfs-authenticate` over SSH answers one for 60 minutes. A key that is empty or ends in `CHANGEME` issues and accepts none. A request with a token logs the token's user in with no password or second factor, must name the token's repository, and is authorized again as that user: view to read, a push right and an upload token to write. A request with no credentials reads a repository anyone may view and gets actions with no token. The upload body is read only after the write check.
Evidence:
- `crates/moqui-git/src/server/lfs.rs:52-55` `const MAX_JSON: u64 = 1024 * 1024;` `const MAX_BATCH: usize = 1000;` `const BATCH_TOKEN_SECONDS: i64 = 15 * 60;` `const SSH_TOKEN_SECONDS: i64 = 60 * 60;`
- `lfs.rs:196` `Some(key).filter(|key| !key.is_empty() && !key.ends_with("CHANGEME"))`
- `lfs.rs:231` `Ok(format!("MoquiLfs v1.{encoded}.{signature}"))`; `lfs.rs:266` `mac.verify_slice(&signature).is_ok()`
- `lfs.rs:394` `if path::resolve(&request.repository).as_deref() != Some(token.repository.as_str()) {`
- `lfs.rs:399` `moqui_core::user::internal_login_user(&token.username)`
- `lfs.rs:485` `if self.token == Some(Operation::Download) {`; `lfs.rs:491` `if !may_push(&self.repository) {`
- `lfs.rs:1019` `let header = issue(username, id, operation, SSH_TOKEN_SECONDS)?;`
Goes in: Git.

### A2. A drive's members as git authorization  [USER]
Draft: When `AT_GIT_REPOSITORY` gives a signed-in user no right on a repository, the git server and the git services ask the drive that holds it (`ResourceDrive.repositoryId`): `org.moqui.resource.FileServices.get#DriveAccess` is called with authorization disabled. Level 1 is view, level 2 with `canWrite` is create and update, level 3 with `canWrite` is delete. The answer is kept in the execution context by user and repository. A push for review (`refs/for/`) is by the repository's own rights only.
Evidence:
- `crates/moqui-git/src/server/mod.rs:585` `if moqui_core::user::authorize_own(GIT_ARTIFACT_TYPE, id, action).is_ok() {`
- `server/mod.rs:629` `.eq("repositoryId", Value::string(id))` (on `moqui.resource.ResourceDrive`); `:647` `"org.moqui.resource.FileServices.get#DriveAccess",`
- `server/mod.rs:607-609` `"view" => level >= 1,` `"create" | "update" => level >= 2 && can_write,` `"delete" => level >= 3 && can_write,`
Goes in: Git (the authorization paragraph, old line 692).

### A3. How a pushed pack is read and what bounds it  [USER]
Draft: A pushed pack is indexed by gix-pack into a quarantine directory: `objects/incoming-<pid>-<n>` of a repository on disk, `runtime/tmp/git-<repositoryId>-incoming-<pid>-<n>` for a `db` one. The pack's checksum and entries are verified and each object is hashed. One object and one delta result are held to `git-server` `max-object-size` (512 MiB). The indexer runs on `pack-threads` threads (all cores when empty). Each pushed commit, tree and tag is parsed, and every object one names must be in the pack or readable in the store. Tree entry names, modes and `.gitmodules` are not checked, and blobs are not read. There is no limit on the object count or the delta chain depth. `max-push-size` and `max-request` are applied by the HTTP route only, to the body as sent, before `Content-Encoding: gzip` is undone; git over SSH applies neither. `idle-timeout` bounds a stalled HTTP body and a client that stops reading; a silent SSH client ends with the SSH connection's 600 second inactivity timeout. A job token's fetch request is at most 1 MiB after gzip is undone. An accepted pack is renamed into `objects/pack` or stored row by row (`db`), where an object over `db-large-object` is inflated into a content blob. A refused push removes its quarantine directory.
Evidence:
- `crates/moqui-git/src/server/pack_in.rs:167` `iteration_mode: gix::odb::pack::data::input::Mode::Verify,`; `:169` `alloc_limit_bytes: max_object,`; `:166` `thread_limit: threads,`
- `crates/moqui-git/src/server/mod.rs:301` `Some(positive_setting("max-object-size").unwrap_or(512 * 1024 * 1024))`
- `pack_in.rs:249` `if self.bases.contains(id) || self.kind_in_pack(id)? == Some(Kind::Blob) { continue; }`
- `crates/moqui-host/src/git_http.rs:223-224` `(false, GitService::UploadPack) => size_setting(&state, "max-request", DEFAULT_MAX_REQUEST),` `(false, GitService::ReceivePack) => size_setting(&state, "max-push-size", DEFAULT_MAX_PUSH),`
- `crates/moqui-host/src/ssh/git.rs:82` `match reader.read(&mut buf).await {` (no count, no timeout); `crates/moqui-host/src/ssh/server.rs:71` `pub(super) const IDLE: Duration = Duration::from_secs(600);`
- `crates/moqui-git/src/server/job_fetch.rs:212` `body.take(MAX_REQUEST + 1).read_to_end(&mut bytes).map_err(io_error)?;`
- `crates/moqui-git/src/db.rs:822-825` `Incoming::Zlib { id, kind, size, data } if size > self.large_object => { … std::io::copy(&mut decoder, &mut writer)`
- `pack_in.rs:120` `std::fs::remove_dir_all(&self.dir)` (in `Drop`)
Goes in: Git.

### A4. No hook file and no git binary on the server; the gix fetches  [ADMIN]
Draft: The git server runs no hook file and no `git` binary: a hook is a gitECA rule. `Command::new` in `crates/moqui-git` is only in `ci/runner/` (the runner's side). A `GitRepository` of `repositoryKind` `remote` is fetched from its `remoteUrl` by `fetch#GitRepository`, by `init#GitRepository`, and by the `fetch_AllGitRepositories_frequent` job every five minutes. `import#GitRepository` copies a branch into a `db` repository from `source`: `git://<otherRepositoryId>`, a directory on the server, or a URL; `remoteUrl` when `source` is empty. A component deploy's `GitProvider::fetch_branch` fetches a URL too. These three fetch through gitoxide's client (`crates/moqui-git/src/fs.rs` `fetch`), not through the smart HTTP client of the push mirrors: no scheme check, no internal-address rule, no `webhook-private-network` test, no size or time limit and no `outbound-check-service` call is in this path. `GitRepository.username` and `accessToken` (encrypted) are given to gix's credential callback, which answers every request for a credential without looking at the host. The service description says a `file` or `ssh` URL runs the system `git` and `ssh`. The framework's callers gate `remote` on the `ADMIN` group (`WikiServices.make#WikiSpaceStorage`, `FileServices` drive creation with storage `mirror`). The pre events of source `fetch` and `import` run before a branch or tag moves.
Evidence:
- `crates/moqui-git/src/fs.rs:297-302` `repo.remote_at(url) … remote.connect(gix::remote::Direction::Fetch)`
- `fs.rs:310` `connection.with_credentials(move |action| match action { gix::credentials::helper::Action::Get(context) => { Ok(token.clone().map(…`
- `crates/moqui-git/src/lib.rs:1138`, `:1518` and `crates/moqui-git/src/checkout.rs:77`: the three `fs::fetch(` call sites
- `lib.rs:1484` `let (from, branch): (Box<dyn GitStore>, String) = if let Some(other) = source.strip_prefix("git://") {`; `:1495` `} else if Path::new(&source).is_dir() {`
- `GitServices.xml:181-183` `git://otherRepositoryId, a repository directory (bare or not), or a URL to fetch (HTTPS; file and ssh run the system git and ssh)` (a description; gix not traced)
- `runtime/components/base/framework/data/MoquiSetupData.xml:125` `serviceName="org.moqui.git.GitServices.fetch#AllGitRepositories" cronExpression="0 0/5 * * * ?"`
- `Cargo.toml:310` `"blocking-network-client", "blocking-http-transport-reqwest-rust-tls",`
- process spawning: `grep Command::new` over `crates/moqui-git/src` (non-test) hits only `ci/runner/http.rs:180` and `ci/runner/mod.rs:222,235,298,332`
Goes in: Git (the outbound paragraph, after "A `remote` repository is a read-only mirror").

### A5. Where a repository is on disk  [ADMIN]
Draft: A `local` or `remote` repository's directory is `GitRepository.localPath` (as written when absolute, else under the runtime directory, `..` not removed), else `runtime/git/<repositoryId>`. The framework has no service that creates a `GitRepository` row except `fork#GitRepository`; an application or the System screens write the row. `export#GitRepository` writes a bare repository at `targetPath` (absolute, or under the runtime directory), and opens the repository already there when the directory has a `HEAD`.
Evidence:
- `crates/moqui-git/src/lib.rs:476-480` `Some(path) if Path::new(&path).is_absolute() => PathBuf::from(path), Some(path) => self.inner.runtime_dir.join(path), None => self.inner.runtime_dir.join("git").join(repository_id),`
- `lib.rs:1434-1437` `Some(target) if Path::new(target).is_absolute() => PathBuf::from(target), Some(target) => self.inner.runtime_dir.join(target),`
- `crates/moqui-git/src/fs.rs:54` `if path.join("HEAD").is_file() { return Self::open(path); }`
Goes in: Git.

### A6. The older push mirror (`push#GitMirror`)  [ADMIN]
Draft: A repository with `pushMirrorRemoteId` is pushed over SSH to the `SystemMessageRemote` it names (`sendUrl`, `username`, `privateKey` and `publicKey` or `password`, `sshHostKeyFingerprint`) by the framework's post-receive rule, async, after each push, fetch, import or write, and by `push#GitMirror`. `pushMirrorRefs` maps any local ref (`from:to`, a trailing `*`); empty is every branch and tag. The local refs offered to the map are all of `refs/`. Without `sshHostKeyFingerprint` the host key is trusted on first use and recorded in `runtime/conf/ssh_known_hosts`. No internal-address rule applies. `outbound-check-service` is asked (`push-mirror`). The service checks no right; the fields are set from the tools screen `System/Resource/GitRepositoryDetail`.
Evidence:
- `crates/moqui-git/src/lib.rs:1315` `let maps = server::push::parse_ref_maps(ref_maps)?;`; `:1333` `let local = repo.store.list_refs("refs/")?;`
- `lib.rs:1331` `SftpClient::for_remote(&remote, &url.host, &username)?`; `:1277` `outbound_allowed(repository_id, Outbound::PushMirror, "")`
- `crates/moqui-host/src/ssh/client.rs:122` `Ok(false) => { russh::keys::known_hosts::learn_known_hosts_path(&self.host, self.port, key, known_hosts)`
- `runtime/components/base/framework/service/Git.gitecas.xml:37` `<service-call name="org.moqui.git.GitServices.push#GitMirror" in-map="{repositoryId:repositoryId}" async="true"/>`
- `crates/moqui-git/src/service/mod.rs:189` `provider_and_id(parameters, true)` then `provider.push_mirror(&id)`
Goes in: Git (the outbound paragraph, old line 694).

### A7. Webhooks  [USER]
Draft: `store#GitWebhook`, `delete#GitWebhook`, `find#GitWebhooks`, `find#GitWebhookDeliveries` and `test#GitWebhook` need the delete right on the repository. A webhook URL is `http://` or `https://`; plain `http` to a public address is accepted, and a user or password in the URL is not refused. The address is checked when a delivery is sent, not when the webhook is stored. The `secret` is the caller's text with no minimum length, stored encrypted, kept when left empty on an update (a changed URL too), and answered only as `hasSecret`. A delivery is a `SystemMessage` of type `GitWebhook`, POSTed by `send#GitWebhookDelivery` with `X-Moqui-Event`, `X-Moqui-Delivery`, the trace headers and, with a secret, `X-Hub-Signature-256` and `X-Moqui-Signature-256` (`sha256=` HMAC-SHA256 of the body). The client denies internal addresses unless `webhook-private-network="true"`: loopback, RFC 1918, link-local, 100.64.0.0/10, 0.0.0.0/8, multicast, 240.0.0.0/4, IPv6 unique-local and link-local, IPv4-mapped and NAT64 forms; the check is in the resolver, on the addresses connected to. It follows no redirect, times out at 10 seconds and reads at most 64 KiB of the answer, which is not stored. The delivery log gives a maintainer the body sent, the HTTP status and each attempt's error text. A push body carries the last 20 commits (id, message, author and committer name and e-mail) and the pusher's user id and username. Nothing is sent of a hidden merge request. `retry#GitWebhookDeliveries` (`authenticate="anonymous-all"`, the job each minute, 200 pending a run) retries after 1, 2, 4 ... minutes and gives up after 8 failures. `outbound-check-service` is asked when a delivery is queued, not when it is sent or retried, and not for a ping. `queue#GitWebhookPush` and `send#GitWebhookDelivery` check no right; no REST resource names them.
Evidence:
- `GitServices.xml:1121` `if (!access.canDelete) { ec.message.addError(…`; `:1123` `if (!/^https?:\/\/[^\s/]+/.test(target))`; `:1130` `if (secret) fields.secret = secret`; `:1097-1098` `… url: hook.url, … hasSecret: !!hook.secret`; `:1204` `httpStatus: message.remoteMessageId, messageText: message.messageText, errorList: errors`; `:1240` `<service verb="retry" noun="GitWebhookDeliveries" authenticate="anonymous-all">`; `:1252` `.limit(200)`
- `runtime/components/base/framework/entity/ResourceEntities.xml:306` `<field name="secret" type="text-medium" encrypt="true"/>`
- `crates/moqui-git/src/service/hosting.rs:53` `const WEBHOOK_TIMEOUT … from_secs(10)`; `:1670` `if !(url.starts_with("https://") || url.starts_with("http://"))`; `:1679-1684` `RestClient::new().deny_internal_addresses(!private).timeout(WEBHOOK_TIMEOUT).max_response_bytes(64 * 1024).truncate_body(true).redirects(0, false)`; `:1693` `.header("x-hub-signature-256", signed.clone()).header("x-moqui-signature-256", signed)`
- `service/hosting.rs:1601` `if field(row, "hiddenDate").is_some() { return Ok(out([("queuedCount", count(0))])); }`; `:1454` (`queue_webhook_push`: `provider_and_id(parameters, true)` only)
- `crates/moqui-lib/src/net.rs:41-73` `internal_address`; `crates/moqui-lib/src/http.rs:560` `builder = builder.dns_resolver(std::sync::Arc::new(PublicOnly));`
Goes in: Git (a Webhooks paragraph; the map has one sentence on them).

### A8. Push mirror transport  [USER]
Draft: An HTTPS push mirror and `fetch#GitRefs` use `crates/moqui-git/src/server/smart_http.rs` on `moqui_lib::http::RestClient`: internal addresses denied in the resolver, no redirect, the system's TLS roots, 60 seconds for the refs and 30 minutes for a push or fetch. An SSH push mirror uses the server's russh client: the mirror's own `credential` logs in (a private key when it contains `PRIVATE KEY`, else a password), `hostKeyFingerprint` is required and pinned, the connection goes to the first address of the one lookup in which every address was public, each protocol call has 120 seconds, and no agent is used. `run#GitRepositoryMirrors` is `authenticate="anonymous-all"` for its job (each minute, 500 due rows, one after another) and takes an optional `mirrorId`; no REST resource names it. A mirror's `credential` is at most 16 KB.
Evidence:
- `crates/moqui-git/src/server/smart_http.rs:84-88` `RestClient::new().deny_internal_addresses(!self.private_network).timeout(timeout).redirects(0, false)`; `:45` `const ADVERTISEMENT_TIMEOUT: Duration = Duration::from_secs(60);`; `:47` `const TRANSFER_TIMEOUT: Duration = Duration::from_secs(30 * 60);`
- `crates/moqui-git/src/mirror.rs:381` `.ok_or_else(|| Error::new("an ssh push mirror needs its hostKeyFingerprint"))?`; `:387` `Some(key) if key.contains("PRIVATE KEY") => { client.public_key_pkcs8(&key, None); }`
- `crates/moqui-host/src/ssh/client.rs:41` `const TIMEOUT: Duration = Duration::from_secs(120);`
- `GitServices.xml:95-96` `<service verb="run" noun="GitRepositoryMirrors" … authenticate="anonymous-all" transaction="ignore">`; `mirror.rs:224` `.limit(500)`
- `crates/moqui-git/src/service/mirror.rs:166` `value.len() > 16 * 1024`
Goes in: Git (the outbound paragraph).

### A9. The hosting REST resources  [USER]
Draft: `/rest/s1/moqui/git/{repositoryId}` maps GET to `get#Repository`, `cloneUrls`, `refs`, `branchRules`, `tree`, `blob`, `compare`, `commits`, `commits/{commitId}` with `diff`, `refs` and `statuses`, `agreement`, `writeCheck`, `mergeRequests` and `mergeRequests/{mergeRequestNum}` with `approvals`, `diff` and `threads`, `pipelines`, `pipelines/definitions`, `pipelines/{runNum}`, `jobs/{jobRunId}` and its `log`, and `artifacts/{artifactId}`. It maps POST to `refs`, `commits/{commitId}/statuses`, `mergeRequests`, a merge request's `close`, `reopen`, `reviews`, `merge`, `threads` and `threads/{threadId}/resolve`, `pipelines`, a run's `rerun`, `cancel` and `approve`, and `jobs/{jobRunId}/retry`; PATCH to a merge request; PUT to its `reviewers`; DELETE to `refs`. No GET maps to a write service. Every method needs a signed-in user. The pipeline and job GETs call `org.moqui.git.GitCiServices` directly; each reads a run only when the caller views the run's repository. A write checks view first (a caller without it is told the repository is not found), then `rest-write-check-service`, then calls the framework service, which checks its own right. A merge request is named by its number; the REST replaces any `mergeRequestId` the caller sent with the id of that number in that repository. `find#MergeRequests` through REST drops `includeHidden` and gives at most 200 a page. `get#Blob` answers a file that is not text whole, as base64.
Evidence:
- `runtime/components/base/tools/service/moqui.rest.xml:271-343`, e.g. `:282` `<resource name="blob"><method type="get"><service name="org.moqui.git.GitRestServices.get#Blob"/></method></resource>`
- `crates/moqui-git/src/service/rest.rs:607-614` `if !may(&id, "view") { add_error(format!("Repository {id} not found")); … } if !may_write(&id, operation, None) { return none(); } Ok(moqui_core::service::sync(name, parameters)?)`
- `rest.rs:762-763` `parameters.insert("mergeRequestId".into(), Value::string(&merge_request.merge_request_id));`; `:784` `parameters.remove("includeHidden");`; `:776` `pub(crate) const MAX_PAGE_SIZE: i64 = 200;`
- `crates/moqui-git/src/ci/service/mod.rs:153-161` `if !may(&repository, "view") { return false; } if !is_yes(run, "hidden") { return true; }`
Goes in: Git (a REST paragraph), with a row in the REST table next to old line 40.

### A10. `/rest/s1/moqui/hosting`  [ANON for `offer`, USER for the rest]
Draft: `GET /rest/s1/moqui/hosting/offer` needs no credentials (`anonymous-view` on the resource, the method and the service). It answers the public base URL, whether the caller is signed in and the caller's own username, the git HTTPS base, the SSH host and port, whether push to review is on, the REST and sign-in paths, whether the LLM gateway is enabled and needs a client, and whether an agreement service is set. With `git-server` `offer-service` set, that service is called with authorization disabled, also for a caller with no credentials, and its `offer` replaces the framework's. `GET hosting/repository?url=` resolves a clone or page URL and answers `found` false for a repository that is not there and for one the caller may not view. `GET hosting/mergeRequests` lists merge requests of every repository the caller may view. `GET hosting/agreement` answers `get#AuthorSigned` for the `authorUserId` or `authorEmail` the caller names.
Evidence:
- `moqui.rest.xml:347-348` `<resource name="offer" require-authentication="anonymous-view">` `<method type="get" require-authentication="anonymous-view">`
- `GitRestServices.xml:26-27` `authenticate="anonymous-view" read-only="true"`
- `crates/moqui-git/src/service/rest.rs:243-244` `("signedIn", Value::Bool(user_id.is_some())), ("username", …)`; `:322` `let offer = match call_hook("offer-service", parameters) {`; `:93-94` `disable_authz: true,`
- `rest.rs:478-484` (`found` is false unless resolved and viewable)
Goes in: the REST table, at old line 41.

### A11. The application hooks the REST calls  [USER]
Draft: `git-server` `rest-write-check-service`, `offer-service` and `agreement-check-service` (all empty by default) are called with authorization disabled. `rest-write-check-service` receives the `operation` text of `verify#Write` as the caller sent it. `agreement-check-service` receives the `authorUserId` or `authorEmail` a viewer of the repository sent. With no `rest-write-check-service` every write is allowed; with one, only an answer of `allowed` true allows. `review-thread-service` (empty by default) is called as the caller, with authorization as it is, and receives the caller's `threadId` unchecked.
Evidence:
- `crates/moqui-git/src/service/rest.rs:93-94` `disable_authz: true,`; `:124-128` `None => Keeper { allowed: true, ..}`; `:138` `allowed: matches!(get("allowed").as_str(), "true" | "Y"),`
- `rest.rs:555-562` (author parameters); `:925` `moqui_core::service::sync(&name, &call)`
- `runtime/components/base/framework/conf/MoquiDefaultConf.xml:1348` `merge-request-url="" rest-write-check-service="" offer-service="" agreement-check-service="" review-thread-service=""`
Goes in: Git.

### A12. Git services with no repository check  [ADMIN]
Draft: `fetch#GitRepository`, `fetch#AllGitRepositories`, `push#GitMirror`, `init#GitRepository`, `export#GitRepository`, `import#GitRepository`, `gc#GitRepositories`, `fsck#GitRepository`, `process#GitUpdate`, `process#PendingGitUpdates`, `queue#GitWebhookPush`, `queue#GitRepositoryMirrorPushes`, `send#GitWebhookDelivery`, `check#MergeRequest`, `sync#MergeRequest` and `refresh#MergeRequests` check no `AT_GIT_REPOSITORY` right. A caller needs authorization for the service itself. The base components call them from the `System/Resource` screens `GitRepositoryList.xml` and `GitRepositoryDetail.xml`, from `Git.gitecas.xml`, from `WikiServices.xml` and from service jobs. `clean#GitUpdates` (`authenticate="false"`) and `run#GitRepositoryMirrors` and `retry#GitWebhookDeliveries` (`authenticate="anonymous-all"`) need no service authorization and take `daysToKeep`, `mirrorId` and `retryLimit`. `get#GitRepositoryAccess` answers the caller's own rights as booleans, and another user's (`userId`) with authorization disabled only.
Evidence:
- `crates/moqui-git/src/service/mod.rs:143-153` (`provider_and_id`: the provider and a non-empty `repositoryId`, nothing else); `:324-327` `let Some((provider, id)) = provider_and_id(parameters, true) else {…}; match provider.import(&id, text(parameters, "source").as_deref())`
- `GitReviewServices.xml:879`, `:921`, `:953` (the three merge request services: no `get#GitRepositoryAccess` call in their scripts); `:892` `target: mr.targetRef, checkOnly: true, includeHidden: true}).disableAuthz().call()`
- `GitServices.xml:468` `<service verb="clean" noun="GitUpdates" authenticate="false" transaction-timeout="600">`; `:95-96`; `:1240`
- `crates/moqui-core/src/service/call.rs:345` `Authz::required_if(def.authenticate == Authenticate::Required)`
Goes in: Git (the services paragraph); cross-reference the System screens.

### A13. Repository settings, refs and branch rules by service  [USER]
Draft: `create#GitRef` needs create and writes only `refs/heads/` and `refs/tags/` names. `delete#GitRef` needs delete. `archive#GitRepository`, `unarchive#GitRepository`, `update#GitRepository`, `store#GitBranchRule` and `delete#GitBranchRule` need delete. `set#GitRepositoryPath` and `setup#GitLfs` need update. `merge#GitRefs` needs update, and view with `checkOnly`. `find#GitRepositories` answers the repositories the caller may view, each with its `remoteUrl`; with `pageNoLimit` it has no page size. `fork#GitRepository` needs view of the source only and takes the new `repositoryId` as given.
Evidence:
- `crates/moqui-git/src/service/hosting.rs:572, 633, 888, 908, 922, 972` (the `allowed(parameters, …)` calls); `:798` `allowed(parameters, if check_only { "view" } else { "update" })`
- `crates/moqui-git/src/hosting.rs:130` `(name.starts_with("refs/heads/") || name.starts_with("refs/tags/"))`
- `service/hosting.rs:179-180` `if flag(parameters, "pageNoLimit") { return (0, usize::MAX); }`; `:322` `("remoteUrl", field_value(row, "remoteUrl")),`
- `crates/moqui-git/src/service/review.rs:81` `let Some(id) = text(parameters, "repositoryId") else {`
Goes in: Git.

### A14. When pipelines are on, and the built-in pipeline  [USER]
Draft: `git-ci` `enabled` is `${git_ci_enabled}`, which no `default-property` sets: with it empty the engine queues runs only while an enabled `GitRunnerPool` row exists, and the framework seeds none. A push or a write through Moqui that moves a branch or creates a tag queues runs (`source="push,write"`, not a mirror's fetch or an import); merge request events queue theirs. With `builtin-enabled="true"` (the default) a commit whose root has a `component.xml` and no `ci.xml` gets one pipeline, `component`, on push and merge-request, with one job `test`. Its image is `builtin-image` (`moqui-build`; `{frameworkVersion}` is the version the `component.xml` names) and must match the pool's `allowedImages` like any job's. Its one step is `crates/moqui-git/src/ci/builtin-component.sh`, run by the runner in the container: it copies the checkout into an MR Moqui tree of the image, runs `./moq component-get <name>` and `./moq test <name>`. The built-in run follows the same trust rules as a `ci.xml` run. With no `run-check-service` a trusted run is allowed and an untrusted one waits. `start-inline="true"` (the default) starts queued jobs on a thread named `git-ci-start` once the queuing transaction commits, instead of waiting for the start job; the thread calls the host type's start service and runs no step. `runner-command` (`moqui ci-run`) is split on whitespace and is the container's command.
Evidence:
- `MoquiDefaultConf.xml:1363` `<git-ci enabled="${git_ci_enabled}" server-url="${git_ci_server_url}" server-id="" run-check-service=""`; `grep -c 'default-property name="git_ci'` on that file: 0
- `crates/moqui-git/src/ci/queue.rs:109` `"true" => true,`; `:115` `.and_then(|find| find.eq("enabled", Value::string("Y")).limit(1).list())`
- `runtime/components/base/framework/service/Git.gitecas.xml:49-50` `<giteca rule-name="Pipelines run for pushes and tags" id="FrameworkQueuePipelineRuns" event="post-receive"` `source="push,write" priority="9" run-on-error="true">`
- `queue.rs:150` `if super::setting("builtin-enabled") == "false" {`; `:155` `.unwrap_or_else(|| "moqui-build".to_string());`
- `crates/moqui-git/src/ci/builtin.rs:71` `events: vec![Event::Push, Event::MergeRequest],`; `:28` `pub const SCRIPT: &str = include_str!("builtin-component.sh");`
- `MoquiDefaultConf.xml:1365` `builtin-enabled="true" builtin-image="moqui-build" builtin-pool="" builtin-workers="2"`; `:1372` `runner-max-requests-per-minute="1200" runner-command="moqui ci-run" start-inline="true"`
- `queue.rs:198` `let default = |trusted: bool| if trusted { "allow" } else { "wait" }.to_string();`
- `crates/moqui-git/src/ci/engine.rs:51` `if super::setting("start-inline") == "false" {`; `:86` `.name("git-ci-start".into())`; `:402` `command: command.split_whitespace().map(str::to_string).collect(),`
Goes in: Pipelines.

### A15. What a job's container and its steps are given  [PEER]
Draft: A job's container is created with `MOQUI_CI_SERVER_URL`, `MOQUI_CI_TOKEN` (the job token), `MOQUI_CI_JOB_RUN_ID` and `CI` in its environment, so the token is in the container's definition on the host. `GET jobs/<id>/job` answers the job's plan, clone URL and, for a trusted run, its secrets, on every call while the job runs. The runner (`moqui ci-run`) gives each step the runner's own environment without `MOQUI_CI_TOKEN`, then the job's variables, the `MOQUI_CI_*` variables and the secrets. It checks the commit out with the system `git`, the token passed as `http.extraHeader` in `GIT_CONFIG_*` environment variables, not in arguments. Job, runner and pool tokens are a prefix (`mqcj_`, `mqcr_`, `mqcp_`) and 32 random bytes in hex, stored as their SHA-256 and looked up by it. A runner token has no expiry; `revoke#Runner` ends it. A registered runner (`moqui ci-run poll`) holds `MOQUI_CI_RUNNER_TOKEN` in its environment and runs steps as its own user with no container.
Evidence:
- `crates/moqui-git/src/ci/engine.rs:405` `("MOQUI_CI_TOKEN".to_string(), job_token.to_string()),`
- `crates/moqui-git/src/ci/runner_http.rs:253` `let secrets: serde_json::Map<String, serde_json::Value> = trust::secrets_for(entity, run, &spec, true)?`
- `crates/moqui-git/src/ci/runner/mod.rs:341` `.env_remove("MOQUI_CI_TOKEN");`; `:526` `env.extend(pairs(&job["secrets"]));`
- `crates/moqui-git/src/ci/runner/http.rs:188` `.env("GIT_CONFIG_VALUE_0", format!("Authorization: Bearer {token}"))`
- `crates/moqui-git/src/ci/token.rs:45` `let mut bytes = [0u8; 32];`; `:157-158` `.eq("tokenHash", Value::string(hash(token)))` `.eq("statusId", Value::string("active"))`
- `crates/moqui-host/src/ci_run.rs:134` `let runner_token = env("MOQUI_CI_RUNNER_TOKEN")?;`
Goes in: Pipelines (the runner REST and container items).

### A16. The run services of a host type, and the seeded host  [ADMIN]
Draft: The container driver is four services of `org.moqui.dev.InstanceServices` (`start#RunDocker`, `inspect#RunDocker`, `remove#RunDocker`, `cleanup#RunsDocker`) that the engine calls with authorization disabled. They check no permission in their bodies; a caller needs authorization for the service. `InstanceHost.hostProtocol` is `unix`, `http` or `https`, and `http` when empty. The entity seed data makes an `InstanceHost` `LocalDocker` at `http://127.0.0.1:2375` and the host types `docker` and `fake`. A container's network mode is the pool's `egressRule`, `bridge` when empty; `host` and `container:...` are refused. A trusted pool's image that the host does not have is pulled; an untrusted pool's is not. The CPU, memory, pid and disk limits are set only when the pool has them. `remove#RunDocker` removes the container `instanceRef` names, whatever its labels, and the containers with the job's and the server's labels.
Evidence:
- `runtime/components/base/framework/service/org/moqui/dev/InstanceServices.xml:132-139` (the four `type="rust"` services, no permission attribute)
- `crates/moqui-git/src/ci/driver/mod.rs:109` `disable_authz: true,` (in `fn call`)
- `crates/moqui-git/src/ci/driver/docker.rs:86` `let protocol = field(host, "hostProtocol").unwrap_or_else(|| "http".to_string());`
- `runtime/components/base/framework/entity/ServerEntities.xml:221-222` `<moqui.server.instance.InstanceHost instanceHostId="LocalDocker" hostTypeId="docker"` `hostProtocol="http" hostAddress="127.0.0.1" adminPort="2375"/>`
- `docker.rs:488` `None => "bridge".to_string(),`; `:497` `!rule.eq_ignore_ascii_case("host") && !rule.to_ascii_lowercase().starts_with("container:")`
- `crates/moqui-git/src/ci/engine.rs:436` `pull_images: is_yes(pool, "trusted"),`
- `docker.rs:769` `let mut ids: Vec<String> = text(parameters, "instanceRef").into_iter().collect();`; `:789` `if let Err(err) = host.remove(&id) {`
Goes in: Pipelines (the container item).

### A17. The runner's archives  [PEER]
Draft: `moqui ci-run` restores a cache and the artifacts a job needs by unpacking a `tar.gz` into the workspace with the `tar` crate (0.4.46) `unpack_in`, overwriting files. An entry whose path would leave the workspace is skipped. Links are stored and restored as links. There is no limit on the unpacked size or the entry count. The archive is what an earlier job of the same repository uploaded.
Evidence:
- `crates/moqui-git/src/ci/runner/archive.rs:62` `tar.set_overwrite(true);`; `:71` `.unpack_in(workspace)`
- `Cargo.lock:8213-8214` `name = "tar"` `version = "0.4.46"`
- `crates/moqui-git/src/ci/artifact.rs:106` `.filter(|row| trusted || !is_yes(row, "protectedRef"))`; `:189` `return Err(Error::new("an untrusted run reads caches and writes none"));`
Goes in: Pipelines.

## B. Stale or wrong in the map

### B1. The runner REST on a host that refuses the framework's routes
Map says (old line 707): "A host whose root screen refuses the framework's routes answers 404 here too."
Code says: `crates/moqui-core/src/web/reserved.rs:222` `pub const SERVED_ON_REFUSING_HOSTS: [&str; 2] = ["/git/", "/ci/runner/"];`; `crates/moqui-host/src/http.rs:1328` `if !moqui_core::web::reserved::served_on_refusing_host(request.uri().path())`
Corrected text: A host whose root screen refuses the framework's routes still serves `/git/` and `/ci/runner/`, each behind its own authentication and web protection.

### B2. "the two git services under /rest"
Map says (old line 698): "`get#GitCommitStatuses` and `create#GitCommitStatus` (the two git services under `/rest`)"
Code says: `runtime/components/base/tools/service/moqui.rest.xml:271-343` maps about 45 methods under `git/{repositoryId}`, e.g. `:282` `<resource name="blob"><method type="get"><service name="org.moqui.git.GitRestServices.get#Blob"/>`
Corrected text: `get#GitCommitStatuses` and `create#GitCommitStatus` answer for a commit only when the caller reads it by id; `includeHidden` is honoured with authorization disabled only. (Drop the parenthesis; see A9.)

### B3. A re-run of an untrusted run
Map says (old line 711): "A re-run of an untrusted run stays untrusted whoever asks for it."
Code says: `crates/moqui-git/src/ci/service/mod.rs:1033` `request.user_id = current_user();` and `:1052` `} else if request.merge_request_id.is_some() && !is_yes(&run, "trusted") {` (only a merge request's run is forced untrusted); `crates/moqui-git/src/ci/trust.rs:61` `(_, Some(user)) => has_update(origin.repository_id, user),`
Corrected text: A re-run of a merge request's run from a fork, pushed for review or detached stays untrusted whoever asks for it. A re-run of a run that was untrusted only because its account had no update right (a push of a new branch or tag by an account with the create right alone) is decided again by the caller's update right and the run check.

### B4. What the server does with the pipeline file
Map says (old line 706): "Nothing of the file is run or expanded on the server"
Code says: `crates/moqui-git/src/ci/plan.rs:61` `out = out.replace(&format!("${{matrix.{name}}}"), value);` (applied to the image, the variables and each step's `run`)
Corrected text: Nothing of the file is run on the server. `${matrix.NAME}` is replaced by the matrix values, as text, when a job is planned; a cache key's `${hash:...}` is the runner's.

### B5. The headers that carry a key
Map says (old line 690): "`Authorization: Bearer` and the `api_key` header also work."
Code says: `crates/moqui-host/src/git_http.rs:241` `api_key: header("api_key").or_else(|| header("login_key")),` (also `:333` for LFS)
Corrected text: `Authorization: Bearer` and the `api_key` or `login_key` header also work.

### B6. Who cancels and who approves
Map says (old line 718): "cancel, retry, run and approve need update"
Code says: `crates/moqui-git/src/ci/service/mod.rs:1007` `let mine = own && current_user().is_some() && current_user() == field(&run, "triggeredByUserId");` (cancel passes `own` true); `:1127-1141` `if !may(&repository, "delete") {` … `if current_user().is_some() && current_user() == field(&run, "triggeredByUserId") {` (a run with a job in an environment that requires approval)
Corrected text: retry, run and re-run need update; cancel needs update or to be the user who triggered the run; approve needs update, and for a run with a job in an environment that requires approval the delete right and another user than who triggered it.

### B7. "another machine"
Map says (old line 704): "a job is a container the server starts on another machine through an `InstanceHost`"
Code says: `crates/moqui-git/src/ci/driver/docker.rs:91` `client = client.unix_socket(address.trim_start_matches("unix://"));` and the seeded host `ServerEntities.xml:221-222` `instanceHostId="LocalDocker" … hostProtocol="http" hostAddress="127.0.0.1" adminPort="2375"`; nothing compares a host's address with the server's.
Corrected text: a job is a container the server starts through an `InstanceHost`, which nothing requires to be another machine: a Unix socket and a loopback address are accepted, and the seed data has a host `LocalDocker` at `http://127.0.0.1:2375`.

### B8. The body limits are the HTTP route's
Map says (old line 688): "`max-request="67108864"`, `max-push-size="2147483648"` … `idle-timeout="120"`"
Code says: `crates/moqui-host/src/git_http.rs:223-224` reads both for HTTP only; `crates/moqui-host/src/ssh/git.rs:77-92` copies the channel with no count; `crates/moqui-git/src/server/mod.rs:773` `gunzip = flate2::read::GzDecoder::new(body);` comes after the count.
Corrected text: `max-request` (upload-pack) and `max-push-size` (receive-pack) bound the HTTP request body as sent, before a `Content-Encoding: gzip` body is inflated; git over SSH applies neither, and its input is bounded in time only by the SSH connection's 600 second inactivity timeout.

### B9. What refuses when `AT_GIT_REPOSITORY` authorization is off
Map says (old line 692): "The server refuses to serve when that type's authorization is not enabled."
Code says: `crates/moqui-git/src/server/mod.rs:480` `if !factory.artifact_flag(GIT_ARTIFACT_TYPE, "authz-enabled") {` is in `server::provider`, used by smart HTTP, SSH and LFS. The services use `provider_and_id` (`service/mod.rs:144`) and `authorize_own`, and `crates/moqui-core/src/user/authz.rs:502-504` `if !artifact_flag(artifact_type, "authz-enabled") { inherited(&mut info); return Ok((true, info)); }`
Corrected text: The git server (smart HTTP, SSH, LFS) refuses to serve when that type's authorization is not enabled. The `org.moqui.git` services and the REST over them do not: with it off every repository check passes. The default conf sets it on.

### B10. The `create#MergeRequest` parameters
Map says (old line 698): "With authorization disabled only: … the `mergeRequestNum`, `pushedForReview`, `headCommitId`, `reviewTopic` and `hidden` of `create#MergeRequest`"
Code says: `GitReviewServices.xml:91` `if (isImported && !authzOff && !access.canDelete) {`; `:93` `if ((pushed || headCommitId || reviewTopic || hidden || givenNum != null) && !authzOff && !isImported) {`; `:95` `if (hidden && !authzOff)`; `:101` `const author = isImported && authorUserId ? String(authorUserId) : me`
Corrected text: With authorization disabled, or with `imported` and the delete right on the repository: `mergeRequestNum`, `pushedForReview`, `headCommitId` and `reviewTopic` of `create#MergeRequest`, and the import's `statusId`, dates and `authorUserId` (another account as the author). `hidden` is taken with authorization disabled only.

### B11. Who detaches a merge request's source
Map says (old line 698): "is detached by the fork's owner (`detach#MergeRequestSource`) or by the fork's deletion"
Code says: `crates/moqui-git/src/service/review.rs:299-300` `let author = field(&row, "authorUserId").is_some_and(|author| !user.is_empty() && author == user); if !author && !authz_disabled() && !super::hosting::may(&source, "delete") {`
Corrected text: is detached by a user with the delete right on the fork, by the merge request's author (`detach#MergeRequestSource`), or by the fork's deletion.

### B12. The hosting row
Map says (old line 41): "`offer` is `anonymous-view` and gives no one's data; `repository` and `mergeRequests` answer only what the caller may view"
Code says: `moqui.rest.xml:352` `<resource name="agreement"><method type="get"><service name="org.moqui.git.GitRestServices.get#AuthorSigned"/>`; `crates/moqui-git/src/service/rest.rs:243-244` (the caller's `signedIn` and `username`)
Corrected text: `offer` is `anonymous-view` and gives the server's settings and the caller's own username; `repository`, `mergeRequests` and `agreement` answer only for repositories the caller may view; `agreement` answers for the `authorUserId` or `authorEmail` the caller names.

### B13. What needs a mirror's credential again
Map says (old line 694): "A change of where it goes (the URL's scheme, host or port, the user, the host key) needs the credential again"
Code says: `crates/moqui-git/src/service/mirror.rs:176-179` `let moved = field(row, "url").unwrap_or_default().trim() != url || username_now != field(row, "username") || fingerprint != field(row, "hostKeyFingerprint");`
Corrected text: Any change of the URL (its path too), of `username` or of `hostKeyFingerprint` needs the credential again in the same call, or `clearCredential`. (`GitServices.xml:50` has the same stale wording.)

### B14. Webhooks do not refuse plain http
Map says (old line 694): "Both follow the webhooks' address rules: no loopback, private or link-local address (written out or resolved) and no plain `http://` unless `webhook-private-network="true"`"
Code says: `crates/moqui-git/src/service/hosting.rs:1670` `if !(url.starts_with("https://") || url.starts_with("http://")) {` and `GitServices.xml:1123` `/^https?:\/\/[^\s/]+/`; the refusal of plain http is `crates/moqui-git/src/server/smart_http.rs:65-67`, used by mirrors and `fetch#GitRefs` only.
Corrected text: Both follow the webhooks' address rule (no loopback, private, link-local, shared or reserved address, written out or resolved) and, unlike a webhook, also refuse plain `http://`, unless `webhook-private-network="true"`.

### B15. The outbound limits hold for HTTPS only
Map says (old line 694): "Limits: 32 MiB of refs, a 1 MiB push report, an 8 GiB fetched pack, 30 minutes a transfer"
Code says: the limits are constants of the HTTP client (`smart_http.rs:39` `MAX_ADVERTISEMENT`, `:41` `MAX_REPORT`, `:43` `MAX_FETCH_PACK`, `:47` `TRANSFER_TIMEOUT`). The SSH push passes the raw channel: `crates/moqui-git/src/mirror.rs:400` `let pushed = push::push(repo.store.as_ref(), refs, covered, &mut &io, &mut output);`
Corrected text: Limits over HTTPS: 60 seconds and 32 MiB for the refs, a 1 MiB push report, an 8 GiB fetched pack, 30 minutes a transfer. An SSH push has 120 seconds for each protocol call and no limit on the refs, the report or the whole transfer.

### B16. "never pushed out" holds for `GitRepositoryMirror` only
Map says (old line 694): "A mirror's patterns cover branches and tags only, so a hidden merge request's head or a framework ref is never pushed out"
Code says: true for the rows (`mirror.rs:121-122` `branch_or_tag(&map.from) … branch_or_tag(&map.to)`). The older mirror has neither check: `crates/moqui-git/src/lib.rs:1315` `server::push::parse_ref_maps(ref_maps)?` and `:1333` `repo.store.list_refs("refs/")?`
Corrected text: A `GitRepositoryMirror`'s patterns cover branches and tags only, so it never pushes a hidden merge request's head or a framework ref; the older `pushMirrorRefs` (set from the tools screen) maps any ref it names.

### B17. Not every fetch follows the address rules or asks the outbound check
Map says (old line 694): "sent only as basic authorization to the host the URL names (no redirect is followed) … each push and each fetch asks `outbound-check-service` (`push-mirror`, `fetch`)"
Code says: `crates/moqui-git/src/fetch_refs.rs:170` `crate::outbound_allowed(repository_id, Outbound::Fetch, "")` is in `fetch#GitRefs`; `crates/moqui-git/src/lib.rs:1073-1203` (`fetch#GitRepository`, the `remote` kind's fetch) and `:1518` (import) have no such call and no address or scheme check (`fs.rs:297-331`).
Corrected text: add: "`fetch#GitRepository`, `import#GitRepository` and a component deploy's fetch use gix's client: the URL's scheme and address are not checked, `outbound-check-service` is not asked, and `GitRepository.accessToken` is given to the host that asks for a credential; whether gix follows a redirect was not traced."

### Checked and found to hold
- Old line 688: the `git-server` defaults (`MoquiDefaultConf.xml:1334-1351`).
- Old line 690: Basic with the password, an access token (40 characters, the username must match when given) or an app password; the second-factor refusal (`server/mod.rs:544-549`); the uniform 401 with no credentials (`:680-681`, `:725-727`); unusable headers counted as failures (`:510-513`); `anonymous-max-concurrent` (`:436-455`); credentials only where `secure` (`:786`).
- Old line 692: view, create, update, delete in `check_command` (`server/mod.rs:1026-1113`); only `refs/heads/`, `refs/tags/` and `refs/for/` pushed (`:1048-1051`); the default branch (`:1060-1061`); the `remote` mirror refusal (`:697-700`); the LFS upload check asked before and after (`lfs.rs:712`, `:747`); path rules (`server/path.rs:38-68`); `set#GitRepositoryPath` (`service/hosting.rs:972`, `:991`).
- Old line 694: the credential field, redaction, `createdByUserId` re-check, `storedAuthzDisabled`, the pinned SSH key with one resolution, the `fetch#GitRefs` prefixes, one push at a time and the back-off (`mirror.rs`, `service/mirror.rs`, `smart_http.rs`, `fetch_refs.rs` at the lines the sub-review listed).
- Old line 696: blame and archive limits and name rules, `delete#GitRepository`'s directory rules (`storage.rs:292-322`, `:543-563`).
- Old line 698: the authorization-disabled-only parameters other than B10, hidden merge request services, reserved contexts, `merge#MergeRequest`, `queue#GitWebhookEvent`, `queue#MergeRequestEvent`, `push-max-commands` and `push-max-request-bytes` (`receive.rs:117-118`).
- Old lines 399, 400, 446, 40.
- Old lines 706-718 other than B1, B3, B4, B6, B7: the job token (32 bytes, SHA-256, running and within time, 410 and 401; `ci/token.rs`, `runner_http.rs:203-216`), the job token on git (`job_fetch.rs`), `queue#PushRuns` and `queue#MergeRequestRuns` refused without authorization disabled (`ci/service/mod.rs:322`, `:401`), hidden runs (`:153-161`), untrusted runs (`ci/trust.rs:50-64`, `ci/artifact.rs:106`, `:189`, `ci/engine.rs:436`), secrets (`trust.rs:94-126`, `ci/service/secrets.rs:46-76`, `:183-189`), the container (`ci/driver/docker.rs:549-578`, `:599-611`), artifacts (`ci/service/mod.rs:739-763`), the deploy step (`ci/deploy.rs:650-667`, `:766-775`), pool services (`ci/service/pools.rs:73-74`).

## C. Suspected weaknesses

### C1. `import#GitRepository` reads another repository or a server directory with no check of the source  severity: High  confidence: confirmed in code (the framework service and the mr-boss call); the reach of a project manager through the mr-boss screen is likely
Where: `crates/moqui-git/src/lib.rs:1470-1530`; `crates/moqui-git/src/service/mod.rs:320-327`; caller `runtime/components/addon/mr-boss/service/ironstone/projects/CodeServices.xml:241-244`
Reached by: a user who manages a project in mr-boss: `ironstone.projects.CodeServices.create#Repository` checks `get#ProjectAccess need: 'manage'` (not ADMIN) when `workEffortId` is given, then passes the caller's `importUrl` on. Also any other caller of `import#GitRepository`.
What happens: `source` is taken as `git://<otherRepositoryId>`, a directory on the server, or a URL for gix. The default branch of the source is copied into the caller's `db` repository. No view right on the other repository is asked, no path rule on the directory, no scheme or address rule on the URL. A project manager can copy another project's private repository into their own, or any git repository directory the server user reads; an internal URL is fetched.
Evidence:
- `lib.rs:1484-1492` `if let Some(other) = source.strip_prefix("git://") { … let other = self.definition(other)?; … Box::new(db::DbStore::of(self.entity()?, &other, self.objects()))`
- `lib.rs:1495` `} else if Path::new(&source).is_dir() {`
- `service/mod.rs:324-327` `let Some((provider, id)) = provider_and_id(parameters, true) else {…}; match provider.import(&id, text(parameters, "source").as_deref())`
- `CodeServices.xml:244` `ec.service.sync().name('org.moqui.git.GitServices.import#GitRepository').parameters({repositoryId, source: String(importUrl).trim()}).disableAuthz().call()`
Not confirmed: whether `mantle.work.GitServices.create#ProjectRepository` or a screen rule before it limits who reaches line 241. Whether a gitECA pre rule of source `import` refuses. gix's handling of `ssh://` and `file://` was not read. The mr-boss `RepositoryDetail/Settings.xml` import transition is ADMIN-only (line 170), in the screen, not in the service.
Suggested fix: in `import`, require view (`AT_GIT_REPOSITORY`) of a `git://` source for the caller, and take a directory or a non-https URL only with authorization disabled. Run URL sources through the address rules `fetch#GitRefs` uses.

### C2. A registered runner gives its runner token to every step  severity: High  confidence: confirmed in code (the step's environment); the claim of other jobs with the copied token is likely
Where: `crates/moqui-host/src/ci_run.rs:134`, `:151`; `crates/moqui-git/src/ci/runner/mod.rs:332-344`; `crates/moqui-git/src/ci/registered.rs:206-322`; `crates/moqui-git/src/ci/runner_http.rs:253`
Reached by: any account whose push or merge request runs a job in a pool of registered runners: with no `run-check-service`, an account with the update right on any repository that names the pool; a step of its `ci.xml` reads the variable.
What happens: `moqui ci-run poll` reads `MOQUI_CI_RUNNER_TOKEN` from its environment and runs each step with that environment; only `MOQUI_CI_TOKEN` is taken out. A step sends the runner token elsewhere. The token has no expiry. With it, `POST /ci/runner/claim` from any address takes the next queued job of the pool whenever the runner is idle, and the job token it answers reads that job's repository at its commit and, through `GET jobs/<id>/job`, its secrets. A developer who pushes to an unprotected branch so gets the secrets scoped to protected branches and environments, and those of the other repositories the pool serves. The documentation says nothing isolates a job from the machine; it does not say the runner's token is in a step's environment.
Evidence:
- `ci_run.rs:134` `let runner_token = env("MOQUI_CI_RUNNER_TOKEN")?;`
- `runner/mod.rs:332` `let mut spawn = Command::new(&options.shell);` … `:341` `.env_remove("MOQUI_CI_TOKEN");` (no `env_clear`, no other `env_remove`)
- `registered.rs:238` `if busy > 0 {` (a runner that is not running a job is given the next one)
- `runner_http.rs:253` `let secrets: … = trust::secrets_for(entity, run, &spec, true)?`
- `docs/interfaces/Pipelines.md:334-335` "nothing isolates a job from the machine: use such a pool for trusted runs, of one owner" (a doc statement)
Not confirmed: I did not run it. The same user can also read the runner's environment through `/proc/<pid>/environ` and leave files for the next job (a changed `git` on the path, a shell profile), so removing the variable alone is not enough.
Suggested fix: clear the runner's own environment for a step (pass only what the job defines), keep the runner token out of the environment (a file only the runner's user reads, with steps run as another user), and give runner tokens an expiry and a bound source.

### C3. A gzip request body is inflated without limit, and SSH has no request limit  severity: Medium  confidence: confirmed in code (memory growth not measured)
Where: `crates/moqui-git/src/server/mod.rs:771-777`; `crates/moqui-host/src/git_http.rs:97-130`, `:221-224`; `crates/moqui-git/src/server/upload.rs:120-128`, `:538-560`, `:650-660`; `crates/moqui-host/src/ssh/git.rs:77-92`
Reached by: upload-pack: anyone who may read a repository (anonymous where a repository is public, any account with view), `POST /git/<repo>/git-upload-pack` with `Content-Encoding: gzip`, or over SSH. Receive-pack: an account with a push right, over HTTP with gzip or over SSH.
What happens: `max-request` (64 MiB) and `max-push-size` (2 GiB) count the body as sent. The server then wraps it in `GzDecoder` with no cap. Upload-pack keeps every `want`, `have`, `shallow` and unknown argument line in memory with no count, so a compressed body expands to many times the limit in memory. A push from an account with a push right writes the inflated pack to the quarantine directory with no total cap. Over SSH there is no byte limit on either service.
Evidence:
- `server/mod.rs:773` `gunzip = flate2::read::GzDecoder::new(body);`
- `git_http.rs:113` `total += data.len() as u64;` (frames of the raw body)
- `upload.rs:123` `self.wants.push(parse_id(parts.next().unwrap_or_default())?);`; `:127` `self.deepen.client_shallow.push(parse_id(rest)?);`; `:552` `arguments.push(line);`; `:654` `haves.push(parse_id(rest)?);`; `:659` `request.caps.insert(argument.clone());`
- `server/mod.rs:1161` `let received = pack_in::receive(store, &mut input, &dir, max_object_size(), pack_threads());` (no `take` unless the account has no push right)
- `ssh/git.rs:82` `match reader.read(&mut buf).await {`
Not confirmed: guards looked for and not found: a `take` on the decoder, a line count in `upload.rs`, a counter in `ssh/git.rs`. The job token's fetch is bounded (`job_fetch.rs:212`). A push's commands are bounded (`receive.rs:117-118`).
Suggested fix: wrap the gunzipped reader in a `take` of the same limit and apply `max-request` and `max-push-size` in `serve_ssh`. Bound the count and bytes of upload-pack request lines as `RequestLimits` does for a push.

### C4. A viewer reads a whole blob or LFS object into server memory through REST  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-git/src/service/mod.rs:605`; `crates/moqui-git/src/browse.rs:290`; `crates/moqui-git/src/lfs_files.rs:134-141`; `crates/moqui-entity/src/resource/source.rs:246`; `crates/moqui-git/src/service/rest.rs:571-576`
Reached by: any signed-in user who may view a repository, `GET /rest/s1/moqui/git/{repositoryId}/blob?path=...`; also `.../commits/{commitId}/diff` and `.../commits?path=...`.
What happens: `get#GitBlob` reads the file whole, an LFS file as its content, and the REST base64-encodes it into the JSON answer. What can be stored is limited by `max-object-size` (512 MiB) and `lfs-max-object-size` (5 GiB), so one request holds up to that, plus the base64 copy, in memory. `get#GitCommitDiff` and `get#GitCommit` diff every file a commit changed with no file cap (compare has one, 300), and `get#GitLog` with `path` walks history until 500 matches with no commit or time budget.
Evidence:
- `service/mod.rs:605` `match provider.blob_at(&id, &revision, &path_segments(parameters, "path")) {`
- `browse.rs:290` `Some((mode, blob)) if !mode.is_tree() => self.file_content(&repo, &blob).map(Some),`
- `lfs_files.rs:136` `Some(info) => Ok(moqui_core::resource::source::read_all(`
- `rest.rs:575` `Value::string(base64::engine::general_purpose::STANDARD.encode(bytes)),`
- `browse.rs:268` `for change in diff::commit_changes(store, &ops::read_commit(store, &id)?)? {` against `crates/moqui-git/src/service/hosting.rs:39` `MAX_COMPARE_FILES: usize = 300;`
Not confirmed: whether the REST layer caps a response, or the request deadline ends the work before memory is taken. No size parameter was found on `get#GitBlob`.
Suggested fix: refuse a blob over a `git-server` limit in `get#GitBlob` (answer its size, serve large content by a streamed download), cap the files of a commit's diff, and give `log` with a path a commit budget.

### C5. A small pack of large or deeply chained objects costs far more than its bytes  severity: Medium  confidence: likely (not run)
Where: `crates/moqui-git/src/server/pack_in.rs:158-171`, `:249`, `:327-344`; `crates/moqui-git/src/db.rs:822-833`; `crates/moqui-git/src/server/mod.rs:1155-1158`
Reached by: any account that may view a repository, through a push to `refs/for/<branch>` (`review-push` is `true` by default); and any account with a push right.
What happens: the caps on an account without a push right count pack bytes (`review-max-push-bytes` 50 MiB, `review-max-account-bytes` 200 MiB a day). Three costs are not bound by them. Memory: each object may inflate to `max-object-size` (512 MiB), and the indexer inflates on every core (`pack-threads` empty). CPU: there is no delta chain depth limit, and `check_closure` asks `kind_in_pack` for every object, which walks its chain to the base, so one chain of N small deltas costs about N²/2 entry reads on a git worker, with no time limit. Storage: in a `db` repository each object over 8 MiB is stored inflated as a content blob, so stored bytes can exceed pack bytes by the deflate ratio.
Evidence:
- `pack_in.rs:169` `alloc_limit_bytes: max_object,` and `:166` `thread_limit: threads,`
- `server/mod.rs:1155` `let cap: u64 = crate::number_setting("review-max-push-bytes", 50 * 1024 * 1024);`
- `pack_in.rs:339-342` `bundle.pack.decode_header(entry, &mut cache.0, &|base| resolve_in(bundle, base))`
- gix-pack 0.77.0 `data/file/decode/header.rs`: `OfsDelta { base_distance } => { num_deltas += 1;` (no depth bound found)
- `db.rs:824-825` `let mut decoder = flate2::read::ZlibDecoder::new(&data[..]); std::io::copy(&mut decoder, &mut writer)`
Not confirmed: the real cost per chain step; whether gix's index writer refuses very deep chains; whether the database compresses blob chunks. `review-max-refused` (30 an hour) counts refused pushes only.
Suggested fix: refuse a pack whose delta chain is deeper than a configured limit, or cache the kind per offset in `check_closure`. Give `pack-threads` a small default. Count inflated bytes toward the review caps, and hold an account without a push right to a lower object size.

### C6. An SSH push mirror's server is read without size or total-time limits  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-git/src/mirror.rs:396-411`; `crates/moqui-git/src/server/push.rs:115-149`, `:310-334`; `crates/moqui-host/src/ssh/client.rs:321-348`
Reached by: a user with the delete right on a repository (on a hosting server, the owner of any repository): `store#GitRepositoryMirror` with an `ssh://` URL and the fingerprint of a server they run; the push starts after every change and from the queue.
What happens: the refs advertisement is read into a map until a flush packet arrives, stderr is appended to a buffer, and the report's lines are pushed to vectors, all with no byte cap. Each read has 120 seconds but the whole conversation has no limit. A server that streams refs without end grows the Moqui process's memory. One that sends a packet every minute holds a service-pool thread, and when run from the queue it holds the `run#GitRepositoryMirrors` pass, which pushes up to 500 due mirrors one after another.
Evidence:
- `push.rs:144` `remote.refs.insert(name.to_string(), parse_id(id)?);` inside `loop { match pktline::read(input)…`
- `client.rs:340` `Received::Stderr(data) => self.stderr.extend_from_slice(&data),`; `:327` `tokio::time::timeout(TIMEOUT, channel.wait())` (per read)
- `mirror.rs:400` `let pushed = push::push(repo.store.as_ref(), refs, covered, &mut &io, &mut output);`; the HTTPS path caps the same reads at `smart_http.rs:195` and `:267`
Not confirmed: the size of the service pool and whether a service-call timeout cuts an async `run#GitRepositoryMirrors` off. The mirror's lease is renewed while held, so it does not end the push.
Suggested fix: wrap the SSH channel's reader in the same limits as HTTPS (advertisement, report, stderr) and give the conversation the 30-minute deadline.

### C7. Git services that trust their caller  severity: Medium  confidence: likely (the checks are absent in code; a route for a non-admin was not found)
Where: `crates/moqui-git/src/service/mod.rs:168-181` (`fetch#GitRepository`), `:185-198` (`push#GitMirror`), `:230-250` (`init#GitRepository`), `:296-316` (`export#GitRepository`); `crates/moqui-git/src/service/hosting.rs:1453-1544` (`queue#GitWebhookPush`), `:1737-1783` (`send#GitWebhookDelivery`); `crates/moqui-git/src/service/mirror.rs:357-378` (`run#GitRepositoryMirrors`); `GitReviewServices.xml:879-997` (`check#MergeRequest`, `sync#MergeRequest`, `refresh#MergeRequests`); `GitServices.xml:468`
Reached by: any caller that passes service authorization for them; the checks found are in screens only (the tools `System/Resource` screens, mr-boss `Settings.xml` with `ec.user.isInGroup('ADMIN')` in the transition script). `FileServices.export#Drive` forwards a drive manager's `targetPath` to `export#GitRepository`.
What happens: `export#GitRepository` writes a bare repository at any path the server process can write, and into a repository already there: its branch ref is set to the exported head, past that repository's branch rules. `init#GitRepository` with `contentRepository` commits `.gitattributes` without the update right `setup#GitLfs` asks. `queue#GitWebhookPush` takes `userId`, `source` and `refUpdates` from its parameters and queues events signed with each webhook's secret, where `queue#GitWebhookEvent` beside it needs the update right. `run#GitRepositoryMirrors` is `anonymous-all` and with a `mirrorId` pushes that mirror at once, past its back-off. `clean#GitUpdates` is `authenticate="false"` and deletes the push log older than the caller's `daysToKeep`. The three merge request services take any `mergeRequestId`, a hidden one's too, call the inner services with authorization disabled, move its head and status, dismiss approvals and queue a `synchronize` event; `check#MergeRequest` answers `mergeableEnumId`.
Evidence:
- `lib.rs:1435` `Some(target) if Path::new(target).is_absolute() => PathBuf::from(target),`; `:1442` `let target = fs::FsStore::init(&path, &definition.branch)?;`; `:1456` `target.compare_and_set_ref(&name, current, head.id)`
- `service/mod.rs:244-245` `if flag(parameters, "contentRepository") { if let Err(err) = provider.setup_lfs(&id, &crate::attributes::DEFAULT_LFS_PATTERNS) {` against `:261` `if let Err(err) = moqui_core::user::authorize_own(GIT_ARTIFACT_TYPE, &id, "update") {`
- `service/hosting.rs:1454` `let Some((provider, id)) = provider_and_id(parameters, true) else {`; `:1476` `let user_id = text(parameters, "userId");`; `:1551` `if allowed(parameters, "update").is_none() { return none(); }` (the sibling)
- `service/mirror.rs:361` `let only = text(parameters, "mirrorId");`
- `GitReviewServices.xml:892` `target: mr.targetRef, checkOnly: true, includeHidden: true}).disableAuthz().call()`; `:943` `.disableAuthz().updateAll({statusId: 'GmrrRequested'})`
- `runtime/components/base/framework/service/org/moqui/resource/FileServices.xml:695-696` `.name('org.moqui.git.GitServices.export#GitRepository').parameters({repositoryId: drive.repositoryId, targetPath: targetPath || null})`
Not confirmed: which routes let a request name a service. No JSON-RPC route was found, and no resource of `moqui.rest.xml` names these services. The System "service run" screen, the load runner and the agent tool exposure were not traced; they decide who reaches these, including the three that need no service authorization.
Suggested fix: put the right in each service: the delete right on the repository for export, fetch and the older mirror; `targetPath` only with authorization disabled or under a fixed directory; refuse `queue#GitWebhookPush`, `run#GitRepositoryMirrors`, `clean#GitUpdates` and the three merge request services without authorization disabled, as `queue#PushRuns` is refused.

### C8. Secret masking misses what is not one log batch  severity: Low  confidence: confirmed in code
Where: `crates/moqui-git/src/ci/log.rs:98-121`, `:217`; `crates/moqui-git/src/ci/runner_http.rs:413-417`; `crates/moqui-git/src/ci/trust.rs:291`
Reached by: a step of a trusted job that has a secret (the code a pusher to a protected branch or an environment's branch chose), read by anyone who views the run.
What happens: a secret is masked only inside the text of one `POST jobs/<id>/log` call. A value that falls across two batches is stored whole in two chunks. The `message` of `POST jobs/<id>/result` (500 characters) and artifact and report content are not masked. When the job's secrets cannot be read for masking, the error is logged and the log is stored with nothing masked. A value shorter than 4 characters is never masked.
Evidence:
- `log.rs:217` `let masked = trust::mask(text, &patterns(entity, job));` (the one call; `grep mask` over `ci/` finds it only in `log.rs` and `trust.rs`)
- `log.rs:115-117` `let made = Arc::new(made.unwrap_or_else(|err| { tracing::error!(job = %id, "the secrets to mask in a job's log were not read: {err}"); Vec::new()`
- `runner_http.rs:417` `.map(|message| message.chars().take(500).collect());`
- `trust.rs:291` `const MASK_MIN: usize = 4;`
Not confirmed: whether the runner sends whole lines only and so keeps a one-line secret in one batch (`LogSender` was not read whole). The map states that a step with a secret can send it elsewhere; this is about what the server shows.
Suggested fix: refuse to store log text while the mask patterns cannot be read, keep a tail of the last batch to match across the boundary, and mask the result message.

### C9. A loopback socket peer counts as a secure transport  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/git_http.rs:293-298`
Reached by: a client that reaches the server over plain HTTP through a reverse proxy on the same host.
What happens: credentials and CI tokens are taken when the socket peer is loopback. Behind a proxy on the same host every request's peer is loopback, so `allow-http="false"` and the `X-Forwarded-Proto` test refuse nothing, and a password, an access token, a job token or a runner token sent over plain HTTP to the proxy is accepted. The refusal is also only advice: git sends the credential after the 401 challenge, which the server gives over plain HTTP too.
Evidence:
- `git_http.rs:294-297` `over_tls || forwarded_https(headers, peer.ip(), state.guard.conf().addressing()) || peer.ip().is_loopback() || state.factory.conf_flag("git-server", "allow-http", false)`
- `git_http.rs:183-186` (`client` is the proxied client address; `secure` is given `peer`)
Not confirmed: how an edge node's link presents its peer.
Suggested fix: when a proxy is believed, test the client address the proxy names and its `X-Forwarded-Proto`, not the socket peer; send no `WWW-Authenticate` challenge on a request that is not secure.

### C10. `fork#GitRepository` uses the new `repositoryId` as a directory name without checking it  severity: Low  confidence: confirmed in code (reach to check)
Where: `crates/moqui-git/src/service/review.rs:81-97`; `crates/moqui-git/src/lib.rs:479`; `crates/moqui-git/src/fork.rs:181-188`
Reached by: a caller of `fork#GitRepository` with view of a `local` source repository. The only caller found is `runtime/components/addon/mr-mantle/service/mantle/smithy/Smithy.js:1051`.
What happens: `localPath` is refused without authorization disabled, but the fork's `repositoryId` is taken as given and joined onto `runtime/git/`. An id with `..`, or an absolute one, makes the bare repository directory outside `runtime/git`.
Evidence:
- `review.rs:81` `let Some(id) = text(parameters, "repositoryId") else {`; `:92-94` `let forked = provider.fork( &source_id, id.trim(),`
- `lib.rs:479` `None => self.inner.runtime_dir.join("git").join(repository_id),`
- `fork.rs:188` `fs::FsStore::init(&fork.path, &fork.branch)?;`
Not confirmed: what id Smithy passes (slice 17); the `id` field type's length limit.
Suggested fix: require the new id to pass `server::path::check_path` as one segment, in `fork_repository`.

### C11. `delete#GitRef` deletes any ref, a merge request's head included  severity: Low  confidence: likely
Where: `crates/moqui-git/src/service/hosting.rs:631-665`; `crates/moqui-git/src/hosting.rs:406`
Reached by: a user with the delete right on the repository, `DELETE /rest/s1/moqui/git/{repositoryId}/refs?refName=refs/merge-requests/<n>/head` or the service.
What happens: a `refName` that starts with `refs/` is used as given, and `write_refs` checks that a name is a branch or tag only when the ref gets a new value. A delete of `refs/merge-requests/<n>/head` (a hidden merge request's too, by its number) or of any other ref of the store passes. The merge request then cannot merge and its commits become unreachable for gc.
Evidence:
- `service/hosting.rs:641-642` `let full = if name.starts_with("refs/") { Some(name.clone())`
- `hosting.rs:406` `if write.new.is_some() && !valid_ref_name(&write.name) {`
Not confirmed: `provider.ref_of` for a name that is not a branch or tag was not read by me; whether an application's gitECA pre rule refuses it.
Suggested fix: apply `valid_ref_name` to deletes too in `write_refs`.

### C12. A revision that is a full ref name reads any ref of the store but a hidden merge request's head  severity: Low  confidence: likely
Where: `crates/moqui-git/src/browse.rs:140-150`, `:102-106`; `crates/moqui-git/src/fs.rs:258`, `:340-386`
Reached by: a viewer of a `remote` (mirror) repository, `revision=refs/moqui-incoming/heads/<branch>` on `get#GitLog`, `get#GitBlob`, `get#GitTree`, `get#GitArchive` (REST `commits`, `blob`, `tree`), and `GET .../refs` with no `refType`.
What happens: `resolve_commit` reads any `refs/...` name and leaves out only hidden merge request heads. A mirror's fetch stages the remote's branches under `refs/moqui-incoming/` before its gate (the gitECA pre events of source `fetch`) passes them, and they stay when a fetch is cut short. During that time a viewer reads a branch the gate has not passed, or refused.
Evidence:
- `browse.rs:140-141` `} else if revision.starts_with("refs/") { match store.read_ref(revision)? {`
- `fs.rs:258` `const INCOMING: &str = "refs/moqui-incoming/";`
- `crates/moqui-git/src/service/mod.rs:442` `_ => "refs/",`
Not confirmed: how long the staged refs exist in practice. Upload-pack does not advertise them (`reach.rs:298-300` keeps `refs/heads/`, `refs/tags/` and merge request heads).
Suggested fix: resolve by name only `refs/heads/`, `refs/tags/` and readable `refs/merge-requests/`, and list only those.

### C13. Approvals stay when a merge request's target changes  severity: Low  confidence: likely
Where: `GitReviewServices.xml:508`, `:520-535`; `crates/moqui-git/src/service/hosting.rs:1905-1917`, `:2070-2084`
Reached by: the merge request's author (view is enough for one pushed for review), `PATCH /rest/s1/moqui/git/{id}/mergeRequests/{n}` with `targetRef`.
What happens: the author moves an approved merge request to another branch. Approvals are rows of the merge request, counted against the new target's rules; with `dismissStaleApprovals` they are compared with the head, which did not change. Reviews given for a change into an unprotected branch count for a protected one. A user with the update right must still call merge.
Evidence:
- `GitReviewServices.xml:508` `if (ec.user.userId !== mr.authorUserId && !access.canUpdate)`; `:527` `fields.targetRef = target`
- `service/hosting.rs:1914` `.filter(|reviewer| head.is_none() || field(reviewer, "reviewedCommitId").as_deref() == head)`
Not confirmed: whether an application (Mantle) resets approvals in its own rule for `updated`.
Suggested fix: set approvals back to requested when `targetRef` changes.

### C14. The services' repository checks pass when `AT_GIT_REPOSITORY` authorization is off  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/authz.rs:502-504`; `crates/moqui-git/src/service/mod.rs:143-153`
Reached by: any signed-in user through `/rest/s1/moqui/git`, on a server whose conf sets `<artifact-execution type="AT_GIT_REPOSITORY" authz-enabled="false"/>`.
What happens: the git server refuses to run in that state "or every check would pass" (`server/mod.rs:476-486`), but the services have no such guard, so every read and write service allows every caller. The default is on.
Evidence: see B9.
Not confirmed: nothing further; this is the consequence of a conf mistake.
Suggested fix: make `provider_and_id` refuse as `server::provider` does.

### C15. `delete#GitRepository` leaves the repository's push mirror rows  severity: Low  confidence: to check
Where: `crates/moqui-git/src/storage.rs:160-171`
Reached by: whoever deletes a repository that has `GitRepositoryMirror` rows.
What happens: the list of hosting tables deleted with a repository names `GitWebhook` and not `GitRepositoryMirror`. Either the mirror rows, with their encrypted credentials, outlive the repository and attach to a later repository of the same id, or the entity's relationship to `GitRepository` makes the delete fail. The map (old lines 696, 717) says the repository's rows go with it.
Evidence: `storage.rs:160-170` `for name in [ GIT_UPDATE, GIT_MERGE_REQUEST, GIT_COMMIT_STATUS, GIT_WEBHOOK, GIT_BRANCH_RULE, GIT_LFS_LOCK, GIT_COMMIT_PUSH, ] { delete_where(entity, name, &of_repository)?; }`; `grep GitRepositoryMirror` over `crates/moqui-git/src` (non-test) finds only `server/push.rs`, `service/mirror.rs` and `mirror.rs`; `ci::delete_repository_rows` (`ci/mod.rs:299-341`) deletes the engine's rows only.
Not confirmed: whether a foreign key from `GitRepositoryMirror` to `GitRepository` exists in the database. A mirror reused under a new repository of the same id is still paused when its giver lacks the delete right, unless `storedAuthzDisabled` is Y.
Suggested fix: add `moqui.resource.GitRepositoryMirror` to the deleted tables, and cancel the repository's queued `GitWebhook` system messages there too.

### C16. A webhook URL may be plain http and carry a user and password; `remoteUrl` is shown to every viewer  severity: Low  confidence: confirmed in code
Where: `GitServices.xml:1123`; `crates/moqui-git/src/service/hosting.rs:1670`, `:322`
Reached by: a user with the delete right on a repository (`store#GitWebhook`); any user who may view a `remote` kind repository and reaches a screen that calls `find#GitRepositories`.
What happens: a webhook to `http://public-host/` is accepted, so commit messages, author e-mail addresses and the signature go in clear. A URL with `user:password@` is stored in the unencrypted `url` field, answered by `find#GitWebhooks`, and sent as basic authorization. A mirror URL refuses both. `find#GitRepositories` answers a mirror's `remoteUrl` to every viewer; nothing refuses a `remoteUrl` with a user and token in it, and an internal host name is shown too.
Evidence:
- `GitServices.xml:1123` `if (!/^https?:\/\/[^\s/]+/.test(target)) { ec.message.addError(ec.l10n.localize('A webhook URL is http or https')); return }`; `:1097` `webhookList.push({webhookId: hook.webhookId, repositoryId: hook.repositoryId, url: hook.url,`
- `service/hosting.rs:322` `("remoteUrl", field_value(row, "remoteUrl")),` in the map built for each row that passed `if may(&id, "view")` (`:267`)
Not confirmed: which application screens show `remoteUrl`; REST `get#Repository` does not answer it (`service/rest.rs:400-420`).
Suggested fix: use `smart_http::check_url` for a webhook URL; answer `remoteUrl` only with the delete right, redacted, and refuse one with a user or password where it is stored.

### C17. The run services put their parameters into the Docker API path and remove a container by any id  severity: Low  confidence: confirmed in code (reach to check)
Where: `crates/moqui-git/src/ci/driver/docker.rs:732`, `:769-792`, `:273-279`
Reached by: a caller with service authorization for `org.moqui.dev.InstanceServices.inspect#RunDocker` or `remove#RunDocker` (the engine calls them with ids the host answered).
What happens: `instanceRef` is formatted into `/containers/{id}/json` and `/containers/{id}?force=true&v=true` without encoding or a check that it is a container id, so a value with `/`, `..` or `?` names another path or query of the Docker API. `remove#RunDocker` force-removes the container `instanceRef` names with its volumes, whatever its labels; only the label listing is held to this server's label. The services check no permission in their bodies.
Evidence:
- `docker.rs:732` `let response = match host.send(Method::Get, &format!("/containers/{id}/json"), None, CALL_TIMEOUT) {`
- `docker.rs:276` `&format!("/containers/{id}?force=true&v=true"),`
- `docker.rs:769` `let mut ids: Vec<String> = text(parameters, "instanceRef").into_iter().collect();`
Not confirmed: who passes service authorization for these services outside the engine (the instance screens belong to another slice).
Suggested fix: accept only hex container ids, encode path segments, and remove a container only when it carries this server's label.

### C18. Unauthenticated requests take a git worker, and one call can walk every repository  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/git_http.rs:251`, `:345`, `:432`; `crates/moqui-git/src/server/mod.rs:262-279`; `GitReviewServices.xml:766-767`; `crates/moqui-git/src/service/hosting.rs:179-181`, `:267`
Reached by: anyone, `ANY /git/...` or `/ci/runner/...`; any signed-in user, `GET /rest/s1/moqui/hosting/mergeRequests`; a user with the delete right on a repository, for webhooks and mirrors.
What happens: git, LFS and the runner REST share one pool (`max-concurrent` 4, `max-queued` 16) and a request takes a worker before its credentials are looked at, so a burst of requests with no or bad credentials makes signed-in clones and runner calls wait or be answered 503; the per-client rate limits are the only bound. `find#MergeRequests` calls `find#GitRepositories` with `pageNoLimit`, which reads every `GitRepository` row and checks view on each, with a `ResourceDrive` lookup for each one the user has no record for. Nothing caps a repository's webhooks or mirrors, and the retry job and the mirror queue each send one after another, so one repository's slow endpoints delay the others'.
Evidence:
- `git_http.rs:432` `let submitted = server::pool(&factory).try_submit(Arc::clone(&factory), move || {` (the runner REST, on the git pool; the token is read inside the job)
- `GitReviewServices.xml:767` `.parameters({repositoryIdList: wanted.length ? wanted : null, includeArchived: true, pageNoLimit: true}).call()`
- `service/hosting.rs:179-180` `if flag(parameters, "pageNoLimit") { return (0, usize::MAX); }`
- `GitServices.xml:1252` `.orderBy('initDate').limit(200).disableAuthz().list())` then one send after another
Not confirmed: the rate limits that apply to these paths (web protection, another slice).
Suggested fix: answer a request with no or malformed credentials before it is given a pool worker where the answer needs no repository; bound `find#MergeRequests` for REST callers; cap webhooks and mirrors per repository and bound each queue pass by time.

### C19. Runner tokens never expire, and a pool of registered runners may take untrusted runs  severity: Low  confidence: confirmed in code
Where: `crates/moqui-git/src/ci/token.rs:150-160`; `crates/moqui-git/src/ci/service/pools.rs:162-193`
Reached by: an operator (`GIT_CI_ADMIN`) who stores a pool; then whoever opens a merge request from a fork.
What happens: `runner_of` accepts a runner token while its row is `active`; there is no expiry, rotation or source binding. `store#RunnerPool` accepts `poolKind` `registered` with `trusted` false, so an approved run of a fork's code runs on a machine nothing cleans between jobs and reads the runner token as in C2. The documentation says to use such a pool for trusted runs; the code does not hold it to that.
Evidence:
- `token.rs:157-158` `.eq("tokenHash", Value::string(hash(token)))` `.eq("statusId", Value::string("active"))`
- `pools.rs:162-165` `for name in ["trusted", "enabled"] { if parameters.contains_key(name) { pool.set(name, yes_no(flag(parameters, name)));` and `:186-188` (the only rule on a registered pool is the `ownerId` with `run-check-service`)
Not confirmed: nothing further.
Suggested fix: refuse a registered pool that takes untrusted runs, and expire runner tokens.

### C20. Pushed trees are not checked for unsafe names, and `write_commit` has no limits  severity: Info  confidence: confirmed in code
Where: `crates/moqui-git/src/server/pack_in.rs:269-277`; `crates/moqui-git/src/checkout.rs:196-226`
Reached by: a pusher (stored trees); an administrator's component deploy for the write.
What happens: a tree with entries named `.git`, `..`, or with `/` is stored and served to clones. `write_commit` skips `.git`, `.`, `..`, names with `/`, links and submodules, so nothing is written outside the target; it has no entry count, depth or byte limit and no duplicate-name check, where `archive.rs` has all four. `.GIT` and `\` are not skipped.
Evidence: `checkout.rs:200` `if name == ".git" || name == "." || name == ".." || name.contains('/') {`; `:209` `} else if entry.mode.is_link() || entry.mode.is_commit() { written.skipped.push(relative);`
Not confirmed: none; a deployed commit is code the administrator chose to run.
Suggested fix: share `archive.rs` `entry_name` and its limits with `write_commit`; consider refusing unsafe tree entry names at push.

### C21. `get#AuthorSigned` answers for any user id or e-mail address  severity: Info  confidence: to check
Where: `crates/moqui-git/src/service/rest.rs:546-565`
Reached by: a signed-in viewer of a repository, `GET /rest/s1/moqui/hosting/agreement?repositoryId=..&authorEmail=..` (or `authorUserId`).
What happens: the caller's `authorUserId` or `authorEmail` goes to `agreement-check-service` with authorization disabled, and `signed`, `message` and `signUrl` come back. For a public repository any account learns whether an address signed its agreement.
Evidence: `rest.rs:555-556` `let email = text(parameters, "authorEmail"); let user = text(parameters, "authorUserId").or_else(…)`; `rest.rs:513` `call_hook("agreement-check-service", parameters)`
Not confirmed: what the application's service answers (slice 17); no service is set by default.
Suggested fix: answer for another author only to a caller with the update right.

## D. Not settled

- Which transports gix accepts in `fs::fetch` (`ssh://`, `file://`, a plain path, `git://`, `ext::`), whether it spawns `ssh` or `git` for them, and whether its HTTP client follows a redirect and asks the credential callback (`fs.rs:310`) for the redirected host. gix-transport was not read; the only evidence is `GitServices.xml:181-183` and a comment at `Cargo.toml:306`.
- Which routes let a request name a service (the System "service run" screen, the load runner, the agent tool exposure). It decides who reaches the services of A12 and C7, C10 and C17.
- `moqui_core::user::internal_login_user`: whether it refuses a disabled or locked account. It logs in the user of an LFS token (15 or 60 minutes after it was issued, `lfs.rs:399`) and of an SSH git command (`server/mod.rs:903`).
- A job token on the LFS endpoint: `serve_lfs` passes a `Bearer mqcj_...` header to `authenticate_with` and so to `login_user_key` (`lfs.rs:405`, `server/mod.rs:514-520`), so a job that fetches LFS objects is answered 401 and counted toward the `ci-token-failure` ban. I did not find a path by which a job reads LFS objects.
- A quarantine directory (`objects/incoming-*`, `runtime/tmp/git-*-incoming-*`, `git-import-*`) left by a killed process: no sweep was found; `gc.rs` was not read.
- Whether a gix error's text can carry a `remoteUrl`'s user and password into `GitRepository.lastFetchError` (`lib.rs:793`); only the prefix is redacted (`fs.rs:331`).
- Whether the service facade logs or audits parameter values (`credential`, `password`, `secret`, `accessToken`, `value`, `token`) of `store#GitRepositoryMirror`, `fetch#GitRefs`, `store#GitWebhook`, `store#CiSecret` and `store#CiEnvironment`.
- `moqui_lib::http::RestClient` builds reqwest without `no_proxy()`, so `HTTPS_PROXY` in the server's environment would be honoured and the public-only resolver would check the proxy's name. `internal_address` has no 6to4 (`2002::/16`) or Teredo case (`net.rs:55-72`). Neither was tested.
- The container: an image's `VOLUME` makes an anonymous volume on the host that the pool's `diskMb` and the tmpfs sizes do not bound (removed with the container, `v=true`). `valid_egress` refuses `host` and `container:`; a Podman `ns:<path>` mode is not refused. Both are an operator's choice of image and pool; neither was tried.
- `moqui_core::web::send_file_response` with an artifact's `name` (a runner's query parameter, at most 200 characters, no slash) as the file name: the header encoding was not read.
- `get#MergeRequest` and `get#MergeRequestDiff` (REST GET) call `sync#MergeRequestHead` with authorization disabled for a merged or closed merge request (`GitReviewServices.xml:428`, `:860`), which can set a missing head ref from the recorded head: a write on GET, limited to restoring that ref. `set_merge_request_head` was not read.
- The web protection sentences of old line 688 (a page-URL git request checked by both paths, the `git-anonymous` limit) and the two imported-merge-request sentences of old line 694 were not traced.
- `ci-artifact://` `read_bytes` reads an artifact whole into memory (`ci/location.rs`, up to `max-artifact-bytes`); which callers read such a location that way was not traced.
- `gc.rs`, `lease.rs`, `events.rs` (the gitECA dispatch and what a rule's script is given), `merge.rs` and `file_commit.rs` were not read.

## E. For other slices

- Slice 17 (mr-boss): `ironstone.projects.CodeServices.create#Repository` passes a project manager's `importUrl` to `import#GitRepository` with `.disableAuthz()` (`CodeServices.xml:244`); see C1.
- Slice 17 (mr-boss): `Projects/Code/RepositoryDetail/Settings.xml` transitions `saveMirror`, `fetchNow`, `exportRepository`, `importRepository` rest on `ec.user.isInGroup('ADMIN')` in the transition script; `saveMirror` accepts `file://` and `ssh://` and writes through `update#moqui.resource.GitRepository`.
- Slice 17 (mr-mantle): the `repositoryId` Smithy passes to `fork#GitRepository` (`Smithy.js:1051`) must be a safe single segment (C10). `SmithyImport.js` (near line 2023) calls `store#` and `delete#GitRepositoryMirror` through `hostCall`; with authorization disabled the row gets `storedAuthzDisabled` Y and its pushes are never held to the giver's right.
- Slice 17: reads through `/rest/s1/moqui/git/{id}` never ask `rest-write-check-service`; an application rule that narrows reads below `AT_GIT_REPOSITORY` view is not applied there. `handle#GitReviewThread` must refuse a `threadId` of another merge request; the framework passes it unchecked (`service/rest.rs:920-923`). Merge request `description`, review `note` and commit-status `description` are stored with `allow-html="any"` or unbounded; job log text, test failure messages and artifact names are a job's output; rendering is the application's.
- Files and drives slice: a drive member's level maps to repository rights (`server/mod.rs:606-611`) through `get#DriveAccess`, called with authorization disabled. `FileServices.export#Drive` forwards the caller's `targetPath` to `export#GitRepository` and its `targetLocation` to `ec.resource.writeZip` at drive level 3 (`FileServices.xml:680-681`, `:695`, `:718`). Drive creation passes the caller's `localPath` into a new `GitRepository` for storage `gitLocal`.
- Accounts and keys slice: `create#UserAccessToken` has no maximum `expireDays` and no scope (`crates/moqui-core/src/service/user_keys.rs:223-227`); login keys are stored as an unsalted hash; an access token is the git password and an `api_key` for REST alike.
- Admin screens slice: `System/Resource/GitRepositoryDetail.xml` reaches `export#GitRepository` (`targetPath` anywhere) and `import#GitRepository` (`source` a server directory, another repository, or a URL fetched with the repository's stored credentials), and sets the older push mirror's fields.
- Instance and host slice: the seed `InstanceHost` `LocalDocker` (`http://127.0.0.1:2375`, no TLS) and the `fake` host type are in `ServerEntities.xml` seed data; the run services check no permission of their own (C17).
- SSH slice: the git channel has no input byte limit and relies on the 600 second connection inactivity timeout (`ssh/git.rs:77-92`, `ssh/server.rs:71`).
- Web protection slice: the `git-anonymous` rate limit does not bound a gzip upload-pack body's inflated size (C3); `/git/` and `/ci/runner/` share one pool with authentication inside the job (C18); a loopback peer is `secure` for git and the runner REST (C9).
- Outbound and HTTP client slice: the proxy and 6to4 notes in D; webhooks may be plain `http://` to public addresses; a webhook delivery sends `traceparent` and `tracestate` to the third-party URL (`service/hosting.rs:1696-1699`).
- Component deploy slice: `GitProvider::fetch_branch` (`checkout.rs:56-82`) fetches `request.url` through gix with no scheme or address rule; `write_commit` has no size limits (C20).
