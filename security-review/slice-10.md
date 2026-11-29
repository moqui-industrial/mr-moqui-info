# Slice 10: cluster transport, edge node and its link, gRPC listener

## Read

Map (frozen copy): lines 1-18, 23, 308-323, 390-391, 412-414, 793-874, 1344-1350, all read. Line 785 (the SSH cluster
channel) was read too because it belongs to this slice.

Read whole:
- `crates/moqui-host/src/cluster_edge/mod.rs`, `listen.rs`, `grpc.rs`; `cluster_notify.rs`; `tls_pin.rs`;
  `grpc_listen.rs`; `http/test_peer.rs`
- `crates/moqui-host/src/edge_link/pair.rs`, `store.rs`, `down.rs`
- `crates/moqui-core/src/edge/delegate.rs`
- `runtime/components/base/framework/data/EdgeSetupData.xml`; the `<edge>` element and the cluster and edge
  `default-property` lines of `MoquiDefaultConf.xml`
- `docs/Run-Deploy.md` "Cluster" and "A local server with an edge node"

Sampled (the functions named, not the whole file):
- `edge_link/accept.rs`: the acceptor, `serve`, `serve_pairing`, `serve_up`, `serve_down`, `PairAttempts`, `hello()`,
  and the `Link` service's `probe`, `pair`, `hello`, `ping`, `deliver`, `put_content`, `signal`, `replicate`,
  `get_offer`, `configure`, `unpair`. Not `admit()`, the pool registry, takeovers, `keep_member_links`.
- `edge_link/dial.rs`: the `LocalLink` service and `connect_down`. Not the dialer loop or the edge member list.
- `edge_link/web.rs` (header lists, `target`, `forward`), `tunnel.rs` (`ports`, `row_bind`, `listen`, `connection`),
  `mod.rs` (constants, answers), `queue.rs` (`receive`, `receive_content`, `from_proto`), `replicate.rs` (`batch_of`),
  `signal.rs` (`edge_takes`, `local_takes`, `receive`)
- `moqui-core/src/cluster/mod.rs`: `start`, `generate_cert_pair`, fingerprints, `apply_remote`, `live_peer_urls`,
  `peer_ssh_fingerprint`. Not the sender loop and outbox.
- `moqui-core/src/edge/queue.rs` (`apply`, `apply_item`, `store_received`, `finish`, `remove_stale_received`),
  `replica.rs` (`read_changes`, `apply_batch_rows`), `setup.rs` (`apply_local`, `check_pass`), `mod.rs` (`NodeRole`)
- `moqui-core/src/service/edge.rs` (`create_pairing_code`, `get_replica_values`), `context/factory.rs` (the cluster
  pair at boot), `web/address.rs` (`for_node`)
- `ssh/cluster.rs` and the cluster parts of `ssh/server.rs` (`auth_publickey`, `exec_request`)
- `pass_authority/mod.rs` lines 15-215; `http.rs` accept loop, `health`, `metrics`; `http/serve.rs` `h2_answer`,
  `grpc_routes`, head of `serve_request`; `term/access.rs` `place` and `check`
- `notws.rs` `fan_out_notice`; `MoquiLib.js` and `WebrootVue.qvt.js` notification functions
- Subscribers of the bus topics: `moqui-devkit/src/deploy/git.rs` (`install`, `apply_remote`, `gate_remote`),
  `live_settings/mod.rs` (`install`), `guard_share.rs` (listener)
- `EdgeServices.xml` (every service's head; a few bodies), the Edge Node and Edge Clients screens (transition list,
  `Connect.xml`, part of `Clients.xml`)
- Queue handlers' role checks only: `moqui-mail/src/edge_mail.rs`, `service/chat_bridge_edge.rs`,
  `service/call_media.rs`
- Example confs: the property lines of each file by grep, not their comments

Not reached: `proxy_header.rs`, `grpc_client.rs`, `edge.rs`, `edge_link/hook.rs`, `offer.rs`, `hosts.rs`,
`balance.rs`, `members.rs`, `member_key.rs`, `front.rs`, `link_names.rs`, `probe.rs`, `xmpp_domain.rs`,
`pass_authority/client.rs` and the rest of `pass_authority/mod.rs`, `moqui-core/src/edge/` `claims.rs`, `pool.rs`,
`cluster_state.rs`, `cluster_list.rs`, `calls.rs`, `sip.rs`, `media.rs`, `owner.rs`, `hosts.rs`, `conf.rs`,
`cluster/direct.rs`, the bodies of the delegated call, SIP, IVR and voicemail services, the wizard screens other than
Connect, and the Run-Deploy sections for all-in-one, pools, standby, edge cluster, front and full stack. The map's
long paragraphs on pools, takeovers, edge clusters and front nodes (old lines 838-866) were not checked against code.

## A. Missing from the map

### A1. What a holder of the cluster certificate can do, by topic  [PEER]
Draft: A peer's message is applied by `moqui_core::cluster::apply_remote`, which clears caches for
`entity-cache-invalidate` and publishes every topic on the local bus. No service or script is called by the transport
itself. What follows is each subscriber's. `notification-message`: the body, less `routeUserIds`, is sent as JSON text to
the open `/notws` sockets of the users the body names that follow its `topic`, and to a TUI link of such a user.
`collab-update`, `calc-update`, `calc-presence`: the co-editing rooms. `session-end`: this process's live copies of the
named sessions are dropped. `rtc-signal`: the call media driver and the SIP engine (kind `sip`). `runtime-settings`:
a timed override of a logging or telemetry setting from the catalog, at most 24 hours. `component-deploy`: the member
writes the files of the named commit (`to`) of a component kept in a database repository and loads or reloads it;
with `component-deploy` `require-passed-run` false (the default) any commit of that repository is taken.
`web-ban`: a ban or lift of a client address, taken only when `from` is a live member row. `edge-state`: the host
table and replicated copies are read again, or links closed. `edge-replica-note`: replication notes. A body with
`clearAll` on `entity-cache-invalidate` clears every list cache and retires sessions whose rows are gone.
Evidence: `crates/moqui-core/src/cluster/mod.rs:493` `pub fn apply_remote(...)` ... `notify::publish(topic, message)`
Evidence: `crates/moqui-host/src/notws.rs:679` `let slots = lock(sockets()).of_users(&users);` and `:688` `let text = client_body.to_string();`
Evidence: `crates/moqui-devkit/src/deploy/git.rs:1031` `if let Err(err) = gate_remote(factory, &name, &to)` and `:799` `if !super::require_passed_run(factory) { return Ok(()); }` and `:1058` `git.write_tree(&id, Some(&to), &staged)`
Evidence: `crates/moqui-host/src/guard_share.rs:74` `moqui_core::cluster::is_live_member(&factory, &facade, &told.from)`
Evidence: `crates/moqui-core/src/live_settings/mod.rs:124` `crate::notify::subscribe(crate::notify::RUNTIME_SETTINGS, listener)`
Goes in: Cluster (replaces the open question at old line 1344)

### A2. The cluster listener before the certificate check  [ANON]
Draft: An unauthenticated connection to the cluster port reaches the TCP accept, a connection slot and the rustls
handshake, nothing else. The slots are 64 shared, at most 8 from one source (an IPv6 /64 is one), and 64 more for the
addresses the `ClusterMember` rows' `clusterBaseUrl` hosts resolve to (read every 30 seconds). A connection past its
slot is closed. The handshake has 10 seconds. The client certificate is mandatory; its SHA-256 must equal this
member's `cluster_tls_cert` and the handshake signature must verify, so the certificate alone is not enough. No HTTP
is read before that. The verifier does not check the certificate's validity dates or the host name. After the
handshake: an HTTP/1.1 head of at most 16 KiB, a body of at most 16 MiB (413 above it) read within 10 seconds; on
HTTP/2 a header list of 16 KiB.
Evidence: `crates/moqui-host/src/cluster_edge/listen.rs:45` `pub(super) const MAX_CONNECTIONS: usize = 64;` `:47` `pub(super) const PER_SOURCE: usize = 8;` `:237` `let member_slots = SourceSlots::new(MAX_CONNECTIONS, 0);`
Evidence: `crates/moqui-host/src/cluster_edge/listen.rs:277` `tokio::time::timeout(CLIENT_IO, acceptor.accept(stream))`
Evidence: `crates/moqui-host/src/cluster_edge/mod.rs:585` `PinVerifier::new(Pin::Certificate(material.digest), true, provider)`
Evidence: `crates/moqui-host/src/tls_pin.rs:72` `Pin::Certificate(digest) => Sha256::digest(end_entity.as_ref()).as_slice() == digest` and `:128`-`:130` `_server_name: &ServerName<'_>, ... _now: UnixTime,`
Evidence: `crates/moqui-host/src/cluster_edge/listen.rs:427` `if declared.is_some_and(|length| length > BODY_LIMIT) { return status(413); }`
Goes in: Cluster

### A3. Cluster material: how it is made, shared and compared  [LOCAL]
Draft: `cluster_tls_cert` and `cluster_tls_key` ship as `CHANGEME`. With both still `CHANGEME`, startup makes one
self-signed pair (common name `moqui-cluster`, valid 10 years) and appends both to `runtime/.env`; one set without the
other stops the start. Members share the pair by copying `.env`. `cluster::start` writes this member's row with
`sessionKeyFingerprint` (SHA-256 hex of `session_cookie_key`, no salt) and `certFingerprint` (SHA-256 hex of the
certificate), and refuses to start when a live member's row has another value of either. The comparison runs at
start only, against rows whose heartbeat is live. `cluster_base_url` empty is `https://127.0.0.1:8444`. No example
conf sets `cluster_bind_address`, and `MoquiDevConf.xml` does not, so `./moq run` binds 8444 on every interface.
Evidence: `crates/moqui-core/src/context/factory.rs:1895` `remember_generated(generated, set_by_boot, "cluster_tls_cert", cert_b64);`
Evidence: `crates/moqui-core/src/cluster/mod.rs:787` `.checked_add(jiff::Span::new().years(10))`
Evidence: `crates/moqui-core/src/cluster/mod.rs:873` `session: sha256_hex(session_key.as_bytes()),`
Evidence: `crates/moqui-core/src/cluster/mod.rs:435` `reject_peer_mismatch(&facade, factory, &instance_id, &fingerprints)?;` (the only call)
Evidence: `crates/moqui-core/src/cluster/mod.rs:916` `format!("https://127.0.0.1:{}", cluster_port()?)`
Evidence: `grep -rn cluster_bind_address runtime/conf` has no hit
Goes in: Cluster

### A4. Probe is anonymous and answers the edge node's Hello  [ANON]
Draft: Any client that offers ALPN `moqui-edge-pair/1` to an edge node's HTTPS port and sends role `C` may call
`Link.Probe` with no certificate. The answer is the node's Hello and its link key fingerprint: the binary version,
link version, built features, capabilities, public names, instance id, node name, `node_role`, the media address and
TURN URLs, and the SIP addresses, domain and registrar flag. The connection has 30 seconds, 4 calls and 2 streams,
and holds a web protection connection slot.
Evidence: `crates/moqui-host/src/edge_link/accept.rs:2684` `async fn probe(...)` ... `:2687` `hello: Some(self.server.hello()),`
Evidence: `crates/moqui-host/src/edge_link/mod.rs:271` `binary_version: env!("CARGO_PKG_VERSION").to_string(),`
Evidence: `crates/moqui-host/src/edge_link/accept.rs:883`-`922` (`hello.node_role`, `hello.media_address`, `hello.turn_urls`, `hello.sip_address`)
Goes in: Edge node, `moqui-edge-pair/1`

### A5. Pairing code and pairing trust  [PEER]
Draft: A pairing code is 12 letters of a 32-letter alphabet (60 bits) from the TLS provider's random source, shown as
three groups of four. Dashes, spaces and case are ignored. Only `single_use_hash` of it is kept (the conf's simple
hash with the fixed single-use salt). `create#PairingCode` takes `validMinutes` 1 to 1440, default 60. A code is not
bound to a node id: the node that uses it names its own id. A node id that is revoked, or has no row, is paired by
any valid code with any key; one that is active with another key is refused. Every refusal of a code is one message.
The local node checks the edge node's web certificate against the built-in WebPKI roots and the host name of the URL;
there is no switch that turns the check off. The link key fingerprint it pins is the one the edge node tells inside
that connection. An operator may give the fingerprint to expect (`expectFingerprint`); with none, whoever holds a
valid certificate for that name receives the code and is pinned. A pairing is revoked by `revoke#EdgeClient` or the
node's own `Link.Unpair`: the row turns `EdgeClientRevoked`, its links close, and an up connection is admitted only
for a key whose row is `EdgeClientActive`.
Evidence: `crates/moqui-host/src/edge_link/store.rs:37` `const CODE_ALPHABET: &[u8] = b"ABCDEFGHJKLMNPQRSTUVWXYZ23456789";` `:426` `let mut random = [0_u8; 12];`
Evidence: `crates/moqui-host/src/edge_link/store.rs:441` `moqui_core::user::single_use_hash(&normalize_code(&code))`
Evidence: `crates/moqui-core/src/service/edge.rs:382` `.filter(|minutes| (1..=1440).contains(minutes))`
Evidence: `crates/moqui-host/src/edge_link/store.rs:164` `if active && key_changed { return Ok(Paired::Refused(` and `:35` `const BAD_CODE`
Evidence: `crates/moqui-host/src/edge_link/pair.rs:246` `None => roots.extend(webpki_roots::TLS_SERVER_ROOTS.iter().cloned()),` and `:420` `if expect.is_some_and(|expect| expect != fingerprint)`
Evidence: `crates/moqui-host/src/edge_link/store.rs:89` `.eq("statusId", Value::string(ACTIVE))` (in `link_up`)
Goes in: Edge node, `moqui-edge-pair/1`

### A6. The delegate list, the queue kinds and `_EDGE_`'s grants as shipped  [PEER]
Draft: The default conf lists 20 delegated services, all of calls and SIP: `CallServices.note#MediaEvent`,
`CallCaptionServices.get#CaptionSpeaker`, `store#CallTranscript`, `transcribe#CaptionAudio`,
`VoiceServices.receive#PhoneCall`, `note#PhoneLeg`, `note#TrunkStatus`, `record#AuthFailure`, `get#CallAudio`,
`SipDeviceServices.check#SipDeviceDigest`, `store#SipRegistration`, `receive#DeviceCall`, `IvrServices.route#IvrCall`,
`CallQueueServices.tick#QueueCall`, `CallTransferServices.expire#CallTransfer`, `refer#Call`,
`VoicemailServices.begin#Voicemail`, `check#VoicemailPin`, `act#PhoneVoicemail`, `get#PhoneVoicemailAudio`. No
`delegate` entry has `allow-anonymous`. It lists 9 queue kinds: `mail`, `mailOut`, `mailStatus`, `chatWebhook`,
`chatMedia`, `edgeEcho`, `callRecording`, `voicemail`, `callAudio`. The `EDGE_DELEGATE` artifact group has 30
services (those 20, the 9 handlers and `echo#Delegate`), each `inheritAuthz="Y"`, granted `AUTHZT_ALWAYS`
`AUTHZA_ALL` to the group `EDGE_DELEGATE`, whose only member is `_EDGE_`. The queue has no rule on which way a kind
travels: a receiver runs the handler of any kind its conf names, and each handler refuses the wrong role itself
(checked for `deliver#EdgeMail`, `deliver#EdgeOutboundMail`, `apply#EdgeWebhook`, `store#EdgeMedia`,
`store#EdgeCallAudio`; the others were not read). `deliver#EdgeMail` runs the delivery with authorization off and
takes the `authservId` and `spamHeaders` the item's payload names.
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:1438`-`1462` (the `delegate` entries), `:1415`-`1466` (the `queue-kind` entries)
Evidence: `runtime/components/base/framework/data/EdgeSetupData.xml:44`-`112` (30 `ArtifactGroupMember` rows, `inheritAuthz="Y"`), `:115` `authzTypeEnumId="AUTHZT_ALWAYS" authzActionEnumId="AUTHZA_ALL"`
Evidence: `crates/moqui-core/src/edge/queue.rs:1060` `let Some(handler) = settings.kinds.get(&item.kind).cloned() else {`
Evidence: `crates/moqui-mail/src/edge_mail.rs:326` `if on_edge_node(&factory) { return Err(LibError::new("deliver#EdgeMail runs on a local node, not on an edge node"` and `:348` `options.authserv_id = edge_authserv;` and `:360` `let _authz = ExecutionContext::with_current(ExecutionContext::disable_authz);`
Evidence: `crates/moqui-core/src/service/chat_bridge_edge.rs:443` and `:778`; `crates/moqui-core/src/service/call_media.rs:268`
Goes in: Edge node, Delegated calls, queue and replication

### A7. The replicated sets and their fields  [PEER]
Draft: Four sets are replicated by default. `mailRecipients`: `EmailAccount` (`emailAddress`, `accountKindEnumId`,
`statusId`, `emailServerId`), `EmailIdentity` (`emailAddress`, `emailAccountId`), `EmailServer` (`storeHost`).
`chatBridges`: `ChatBridge` (`typeEnumId`, `adapterName`, `statusId`, `webhookPublicKey`,
`webhookToleranceSeconds`). `voiceTrunks`: `VoiceTrunk` (`name`, `host`, `port`, `transportEnumId`,
`mediaEncryptionEnumId`, `providerProfileEnumId`, `authJson`, `registerFlag`, `emergencyCapable`,
`inboundAddresses`, `fromDomain`, `disabled`), `VoicePolicy` (the fraud policy fields), `PhoneNumber`
(`voiceTrunkId`). `voiceFallbacks`: `PhoneNumberFallback` (`voiceTrunkId`, `voicemailFlag`, `greetingLocation`,
`forwardNumber`, `forwardSeconds`, `forwardMaxConcurrent`, `forwardMaxPerDay`). The only credential among them is
`VoiceTrunk.authJson`, encrypted on the local node, sent as the entity facade reads it, and kept on the edge node in
`EdgeReplicaValue.fieldsJson` (`encrypt="true"`). No chat bridge secret, API key or inbound token is replicated.
Replication is one way: there is no call by which an edge node writes a replicated record back, and the edge node's
copies are read only there. `get#ReplicaValues` on the edge node returns each record's fields as stored, `authJson`
included, to a caller authorized for it; no screen calls it. `EdgeQueueItem.payload` and an item's content under
`dbresource://moqui/edge/content/` are not field-encrypted.
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:1419`-`1423`, `:1428`-`1430`, `:1469`-`1477`
Evidence: `runtime/components/base/framework/entity/VoiceEntities.xml:41` `<field name="authJson" type="text-long" encrypt="true"/>`
Evidence: `runtime/components/base/framework/entity/EdgeEntities.xml:278`-`279` `pkJson ... encrypt="true"`, `fieldsJson ... encrypt="true"`; `:140` `<field name="payload" type="text-very-long"/>`
Evidence: `crates/moqui-core/src/service/edge.rs:1213` `row.insert("fields".to_string(), moqui_lib::json::from_json(&value.fields));`
Goes in: Edge node, Delegated calls, queue and replication

### A8. Forwarded requests: where each trusted header is removed or set  [ANON]
Draft: On the edge node `forward` removes the hop-by-hop headers (and the ones `Connection` names), then
`forwarded`, `x-forwarded-for`, `x-forwarded-host`, `x-forwarded-port`, `x-forwarded-proto`, `x-real-ip`,
`x-moqui-edge-client`, `x-moqui-edge-proto`, `x-moqui-tunnel` and the node's own client-IP header, then `Host`; it
then sets `x-moqui-edge-client` to the client's `ip:port` and `x-moqui-edge-proto` to `https` or `http`. The client is
the edge node's own view (`guard.client_of`: the TCP peer, or a trusted proxy's header). `X-Moqui-Test-Peer` is
removed earlier, in `serve_request`, on every server and before the forward. `x-pass-client-ip` is not removed by
any host code; it reaches the member's scripts, which believe it only with a registered PASS client's secret
(`Account.js`). Only a WebSocket's extended CONNECT (`:protocol` `websocket`) is marked and re-made as a CONNECT with
that fixed protocol, so a client cannot open a `moqui-tunnel`. On the member the down connection is the only reader
of `x-moqui-edge-*`: a request with `x-moqui-edge-client` goes to the app whatever its path, the forwarding headers
are removed again, and the named address becomes both the request's peer (`ConnectInfo`) and its client
(`ClientAddr`), with `RequestVia::Edge`. A direct listener neither reads nor removes `x-moqui-edge-*`.
Evidence: `crates/moqui-host/src/edge_link/web.rs:85`-`95` (`FORWARDING`), `:612` `strip_forwarding(&mut headers, server.client_ip_header());` `:615` `headers.insert(CLIENT_HEADER, value);` `:617` `headers.insert(PROTO_HEADER, HeaderValue::from_static(scheme));`
Evidence: `crates/moqui-host/src/http/serve.rs:565` `request.headers_mut().remove(super::test_peer::HEADER);`
Evidence: `crates/moqui-host/src/http/serve.rs:215` `.is_some_and(|protocol| protocol.as_str() == "websocket");` then `:217` `request.extensions_mut().insert(ExtendedConnect);`
Evidence: `crates/moqui-host/src/edge_link/down.rs:155` `if request.headers().contains_key(CLIENT_HEADER) {` `:219` `super::web::strip_forwarding(headers, ...)` `:223` `remote: client,`
Evidence: `runtime/components/base/framework/service/org/moqui/public/Account.js:61` `forwarded = request.getHeader('x-pass-client-ip') || ''` with `clientRegistered(` at `:64`
Goes in: Edge node, Terminate hosts; Client IP

### A9. What a local node takes from its edge node besides requests  [PEER]
Draft: Beyond forwarded requests, tunnels, delegated calls and queued items, a local node acts on these values an
edge node sends. `LocalLink.Drain` sets or clears the member's own drain, so `/health` answers 503. `LocalLink.PutContent`
stores up to 64 MiB a call under `dbresource://moqui/edge/content/in/<node>/`. The Hello's instance id is written to
`runtime/.env` as `edge_node_id`, and its media address, TURN URLs, SIP addresses and TURN secret go into the
`CallMediaNode` and `SipNode` rows and memory. The edge member list names up to 64 addresses the node dials. At
Apply the offer's chat address is written to `.env` as `channels_public_url` (an `http` or `https` URL), and the
offer's PASS client id names the properties `pass_edge_client`, `pass_client_<id>_sites` and
`pass_client_<id>_callback` written there. A value with a line break is refused by the `.env` writer.
Evidence: `crates/moqui-host/src/edge_link/dial.rs:512` `async fn drain(...)` ... `member.drain(drain)`
Evidence: `crates/moqui-host/src/edge_link/dial.rs:483` `async fn put_content(` and `crates/moqui-core/src/edge/queue.rs:630` `if content.len() > MAX_CONTENT_BYTES {`
Evidence: `crates/moqui-core/src/edge/setup.rs:445` `let url = match offer.chat.public_url.trim() {` ... `:453` `&[(CHAT_PUBLIC_URL, url)],`
Evidence: `crates/moqui-core/src/edge/setup.rs:476` `let client = match offer.pass.client_id.trim() {` and `:516` `let sites_name = format!("pass_client_{client}_sites");`
Evidence: `crates/moqui-lib/src/env.rs:171` `if name.is_empty() || name.contains(['=', '\n', '\r']) || value.contains(['\n', '\r']) {`
Goes in: Edge node, Delegated calls, queue and replication

### A10. What a compromised edge node holds that the map does not say  [PEER]
Draft: A dedicated edge node holds the trunks' `authJson`, so it can register and place calls on the trunks with
their credentials, not only route calls. In terminate mode it sees the session cookies, passwords and second-factor
codes of everyone who signs in through a terminate host, staff included. It names the client address of every
forwarded request and tunnel, which the member's web protection, limits and logs use. It can drain members.
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:1470` `<entity name="moqui.call.VoiceTrunk" fields="...authJson,..."/>`
Evidence: `crates/moqui-host/src/edge_link/down.rs:223`-`224` `remote: client, client: client.ip(),`
Goes in: Edge node, SIP; Terminate hosts

### A11. gRPC listener: what is and is not applied  [ANON]
Draft: The gRPC listener admits each connection through web protection (`guard.admit`). With TLS the handshake has
10 seconds and ALPN is `h2` only. Without certificates it serves h2c with no handshake step; the PASS authority is
then left off unless the address is loopback or `pass_authority_grpc_insecure=true`, and the OTLP receiver is served
in clear with no such check. The tonic server is built with its defaults: no keepalive, request timeout or stream
limit is set in this code. A gRPC call on the HTTPS listener (content type `application/grpc`, `application/grpc+...`
or `application/grpc;...`, over HTTP/2) goes to the same routes before `serve_request`, so web protection's
per-request check, the URI length limit and the request deadline do not run for it, and the PASS authority's caller
address is the connection's TCP peer, never a proxy's header. A request for an edge node's terminate host and one for
a host that refuses framework routes are not taken as gRPC.
Evidence: `crates/moqui-host/src/grpc_listen.rs:256` `let Some(slot) = guard.admit(remote.ip()) else {` `:264` `None => Box::new(stream),` `:266` `tokio::time::timeout(std::time::Duration::from_secs(10), acceptor.accept(stream))`
Evidence: `crates/moqui-host/src/grpc_listen.rs:78` `if tls || bind.ip().is_loopback() || insecure {` (called only for the PASS routes)
Evidence: `crates/moqui-host/src/grpc_listen.rs:230` `tonic::transport::Server::builder().add_routes(routes).serve_with_incoming_shutdown(incoming, stop)`
Evidence: `crates/moqui-host/src/http/serve.rs:434`-`438` `if let Some(grpc) = grpc_routes(web, &request) { ... request.extensions_mut().insert(remote); let call = grpc.oneshot(request);`
Goes in: Host routes (the OTLP/gRPC ingest and PASS authority gRPC rows)

### A12. Received queue content and receipts  [PEER]
Draft: `PutContent` (both ways) keeps each upload at `dbresource://moqui/edge/content/in/<node>/<item id>.<uuid>`,
at most 64 MiB, in a transaction of its own. The node and item id are one path segment each (letters, digits, `-`,
`_`, `.`). A delivery may name only a location under its own item's prefix. The content is removed when its delivery
is answered; content with no delivery stays until the retention pass (`queue-retention-days`, 14). Each applied item
leaves one `EdgeReceipt` row for the same period. The receiver does not check a delivered item's payload size; the
1 MiB limit is the sender's at enqueue, and the message limit is 16 MiB.
Evidence: `crates/moqui-core/src/edge/queue.rs:611` `(Some(node), Some(id)) => Ok(format!("{CONTENT_IN}{node}/{id}."))` and `:639` `crate::entity::uuid_v4()?`
Evidence: `crates/moqui-core/src/edge/queue.rs:1033` `if !is_received(paired_node_id, &item.queue_item_id, &item.content_location) {`
Evidence: `crates/moqui-core/src/edge/queue.rs:1430` `fn remove_stale_received(resources, facade, cutoff)`
Evidence: `crates/moqui-host/src/edge_link/queue.rs:76` `payload: item.payload,` (in `from_proto`, no size check)
Goes in: Edge node, Delegated calls, queue and replication

## B. Stale or wrong in the map

### B1. The cluster topic list is short by three
Map says (old line 799): "one of the bus topics (`moqui_core::notify::TOPICS`): `entity-cache-invalidate`, `notification-message`, `collab-update`, `session-end`, `rtc-signal`, `runtime-settings`, `component-deploy`, `edge-replica-note` or `web-ban`"
Code says: `crates/moqui-core/src/notify/topic.rs:72` `pub const TOPICS: &[&str] = &[ENTITY_CACHE_INVALIDATE, NOTIFICATION_MESSAGE, COLLAB_UPDATE, CALC_UPDATE, CALC_PRESENCE, SESSION_END, RTC_SIGNAL, RUNTIME_SETTINGS, COMPONENT_DEPLOY, EDGE_REPLICA_NOTE, WEB_BAN, EDGE_STATE];`
Corrected text: one of the twelve bus topics (`moqui_core::notify::TOPICS`): `entity-cache-invalidate`, `notification-message`, `collab-update`, `calc-update`, `calc-presence`, `session-end`, `rtc-signal`, `runtime-settings`, `component-deploy`, `edge-replica-note`, `web-ban` or `edge-state`.

### B2. The cluster listener's connection limit
Map says (old line 799): "At most 64 connections."
Code says: `crates/moqui-host/src/cluster_edge/listen.rs:236`-`237` `let slots = SourceSlots::new(MAX_CONNECTIONS, PER_SOURCE); let member_slots = SourceSlots::new(MAX_CONNECTIONS, 0);`
Corrected text: At most 64 connections from addresses that are not members', at most 8 of them from one source (an IPv6 /64 is one), and 64 more for the addresses of the `ClusterMember` rows.

### B3. The SSH cluster channel is taken whenever the SSH server runs
Map says (old line 785): "The default transport is HTTPS, so the channel is off unless a member advertises SSH, and the SSH server must be listening."
Code says: `crates/moqui-host/src/ssh/server.rs:939`-`952` `if user == super::cluster::CLUSTER_USER { if super::cluster::is_cluster_key(public_key) { ... self.cluster = true; ... return Ok(Auth::Accept); }` (no check of `cluster_transport` or of a member row); `:1099`-`1112` `if self.cluster { ... tokio::spawn(super::cluster::serve_channel(...`
Corrected text: A member sends over SSH only to a peer whose base URL is `ssh://`. The receiving side is not conditional: whenever the SSH server listens, on its port and on an edge node's SSH tunnel to it, a login as `moqui-cluster` with the key derived from `cluster_tls_key` is accepted and its `cluster <topic>` channels are applied, whatever `cluster_transport` is.

### B4. `EDGE_DELEGATE` no longer starts with only the echo
Map says (old line 813): "the `EDGE_DELEGATE` artifact group, which starts with only the diagnostic `echo#Delegate`, must grant it"
Code says: `runtime/components/base/framework/data/EdgeSetupData.xml:44`-`112` (30 `ArtifactGroupMember` rows of `EDGE_DELEGATE`)
Corrected text: the `EDGE_DELEGATE` artifact group must grant it; the seed data puts 30 services in it (`echo#Delegate`, the 9 queue handlers and the 20 delegated call and SIP services), each with `inheritAuthz="Y"`.

### B5. The replication batch limit is the sender's
Map says (old line 813): "a queued item's payload is at most 1 MiB, refused at enqueue, and a replication batch at most 500 records and 4 MiB"
Code says: `crates/moqui-host/src/edge_link/replicate.rs:343` `for part in replica::split_by_size(changes, replica::MAX_BATCH_BYTES)` (the sender); `crates/moqui-host/src/edge_link/replicate.rs:56`-`75` `batch_of` and `crates/moqui-core/src/edge/replica.rs:750` `for change in &batch.changes {` (the receiver, no count, size, set name or entity name check)
Corrected text: a queued item's payload is at most 1 MiB, refused at enqueue on the sender, and a sender splits a replication batch at 500 records and 4 MiB. The receiving edge node applies whatever one 16 MiB message carries, under any set and entity name, for the sending pairing.

### B6. Which roles ignore a client-IP header with no trusted proxies
Map says (old line 311): "On an edge node (`node_role=front_edge`) and an all-in-one node (`node_role=all-in-one`) a header with an empty trusted-proxy list is ignored"
Code says: `crates/moqui-core/src/web/address.rs:158` `crate::edge::takes_links(),` and `:167` `if takes_links && !header.trim().is_empty() && trusted.is_empty() {`
Corrected text: On every node that takes links (`node_role` `front`, `front_edge`, `edge` or `all-in-one`) a header with an empty trusted-proxy list is ignored, with an error at startup.

### B7. The open question on what a peer can do
Map says (old line 1344): "A peer that holds the cluster certificate can clear entity one-caches, push `notification-message` and `collab-update` onto the local bus, and drop named live sessions. How far a crafted notification body is rendered to a browser was not traced past `notify::publish`."
Code says: `crates/moqui-core/src/cluster/mod.rs:499` `notify::publish(topic, message)` for all twelve topics (A1); `crates/moqui-host/src/notws.rs:686`-`688` (the body less `routeUserIds`, as text, to the named users' sockets); `runtime/components/base/webroot/screen/webroot/js/WebrootVue.qvt.js:440` `message: jsonObj.title` (a Quasar notify with no `html`), `:9465` `{{histItem.message}}`, `:441` `moqui.linkNotifyAction(jsonObj.link, "View")`; `runtime/components/base/webroot/screen/webroot/js/MoquiLib.js:736` `notif.onclick = () => root.open(jsonObj.link);`
Corrected text: A peer that holds the cluster certificate publishes on any of the twelve topics (see Cluster). A `notification-message` body reaches the browser of each user it names whose socket follows its topic. The shell shows `title` as text in a toast and in the notification history, and as the title of a desktop notification; `link` is followed when the user clicks, by `moqui.openLink` or `window.open`, with no check of its scheme. A page's own listener for a topic gets the whole body as data; those were not traced.

### B8. Where an `EdgePort` row's port binds
Map says (old line 821): "each `moqui.edge.EdgePort` row is a TCP port the edge node listens on (on `edge_ssh_tunnel_host` for SSH, `edge_xmpp_host` for XMPP)"
Code says: `crates/moqui-host/src/edge_link/tunnel.rs:410`-`414` `TUNNEL_SSH => "edge_ssh_tunnel_host", TUNNEL_SMTP => "edge_smtp_tunnel_host", _ => "edge_xmpp_host",`
Corrected text: (on `edge_ssh_tunnel_host` for SSH, `edge_smtp_tunnel_host` for SMTP, `edge_xmpp_host` for XMPP; every address while the property is empty).

## C. Suspected weaknesses

### C1. The address an edge node names passes the member's loopback rules  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/edge_link/down.rs:223`; `crates/moqui-host/src/http.rs:957`-`961`, `:977`-`985`, `:1679`; `crates/moqui-host/src/git_http.rs:296`; `crates/moqui-host/src/dav_http.rs:74`; `crates/moqui-host/src/term/access.rs:176`-`177`; `crates/moqui-host/src/ssh/server.rs:800`
Reached by: an edge node (a compromised one names any address), or any client that reaches the edge node from the edge host's own loopback (a local process there, or a proxy on that host that is not in `webapp_trusted_proxies`), with a request for a terminate host or a connection to the SSH tunnel port.
What happens: The member makes the named address the request's TCP peer. `/health` and `/metrics` answer a loopback peer, git and DAV take credentials from a loopback peer as if over TLS, and an SSH session from a loopback peer is `Place::Local`, which skips `terminal` `remote` and the recent sign-in for a command or host session. Only the browser terminal's rule excludes a request that came through the edge (`self.via == RequestVia::Direct`); the others do not look at `RequestVia`. The same address feeds web protection's exempt rules and limits.
Evidence: `down.rs:222`-`228` `let peer = Peer { remote: client, client: client.ip(), ... via: moqui_core::web::RequestVia::Edge };`
Evidence: `http.rs:957` `async fn health(State(state), ConnectInfo(peer): ConnectInfo<SocketAddr>)` ... `status_allowed(..., &peer.ip().to_canonical().to_string())`; `http.rs:1679` `|| ip.parse::<IpAddr>().is_ok_and(|address| address.to_canonical().is_loopback())`
Evidence: `term/access.rs:177` `if self.ssh { return if loopback_peer { Place::Local } else { Place::Remote { secure: true, via_edge: false } }; }` and `ssh/server.rs:800` `facts: crate::term::access::Facts::over_ssh(self.peer.ip()),`
Not confirmed: a host session still needs a signed-in user with `SSH_SHELL` or `TERMINAL_HOST` and the conf switch (dev instances by default). What `/metrics` discloses was not assessed. Whether an operator can put a proxy on the edge host in front of the link port (the docs say none that ends TLS) was not explored.
Suggested fix: Keep `RequestVia::Edge` (and a mark on tunneled SSH and XMPP connections) where the peer is checked, and treat a peer named by a link as never loopback in `status_allowed`, `secure()` and `Facts::place`.

### C2. A paired node can fill the other end's database through Replicate and PutContent  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/edge_link/accept.rs:2910`-`2923`, `:2893`; `crates/moqui-core/src/edge/replica.rs:716`-`812`; `crates/moqui-host/src/edge_link/queue.rs:163`-`218`; `crates/moqui-host/src/edge_link/dial.rs:483`
Reached by: a paired local node on its up connection (`Link.Replicate`, `Link.PutContent`), and an edge node on the down connection (`LocalLink.PutContent`).
What happens: `apply_batch_rows` writes one `EdgeReplicaValue` row per change with the set and entity names the sender gives; it checks neither against the edge node's `<replicate>` conf, nor the number of changes, nor a total per pairing. `PutContent` stores up to 64 MiB a call under a new name each time and keeps it until a delivery is answered or the 14-day retention pass; nothing counts it against the pairing's queue cap. On an edge node that serves several pairings one pairing can exhaust the shared database; a compromised edge node can do the same to its local node's content store.
Evidence: `replica.rs:750`-`770` `for change in &batch.changes { ... row.set("setName", Value::string(&batch.set_name)); row.set("entityName", Value::string(&change.entity_name)); ... row.create_or_update(facade)?;`
Evidence: `edge_link/queue.rs:178` only `if total > queue::MAX_CONTENT_BYTES {` per call; `moqui-core/src/edge/queue.rs:636`-`639` `format!("{}{}", received_location(node, queue_item_id)?, crate::entity::uuid_v4()?)`
Not confirmed: whether the database or the content store has a quota of its own; whether readers of the replica rows slow down with junk sets (they filter by set name where read).
Suggested fix: On the receiver refuse a set or entity the conf does not replicate, cap the changes of a batch and the rows and bytes of a pairing, and count received content against the pairing's queue cap.

### C3. The cluster login is accepted on the SSH port whatever the transport  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/ssh/server.rs:939`-`952`, `:1099`-`1112`; `crates/moqui-host/src/ssh/cluster.rs:52`-`61`
Reached by: anyone holding `cluster_tls_key`, on the SSH port (often public for git) and through an edge node's SSH tunnel port.
What happens: The docs and the map confine the cluster to port 8444 "between the members only". The SSH server also accepts `moqui-cluster` with the key derived from `cluster_tls_key` and applies its frames on every topic, with no check that `cluster_transport` is `ssh`, that any member advertises `ssh://`, or that the source is a member. A leaked cluster key is then usable from the internet wherever SSH is reachable, including `component-deploy`, `session-end` and `web-ban` messages.
Evidence: `server.rs:939` `if user == super::cluster::CLUSTER_USER { if super::cluster::is_cluster_key(public_key) { ... return Ok(Auth::Accept);`
Evidence: `cluster.rs:53`-`57` `let der = crate::cluster_edge::cluster_key_der()?; ... hasher.update(b"moqui cluster ssh login\0"); hasher.update(&der);`
Not confirmed: nothing; the handler has no other gate before `serve_channel`.
Suggested fix: Accept the `moqui-cluster` login only when this member's transport is `ssh` or a live member row advertises `ssh://`, and only from the members' addresses; refuse it on a connection that came down an edge tunnel.

### C4. A `ClusterMember` row decides where cluster messages go and, for `ssh://`, which host key is trusted  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/cluster/mod.rs:1327`-`1350`, `:1476`-`1483`; `crates/moqui-host/src/ssh/cluster.rs:169`-`178`; `crates/moqui-host/src/cluster_notify.rs:118`, `:185`
Reached by: whoever can write a live row of `moqui.server.ClusterMember` (the entity tools, a database role); for `pg-notify:` any database role that can `LISTEN`.
What happens: The sender posts every topic to each live row's `clusterBaseUrl` without comparing the row's `certFingerprint` or `sessionKeyFingerprint` to its own. For an `https://` row the pinned certificate still protects the message. For an `ssh://` row the host key it pins is `sshHostKeyFingerprint` of that same row, and the client's key proof gives nothing to the server, so a row naming another host and that host's key receives every cluster message (notification bodies, co-editing updates, call signaling). A `pg-notify:` row makes members send every message as `NOTIFY moqui_cluster`, readable by any session of the database.
Evidence: `mod.rs:1336`-`1348` `for member in load_members(facade)? { if member.instance_id == instance_id || !is_live(...) { continue; } let base = trim_base(&member.base_url); ... bases.push(base);`
Evidence: `ssh/cluster.rs:177` `moqui_core::cluster::peer_ssh_fingerprint(&facade, base_url)?`
Not confirmed: who besides `ADMIN` can write the entity; whether the entity tools show or edit it.
Suggested fix: Send only to rows whose `certFingerprint` equals this member's, and for `ssh://` peers authenticate the host with something derived from the cluster key rather than a value in the row.

### C5. The PASS authority's wrong-secret limit is keyed by the exact TCP peer  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/pass_authority/mod.rs:131`-`154`, `:189`-`213`; `crates/moqui-host/src/http/serve.rs:434`-`438`
Reached by: anonymous, a `PassAuthority` call with a wrong `x-pass-client-secret` on the gRPC listener or on the HTTPS listener over HTTP/2.
What happens: After 10 wrong secrets from one address every call from that address is refused for the rest of the 10 minutes, right secret or not, before the secret is checked. The address is the connection's peer, so behind a load balancer, a NAT or a front node all PASS servers share one key and one caller locks the others out. The key is the full address, so an IPv6 caller with a /64 never reaches the limit, and the table has no size cap (pairing counts sources by /64 and caps the table at 10,000).
Evidence: `mod.rs:194` `if throttled(&lock(&self.failures), remote, Instant::now()) { return Err(Status::resource_exhausted(...` then `:197` `core::check_client(&id, &secret)`
Evidence: `mod.rs:131` `failures: Mutex<HashMap<Option<IpAddr>, (Instant, u32)>>,` and `:151` `failures.retain(|_, (began, _)| now.duration_since(*began) < FAILURE_WINDOW);`
Evidence: `serve.rs:437` `request.extensions_mut().insert(remote);` (the TCP peer, not `guard.client_of`)
Not confirmed: whether web protection's connection limits make the lockout or the table growth impractical; the secrets' entropy makes guessing unlikely either way.
Suggested fix: Key by `source_key` of the believed client address, cap the table, and do not refuse a call whose secret is right.

### C6. A notification's `link` is followed with no scheme check  severity: Low  confidence: to check
Where: `runtime/components/base/webroot/screen/webroot/js/MoquiLib.js:736`; `runtime/components/base/webroot/screen/webroot/js/WebrootVue.qvt.js:349`-`364`, `:441`, `:9465`
Reached by: a cluster peer's `notification-message` (A1), or any server code that puts a caller's value in a notification's `link`; the user must click the toast's button, the history row or the desktop notification.
What happens: `isExternalLink` treats any `scheme:` text as external, and `openLink` passes it to `window.open(text, "_blank", "noopener")`; a desktop notification's click calls `window.open(jsonObj.link)` with no `noopener`. A `javascript:` link is not refused in either place.
Evidence: `MoquiLib.js:736` `if (jsonObj.link && jsonObj.link.length) notif.onclick = () => root.open(jsonObj.link);`
Evidence: `WebrootVue.qvt.js:352` `if (!/^[a-z][a-z0-9+.-]*:/i.test(text)) return false;` and `:363` `else if (root.open) root.open(text, "_blank", "noopener");`
Not confirmed: what current browsers do with `window.open("javascript:...")` from these two call sites (origin of the new window, pop-up blocking); which services let a user choose a notification's link. Not tested.
Suggested fix: Follow only `http:`, `https:` and paths; drop any other scheme in `openLink` and in the desktop notification's click.

### C7. A cluster message makes a member load a commit the sender names  severity: Info  confidence: confirmed in code
Where: `crates/moqui-devkit/src/deploy/git.rs:1023`-`1066`, `:798`-`801`
Reached by: a holder of the cluster certificate (HTTPS, SSH, or `NOTIFY` on the shared database with `cluster_transport=notify`).
What happens: A `component-deploy` body with `action` `update`, the name of a component kept in a database repository and a commit id in `to` makes each member write that commit's tree and reload the component. With `require-passed-run` false, the default, no attestation is asked, so a commit pushed to that repository but never deployed is loaded. This is the one topic that leads to code being run.
Evidence: `git.rs:799` `if !super::require_passed_run(factory) { return Ok(()); }` and `:1058` `git.write_tree(&id, Some(&to), &staged)`
Not confirmed: whether `write_tree` takes a commit reachable from no branch; who may push to a deployed component's repository.
Suggested fix: On a member apply only the commit the shared `DeployedComponent` row names, not the one in the message.

## D. Not settled

- The tonic and hyper defaults of the gRPC listener (streams per connection, header list size, idle connections) were not read; `grpc_listen.rs:230` sets none. An h2c connection that sends nothing holds a web protection slot with no timeout in this code.
- `admit()` (`accept.rs:2410`-`2660`) and the map's statements on pools, takeovers, member keys, edge clusters and front nodes (old lines 838-866) were not checked.
- The guards of the delegated services were read for `get#CallAudio` only (`call_media.rs:83`-`90`, a prefix and no `..`). `receive#DeviceCall`, `refer#Call`, `receive#PhoneCall`, `transcribe#CaptionAudio`, `store#CallTranscript`, `act#PhoneVoicemail` and the rest were not read; whether one can be steered to another user's data is for the calls slice.
- `get#CallAudio` is `authenticate="false"` (`VoiceServices.xml:166`-`167`); who besides the link can call it was not traced.
- Whether `EntityValue::get` returns `authJson` decrypted in `replica.rs:501`-`507` (so that it crosses the link in clear inside TLS) was assumed from the edge engine using it, not traced.
- The pairing code is kept in session attributes (`newEdgePairingCode` on the edge node until shown, `edgePairingCode` on the local node until paired: `Clients.xml:40`, `Connect.xml:29`). Whether session attributes are written to the session row was not traced.
- `runtime/components/addon/mr-mantle/script/PassApi.js:271` reads `x-pass-client-ip` into `visitorAddress`; whether it is used only for a registered client was not traced (slice 15).
- The TUI's rendering of a notification's `title` (`tui.rs:627`, `push_of` at `:653`) was not traced for control characters.
- The two members that start at the same moment with different `session_cookie_key` values each see no live row and both start; the heartbeat does not compare again (`reject_peer_mismatch` has one caller). Effect not assessed.
- An up connection with any certificate costs one `EdgeClient` read `for update` before it is refused (`store.rs:79`-`92`); bounded only by web protection's connection limits.
- `apply#EdgeSetup` takes the PASS client id from the edge node's offer; an id equal to an existing direct client's would overwrite that client's `pass_client_<id>_sites` and `_callback` in `.env` (`setup.rs:476`, `:516`). Needs an administrator's Apply against a hostile edge node; not explored further.

## E. For other slices

- Monitoring: the OTLP/gRPC receiver is served on h2c with no certificate and no loopback rule, so its ingest key crosses in clear (`grpc_listen.rs:78` guards PASS only).
- Monitoring: `runtime-settings` from any cluster peer sets a logging or telemetry override for up to 24 hours (`live_settings/mod.rs:124`); what the catalog allows (an export endpoint, a log level that prints secrets) was not read.
- Component deploy: see C7; `gate_remote` is the only check on a peer's `component-deploy`.
- Collab and CalcGrid: a cluster peer's `collab-update` is applied to the document before it is broadcast; `calc-update` makes rooms read the edit log. Not traced.
- Calls and SIP: a cluster peer's `rtc-signal` of kind `sip` reaches the SIP engine (`sip/mod.rs:560`); what it can start was not read. The 20 delegated services and `get#CallAudio` `authenticate="false"` are yours.
- Notifications client: C6, and every page listener of a topic takes a peer's body as data.
- SSH: `Facts::over_ssh` trusts a loopback peer that an edge tunnel may have named (C1); the `moqui-cluster` login (C3).
- Web protection: gRPC calls on the HTTPS listener skip `guard.check` (A11).
- PASS (slice 15): `x-pass-client-ip` is never stripped by the host or the edge node; `apply#EdgeSetup` writes `pass_client_<id>_*` under an id the edge node's offer names.
- Mail: `deliver#EdgeMail` takes `authservId` and `spamHeaders` from the edge node's payload and delivers with authorization off (`edge_mail.rs:348`, `:360`).
- Secrets: `ClusterMember.sessionKeyFingerprint` is an unsalted SHA-256 of `session_cookie_key` in a database row (`cluster/mod.rs:873`).
- Backups: `EdgeQueueItem.payload` and queued content are not field-encrypted (`EdgeEntities.xml:140`).
