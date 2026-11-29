# Slice 9: real-time communication and the BasicComms app

This slice was reviewed in three parts, by the slice owner and two forks; their items are merged here and numbered through (main part first, then XMPP and TURN, then SIP and voicemail). A fourth part (chat bridges and SMS, Web Push and FCM, call recording, captions) could not be given a reviewer of its own and is only sampled in the main part: see Read. Nothing was run; every statement is from reading code.

## Read

**Part: BasicComms, chat, chat keys, notifications, calls and guests; bridges, SMS, push, recording and captions sampled.**

Read whole: `runtime/components/base/basic-comms/MoquiConf.xml`, `data/BasicCommsSetupData.xml`, `screen/BasicComms.xml`, `screen/BasicComms/Chat.xml`, `screen/CallGuest.xml`, `screen/System/ChatBridges.xml` (transitions), `template/UploadTransitions.xml`, `service/org/moqui/comms/CommsServices.xml`; `crates/moqui-core/src/service/chat_link.rs`, `chat_keys.rs`; `crates/moqui-host/src/channels.rs`, `speech_local.rs`; `crates/moqui-host/src/notws/rtc.rs` lines 1-420 and 655-868; `runtime/components/base/framework/service/org/moqui/call/SpeechServices.xml`; the map lines given.

Read in part (the access checks, not every branch): `framework/service/org/moqui/chat/ChatServices.xml` (header notes; `get#RoomAccess`, `send#Message` to line 2420 and 2470-2498, `add#Member`, `set#MemberRole`, `signal#Typing`, `upload#Attachment`, `get#Attachment`, the link preview services, `create#Room` to 1372, `deliver#AgentMessage`, `get#UserStatuses`, `publish#UserStatus`; an `awk` count of `get#RoomAccess` and `authzDisabled()` in every service); `ChatKeys.js` (`roomPeers`, `callPeers`, `reachable`, `ownDevice`, `storeKey`, the key settings, `web`); `webroot/screen/webroot.xml` 130-232 and `webroot/ChatKeys.xml`; `call/CallServices.xml` (service list, links and guests); `call/Calls.js` (`canSee`, `bind`, `bindLeg`, `get`, ICE servers, 1358-1672 links and guests); `call/CallRecordings.js` (`canSee`, `isHost`, `canRead`, `caller`, `start`, `stop`, `pause`, `resume`, `ack`, `withdraw`, `file`, `remove`); `call/CallCaptions.js` 60-140; `crates/moqui-host/src/notws.rs` (upgrade, socket loop, fan-out); `crates/moqui-host/src/rtc/driver.rs` 340-470; `rtc/tcp.rs` 30-60; `crates/moqui-core/src/service/chat_bridge_web.rs` 257-350 and 440-560; `crates/moqui-channels/src/telnyx.rs` 86-166 and 436-475; `chat/ChatBridgeServices.xml` (grep of services and permission checks); `call/Sms.js` 76-106 and 227-271, `SmsServices.xml`; `crates/moqui-core/src/web/mod.rs` 1247-1276 and 1370-1500 (how a file is sent); `crates/moqui-lib/src/http.rs` 536-562 and 706-850 (the internal-address guard); `crates/moqui-lib/src/safe_html.rs`; `webroot/screen/webroot/js/WebrootChat.js` 655-760 (client sanitizing).

Grep only: `ChatScreenServices.xml` (authorization calls, `upload#ChatFiles`, `find#RecordRoom` read), `InboxServices.xml` (`run#Operation` to line 120), the BasicComms `Calls`, `Inbox`, `Settings` screens (transition names and file responses), `web_push.rs` (endpoint check and client), the conf defaults of the slice's properties.

Not reached: `Chat.qvue`, `Call.qvue`, `CallGuest.qvue` beyond greps for `v-html`; `ComposeServices.xml`, `MailSettingsServices.xml`, `CommsHomeServices.xml`, `FilePickerServices.xml`, the rest of `InboxServices.xml` and the Settings/MailAccounts screens (the mail client, left to the mail slice); `fcm.rs`; `crates/moqui-rtc/src/sfu/`, `record/`, `audio/`, `tap.rs`; `crates/moqui-host/src/rtc/mod.rs`, `media.rs`, `recorder.rs`, `captions.rs`; `chat_bridge.rs` (delivery worker) and `chat_bridge_edge.rs`; `crates/moqui-channels/src/webhook.rs` beyond a grep; `docs/interfaces/Chat-Keys.md`, `WebRTC.md`, `SMS.md` (their statements were not compared line by line: the map's lines were checked against the code instead). A third fork for bridges, SMS, push, recording and captions could not be started (the session's limit of concurrent agents), so those areas are sampled here, not reviewed.

**Part: XMPP and TURN.**

Paths are relative to `<mr-moqui>`. `XmppServices.xml` is
`runtime/components/base/framework/service/org/moqui/chat/XmppServices.xml`; `ChatServices.xml` is beside it.

Read whole:
- `crates/moqui-xmpp/src/`: `lib.rs`, `conn.rs`, `backend.rs`, `registry.rs`, `scram.rs`, `fast.rs`, `framing.rs`, and
  `session/` `mod.rs`, `auth.rs`, `iq.rs`, `chat.rs`, `pep.rs`, `push.rs`, `sm.rs`, `mam.rs`.
- `crates/moqui-host/src/xmpp/` `mod.rs`, `ws.rs`, `upload.rs`; `crates/moqui-host/src/xmpp_off.rs`.
- `XmppServices.xml` (all 832 lines), `runtime/components/base/framework/data/XmppSecurityData.xml`, `XmppSetupData.xml`,
  `runtime/components/base/framework/entity/XmppEntities.xml`.
- `runtime/components/base/basic-comms/screen/BasicComms/Settings/ChatApps.xml`.
- `crates/moqui-rtc/src/turn/mod.rs`, `crates/moqui-host/src/rtc/turn.rs`.
- `crates/moqui-lib/src/source_guard.rs` lines 14-200 (the guard and its policy).
- The app password code: `crates/moqui-core/src/service/user_keys.rs` 378-582, `crates/moqui-core/src/user/login.rs`
  395-505, 640-760, 1303-1331, 1420-1480, 1505-1560, 1672-1762.
- The XMPP and TURN properties in `runtime/components/base/framework/conf/MoquiDefaultConf.xml` (267-285, 350-385, 690-691).

Sampled:
- `ChatServices.xml`: `get#RoomAccess` (154-244), the head of `create#Room` (1287-1345), `clear#MessageContent`
  (2789-2818), `upload#Attachment` and `get#Attachment` (3143-3221), `clean#PendingAttachments` (3222-3240), the head of
  `disconnect#UserStatus`. `send#Message`, `edit#Message`, `redact#Message`, `react#Message`, `add#Member`, `find#Rooms`,
  `mark#Read`, `signal#Typing`, `set#UserStatus`, `heartbeat#UserStatus`, `get#UserStatuses` were not read (the chat part).
- `crates/moqui-core/src/service/call_media.rs` 370-470 (`make_ice_servers`), `Calls.js` 1748-1773 (`iceServers`,
  `guestIceServers`), `crates/moqui-host/src/rtc/turn_probe.rs` 14-60 (its header only).
- `docs/interfaces/XMPP.md` lines 96-130 and 196-222; `docs/interfaces/TURN.md` by grep only.
- `crates/moqui-core/src/context/factory.rs` 1005-1035, 1810-1840 (generated secrets).

Not reached:
- The `turn-server-proto` crate (the MESSAGE-INTEGRITY check of a TURN credential, its nonce, whether it ever drops a
  user) and the `rxml` crate (the claim that it refuses DTDs, entity declarations and processing instructions is from
  the comment in `framing.rs:16-17` and its test at `framing.rs:269-273`).
- `crates/moqui-xmpp/src/jids.rs`, `features.rs`, `ns.rs`, `session/xml.rs` and every test file.
- `crates/moqui-host/src/edge_link/` (the XMPP tunnel of an edge node, `xmpp_domain::sniff`, `tunnel::xmpp_to_pairing`).
- How `ClientAddr` is computed (`moqui_core::web::address::ClientAddressing`), the access log, the web protection of
  `/xmpp-upload/`.
- The rest of `turn_probe.rs`, `crates/moqui-host/src/rtc/mod.rs` beyond the TURN start, the TURN tests.

**Part: SIP, voice services and voicemail.**

Paths are relative to the repository root. `call/` is short for `runtime/components/base/framework/service/org/moqui/call/`,
`bc/` for `runtime/components/base/basic-comms/`.

Read whole: `call/Voice.js`, `call/VoiceServices.xml` (definitions and descriptions), `call/SipDevices.js`,
`call/SipDeviceServices.xml`, `call/Voicemail.js`, `call/VoicemailServices.xml` (internal half whole, user half by
definition), `crates/moqui-core/src/service/sip_credential.rs` (to line 200), `crates/moqui-sip/src/stun.rs`,
`bc/MoquiConf.xml`, `bc/data/BasicCommsSetupData.xml`, `bc/screen/System/Voice.xml`, `bc/template/VoiceTransitions.xml`,
`bc/template/DialerTransitions.xml`, `bc/screen/BasicComms/Calls/Voicemail.xml`, `bc/screen/BasicComms/Settings/Phone.xml`,
the SIP and voicemail properties of `MoquiDefaultConf.xml` (lines 305-349, 389-412).

Read in part (the functions named in the evidence): `crates/moqui-sip/src/ua.rs` (BlockInspector, address matching,
`start`, `accept_tls`, `incoming`, `authenticate`, `new_call`, `connect`), `digest.rs` (NonceBook, ResponseCheck),
`ua_phones.rs` (`register_phone`, `realm_of`, `check_device`, `fork_one`), `media.rs` (`receive`, `update`,
`allow_source`), `crates/moqui-lib/src/source_guard.rs` (SourceGuard, RequestGate), `crates/moqui-host/src/sip/mod.rs`
(settings, `call_service`, `event`, `incoming`, `ring_inbound`, `command`, `control`, `dial`), `phones.rs` (directory,
`device_answered`, `drop_device`, `incoming_device`), `audio.rs` (roots, convert), `voicemail.rs` (constants, PIN
phases, logging), `fallback.rs` (header and outline), `crates/moqui-core/src/service/call_media.rs` (`get_call_audio`,
`get_phone_voicemail_audio`, outline of the rest), `crates/moqui-core/src/web/mod.rs` `send_resource_response`,
`call/Ivr.js` (admin guards, prompt upload), `call/CallQueues.js` (guards, `storeQueueAudio`), `call/CallHandling.js`
(guards, `numberSteps`, `evaluate`, `updateSettings`, `checkTarget`, `searchDialable`, `dialerData`),
`call/CallTransfers.js` (`myCall`, `externalRefusal`, `refer`), `call/Calls.js` (`start` callee checks,
`startFromDevice`, `deviceCaller`), the transitions of every `bc/screen/System/Voice/*.xml` (by grep, not the forms),
`Settings/PhoneDevices.xml`, `Settings/CallHandling.xml`, `Calls/Queues.xml`, `docs/interfaces/Voicemail.md` (Phone
access, Greetings, Access), rsipstack 0.8.5 `transport/tls.rs`, `stream.rs`, `transport_layer.rs` (client CA handling,
idle timeout, message size).

Not reached: `crates/moqui-sip/src/` `registrar.rs`, `sdp.rs`, `srtp.rs`, `dial.rs`, `resolve.rs`, `race.rs`,
`dtmf.rs`, `rtp.rs` (constants only); `crates/moqui-host/src/sip/` `leg.rs`, `ivr.rs`, `edge.rs`, `owners.rs`,
`trunk_lock.rs`, `prompt.rs` (headers or greps only); the bodies of `call/CallHandling.js` lines 200-680 (plans and
routing), `call/CallQueues.js` and `call/CallTransfers.js` beyond their guards, `call/Ivr.js` routing; every `.qvue`
and `.tui.json` file; `docs/interfaces/SIP.md` beyond its headings and three lines. No test was run.

## A. Missing from the map

### A1. The BasicComms app  [USER]
Draft: BasicComms (`runtime/components/base/basic-comms`) is the framework's Comms app. It is mounted as `BasicComms` under `webroot/screen/webroot/apps.xml` by the component's `MoquiConf.xml`. Its screens are authorized by the artifact group `BASIC_COMMS` on `component://basic-comms/screen/BasicComms.xml` with `inheritAuthz="Y"`: `BASIC_COMMS_USERS` (allow), `BASIC_COMMS_ADMIN` (always) and `ADMIN` (always). `ALL_USERS` has no grant. `BASIC_COMMS_ADMIN` is named nowhere else in the repository. The subscreens are Inbox, Chat, Calls, Home, Panel and Settings. Their transitions answer JSON from `org.moqui.comms.*` (the component's screen services), `org.moqui.chat.ChatServices`, `org.moqui.chat.ChatBridgeServices`, `org.moqui.chat.ChatKeyServices` and `org.moqui.call.*`. No REST resource names those services: the one `*.rest.xml` file in `runtime/components/base` (`tools/service/moqui.rest.xml`) has no `org.moqui.chat`, `org.moqui.call` or `org.moqui.comms` service. They are reached only where a screen transition, a socket (`/notws`, `/callws`), an XMPP session, a job or server code names them. The component also mounts `System/Voice` and `System/ChatBridges` under `component://tools/screen/System.xml` (authorized by `SYSTEM_APP`), and the token route `/call/<token>`. An app that mounts these screens under its own root authorizes them by that root (data file comment; IronStone BOSS, another slice).
Evidence: `runtime/components/base/basic-comms/MoquiConf.xml:21` `<subscreens-item name="BasicComms" menu-title="Comms" menu-index="22" location="component://basic-comms/screen/BasicComms.xml"/>`
Evidence: `runtime/components/base/basic-comms/data/BasicCommsSetupData.xml:22-25` `<artifacts artifactName="component://basic-comms/screen/BasicComms.xml" artifactTypeEnumId="AT_XML_SCREEN" inheritAuthz="Y"/>` `<authz artifactAuthzId="BASIC_COMMS_USERS" userGroupId="BASIC_COMMS_USERS" authzTypeEnumId="AUTHZT_ALLOW" .../>` `<authz artifactAuthzId="BASIC_COMMS_APPADMIN" userGroupId="BASIC_COMMS_ADMIN" authzTypeEnumId="AUTHZT_ALWAYS" .../>`
Evidence: `runtime/components/base/basic-comms/MoquiConf.xml:26-27` `<subscreens-item name="Voice" ... location="component://basic-comms/screen/System/Voice.xml"/>` `<subscreens-item name="ChatBridges" ...>`
Evidence: `grep -n -i -E "chat|call\.|comms|voice|xmpp|sip" runtime/components/base/tools/service/moqui.rest.xml` finds nothing; `find runtime/components/base -name "*.rest.xml"` finds only that file.
Evidence: `grep -rn BASIC_COMMS_ADMIN` over `runtime/components`, `crates`, `docs` finds only `BasicCommsSetupData.xml:20,23,25`.
Goes in: a new section "BasicComms" (Apps), with a pointer from the screens table.

### A2. Chat services: who reaches a room  [USER]
Draft: `org.moqui.chat.ChatServices` holds rooms, members, messages, files, polls, read markers and presence. Entity filters do not apply to `moqui.chat.*`, so each service that takes a `chatRoomId` asks `get#RoomAccess` for the current user: a current member (a direct room's members always), any user for a room with visibility `CrvUsers`, and for a record room a user the theme's `STRT_RECORD_VISIBLE_SERVICE` answers yes for. A room the user cannot reach is "not found". An external user (`EXTERNAL_USER`) reaches no room bound to a record and no public room they are not a member of. Members post, react, pin and edit or delete their own messages; moderators and owners delete others' messages and change members; owners change visibility and archive. A parameter that names another user or actor (`get#RoomAccess.userId`, `send#Message.senderUserId` and `senderActorId`, `signal#Typing.userId`, `set#UserStatus.userId`, `get#UnreadCounts.userId`) is taken only when `ec.artifactExecution.authzDisabled()` is true. `create#Room` skips the record visibility check when authorization is disabled. A message body is `allow-html="safe"` and at most 65,536 characters; an encrypted room's ciphertext at most 131,072; `clientRef` matches `^[A-Za-z0-9_.:-]{1,64}$`. A member adds any enabled account to a room that is not direct, and starts a direct room with any enabled account; no provider hook limits whom.
Evidence: `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:192` `if (userId !== currentUserId && !ec.artifactExecution.authzDisabled()) { ec.message.addError(...) return }`
Evidence: `ChatServices.xml:2225` `if (!ec.artifactExecution.authzDisabled()) { ec.message.addError(ec.l10n.localize('A message is sent as yourself')); return }`
Evidence: `ChatServices.xml:2182` `<parameter name="body" allow-html="safe"/>`; `:2294` `if (html.length > 65536) {`
Evidence: `ChatServices.xml:1367-1368` `const internal = ec.artifactExecution.authzDisabled()` `if (!internal) { const check = ...check#RecordVisible`
Evidence: `ChatServices.xml:1625-1629` (add#Member) `const found = new Set(...find('moqui.security.UserAccount').condition('userId', 'in', targets)...disableAuthz().list())`
Goes in: a new section "Chat" beside "Chat bridges".

### A3. Chat files  [USER]
Draft: A member who may post uploads a file with the Chat screen's `upload` transition (`ChatScreenServices.upload#ChatFiles`, then `ChatServices.upload#Attachment` for each file in its own transaction). The file is kept at `dbresource://chat/<chatRoomId>/<chatAttachmentId>/<name>` (`chat_attachment_root` names another root). The name is the last path segment with control characters removed, at most 200 characters. The content type is the one the client declared. The service sets no size limit and no quota; the request limit is `webapp_max_upload`. A file sent in chunks (`uploadChunk`) is at most 25 MB. A file never sent with a message is removed after 24 hours (`clean#PendingAttachments`). In an encrypted room the file is kept as `encrypted`, `application/octet-stream`. `send#Message` takes only files of that room that the sender uploaded and that no message has yet. The `attachment` transition (GET, `chatAttachmentId`) reads through `get#Attachment`: the room must be readable by the caller at the time of the read, and a file not yet sent is given only to its uploader. It is sent by `ec.web.sendResourceResponse`: an attachment, or inline when `inline=true` and the stored type is png, jpeg, gif or webp. A file whose name has an active type (HTML, SVG, XML, JavaScript) is never inline; a user file is `private, no-store`.
Evidence: `ChatServices.xml:3166-3168` `const access = ...get#RoomAccess...` `if (!access.canPost) {`
Evidence: `ChatServices.xml:3173-3175` `let name = String((sent ? sent.fileName : file.getName()) || '').split(/[\\/]/).pop().replace(/[\u0000-\u001f]/g, '').trim()` `if (name.length > 200) name = name.slice(-200)`
Evidence: `ChatServices.xml:3181-3187` `const chatRoot = (System.getProperty('chat_attachment_root') || 'dbresource://chat')` ... `else file.write(location)`
Evidence: `ChatServices.xml:3211-3214` `if (row.eventSeq == null && row.uploadedByUserId !== ec.user.userId) { missing(); return }` `if (!access.canRead) { missing(); return }`
Evidence: `ChatServices.xml:2353` `if (!row || row.chatRoomId !== chatRoomId || (row.uploadedByUserId ?? null) !== (sender ?? null) || row.eventSeq != null) {`
Evidence: `basic-comms/screen/BasicComms/Chat.xml:140` `else ec.web.sendResourceResponse(out.location, String(inline) === 'true' && /^image\/(png|jpe?g|gif|webp)$/i.test(out.contentType || ''))`
Evidence: `crates/moqui-core/src/web/mod.rs:1420` `let inline = inline && (application_file || user_file_inline(file_content_type(file_name, last), true).0);`
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:79` `<default-property name="webapp_max_upload" value="2147483648"/>`
Goes in: the new "Chat" section.

### A4. Files sent in chunks  [USER]
Draft: The Chat and Compose screens include `uploadChunk` (POST) and `uploadStatus` (GET) from `basic-comms/template/UploadTransitions.xml`, which call `org.moqui.edge.ClientSyncServices.upload#Chunk` and `get#UploadStatus` (`allow-remote="false"`). An upload is found by the current user's id and `uploadId` (`^[A-Za-z0-9_.:-]{1,64}$`), so a user reaches only their own. A file is at most 25 MB; a chunk other than the last at least `client_upload_min_chunk_bytes` (256 KB); a user has at most `client_upload_max_count` (20) open uploads of `client_upload_max_mb` (100) MB in all. The chunks and the joined file are under `dbresource://upload/<userId>/<token>`. An upload with no chunk for `client_upload_expire_hours` (24) is removed by `clean#ClientUploads`.
Evidence: `runtime/components/base/framework/service/org/moqui/edge/ClientSyncServices.xml:179` `if (!/^[A-Za-z0-9_.:-]{1,64}$/.test(uploadId)) {`
Evidence: `ClientSyncServices.xml:182-186` `const limit = Math.min(Number(maxBytes || 26214400), 26214400)` ... `find(UPLOAD).condition({userId: userId, uploadId: uploadId}).forUpdate(true).disableAuthz().one()`
Evidence: `ClientSyncServices.xml:205-206` `const maxCount = property('client_upload_max_count', 20)` `const maxBytesOpen = property('client_upload_max_mb', 100) * 1048576`
Evidence: `ClientSyncServices.xml:215` ``storeLocation: `dbresource://upload/${userId}/${token}` ``
Goes in: the new "BasicComms" section (or the client sync section, if another slice writes one).

### A5. Chat link previews (the server fetches URLs of chat messages)  [USER]
Draft: After a message or its edit commits, `ChatServices.fetch#LinkPreviews` (`authenticate="anonymous-all"`, `allow-remote="false"`, registered on commit by `queue#LinkPreviews`) reads up to 3 links of the body. A link is http or https, has no user or password, is on port 80 or 443, is at most 2,048 characters, and is not a `/qapps` path. `fetch#LinkPage` (`crates/moqui-core/src/service/chat_link.rs`) uses `moqui_lib::http::RestClient` with `deny_internal_addresses(true)`: an internal address written in the URL or in a redirect is refused, and a name is resolved by the `PublicOnly` resolver, which fails when any answer is internal. It follows 3 redirects to any host (any port), waits 5 seconds, reads 512 KB, and keeps the title, description and site name of `text/html` or `application/xhtml+xml`. No picture is fetched. No `traceparent` is sent. A preview is cached in `ChatLinkPreview` for 24 hours (1 hour when it failed), by the SHA-256 of the URL. Off when `chat_link_previews` is `false`, when the sender's preference `CHAT_LINK_PREVIEWS` is `N`, in an encrypted room, and for a bridge's external actor. `chat_link_preview_service` names a service asked in place of the network. No limit other than the 3 links a message bounds how often a user makes the server fetch.
Evidence: `ChatServices.xml:3738` `<service verb="fetch" noun="LinkPreviews" authenticate="anonymous-all" allow-remote="false">`; `:3732` `ec.service.special().name('org.moqui.chat.ChatServices.fetch#LinkPreviews')...registerOnCommit()`
Evidence: `crates/moqui-core/src/service/chat_link.rs:48-51` `const MAX_LINKS: usize = 3;` `const MAX_PAGE_BYTES: u64 = 512 * 1024;` `const TIMEOUT: ... from_secs(5);`
Evidence: `chat_link.rs:402-407` `moqui_lib::http::RestClient::new().deny_internal_addresses(true).timeout(TIMEOUT).max_response_bytes(MAX_PAGE_BYTES).truncate_body(true).redirects(3, true)`
Evidence: `crates/moqui-lib/src/http.rs:719` `if deny_internal && internal_literal(next) {` ... `attempt.error(`; `:555-556` `if self.deny_internal { builder = builder.dns_resolver(std::sync::Arc::new(PublicOnly)); }`
Evidence: `chat_link.rs:126-128` `if !(number == 80 && scheme == "http" || number == 443 && scheme == "https") { return None; }`
Evidence: `ChatServices.xml:3721-3723` `if (String(System.getProperty('chat_link_previews') || '').trim() === 'false') return` ... `condition('encrypted', 'Y').count()) return`
Goes in: the outbound section (a row beside Web Push), with a line in the new "Chat" section.

### A6. Presence answers  [USER]
Draft: `ChatServices.get#UserStatuses` (`authenticate="false"`, reached from `/userStatuses` with authorization disabled) answers, for up to 500 user ids of the caller's choice, each user's presence, status text, emoji, clear-at time, `inCall` and `lastActiveDate`. It checks no shared room. An external caller (`EXTERNAL_USER`) gets only their own. An id with no `UserStatus` row is answered as offline, the same as an id that is no account.
Evidence: `ChatServices.xml:4070-4073` `let ids = Array.from(new Set(...)).slice(0, 500)` `if (me && ids.some((id) => id !== me) && ...get#ExternalUsers...anyExternal !== false) ids = ids.filter((id) => id === me)`
Evidence: `ChatServices.xml:4097-4099` `const item = {userId: id, presence: presence, statusText: ..., inCall: !!row && row.inCall === 'Y', lastActiveDate: active}`
Evidence: `runtime/components/base/webroot/screen/webroot.xml:183-185` `...split(',')...slice(0, 500)` `get#UserStatuses').parameter('userIdList', ids).disableAuthz().call()`
Goes in: the `/userStatus` row of the root transitions table (old line 441).

### A7. Notification socket: topics and sizes  [USER]
Draft: A `/notws` client sends `subscribe:` and `unsubscribe:` text frames; a socket follows at most 256 topics, and `ALL` follows every topic. A topic is only a filter: a notification is queued on the sockets of the users its `ROUTE_USER_IDS` name, so following another user's `chatRoom:<id>`, `chatUser:<userId>` or `rtc:<callSessionId>` delivers nothing. Chat pushes are not persisted notifications on `chatRoom:<chatRoomId>` (the room's member users), `chatUser:<userId>` and `userStatus` (the user's room co-members). The socket's session or login key is checked again every 60 seconds. A text message on `/notws` may be up to 16 MiB (`MAX_CLUSTER_BODY`); the 128 KiB limit is on call frames only.
Evidence: `crates/moqui-host/src/notws.rs:120` `const MAX_TOPICS: usize = 256;`
Evidence: `notws.rs:674-679` `let users = json_users(&message.body);` ... `let slots = lock(sockets()).of_users(&users);`
Evidence: `notws.rs:695` `topics.contains("ALL") || (!topic.is_empty() && topics.contains(&topic))`
Evidence: `notws.rs:114` `const SESSION_CHECK: std::time::Duration = std::time::Duration::from_secs(60);`
Evidence: `notws.rs:261-262` `ws.max_message_size(moqui_core::cluster::MAX_CLUSTER_BODY).max_frame_size(moqui_core::cluster::MAX_CLUSTER_BODY)`; `crates/moqui-core/src/cluster/mod.rs:78` `pub const MAX_CLUSTER_BODY: usize = 16 * 1024 * 1024;`
Goes in: the Notifications row (old line 395).

### A8. Call services: who reaches a call  [USER]
Draft: `org.moqui.call.CallServices` (logic in `Calls.js`) are reached from the BasicComms Calls screens and from `/notws` and `/callws`. A user sees a call they are a participant of and were not removed from, a meeting whose call link they own, and a group call of a room they are a current member of (not a direct or phone call); any other call is "not found". `bind#Connection` (`allow-remote="false"`) needs the leg to be the caller's, in that call, admitted and answered. Only a call's host or the link's owner removes a participant; someone with an answered leg in the call, or the link's owner, admits or denies a waiting guest. A call link belongs to its maker (`create#CallLink`, with a room only one the user may post in); it lasts 1 hour to 90 days (a week by default); `find#CallLinks`, `revoke#CallLink` and `open#CallLink` act on the caller's own links. The ICE servers go to an admitted participant with an answered leg.
Evidence: `runtime/components/base/framework/service/org/moqui/call/Calls.js:187-195` `function canSee(session, userId) {` ... `if (linkOwner(session) === userId) return true` `return session.kindEnumId !== 'CskDirect' && session.kindEnumId !== 'CskPhone' && roomMember(session.chatRoomId, userId)`
Evidence: `Calls.js:1050` `if (!leg || leg.callSessionId !== session.callSessionId || participant?.userId !== me) {`; `:1075-1076` `if (participant.admissionStatusId !== 'CasAdmitted') return refuse('notAdmitted'...` `if (leg.statusId !== 'ClsAnswered') return refuse('legClosed'...`
Evidence: `Calls.js:1655` `if (mine?.roleEnumId !== 'CprHost' && linkOwner(session) !== me) return refuse('notAllowed', 'Only the host removes people')`
Evidence: `Calls.js:57-58` `const LINK_HOURS = 24 * 7` `const LINK_MAX_HOURS = 24 * 90`; `:1444` `if (!link || link.ownerUserId !== me) return refuse('notFound', 'Call link not found')`
Goes in: the call section, before "Call media".

### A9. Call guest page: what is not in the map  [ANON]
Draft: The guest page has seven transitions, all `require-session-token="false"`: `joinGuest`, `guestState`, `iceServers`, `recordingState`, `ackRecording`, `withdrawRecording` and `leaveGuest`. `guestState`, `iceServers` and `recordingState` are `read-only` with no `method`, so the credential is taken from a query string as well as from a body. Each but `joinGuest` and `leaveGuest` checks the token again with `check#CallLinkToken` before it reads the credential. The route's context gives any holder of the token the link's name, its owner's name, the policy, whether it has video, whether it is encrypted, and whether a meeting going on is being recorded. A guest's `joinGuest` starts the link's meeting when none is going (on the first live media node), as a call started by the link's owner. A meeting takes at most 50 guests waiting or admitted (`callFull`). Each join pushes the guest's name to the people in the call and to the link's owner. `/callws` holds at most 64 sockets on a node that have not yet sent a credential; another is answered 503. A guest's credential is not counted as a failed login when it is wrong.
Evidence: `runtime/components/base/basic-comms/screen/CallGuest.xml:27,39,51,63,75,85,95` `<transition name="joinGuest" require-session-token="false">` ... `<transition name="iceServers" require-session-token="false" read-only="true">` `<transition name="recordingState" require-session-token="false" read-only="true">`
Evidence: `Calls.js:1474-1475` `routeContext: { name: link.name, ownerName: owner, policy: ..., video: ..., encrypted: link.e2eeRequired === 'Y', recording: going ? lobbyRecording(going.callSessionId) : null },`
Evidence: `Calls.js:1480-1497` (`linkSession`) `session.setFields({ ... statusId: 'CssActive', ... startedByUserId: link.ownerUserId, ... mediaNodeId: nodes[0].instanceId`
Evidence: `Calls.js:1525-1527` `.condition('admissionStatusId', 'in', ['CasWaiting', 'CasAdmitted']).count()` `if (guests >= MAX_INVITEES) return refuse('callFull', 'The call is full')`; `:53` `const MAX_INVITEES = 50`
Evidence: `Calls.js:1553-1554` `if (!participantOf(session.callSessionId, link.ownerUserId)) { push([link.ownerUserId], {`
Evidence: `crates/moqui-host/src/notws/rtc.rs:692` `const MAX_GUEST_WAITING: usize = 64;`; `:680-681` `let Some(waiting) = GuestWaiting::take() else { return state.guard.unavailable("too many call sockets are waiting to sign in");`
Goes in: the call guest text (old lines 582-593) and the Call guests row (old line 392).

### A10. Call frames relayed to the room  [USER]
Draft: A bound leg's `mute`, `hand`, `reaction` and `unpublish` frames are sent to every other leg of the room as the client wrote them, with `id` removed and `from` set to the sender's leg by the media node. A guest's admitted leg sends them too. The frame is at most 128 KiB. No rate limit applies to them. Any other `rtc` value is answered as an error.
Evidence: `crates/moqui-host/src/rtc/driver.rs:435-443` `"mute" | "hand" | "reaction" | "unpublish" => match self.sfu.generation(&key) { Some(g) if g == generation => { let mut relay = frame.clone(); ... o.remove("id"); o.insert("from".to_string(), Json::String(leg.to_string())); ... self.spread(room, Some(leg), relay, None, None);`
Evidence: `crates/moqui-host/src/notws/rtc.rs:60` `const MAX_FRAME: usize = 128 * 1024;`; `:857-858` (guest) `_ => match bound(slot.id, &scope.call, &scope.leg) { Some(binding) => forward(factory, slot, &binding, &id, frame),`
Goes in: "Call media", or the Notifications row.

### A11. ICE-TCP per source and idle limits  [ANON]
Draft: Of the 1,000 ICE-TCP connections, one source address holds at most 64. A connection that sends nothing for 30 seconds is closed.
Evidence: `crates/moqui-host/src/rtc/tcp.rs:36-40` `const MAX_CONNECTIONS: usize = 1_000;` `const PER_SOURCE: usize = 64;` `const IDLE: Duration = Duration::from_secs(30);`
Goes in: "Call media", the ICE-TCP paragraph (old line 887).

### A12. The people search of the Comms screens  [USER]
Draft: `org.moqui.comms.CommsServices.search#Users` answers the user id and the full name (or username) of every enabled account whose username or name has the term, with `disable-authz="true"`, 50 at most a call; an empty term matches every account. It leaves out usernames that start with `_`. It asks no provider and checks no organization, room or `EXTERNAL_USER`. It is behind the `searchUsers` transitions of Chat, Calls, Calls/History, Settings/MailAccounts and the `VoiceTransitions.xml` template.
Evidence: `runtime/components/base/basic-comms/service/org/moqui/comms/CommsServices.xml:29-39` `<set field="pageLimit" from="Math.min(Math.max(Number(limit) || 10, 1), 50)"/>` `<entity-find entity-name="moqui.security.UserAccount" list="accountList" limit="${pageLimit}" disable-authz="true">` ... `<econdition field-name="username" operator="not-like" value="\_%"/>`
Evidence: `basic-comms/screen/BasicComms/Chat.xml:155` `...name('org.moqui.comms.CommsServices.search#Users').parameters({term: term || '', limit: 12}).call()`; `Calls.xml:398`; `Calls/History.xml:170`
Goes in: the new "BasicComms" section.

### A13. A room's bridges from the Chat screen, and the bridge's own settings  [ADMIN]
Draft: The Chat screen's `bridgeChoices`, `storeRoomBridge` and `endRoomBridge` transitions call `ChatBridgeServices.find#Bridges`, `store#RoomBridge` and `end#RoomBridge` with authorization disabled; each service checks `ec.user.hasPermission('ChatBridgeAdmin')` itself. `ChatBridgeAdmin` is granted to `ADMIN` by `ChatBridgeSetupData.xml`. System › ChatBridges has two transitions, `setDisabled` (`store#Bridge`) and `retryDelivery`. The SMS adapter reads from the bridge's `configJson`: `apiKey` (sent as `Authorization: Bearer`), `apiBaseUrl` (`https://api.telnyx.com` by default; an `http://` address is accepted), `publicKey`, `webhookToleranceSeconds`, `maxInboundMediaBytes` (at most the adapter's 20 MiB cap), and `allowInternalAddresses`, which makes the adapter's HTTP client take internal addresses for the API and for inbound media.
Evidence: `basic-comms/screen/BasicComms/Chat.xml:462` `...ChatBridgeServices.find#Bridges').requireNewTransaction(true).disableAuthz().call()`; `:472-475`; `:484-485`
Evidence: `runtime/components/base/framework/service/org/moqui/chat/ChatBridgeServices.xml:763,876,937,973` `if (!ec.user.hasPermission('ChatBridgeAdmin')) { ec.message.addError(...'Chat bridges are for administrators')); return }`
Evidence: `runtime/components/base/framework/data/ChatBridgeSetupData.xml:19` `<moqui.security.UserGroupPermission userGroupId="ADMIN" userPermissionId="ChatBridgeAdmin" fromDate="0"/>`
Evidence: `crates/moqui-channels/src/telnyx.rs:242` `if !(config.api_base_url.starts_with("https://") || config.api_base_url.starts_with("http://")) {`; `:122-124` `allow_internal: config.get("allowInternalAddresses").is_some_and(...)`; `:150-161` `fn client(&self, allow_internal: bool)` ... `.deny_internal_addresses(deny)`
Goes in: "Chat bridges", Administration.

### A14. XMPP listeners: default bind, timeouts, where failures are counted  [ANON]
Draft: `xmpp_host` defaults to `0.0.0.0`, so `xmpp_port` listens on every IPv4 address once it is set. `xmpp_tls_host` is
empty by default and then takes `xmpp_host`; an empty host is `0.0.0.0`. A direct TLS handshake and a STARTTLS handshake
each have 10 seconds. A connection with nothing read for 600 seconds is closed, and a write the client does not take for
60 seconds ends it. The sign-in deadline is checked on a 30 second tick, so a connection that never signs in lasts 60 to
90 seconds. The failure counter is in memory in each node's process (`Server.guard`): it is not shared between nodes,
not kept across a restart, and not the web sign-in's. `xmpp_s2s_port` is declared in the default conf and no code reads
it. The XMPP sign-in services `get#Account`, `get#ScramCredentials`, `check#PlainPassword`, `check#Credential` and the
four FAST token services are `authenticate="false"` and run with authorization disabled (`Caller::Internal`).
Evidence:
- `runtime/components/base/framework/conf/MoquiDefaultConf.xml:372` `<default-property name="xmpp_host" value="0.0.0.0"/>`; `:374` `<default-property name="xmpp_tls_host" value=""/>`; `:385` `<default-property name="xmpp_s2s_port" value=""/>` (grep of `xmpp_s2s_port` over `crates/` and `runtime/components/base`: only these two conf lines).
- `crates/moqui-host/src/xmpp/mod.rs:260-263` `.unwrap_or_else(|| property("xmpp_host")); let host = if host.is_empty() { "0.0.0.0".to_string() } else { host };`
- `crates/moqui-xmpp/src/conn.rs:42` `const IDLE: Duration = Duration::from_secs(600);` `:45` `pub const SIGN_IN_WITHIN: Duration = Duration::from_secs(60);` `:46` `const TICK: Duration = Duration::from_secs(30);` `:49` `const WRITE_STALL: Duration = Duration::from_secs(60);` `:151` `tokio::time::timeout(Duration::from_secs(10), acceptor.accept(stream))`
- `crates/moqui-xmpp/src/lib.rs:121` `guard: Mutex::new(SourceGuard::new(GuardPolicy::default())),`
- `crates/moqui-host/src/xmpp/mod.rs:598` `Caller::Internal => ExecutionContext::with_current(ExecutionContext::disable_authz),`
- `XmppServices.xml:33` `<service verb="get" noun="Account" authenticate="false" allow-remote="false">`
Goes in: XMPP (the listeners sentence and the Failures bullet).

### A15. Stanzas routed between users without a service call  [USER]
Draft: Three kinds of stanza do not become a service call. An `iq` to another local user's full JID, a `message` to a
local user that carries no body, OMEMO payload, correction, retraction, reaction, displayed marker or chat state, and a
directed `presence` to a local user are handed as they are to that user's sessions on the same node (`route_to`). The
server sets `from` to the sender's full JID. No room or other relation between the two users is checked; the receiving
session drops a stanza whose sender's bare JID is in its user's block list, after the stanza was queued for it. A
message with a body to a local user's JID opens or reuses the direct room with that user
(`XmppServices.get#DirectRoom`, which calls `ChatServices.create#Room` with `CrtDirect`) and is stored by
`send#Message`. A JID resolves to a user through `XmppServices.get#Users`, which answers any username for a user who is
not `EXTERNAL_USER`, 200 ids and 50 names a call. There is no per-session stanza rate limit; a session's stanzas are
worked one at a time.
Evidence:
- `crates/moqui-xmpp/src/session/iq.rs:92-94` `if let Target::User(user_id, Some(resource)) = &target { // to another user's resource (Jingle, a disco of their client): routed as it is` `return self.route_to(user_id, Some(resource), iq).await;`
- `crates/moqui-xmpp/src/session/chat.rs:132-135` `if !self.storable(&message) { ... return self.route_to(&user_id, resource.as_deref(), message).await;`
- `crates/moqui-xmpp/src/session/chat.rs:449` `self.route_to(&user_id, resource.as_deref(), presence).await;`
- `crates/moqui-xmpp/src/session/iq.rs:158` `self.server.registry.send(&entry, Inbound::Stanza(stanza.clone()));` and `:165-168` (in `on_routed`) `if self.is_blocked(&bare).await { return; }`
- `crates/moqui-xmpp/src/session/mod.rs:447` `xml::set_attr(&mut element, "from", self.my_full());`
- `XmppServices.xml:211-212` `ec.service.sync().name('org.moqui.chat.ChatServices.create#Room').parameters({roomTypeEnumId: 'CrtDirect', memberUserIdList: [userId]}).call()`
- `XmppServices.xml:171` `.condition('userId', 'in', Array.from(userIdList).slice(0, 200))` and `:177-184` (the `EXTERNAL_USER` filter).
Goes in: XMPP, Authorization bullet.

### A16. App passwords from BasicComms Settings, Chat apps  [USER]
Draft: `/apps/BasicComms/Settings/ChatApps` has the transitions `createXmppPassword` and `revokeAppPassword`, which call
`org.moqui.impl.UserServices.create#UserAppPassword` and `revoke#UserAppPassword` for the session's user.
`create#UserAppPassword` takes a `name` and makes 20 characters from a 31-symbol alphabet. It stores the SHA-256 login
key hash and the SCRAM-SHA-256 salt, iteration count, stored keys and server keys (`UserAppPassword.scram*`, fields not
encrypted). It asks for no recent sign-in. The screen keeps the new password in the session attribute
`newXmppPassword` until the screen is next rendered. The password is not bound to XMPP: the same row signs in to DAV,
SSH and SFTP, git over HTTP, the LLM gateway and A2A (`login_app_password`). mr-boss `Commons/Settings/Sync.xml` calls
the same services.
Evidence:
- `runtime/components/base/basic-comms/screen/BasicComms/Settings/ChatApps.xml:22-23` `<transition name="createXmppPassword">` `<service-call name="org.moqui.impl.UserServices.create#UserAppPassword" in-map="{name:name}" out-map="passwordOut"/>`
- `ChatApps.xml:25` `ec.web.sessionAttributes.newXmppPassword = passwordOut.password ?? ''`
- `crates/moqui-core/src/service/user_keys.rs:393-398` `let password = crate::user::new_app_password()?; let hashed = crate::user::hash_login_key(&crate::user::app_password_key(&password))?; ... scram_fields(facade, &user_id, &password, &mut row)?;` (no recent sign-in check in `create_app_password`, 382-409; grep of `recent` in the file finds only a doc comment at 617).
- `crates/moqui-core/src/user/login.rs:747-748` `pub fn new_app_password() ...` `const ALPHABET: &[u8] = b"abcdefghjkmnpqrstuvwxyz23456789";`
- `runtime/components/base/framework/entity/SecurityEntities.xml:464-467` `<field name="scramSalt" type="text-short"/> ... <field name="scramServerKeys" type="text-medium"/>`
- Other takers of `login_app_password`: `crates/moqui-dav/src/dav/mod.rs:287`, `crates/moqui-host/src/ssh/server.rs:912`, `crates/moqui-git/src/server/mod.rs:525`, `crates/moqui-llm/src/gateway.rs:681`, `crates/moqui-llm/src/a2a/mod.rs:237`.
Goes in: XMPP, Sign-in bullet (or a BasicComms app section, with a pointer from the identity section).

### A17. What an XMPP sign-in checks and records  [ANON]
Draft: A SCRAM or FAST sign-in is decided in `moqui-xmpp` from `get#Account` (`canLogin`: `disabled` is not `Y`, or
`disabledDateTime` is past) and the stored verifiers or token. It writes no `UserLoginHistory` row and does not update
`UserAppPassword.lastUsedDate`; the sign-in is a log line at INFO, a failure a log line at WARN with the address and no
username. A PLAIN sign-in goes through `login_app_password`, which writes the history row and `lastUsedDate`. After the
sign-in every service call logs the user in again with `internal_login_user`, which refuses a disabled or terminated
account and one whose password must change. No client address is given to that login, so `ipAllowed` of the account and
its groups is not checked for XMPP.
Evidence:
- `crates/moqui-xmpp/src/session/auth.rs:419` `tracing::info!("XMPP sign-in of {} from {}", account.username, self.peer);` `:399` `tracing::warn!("XMPP sign-in from {} failed: {condition}", self.peer);`
- `XmppServices.xml:52` `canLogin = account.disabled !== 'Y' || (until != null && until < Number(ec.user.nowTimestamp))`
- `crates/moqui-core/src/service/user_keys.rs:462-523` (`get_scram_credentials` reads and writes nothing else); `crates/moqui-core/src/user/login.rs:721` `recorded_login(&account_username)?;` and `:726` `used.set("lastUsedDate", stamp_value(now));` (in `check_app_password`).
- `crates/moqui-host/src/xmpp/mod.rs:600` `if let Err(err) = moqui_core::user::internal_login_user(username) {`
- `crates/moqui-core/src/user/login.rs:1451-1456` `/// ... With no address, as for a login outside a request, nothing is checked.` `if client_ip.is_empty() { return Ok(()); }`; `with_client_ip` callers are `moqui-llm/src/gateway.rs:733`, `moqui-llm/src/a2a/mod.rs:227`, `moqui-dav/src/dav/mod.rs:285`, `moqui-host/src/tui.rs:470`, `moqui-host/src/ssh/server.rs:911,916`, none under `xmpp/`.
Goes in: XMPP, Sign-in bullet.

### A18. XMPP upload files: where they are kept and for how long  [ANON]
Draft: An upload is stored at `dbresource://xmpp-upload/<xmppUploadId>/<name>` (the property `xmpp_upload_root` names
another root). A file that was put is served at its URL with no expiry: the read checks only the token's row,
`completedDate` and that the location has bytes. `clean_XmppUploads_daily` (`XmppServices.clean#Uploads`) removes only
slots never put within an hour, and expired FAST tokens. `attach#Upload` makes a `ChatAttachment` of the room on the
same stored file, with the uploader's file name and content type. A user's slots are limited to 60 an hour and ten times
`xmpp_upload_max_bytes` an hour; there is no total per user and no drive quota. The route takes any method: `OPTIONS`
is 204, `PUT` writes, and every other method is answered as a read. A read loads the whole file into memory on a
request worker. The token is 32 random characters for a slot, and for a chat file the first 40 letters and digits of
`singleUseCodeHash(xmpp_upload_secret + ':' + chatAttachmentId)`.
Evidence:
- `XmppServices.xml:674` `const root = (System.getProperty('xmpp_upload_root') || 'dbresource://xmpp-upload').replace(/\/+$/, '')`; `:671` `token = ec.user.randomString(32)`; `:667` `if (recent.length >= 60 || askedBytes + Number(fileSize) > most * 10)`
- `XmppServices.xml:743` `.condition('completedDate', null).condition('createdDate', '<', hourAgo)` (the only delete of `XmppUpload` rows; grep of `XmppUpload` over `crates/` and `runtime/components/base`).
- `XmppServices.xml:699` `row.setFields({chatRoomId: chatRoomId, location: upload.location, fileName: upload.fileName, contentType: upload.contentType,`
- `XmppServices.xml:722` `const token = String(ec.user.singleUseCodeHash(secret + ':' + file.chatAttachmentId)).replace(/[^A-Za-z0-9]/g, '').slice(0, 40)`
- `crates/moqui-host/src/xmpp/mod.rs:218` `axum::routing::any(upload::handle),`; `crates/moqui-host/src/xmpp/upload.rs:140` `if method == Method::OPTIONS {` `:155` `if method == Method::PUT {` then the read path; `:181-187` `if field(&row, "completedDate").is_empty() { ... 404 }` `let bytes = match factory.resource().location_bytes(&location)`.
Goes in: Routes table, XMPP uploads row; XMPP section.

### A19. TURN listeners: bind, stream limits, credential life  [ANON]
Draft: The TURN listeners bind `turn_host`, which is `rtc_media_host` when empty; the URLs name `turn_public_host`, the
media node's public address when empty. The TCP and TLS listeners take 512 connections at once and 16 from one source
(an IPv6 /64 is one). A connection has 10 seconds to send its first whole message (the TLS handshake included), is
closed after 10 minutes with nothing read or written, after 512 messages wait to be written to it, and when a write
takes over 5 seconds. The UDP listener has no per-source limit; it reads datagrams into a 2,048 byte buffer. A request
with no credential is answered by `turn-server-proto` (401 with a nonce; nonces last 600 seconds). A credential lasts
`turn_credential_hours` (4; held to 1..24). `turn_external_urls` are handed out with the same username and a credential
under the same secret. A leg the media node revoked is refused for 24 hours. An XMPP user's credential
(`xmpp.<userId>`) is never revoked; it ends at its expiry.
Evidence:
- `crates/moqui-host/src/rtc/turn.rs:141-143` `let bind = if bind.trim().is_empty() { media_bind.ip() }`; `:85-90` `max_connections: 512, per_source: 16, handshake: Duration::from_secs(10), ... idle: Duration::from_secs(10 * 60), max_queued: 512,`; `:65` `const WRITE_TIMEOUT: Duration = Duration::from_secs(5);`; `:441` `let mut buf = vec![0u8; 2_048];`; `:463` `for _ in 0..64 { match socket.recv_from(&mut buf)` (no source check before `turn.handle_client`).
- `crates/moqui-rtc/src/turn/mod.rs:300` `server.set_nonce_expiry_duration(Duration::from_secs(600));`; `:67` `const REVOKED_FOR: Duration = Duration::from_secs(24 * 3600);`
- `crates/moqui-core/src/service/call_media.rs:419-423` `.parse().unwrap_or(4).clamp(1, 24);` `:428` `let expiry = now + hours * 3600;`
- `crates/moqui-host/src/rtc/driver.rs:292,328` are the only `revoke(` calls (a call's leg); `XmppServices.xml:817-819` makes the XMPP credential with `callLegId: 'xmpp.' + ec.user.userId`.
Goes in: TURN, Limits bullet and the opening paragraph.

### A20. System › Voice administration screens  [ADMIN]
Draft: basic-comms mounts `System/Voice` (`component://basic-comms/screen/System/Voice.xml`) under the tools System app, with eleven subscreens: `Status`, `Trunks`, `Numbers`, `CallerIds`, `Fraud`, `Emergency`, `Phones`, `RingGroups`, `Schedules`, `IvrMenus`, `Queues`. The screens are authorized by the System app's group (`SYSTEM_APP`, `ADMIN` always). Every service behind them refuses a caller without the `VoiceAdmin` permission with `notAllowed` (`ADMIN` holds it in the seed data): `VoiceServices` `find#`, `store#`, `delete#VoiceTrunk`, `find#`, `store#`, `delete#PhoneNumber`, `find#CallerIdGrants`, `grant#`, `revoke#CallerId`, `find#`, `store#`, `delete#EmergencyLocation`, `get#`, `update#VoicePolicy`, `find#`, `store#VoiceUserSetting`, `find#AuthBlocks`, `clear#AuthBlock`, `get#VoiceStatus`; `IvrServices` `find#`, `store#`, `delete#IvrMenu`, `store#`, `delete#IvrOption`, `store#IvrPrompt`, `get#IvrPromptAudio`, `get#CallTargetOptions`; `CallQueueServices` `find#`, `store#`, `delete#CallQueue`, `store#`, `delete#CallQueueAgent`, `store#CallQueueAudio`; `CallHandlingServices` `find#`, `store#`, `delete#RingGroup`, `store#`, `delete#RingGroupMember`, and the shared schedules. A trunk's password is written only: `find#VoiceTrunks` answers `hasPassword`. Three transitions take an audio upload: `IvrMenus/uploadPrompt`, `Queues/uploadAudio` and `RingGroups/uploadGreeting`. Each file is at most 10 MB, is checked as WAV or Ogg Opus by its first 96 bytes, and is stored under `dbresource://moqui/call/prompt/menu/<ivrMenuId>/`, `dbresource://moqui/call/prompt/queue/<callQueueId>/` or `dbresource://moqui/call/voicemail/greeting/<voicemailBoxId>/`. No screen transition serves a prompt or hold music file; `RingGroups/greeting` serves a ring group's greeting to a voice administrator. The shared transitions `searchUsers` and `searchTargets` (`template/VoiceTransitions.xml`) read `UserAccount` with authorization disabled and check no permission of their own.
Evidence: `bc/MoquiConf.xml:25` `<subscreens-item name="Voice" menu-title="Voice" menu-index="17" menu-group="Integration" location="component://basic-comms/screen/System/Voice.xml"/>`
Evidence: `runtime/components/base/tools/data/ToolsSecurityData.xml:37,59` `<artifacts artifactName="component://tools/screen/System.xml" ... inheritAuthz="Y"/>`, `<authz artifactAuthzId="SYSTEM_APP_ADMIN" userGroupId="ADMIN" authzTypeEnumId="AUTHZT_ALWAYS" .../>`
Evidence: `call/Voice.js:96-103` `return !!ec.user.userId && ec.user.hasPermission('VoiceAdmin')` ... `return isAdmin() ? null : refuse('notAllowed', 'Only a voice administrator may do this')`; each admin function starts `const denied = notAdmin()` (`Voice.js` 1039, 1045, 1104, 1115, 1137, ... ; `Ivr.js` 293, 299, 336, 354, 380, 446, 468, 477; `CallQueues.js` 429, 436, 475, 492, 511, 521; `CallHandling.js` 905, 911, 950, 966, 976)
Evidence: `runtime/components/base/framework/data/VoiceSetupData.xml:54-55` `<moqui.security.UserPermission userPermissionId="VoiceAdmin" .../>`, `<moqui.security.UserGroupPermission userGroupId="ADMIN" userPermissionId="VoiceAdmin" fromDate="0"/>`
Evidence: `call/Voice.js:1030` `hasPassword: !blank(auth.password),`
Evidence: `call/Ivr.js:36,416-421` `const MAX_PROMPT_BYTES = 10 * 1024 * 1024`, `const kind = audioKind(String(file.getString('ISO-8859-1') || '').slice(0, 96))`, ``const upload = `${PROMPT_ROOT}/${folder}/upload-${stamp}.${kind}` ``
Evidence: `call/CallQueues.js:532` ``const stored = ivr('storePromptFile', { file: p.file, folder: `queue/${queue.callQueueId}` })``
Evidence: `get#IvrPromptAudio` is named only in `call/IvrServices.xml:131` (grep over `runtime/components/base`, tests left out)
Evidence: `bc/screen/System/Voice/RingGroups.xml:65,70` `...VoicemailServices.get#VoicemailGreeting').parameter('ringGroupId', ringGroupId || '')`, `else ec.web.sendResourceResponse(out.location, true)`
Evidence: `bc/template/VoiceTransitions.xml:26` `const account = ec.entity.find('moqui.security.UserAccount').condition('userId', selected).disableAuthz().one()`
Goes in: a new "Voice administration" paragraph under SIP, or the BasicComms section

### A21. BasicComms phone screens and the services behind them  [USER]
Draft: The BasicComms phone screens call the voice services with authorization disabled, each in its own transaction; the services decide by the signed-in user. `Calls/Dialer` and `Panel/Dialer` (`dialerData`, `dialSearch`, `dialNumber`) reach `CallHandlingServices.get#DialerData`, `search#Dialable` and `VoiceServices.place#PhoneCall`. `Calls/Voicemail` (`voicemail`, `audio`, `mark`, `delete`, `restore`, `retryTranscript`, `callBack`) reaches `VoicemailServices` by `voicemailId`: a message of a box the user does not read is `notFound`. `Settings/Phone` (`settings`, `saveSettings`, `setPin`, `uploadGreeting`, `deleteGreeting`, `greeting`) acts on the user's own box only. `Settings/PhoneDevices` (`devices`, `add`, `newPassword`, `remove`) reaches `SipDeviceServices`: a device that is not the user's is `notFound` unless the caller holds `VoiceAdmin`. `Settings/CallHandling` (`handling`, `change`) maps `op` to one of seven `CallHandlingServices` services through a fixed table; a rule, list or schedule of another user is `notFound`. `Calls/Queues` (`setStatus`) changes only the caller's own agent status. The audio transitions answer with `ec.web.sendResourceResponse`: the content type comes from the stored file name (`.ogg`, `.wav`), the answer is `private, no-store`, and a type that can run script is sent as an attachment.
Evidence: `bc/template/DialerTransitions.xml:43` `...VoiceServices.place#PhoneCall').parameters({phoneNumber: phoneNumber || '', ...}).requireNewTransaction(true).disableAuthz().call()`
Evidence: `call/Voicemail.js:157-161` `const voicemail = voicemailId ? one(VOICEMAIL, { voicemailId }) : null` / `const box = readableBox(voicemail)` / `return box ? { voicemail, box } : null`
Evidence: `call/SipDevices.js:159` `if (!device || !ec.user.userId || (device.userId !== ec.user.userId && !isAdmin())) {`
Evidence: `bc/screen/BasicComms/Settings/CallHandling.xml:44-46` `const OPS = {settings: 'update#CallHandlingSetting', storeRule: 'store#CallHandlingRule', ...}` / `const service = OPS[ec.web.parameters.op]`
Evidence: `call/CallHandling.js:786,823,831` `(!rule || rule.userId !== me)) return refuse('notFound', 'Rule not found')`, `return list && list.userId === me ? list : null`
Evidence: `bc/screen/BasicComms/Calls/Voicemail.xml:49` `else ec.web.sendResourceResponse(out.location, String(inline) === 'true')`
Evidence: `crates/moqui-core/src/web/mod.rs:1380-1384` (doc comment, checked against the code below it at 1421) `anything else (a drive's or a record's file, a temporary zip) is private, no-store ... one of an active type is sent as an attachment even when asked inline`
Goes in: the BasicComms section (with the parent's Chat, Calls and Inbox rows)

### A22. A phone's SIP credentials: who makes them and how long they hold  [USER]
Draft: `SipDeviceServices.create#SipDevice` gives any signed-in user a desk-phone credential for their own account (another user's only with `VoiceAdmin`), at most 10 active devices a user, with the registrar on or off. It asks for no recent sign-in. The credential holds until `rotate#SipDeviceCredential` or `revoke#SipDevice`, until an administrator's `revoke#AccountAccess`, or while the account is disabled; a password change does not end it (no caller of `revokeUserDevices` but `IdentityServices` was found). `get#SipDeviceAuth` answers nothing for a device whose user is disabled. `find#SipDevices` returns each binding's source address, port and user agent to the device's owner and to a voice administrator, never a verifier.
Evidence: `call/SipDevices.js:180-187` `function create(p) {` ... `if (userId !== me && !isAdmin()) return refuse('notAllowed', 'You may add phones only for yourself')` ... `.count() >= MAX_DEVICES`
Evidence: `call/SipDevices.js:23` `const MAX_DEVICES = 10`
Evidence: `call/SipDevices.js:274-276` `if (!device || device.statusId !== 'SdsActive') return {}` / `if (!account || account.disabled === 'Y') return {}`
Evidence: `call/SipDevices.js:235-237` (comment) `for an administrator's revocation of the user's access (org.moqui.admin.IdentityServices.revoke#AccountAccess ...)`; the caller itself was not read
Evidence: `call/SipDevices.js:172` `contactUri: r.contactUri, transport: r.transport, sourceAddress: r.sourceAddress, sourcePort: ...`
Goes in: SIP, "The registrar (V4)"

### A23. STUN Binding answers on the SIP UDP port  [ANON]
Draft: The SIP UDP socket answers a STUN Binding request (RFC 5626 keepalive) from any source with a Binding success carrying the source's address (32 bytes for IPv4, 44 for IPv6). The answer is sent before the SIP stack sees the datagram, so it is given with the registrar off, to a blocked source, and outside `sip_request_rate`. No other STUN message is answered.
Evidence: `crates/moqui-sip/src/ua.rs:613-622` `let (len, from) = self.0.recv_from(buf).await?;` / `match crate::stun::binding_response(&buf[..len], from) {` / `Some(answer) => { if let Err(err) = self.0.send_to(&answer, from).await {`
Evidence: `crates/moqui-sip/src/ua.rs:645-649` `// a UDP phone's STUN keepalive (RFC 5626) is answered on this socket before the SIP stack sees it` ... `Arc::new(StunAnswering(socket))` (not conditional on `config.registrar`)
Evidence: `crates/moqui-sip/src/stun.rs:17` `Only the Binding request is answered here, with no authentication (none is defined for this use)`
Goes in: SIP, "Who is answered" or "Floods"

### A24. SIP stream limits not in the Floods bullet  [ANON]
Draft: A TLS client has 10 seconds to finish its handshake; at most 128 handshakes run at once and 8 from one source (an IPv6 /64 is one), and a connection past either is closed. A TCP or TLS connection that sends no byte for 300 seconds is closed (rsipstack's default; a CRLF keepalive counts as a byte). No deadline closes a connection that never sends a valid request. A SIP message over a stream is at most 65,535 bytes.
Evidence: `crates/moqui-sip/src/ua.rs:87-91` `pub const TLS_HANDSHAKE: Duration = Duration::from_secs(10);` / `pub const MAX_TLS_HANDSHAKES: usize = 128;` / `pub const TLS_HANDSHAKES_PER_SOURCE: usize = 8;`
Evidence: rsipstack 0.8.5 `src/transport/transport_layer.rs:32` `pub const DEFAULT_STREAM_IDLE_TIMEOUT_MS: u32 = 300_000;`; no `set_stream_idle_timeout` call in `crates/moqui-sip/src` (grep)
Evidence: rsipstack 0.8.5 `src/transport/stream.rs:20` `pub(super) const MAX_SIP_MESSAGE_SIZE: usize = 65535;`
Goes in: SIP, "Floods"

### A25. The engine's internal services return secrets in the clear  [LOCAL]
Draft: `VoiceServices.get#EngineConfig` returns each enabled trunk's decrypted `password`, and `SipDeviceServices.get#SipDeviceAuth` returns a device's decrypted `ha1` verifiers. Both are `authenticate="false" allow-remote="false"` and are called by the SIP engine in process with authorization disabled. `VoiceServices.send#SipControl`, `receive#PhoneCall`, `note#PhoneLeg`, `record#AuthFailure`, `register#SipNode`, `SipDeviceServices.store#SipRegistration`, `receive#DeviceCall`, `VoicemailServices.check#VoicemailPin`, `act#PhoneVoicemail`, `store#Voicemail` and `CallTransferServices.refer#Call` are declared the same way. `receive#DeviceCall` and `refer#Call` sign in as the device's user by name (`internalLoginUser`) before they place or transfer a call.
Evidence: `call/VoiceServices.xml:190` `<service verb="get" noun="EngineConfig" authenticate="false" allow-remote="false">`
Evidence: `call/Voice.js:888` `password: auth.password || null, authUsername: auth.authUsername || null, realm: auth.realm || null,`
Evidence: `call/SipDeviceServices.xml:133` `<service verb="get" noun="SipDeviceAuth" authenticate="false" allow-remote="false">`; `call/SipDevices.js:280` `verifierList.push({ algorithm: v.algorithm, ha1: v.ha1 })`
Evidence: `crates/moqui-host/src/sip/mod.rs:742-743` `let _authz = ExecutionContext::with_current(ExecutionContext::disable_authz);` / `let called = moqui_core::edge::owner::with(owner, || moqui_core::service::sync(name, &parameters));`
Evidence: `call/SipDevices.js:467` `ec.user.internalLoginUser(account.username)`; `call/CallTransfers.js:436` `ec.user.internalLoginUser(account.username)`
Goes in: SIP, "Credentials"

### A26. The dialer's search falls back to the user directory  [USER]
Draft: `CallHandlingServices.search#Dialable` (the dialer's `dialSearch`) asks the `recipient-source` providers for people with phone numbers. When no provider answers, it searches `UserAccount` by username and full name (a contains match, 2 to 100 characters) and returns each enabled user that one of the deployment's numbers rings, with those numbers, at most 25. It checks no group or permission and does not test `EXTERNAL_USER`.
Evidence: `call/CallHandling.js:1161-1172` `if (unavailable) {` ... `const accounts = Array.from(find(ACCOUNT).condition(cf.makeCondition([cf.makeCondition('username', 'like', like, false, true), cf.makeCondition('userFullName', 'like', like, false, true)], 'or')).condition('disabled', '!=', 'Y').limit(50).list())` ... `resultList.push({ sourceId: 'framework.users', itemId: account.userId, userId: account.userId, name: account.userFullName || account.username, ...`
Goes in: BasicComms section (Calls)

### A27. Conf properties that name audio the engine plays  [LOCAL]
Draft: `voicemail_prompt_location`, `call_hold_music_location`, `call_recording_prompt_audio` and `call_captions_prompt_audio` name resource locations (any scheme) whose files the SIP engine reads and plays to callers. They are empty by default. `sip_public_address` is the address put in Contact headers and SDP, and is required when a SIP host binds every address; `sip_domain` is the digest realm (`sip_public_address`, else `moqui`, when empty).
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:389,398,412` `voicemail_prompt_location: a folder (any resource location)` (comment), `<default-property name="voicemail_prompt_location" value=""/>`, `<default-property name="call_hold_music_location" value=""/>`
Evidence: `crates/moqui-host/src/sip/prompt.rs:66-67` `Notice::Recording | Notice::RecordingAck => "call_recording_prompt_audio",` / `Notice::Captions => "call_captions_prompt_audio",`
Evidence: `crates/moqui-host/src/sip/mod.rs:218-221` `let domain = or("sip_domain", &public.map(|p| p.to_string()).unwrap_or_else(|| "moqui".to_string()),`
Goes in: SIP (settings) and Voicemail

## B. Stale or wrong in the map

### B1. The guest page has seven transitions, not three
Map says (old line 583): "The page's transitions are `joinGuest`, `guestState` and `leaveGuest`, without the session token."
Code says: `runtime/components/base/basic-comms/screen/CallGuest.xml:51` `<transition name="iceServers" require-session-token="false" read-only="true">`; `:63` `<transition name="recordingState" require-session-token="false" read-only="true">`; `:75` `<transition name="ackRecording" require-session-token="false">`; `:85` `<transition name="withdrawRecording" require-session-token="false">`
Corrected text: The page's transitions are `joinGuest`, `guestState`, `iceServers`, `recordingState`, `ackRecording`, `withdrawRecording` and `leaveGuest`, all without the session token.

### B2. The `call-guest` rate limit is a per-client rule, which is off on the default conf
Map says (old line 585): "basic-comms rate-limits it per client (`call-guest`: 10 a minute, burst 5)."
Code says: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:851-854` (comment) `The per-client parts (max-per-client, methods, rate-limit, ban and the rules) are on when trusted-proxies is set, or with enabled="true"`; `:102` `<default-property name="webapp_web_protection" value=""/>`; `:101` `<default-property name="webapp_trusted_proxies" value=""/>`; `basic-comms/MoquiConf.xml:14` `<rate-limit name="call-guest" path="/call/*/joinGuest" methods="POST" requests="10" seconds="60" burst="5"/>` (the conf comment is the evidence for "off": the guard code that reads `enabled` was not read)
Corrected text: basic-comms declares a per-client rate limit for it (`call-guest`: 10 a minute, burst 5), which applies only while per-client web protection is on (`webapp_trusted_proxies` set, or `webapp_web_protection` `true`); on the default conf `joinGuest` has no per-client limit.

### B3. The `/ChatKeys` row leaves out `settings` and `settingsStore`
Map says (old line 436): "`/ChatKeys/device`, `devices`, `rename`, `revoke`, `whoami`, `upload`, `query`, `claim`, `send`, `sync`, `storeKey`, `signingUpload`, `signaturesUpload`, `backupVersion*`, `backupKeys*`"
Code says: `runtime/components/base/webroot/screen/webroot/ChatKeys.xml:98,102,106` `<transition name="backupVersions" read-only="true" ...>` `<transition name="settings" read-only="true" ...>` `<transition name="settingsStore" method="post" ...>`; `framework/service/org/moqui/chat/ChatKeys.js:1177-1186` `function getKeySettings(p)` ... `const member = find(MEMBER).condition({ chatRoomId: String(p.chatRoomId), userId: me }).condition('leftDate', null).count() > 0`
Corrected text: add `settings` and `settingsStore` to the list, and: `settings` answers the caller's preference `CHAT_VERIFIED_DEVICES_ONLY` and, with a `chatRoomId`, that room's `verifiedDevicesOnly` only to a current member (false otherwise); `settingsStore` writes only the caller's preference.

### B4. Inbound bridge media is from public addresses only unless the bridge's settings say otherwise
Map says (old line 393): "Files a text names are fetched by the adapter from public addresses only"
Code says: `crates/moqui-channels/src/telnyx.rs:442-446` `fn fetch(&self, bridge: &BridgeInfo, url: &str, max_bytes: u64) ... let response = self.client(config.allow_internal).get(url)`; `:150-161` `let make = |deny: bool| { RestClient::new()...redirects(3, true).deny_internal_addresses(deny) }; if allow_internal { self.internal.get_or_init(|| make(false)) }`; `:122-124` `allow_internal: config.get("allowInternalAddresses")...`
Corrected text: Files a text names are fetched by the adapter from public addresses only (3 redirects, each checked), unless the bridge's `configJson` sets `allowInternalAddresses` (a `ChatBridgeAdmin` setting, meant for a test's fake provider), which lifts the guard for the API calls and the media fetch of that bridge.

### B5. The Notifications row's 128 KiB is the call frames' limit, not the socket's
Map says (old line 395): "At most 4 bound legs a socket, 128 KiB a frame."
Code says: `crates/moqui-host/src/notws.rs:261-262` `ws.max_message_size(moqui_core::cluster::MAX_CLUSTER_BODY).max_frame_size(moqui_core::cluster::MAX_CLUSTER_BODY)`; `crates/moqui-core/src/cluster/mod.rs:78` `pub const MAX_CLUSTER_BODY: usize = 16 * 1024 * 1024;`; `crates/moqui-host/src/notws/rtc.rs:135` `if text.len() > MAX_FRAME { error(slot, &call, &leg, &id, "tooLarge", ...`
Corrected text: At most 4 bound legs a socket; a call frame over 128 KiB is refused (`tooLarge`) after it was read; the socket itself takes messages up to 16 MiB.

### B6. The session's minute check does not test "may sign in"
Map says (old lines 1060-1061): "A session checks every minute that its app password is not revoked and the account may sign in, and ends when not."
Code says: `XmppServices.xml:87` `if (account.disabled === 'Y' && !(until != null && until < Number(ec.user.nowTimestamp))) return` and `:89` `valid = !!password && password.userId === userId && !password.revokedDate`. `until` is `disabledDateTime`, the time the account was locked, so a locked account with that field set passes at once. `terminateDate`, `requirePasswordChange` and `ipAllowed` are not read. The sign-in gate for service calls is another function: `crates/moqui-core/src/user/login.rs:1305-1313` `if still_disabled(account, now) { ... } if terminated(account, now) { return Err(...) }`.
Corrected text: A session checks every minute (`check#Credential`) that its app password is not revoked and that the account is not disabled with no `disabledDateTime`, and ends when not. An account past its `terminateDate`, or locked after failed logins, keeps its session; its service calls are refused by `internal_login_user`.

### B7. Not every stanza is a service call, and not every service is the room's or the user's own
Map says (old lines 1069-1071): "each stanza becomes a service call as the signed-in user, through `XmppClientServices` (granted to `ALL_USERS`), and every service checks the room (`get#RoomAccess`) or works on the user's own rows."
Code says: `crates/moqui-xmpp/src/session/iq.rs:94` `return self.route_to(user_id, Some(resource), iq).await;` (no service call, see A15). `XmppServices.xml:162-187` `get#Users` reads `UserAccount` for any id or name unless the caller is `EXTERNAL_USER`. `crates/moqui-xmpp/src/backend.rs:94-95` names `ChatServices.disconnect#UserStatus` and `get#UserStatuses`, called as the user at `session/chat.rs:467,503` and `session/mod.rs:532`; neither is in the group (`XmppSecurityData.xml:21`); both are `authenticate="false"` (`ChatServices.xml:4046,4248`). `get#PushTargets` is called with authorization disabled (`session/push.rs:43`).
Corrected text: Most stanzas become a service call as the signed-in user, through `XmppClientServices` (granted ALWAYS to `ALL_USERS`): those services check the room (`get#RoomAccess`) or work on the user's own rows, except `get#Users` (any username, for a user who is not external) and `get#PepItems` (another user's node, by its access model). An `iq`, a bodyless `message` or a `presence` to another local user is routed to that user's sessions with no service call.

### B8. `/xmpp-upload` methods and the SVG rule
Map says (old line 398): "`PUT`, `GET`, `OPTIONS /xmpp-upload/{token}/{name}`" and "served as an attachment (images, audio and video inline, not SVG)".
Code says: `crates/moqui-host/src/xmpp/mod.rs:218` `axum::routing::any(upload::handle),` and `crates/moqui-host/src/xmpp/upload.rs:191-194` `let inline = ["image/", "audio/", "video/"].iter().any(|prefix| kind.starts_with(prefix)) && kind != "image/svg+xml";` (`kind` is the slot's `contentType`, the uploader's text: `XmppServices.xml:676` `contentType: contentType || 'application/octet-stream'`).
Corrected text: Any method reaches the route: `OPTIONS` is 204, `PUT` writes, any other method reads. The content type is the one the uploader gave the slot. A type that starts with `image/`, `audio/` or `video/` is served inline, except the exact text `image/svg+xml` (a type with a parameter or other case, such as `image/svg+xml; charset=utf-8`, is inline); every answer has `nosniff` and `Content-Security-Policy: sandbox; default-src 'none'`.

### B9. An `open` PEP node is not any local user's
Map says (old line 1075): "`open` any local user".
Code says: `XmppServices.xml:486` `if (open && ec.user.userId && !users.has(ec.user.userId) && !ec.user.hasPermission('EXTERNAL_USER')) userIdList.push(ec.user.userId)`
Corrected text: `open` any local user who is not external (an `EXTERNAL_USER` reads it only when they share a room with the owner).

### B10. The TURN rule for "the TURN listeners' own address" compares the bound address
Map says (old lines 940-941): "nor another port of a media node's address or of the TURN listeners' own address (a relay there would come from the server itself, past a firewall that keeps the outside off those ports)".
Code says: `crates/moqui-rtc/src/turn/mod.rs:354-357` `&& !self.servers.iter().any(|s| s.listen_address().ip().to_canonical() == ip)`, and the listeners are made from the bound sockets: `crates/moqui-host/src/rtc/turn.rs:341-343` `UdpSocket::bind((s.bind, p))` ... `bound.udp = socket.local_addr().ok();` `:383` `Turn::new(s.config.clone(), &listeners)`. `s.public_ip` is used only for the relay address reported to clients (`turn.rs:519` `SocketAddr::new(public_ip, addr.port())`).
Corrected text: nor another port of a media node's address (the `allowed_peers` addresses, which hold the media node's public address and its bind address when that is not a wildcard), nor the address a TURN listener is bound to. A public address of the host that is neither (the address behind `turn_public_host` when it differs from the media address, another interface) is not refused; see C18.

### B11. `allow-remote` is not read by any code
Map says (old lines 1052-1084 lean on it through `XmppServices`; the same phrase is in 37 lines of the map): services "are `allow-remote="false"`".
Code says: grep of `allow-remote` and `allow_remote` over `crates/` finds only comments (`crates/moqui-core/src/service/speech.rs`, `crates/moqui-llm/src/tools/catalog.rs:18` "`allow-remote` plays no part", `crates/moqui-host/src/load_runner/service_call.rs:23`) and test data. The XSD default is false (`runtime/components/base/framework/xsd/service-definition-3.xsd:121`).
Corrected text: (a caveat for the map's "How to read this") `allow-remote` is declared in the service files and no code enforces it. A service is reached only where a screen transition, a REST resource, a job, an `AgentToolExposure` row or server code names it; the map states that no route calls a service by a caller-chosen name (old line 622).

### B12. Voicemail PIN guesses a day
Map says (old line 1094-1095): "so the box's limit is the one that holds: about 240 guesses a day, which tries every four-digit PIN in six weeks and every six-digit one in eleven years"
Code says: `call/Voicemail.js:38-40` `const BOX_FAILURES = 5` / `const BOX_WINDOW_MS = 15 * 60000` / `const BOX_BLOCK_MS = 15 * 60000`; `call/Voicemail.js:583-587` `const fresh = (ms(box.pinFailureDate) || 0) >= now - BOX_WINDOW_MS` / `const count = (fresh ? Number(box.pinFailureCount || 0) : 0) + 1` / `pinBlockedUntil: count >= BOX_FAILURES ? new Date(now + BOX_BLOCK_MS) : box.pinBlockedUntil`. Five failures made at once block the box for 15 minutes from the fifth; when the block ends the window's first failure is also 15 minutes old, so the count starts over. That is 5 checked guesses every 15 minutes.
Corrected text: "so the box's limit is the one that holds: up to 480 guesses a day (5 every 15 minutes), which tries every four-digit PIN in three weeks and every six-digit one in under six years"

### B13. Who reads voicemail audio and greetings
Map says (old line 1102-1104): "The audio is read only through `get#VoicemailAudio` and `get#VoicemailGreeting`, from the Calls `Voicemail` and Settings `Phone` screens' transitions: the box's owner gets the file, anyone else "not found""
Code says: `call/Voicemail.js:147-148` `if (box.userId) return box.userId === me ? box : null` / `return box.ringGroupId && groupsOf(me).includes(box.ringGroupId) ? box : null`; `call/Voicemail.js:308-310` `if (!ec.user.hasPermission('VoiceAdmin') || !one('moqui.call.RingGroup', { ringGroupId })) { return { refusal: refuse('notFound', 'Ring group not found') } }`; `bc/screen/System/Voice/RingGroups.xml:63-70` (a third transition, `greeting`); `call/Voicemail.js:541-546` (the email attachment: `attachmentLocation: voicemail.audioLocation`); `crates/moqui-core/src/service/call_media.rs:200,216` (`get_call_audio`, `get_phone_voicemail_audio`, for the edge node's engine).
Corrected text: "The audio is read through `get#VoicemailAudio` and `get#VoicemailGreeting`, from the Calls `Voicemail`, Settings `Phone` and System › Voice `RingGroups` screens' transitions: a user's box is its owner's, a ring group's box is its members' (messages) and a voice administrator's (settings and greeting); anyone else gets "not found" (an empty JSON answer). The email notice attaches the audio when the box's `attachAudio` is on. An edge node's engine reads greetings, prompts and, after an accepted PIN, a box's messages through `get#CallAudio` and `get#PhoneVoicemailAudio`."

### B14. Greeting conversion
Map says (old line 1106-1108): "A greeting upload is at most 10 MB, checked as WAV or Ogg Opus by its first bytes, then decoded and re-encoded by the server (`convert#GreetingAudio`, internal, which reads and writes only under the greetings' root); a minute is kept."
Code says: `crates/moqui-host/src/sip/audio.rs:207-210` `// both under one root: a greeting stays a greeting, a prompt a prompt` / `let same_root = [GREETING_ROOT, PROMPT_ROOT].iter().any(|root| under(root, &source) && under(root, &target));`; `call/Voicemail.js:979-990` `} catch (err) { ec.logger.info(`Voicemail greeting of box ... kept as uploaded: ...`)` ... `const kept = converted ? target : upload`; `call/VoicemailServices.xml:361` `Only in a build with phone calls (the sip feature): elsewhere the call fails and the upload is kept as it is.`
Corrected text: "A greeting upload is at most 10 MB and is checked as WAV or Ogg Opus by its first 96 bytes. In a binary with the `sip` feature the server decodes and re-encodes it (`convert#GreetingAudio`, internal, which reads and writes only under the greetings' root or the prompts' root, both locations under the same one) and keeps a minute. In a binary without it the upload is stored as it came, under the same root, with its length unchecked."

### B15. Plain RTP sources
Map says (old line 1033): "Plain RTP is taken only from the SDP's address and, once the first packet latched, only from that source"
Code says: `crates/moqui-sip/src/media.rs:242-246` `let allowed = if self.latched { from == self.remote } else { self.signaled.is_unspecified() || from.ip() == self.signaled || Some(from.ip()) == self.also };`
Corrected text: "Plain RTP is taken only from the SDP's address (for a registered phone, also the address it signals from; from any address when the SDP's address is unspecified, 0.0.0.0) and, once the first packet latched, only from that source"

### B16. Where outbound calls start
Map says (old line 990): "Calls go out only from `send#SipControl` (the `rtc-signal` cluster topic, kind `sip`, to that node), which only the voice services send"
Code says: `crates/moqui-host/src/sip/fallback.rs:164-189` `fn forward_fallback(&mut self, leg: &str, number: &str, seconds: u64) -> bool {` ... `self.dial(&body);` (an edge node's engine dials a number's replicated fallback forward itself while the local node is away; the map states this at old line 819).
Corrected text: "Calls go out only from `send#SipControl` (the `rtc-signal` cluster topic, kind `sip`, to that node), which only the voice services send, and, on an edge node while its local node is away, from the engine's own fallback forward (see the edge node section)"

### B17. What a blocked source still gets
Map says (old line 982-983): "its datagrams and stream messages are dropped before a transaction is made, nothing is answered"
Code says: `crates/moqui-sip/src/ua.rs:613-622` (the STUN answer is sent in `recv_from`, before the inspector at `ua.rs:469` `if lock(&self.guard).is_blocked(addr.ip(), now) { return None; }`); `crates/moqui-sip/src/ua.rs:492-493` `TransportEvent::New(connection) if connection.is_reliable() => { if !lock(&self.gate).connection_opened(remote_ip(connection)) {` (a blocked source's new TCP or TLS connection is not closed for the block and counts toward the connection caps).
Corrected text: "its SIP datagrams and stream messages are dropped before a transaction is made and no SIP answer is sent; a STUN Binding request on the UDP port is still answered, and its TCP and TLS connections stay open within the connection caps"

## C. Suspected weaknesses

By severity: Medium: C1, C2, C11, C12, C13, C14, C25; Low: C3, C4, C5, C6, C7, C8, C15, C16, C17, C18, C19, C20, C21, C22, C26, C27, C28; Info: C9, C10, C23, C24, C29, C30.

### C1. Any Comms user lists every account and can message or add it; only calls ask the apps who may be reached  severity: Medium  confidence: confirmed in code (whether an app narrows it elsewhere: to check)
Where: `runtime/components/base/basic-comms/service/org/moqui/comms/CommsServices.xml:17-45`; `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:1334-1340` (`create#Room`), `:1625-1629` (`add#Member`)
Reached by: any signed-in user who may open the Comms screens (`BASIC_COMMS_USERS`, or an app's root that mounts them), `GET .../Chat/searchUsers?term=`, `.../Calls/searchUsers`, `.../Calls/History/searchUsers`; then `.../Chat/createDirect` or `.../Chat/addMembers` with any `userId`.
What happens: `search#Users` reads `UserAccount` with authorization disabled and answers the id and name of every enabled account (an empty term matches all, 50 a call, so a few letters walk the directory), with no organization, provider or `EXTERNAL_USER` check. `create#Room` and `add#Member` then take any enabled account as a member without that account's consent, which also puts the two in each other's `/ChatKeys` reach and presence pushes. Calls do ask the apps (`call-target`, IronStone: the user's organizations) and answer a refused callee "as a user that does not exist", but the Calls picker lists that same user, and chat has no such hook, so in a deployment with several organizations a user of one finds and messages the users of another. mr-boss overrides `searchUsers` only on `Inbox/Mail.xml`.
Evidence: `CommsServices.xml:31` `<entity-find entity-name="moqui.security.UserAccount" list="accountList" limit="${pageLimit}" disable-authz="true">`
Evidence: `ChatServices.xml:1625-1628` `const found = new Set(Array.from(ec.entity.find('moqui.security.UserAccount').condition('userId', 'in', targets)...disableAuthz().list())...)` `if (missing.length) { ec.message.addError(`User ${missing.join(', ')} not found`); return }`
Evidence: `Calls.js:738-739` `// an app's call-target providers may keep the people called to the user's own (the same answer as for no such user)` `if (refusedTargets(invitees).length) return refuse('noCallee', 'Choose someone to call')`; `grep -rn "call-target\|chat-target"` over `chat/` finds nothing.
Evidence: `runtime/components/addon/mr-boss/screen-extend/basic-comms/screen/BasicComms/Inbox/Mail.xml:22-24` is the only `searchUsers` override found in mr-boss.
Not confirmed: whether IronStone keeps users of different organizations out of each other's reach some other way (an entity filter on `UserAccount` does not apply: authorization is disabled); whether an external user can be a `BASIC_COMMS_USERS` member in any app; the XMPP side says an external user "learns only the usernames of the people of their own rooms", which this search does not follow.
Suggested fix: Ask a provider hook (the `call-target` one, or a `chat-target` beside it) in `search#Users`, `create#Room`, `add#Member` and the mention lists, and leave external users out of the search for anyone, and out of its answers for an external caller.

### C2. A chat message may carry an external image, so a sender learns each reader's address and when they read  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-lib/src/safe_html.rs:30-36`; `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:2182,2296`; `runtime/components/base/basic-comms/screen/BasicComms/Chat.qvue:380-381`
Reached by: any member of a room, `POST .../Chat/send` with `body=<p><img src="https://host.example/x.png?u=1"></p>`; every other member's browser loads it when the room shows the message.
What happens: The body is cleaned with ammonia's defaults plus three `span` attributes, and the room renders it with `v-html`. `send#Message` treats a body with only an `<img>` as not empty, so images in bodies are expected, and nothing limits `src` to this server. The default `Content-Security-Policy` has no `img-src`. The link preview code avoids exactly this ("no picture is read, so no reader's address reaches a third party"), and read receipts are a user's choice (`CHAT_READ_RECEIPTS`), which a remote image gets around. The same holds for an encrypted room: the client's DOMPurify list allows `img` with `src`.
Evidence: `safe_html.rs:33-34` `let mut builder = ammonia::Builder::default();` `builder.add_tag_attributes("span", &["data-mention-id", "data-record-entity", "data-record-id"]);`
Evidence: `ChatServices.xml:2296` `const emptyBody = !bodyText && !/<img\b/i.test(html)`
Evidence: `Chat.qvue:381` `v-html="item.bodyHtml" @click="room.bodyClick($event)"></div>`
Evidence: `runtime/components/base/webroot/screen/webroot/js/WebrootChat.js:665-670` `ALLOWED_TAGS: [..., "i", "img", "ins", ...]`, `ALLOWED_ATTR: [..., "alt", "src", ...]` with the comment "what the server lets into a plain room's message (allow-html="safe", ammonia's defaults and the mention and record spans) and no more"
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:827` `<response-header type="screen-render" name="Content-Security-Policy" value="frame-ancestors 'none'; form-action 'self';"/>`
Evidence: ammonia 4.2.5 `src/lib.rs:383` (default tags) `"header", "hgroup", "hr", "i", "img",`; `:413-414` `"img" => hashset![ "align", "alt", "height", "src", "width"`; `:455` `"https",` (default URL schemes), read in the cargo registry copy.
Not confirmed: whether `Chat.qvue` rewrites `img` sources before showing a body (`decorateBody` at line 287 only rewrites mention spans); the referrer policy.
Suggested fix: In chat bodies keep only images whose `src` is this server's own image route (`richTextImage`), or drop `img` from chat's cleaner and the client's list; or send an `img-src 'self' data: blob:` policy on the app pages.

### C3. Chat files have no size limit or quota of their own  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:3143-3192`
Reached by: any member who may post in any room (a user makes a private room alone), `POST .../Chat/upload` with a `file` part.
What happens: `upload#Attachment` writes the uploaded part to `dbresource://chat/...` whatever its size and counts it against nothing. The only bound is the request's (`webapp_max_upload`, 2 GiB by default). Call recordings count against the owner's drive quota and chunked uploads stop at 25 MB and 100 MB open, but a plain multipart upload to chat does neither, so one user can fill the database-backed store; unsent files go after a day, sent ones stay (a room has no retention unless `retentionDays` is set).
Evidence: `ChatServices.xml:3185-3187` `fileSize = Number((sent ? sent.fileSize : file.getSize()) || 0)` `if (sent) ec.resource.getLocationReference(location).copyFrom(sent.location)` `else file.write(location)` (no comparison of `fileSize` with a limit anywhere in the service)
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:79` `<default-property name="webapp_max_upload" value="2147483648"/>`
Not confirmed: whether the `dbresource://` store or the screen layer refuses a large file before the service (not traced); whether the artifact tarpit bounds the rate of uploads.
Suggested fix: Give `upload#Attachment` a size limit (a property, with the chunked path's 25 MB as the default) and count chat files toward a per-user or per-room quota.

### C4. A few anonymous connections keep every guest out of `/callws`  severity: Low  confidence: confirmed in code (a per-client connection cap in front of it: not traced)
Where: `crates/moqui-host/src/notws/rtc.rs:670-688,691-713,737`
Reached by: anyone who can open a WebSocket to `GET /callws` with an allowed or absent `Origin`; no link token is needed.
What happens: A socket that has not yet sent its credential holds one of 64 places on the node for up to 10 seconds. A client that opens 64 sockets and sends nothing, and opens them again every 10 seconds, has every other guest's upgrade answered 503, so no guest gets media signaling on that node. The places are not per source, and a wrong or missing credential is not counted for web protection.
Evidence: `rtc.rs:692` `const MAX_GUEST_WAITING: usize = 64;`; `:53` `const GUEST_AUTH_WAIT: Duration = Duration::from_secs(10);`; `:680-682` `let Some(waiting) = GuestWaiting::take() else { return state.guard.unavailable("too many call sockets are waiting to sign in"); };`; `:737` `let first = tokio::time::timeout(GUEST_AUTH_WAIT, socket.recv()).await;`
Not confirmed: whether `connections max-per-client="64"` of web protection applies to this route and is on (it is a per-client part, off on the default conf); how a browser without an `Origin` header is treated by `origin_allowed`.
Suggested fix: Hold the waiting places per source (as `rtc/tcp.rs` does with `SourceSlots`), and take the credential in the upgrade request's first message with a shorter wait.

### C5. Fifty guest joins fill a link's meeting until it ends, and on the default conf nothing slows them  severity: Low  confidence: confirmed in code for the count; likely for the rate limit (depends on B2: the guard code was not read)
Where: `runtime/components/base/framework/service/org/moqui/call/Calls.js:1514-1561` (`guestJoin`), `:1414-1438` (`revokeGuest`); `runtime/components/base/basic-comms/MoquiConf.xml:14`
Reached by: anyone who holds a call link (`POST /call/<token>/joinGuest`, no session, no CSRF token).
What happens: Each join makes a `CallGuest`, a `CallParticipant` and a `CallLeg`, starts the meeting when none is going, and pushes the chosen name to the link's owner and the people in the call. The service refuses a join once 50 guest participants of the meeting are `CasWaiting` or `CasAdmitted`. A guest who leaves, whose credential runs out or whose offered leg times out keeps that admission status (only a removal or a denial changes it), so 50 joins from one holder of the link answer every later guest `callFull` for as long as that meeting runs, unless someone in the call denies the waiting names one by one. The declared limit (10 a minute a client) is a per-client rule, which is off unless per-client web protection is on; with it on, the 50 take five minutes from one address.
Evidence: `Calls.js:1525-1527` `.condition('admissionStatusId', 'in', ['CasWaiting', 'CasAdmitted']).count()` `if (guests >= MAX_INVITEES) return refuse('callFull', 'The call is full')`
Evidence: `Calls.js:1422-1425` `if (reason === 'CerRemoved' && !['CasRevoked', 'CasDenied'].includes(participant.admissionStatusId)) { participant.setFields({ admissionStatusId: 'CasRevoked', revokedDate: now }, ...` (the only change of the status in `revokeGuest`); `:1607` `revokeGuest(g.guest, 'CerHangup')` (a guest's own leave); `:1277` `revokeGuest(guest, 'CerHangup')` (an expired credential)
Evidence: `Calls.js:1538-1546` `guest.create()` ... `participant.create()` `const leg = makeLeg(session, participant, ...)`
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:851-852` `The per-client parts (max-per-client, methods, rate-limit, ban and the rules) are on when trusted-proxies is set, or with enabled="true"`
Not confirmed: the guard's reading of `enabled=""` (not read). A waiting guest's offered leg is closed by `expire#Calls` after `call_ring_seconds` (`Calls.js:1222-1224,1300-1302`, the `offered` item), which looks as if a guest who waits in the lobby longer than 45 seconds has no leg left to admit; that was not followed further.
Suggested fix: Count only guests with an open leg, limit joins per link in the service (a few a minute, whatever the client), and take a waiting guest out when its page's socket is gone.

### C6. An invisible user's last activity and call state are still answered  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:4086-4099`
Reached by: any signed-in user who is not external, `GET /userStatuses?userIds=<id>,...` (up to 500 ids, no shared room needed).
What happens: For a user whose status is invisible the presence is answered `offline`, but the same item carries `lastActiveDate` (the user's last activity, to the millisecond) and `inCall`, so a caller sees that the user is active now and whether they are in a call. The status text and emoji are answered too. The same item goes to room co-members on `userStatus` pushes (without `lastActiveDate`).
Evidence: `ChatServices.xml:4092` `if (!seen || now - seen > OFFLINE_AFTER || chosen === 'UpsInvisible') presence = 'offline'`
Evidence: `ChatServices.xml:4097-4099` `const item = {userId: id, presence: presence, statusText: row && !expired ? row.statusText ?? null : null, ... inCall: !!row && row.inCall === 'Y', lastActiveDate: active}`
Not confirmed: whether a client shows `lastActiveDate` anywhere (the answer carries it either way).
Suggested fix: For an invisible user (and for an id other than the caller's, when offline) answer no `lastActiveDate` and `inCall` false; consider limiting other users' status to those the caller shares a room with.

### C7. A room member's `agentRef` is any service name a moderator gives, and each message then calls it  severity: Low  confidence: confirmed in code that it is not checked; no request path that sets it was found
Where: `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:1596,1623,1668,1673` (`add#Member`), `:1774,1799` (`set#MemberRole`), `:4023-4033` (`deliver#AgentMessage`)
Reached by: not from a request today: the BasicComms `addMembers` and `setRole` transitions pass no `agentRef`, and no other caller in `runtime/components` passes one (grep). It is reached by whatever calls `add#Member` or `set#MemberRole` in process with an `agentRef` it took from a user (an app, an XMPP command, an agent's tool).
What happens: A moderator or owner of a room (anyone who makes a room is its owner) may give an agent member any text as `agentRef`. The role itself is limited to an `AgentDefinition`'s chat user, but the service name is not compared with that agent's. `send#Message` then runs `deliver#AgentMessage` asynchronously for each message, which calls the named service with the message's fields. Which user and authorization that asynchronous call runs with was not traced.
Evidence: `ChatServices.xml:1623` `if ((role !== 'CmrMember' || agentRef) && !access.canModerate) {`; `:1799` `if (agentRef != null) row.set('agentRef', agentRef || null)`
Evidence: `ChatServices.xml:4033` `ec.service.sync().name(agentRef).parameters(parameters).call()`
Evidence: `basic-comms/screen/BasicComms/Chat.xml:415` `...add#Member').parameters({chatRoomId: chatRoomId || '', userIdList: ids}).call()`; `:431` `...set#MemberRole').parameters({chatRoomId: ..., userId: ..., roleEnumId: roleEnumId || ''}).call()`
Not confirmed: the user and authorization of the `ec.service.async()` call; whether the XMPP services or an app (mr-boss) pass `agentRef` (the XMPP part of this report covers `XmppServices.xml`).
Suggested fix: Take the service from the `AgentDefinition` of the member's chat user (or an allow-list of agent entry services), not from a parameter.

### C8. Relayed call frames have no rate limit and reach every leg, a guest's included  severity: Low  confidence: confirmed in code
Where: `crates/moqui-host/src/rtc/driver.rs:435-449`; `crates/moqui-host/src/notws/rtc.rs:141-155,855-866`
Reached by: any participant with a bound leg, and an admitted guest over `/callws`: `{rtc:'reaction', callSessionId, callLegId, ...}` frames.
What happens: The media node copies the whole frame (up to 128 KiB, any fields) to every other leg of the room, with only `id` removed and `from` set. Nothing counts frames per leg, so one leg can push megabytes a second to up to 49 others' signaling sockets; a socket that falls behind is closed ("the client fell behind"), which drops those people's signaling. The frame's own fields other than `from` are the sender's, so a client that trusts a field of a relayed frame trusts the sender.
Evidence: `driver.rs:437-443` `let mut relay = frame.clone(); if let Some(o) = relay.as_object_mut() { o.remove("id"); o.insert("from".to_string(), Json::String(leg.to_string())); } self.spread(room, Some(leg), relay, None, None);`
Evidence: `crates/moqui-host/src/notws.rs:706-709` `Err(tokio::sync::mpsc::error::TrySendError::Full(_)) => { unregister(slot.id); slot.overflow.notify_one(); }`
Not confirmed: whether `spread` uses the same queue as notifications for every leg (the `Full` branch above is the notification fan-out's; `driver.rs` `spread` and `reply` were not read); what `Call.qvue` does with a relayed frame's fields.
Suggested fix: Keep only the fields each of these frames needs (a short reaction, a boolean), cap their size at a few hundred bytes, and rate-limit them per leg.

### C9. "Authorization disabled" doubles as "trusted caller" in the chat and call services  severity: Info  confidence: confirmed in code (no path that misuses it was found)
Where: `runtime/components/base/framework/service/org/moqui/chat/ChatServices.xml:192,2225,2231,3125,4164`, `:1367`; callers `runtime/components/base/webroot/screen/webroot.xml:143,161,173,185,197,222`, `basic-comms/screen/BasicComms/Chat.xml:462,475,485,497,509`, `crates/moqui-host/src/notws/rtc.rs:186,203,220`
Reached by: a transition or socket that calls a chat service with `.disableAuthz()`.
What happens: The services take `userId`, `senderUserId` and `senderActorId` (act as another user or a bridge's actor) and skip the record check of `create#Room` whenever `ec.artifactExecution.authzDisabled()` is true. The root transitions (`/setUserStatus`, `/chatTyping`, `/chatUnread`) and `/notws` call them with authorization disabled because no app's authorization covers them. Today each of those callers builds its parameter map from named fields and passes no `userId`, so nothing is reached; a transition that later passes a request's map through would let a user act as any other.
Evidence: `ChatServices.xml:4164` `if (userId !== me && !ec.artifactExecution.authzDisabled()) { ec.message.addError(ec.l10n.localize('You set only your own status')); return }`
Evidence: `webroot.xml:157-161` `for (const name of ['status', 'statusText', 'emoji']) if (params[name] != null) call[name] = String(params[name])` ... `set#UserStatus').parameters(call).disableAuthz().call()`
Not confirmed: callers in the addon components (mr-boss, mr-mantle) were not searched for this pattern beyond a grep for whole-map parameters, which found none in `runtime/components`.
Suggested fix: Give the "as another user" parameters their own internal services (`allow-remote="false"`, refusing unless called from the bridge, an agent or a job), so that turning authorization off for a screen's convenience does not also grant impersonation.

### C10. An SMS bridge's API base may be `http://`, and one setting lifts the address guard  severity: Info  confidence: confirmed in code
Where: `crates/moqui-channels/src/telnyx.rs:97-100,122-124,150-161,242-244,388-391`
Reached by: a user with `ChatBridgeAdmin` (`ADMIN`), through `ChatBridgeServices.store#Bridge` `configJson`.
What happens: `start` accepts an `apiBaseUrl` that begins with `http://`, and each send posts `Authorization: Bearer <apiKey>` there, so a mistyped or downgraded address sends the provider key in the clear. `allowInternalAddresses` (documented for tests) makes the adapter's client take loopback and private addresses for the API and for the media a text names, so with it an inbound text can make the server fetch an internal URL.
Evidence: `telnyx.rs:242` `if !(config.api_base_url.starts_with("https://") || config.api_base_url.starts_with("http://")) {`; `:388-391` `.post(format!("{}/v2/messages", config.api_base_url)).header("authorization", format!("Bearer {}", config.api_key))`
Not confirmed: no screen that edits `configJson` was found (System › ChatBridges only disables and retries), so how an administrator sets it was not traced.
Suggested fix: Refuse `http://` unless `allowInternalAddresses` is set, and refuse `allowInternalAddresses` unless `instance_purpose` is `dev` or `test`.

### C11. `ipAllowed` is not checked for XMPP sign-in or its service calls  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-host/src/xmpp/mod.rs:596-603`; `crates/moqui-core/src/user/login.rs:1451-1456`
Reached by: a user whose account or group has `ipAllowed` set, or anyone holding that user's app password, from any address, over `xmpp_port`, `xmpp_tls_port` or `/xmpp-websocket`.
What happens: The session's sign-in (SCRAM, FAST) never calls a login function, and each service call logs the user in with `internal_login_user(username)` on a worker that has no request and no `with_client_ip`. `check_ip_allowed` returns Ok for an empty address. The session reads and writes the user's chat from an address the account is not allowed to sign in from. DAV, SSH, the LLM gateway, A2A and the terminal pass the client address; XMPP does not.
Evidence: `mod.rs:600` `if let Err(err) = moqui_core::user::internal_login_user(username) {`; `login.rs:1454-1456` `if client_ip.is_empty() { return Ok(()); }`; `crates/moqui-dav/src/dav/mod.rs:285` `let logged_in = moqui_core::user::with_client_ip(&request.client_ip, || {` (the pattern XMPP lacks). `Caller::User(String)` carries the username only (`crates/moqui-xmpp/src/backend.rs:33`).
Not confirmed: whether `crate::web::current_client_ip()` can be non-empty on a pool worker from an earlier job (it is the request's; not traced). Not run.
Suggested fix: Carry the session's peer address in `Caller::User` and wrap `run_service` (and the sign-in lookups) in `with_client_ip`; refuse the SASL exchange when `ipAllowed` does not match.

### C12. A connected XMPP app keeps a locked account locked  severity: Medium  confidence: likely
Where: `crates/moqui-core/src/user/login.rs:1303-1310`, `1736-1746`; `crates/moqui-xmpp/src/session/mod.rs:505-517`; `XmppServices.xml:87`
Reached by: anyone who can make three failed web sign-ins for a username (the default `max-failures`), while that user has an XMPP app connected.
What happens: Three bad passwords lock the account for 5 minutes (`disable-minutes`). `check#Credential` passes a locked account (its `disabledDateTime` is in the past), so the XMPP session stays. Every service call of the session (the presence heartbeat each 60 seconds, each stanza, each push that looks a room up) runs `internal_login_user`, whose gate counts a failed login for an account that is still disabled, and a count over the maximum writes `disabledDateTime` to now. The lock starts again each minute and does not end while the app stays connected; the web sign-in stays refused.
Evidence: `login.rs:1305-1309` `if still_disabled(account, now) { if !user_id.is_empty() { increment_failed(facade, &user_id)?; } return Err(Error::new(INVALID_LOGIN)); }`; `login.rs:1736-1743` `let disable = next > policy::max_failures(); ... let when = if disable { now_value() }`; `session/mod.rs:512-516` `.call(services::HEARTBEAT, json!({"idleSeconds": ...}))`; `MoquiDefaultConf.xml:912` `<login max-failures="3" disable-minutes="5" history-store="true"/>`.
Not confirmed: `internal_login` reads the account through the entity cache (`find_username_cached`, `login.rs:1642-1647`) and `increment_failed` writes with raw SQL; whether the cached row shows the lock on the node that runs the XMPP calls was not traced. Not run. The same gate serves DAV app passwords and queued work, which belongs to the identity slice.
Suggested fix: Do not count a failure in `gate_account` for an internal login (no credential was tried); end an XMPP session, or skip its service calls, while the account is locked.

### C13. TURN: usernames from unauthenticated requests are kept without bound  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-rtc/src/turn/mod.rs:473-492`
Reached by: anyone who can send a datagram to `turn_port` or open one of the TURN TCP or TLS connections (TURN is off by default; UDP sources can be forged).
What happens: `admit_message` runs before the server checks MESSAGE-INTEGRITY. For any request whose USERNAME has the form `<future expiry>:<text up to 192 bytes>`, it computes the password and calls `add_user` on every listener's `TurnServer`, and inserts the name in `self.users`. Nothing removes a name from `users` or from the servers (grep of `users.remove`, `users.retain`, `remove_user` in the file: none), so each distinct forged username grows memory for the life of the process. Honest credentials also stay after they expire.
Evidence: `mod.rs:476` `let good = leg_of(username, unix_now()).filter(|leg| !self.is_revoked(leg));` `:480-491` `if !self.users.contains(username) { let pass = good.map(|leg| self.password_of(username, leg)).unwrap_or_default(); for server in &mut self.servers { server.add_user(username.clone(), pass.clone()); } ... self.users.insert(username.clone()); }`; the comment at `:474-475` "one it has (it expired or its leg was revoked since) is dropped, since the server would still take it".
Not confirmed: `turn-server-proto` was not read (whether `add_user` has a cap of its own). The UDP loop has no per-source rate limit (`crates/moqui-host/src/rtc/turn.rs:463-470`). Not run.
Suggested fix: Add a user only after the server's 401 challenge was answered with a valid nonce, or cap and expire the table (drop a name at its expiry, bound the count, per-source rate on UDP).

### C14. A file uploaded over XMPP outlives the deletion and retention of its message  severity: Medium  confidence: confirmed in code
Where: `ChatServices.xml:2807-2811`, `3235`; `XmppServices.xml:699`, `743`; `crates/moqui-host/src/xmpp/upload.rs:181-187`
Reached by: any holder of the upload URL (the uploader, every XMPP reader of the room, anyone it was passed to), after the message was deleted (`redact#Message`) or removed by room retention.
What happens: `attach#Upload` makes the chat file on the upload's own location, `dbresource://xmpp-upload/...`. `clear#MessageContent` deletes a stored file only when its location starts with the chat root (`dbresource://chat/`), so this file stays; the `XmppUpload` row stays too, since `clean#Uploads` removes only slots never put. The URL goes on serving the file with no expiry. A file uploaded in the web client is under the chat root and is deleted.
Evidence: `ChatServices.xml:2807` `const chatRoot = (System.getProperty('chat_attachment_root') || 'dbresource://chat').replace(/\/+$/, '') + '/'` `:2809` `try { if (file.location && String(file.location).startsWith(chatRoot)) ec.resource.getLocationReference(file.location).delete() }`; `XmppServices.xml:699` `location: upload.location`; `XmppServices.xml:743` `.condition('completedDate', null).condition('createdDate', '<', hourAgo)`.
Not confirmed: the rest of `redact#Message` and `clean#RoomRetention` (only `clear#MessageContent` was read; its description says both call it). Not run.
Suggested fix: In `clear#MessageContent` and `clean#PendingAttachments` also delete a file under the XMPP upload root when no other `ChatAttachment` has the location, and delete the `XmppUpload` rows of the file (by `location` or `chatAttachmentId`).

### C15. An XMPP session outlives the account's `terminateDate` and keeps receiving room messages  severity: Low  confidence: likely
Where: `XmppServices.xml:82-90` (`check#Credential`); `crates/moqui-xmpp/src/session/mod.rs:660-666`; `crates/moqui-xmpp/src/registry.rs:147-180`
Reached by: a user whose account passed its `terminateDate` while an XMPP session was bound.
What happens: `check#Credential` reads `disabled` and the app password only, so the session is not ended. Its service calls fail, but chat pushes are delivered by user id from the notification bus, and `event_out` builds the message stanza from the push and the session's cached room and username maps with no service call. The session goes on receiving the messages of the rooms it had cached (direct rooms, joined rooms) until it disconnects. A web session of such an account is ended (`account_closed`, `login.rs:1530-1533`, which tests `terminated(account, now)`).
Evidence: `XmppServices.xml:87` (quoted in B6); `session/mod.rs:663-665` `if let Some(found) = self.rooms.get(chat_room_id) { return Some(found.clone()); }`; `registry.rs:165-171` `users.iter().flat_map(|user_id| sessions.of_user(user_id).cloned())`; `login.rs:1311-1313` `if terminated(account, now) { return Err(Error::new(INVALID_LOGIN)); }`.
Not confirmed: whether the chat push's `userIds` still names a terminated member (the push is built in `ChatServices`, not read). A message with files needs `get#AttachmentUrls`, which fails, so only text is delivered. Not run.
Suggested fix: Make `check#Credential` use the same test as the sign-in gate (`account_closed` plus the lock), and end the session when `internal_login_user` refuses the user.

### C16. An upload URL with its token is written to the log  severity: Low  confidence: confirmed in code
Where: `crates/moqui-xmpp/src/session/chat.rs:303-310`
Reached by: any signed-in XMPP user who sends a message with an out-of-band link (`jabber:x:oob`) to an upload URL of this server that is not their own completed upload, such as a link another user shared.
What happens: `attach#Upload` refuses an upload that is not the caller's ("No such upload of yours"), and the session logs the whole URL at WARN. The token in the URL is the only thing needed to read the file, so a reader of the server log can fetch other users' files.
Evidence: `chat.rs:309` `Err(err) => tracing::warn!("XMPP: upload {url} not attached: {err}"),`; `XmppServices.xml:692` `if (!upload || upload.userId !== ec.user.userId || !upload.completedDate) { ec.message.addError('No such upload of yours'); return }`.
Not confirmed: whether the HTTP access log also records `/xmpp-upload/<token>/...` paths (another slice).
Suggested fix: Log the upload's file name or the token's hash, not the URL.

### C17. TURN allocation quotas are per username, and a leg or user can get many usernames  severity: Low  confidence: likely
Where: `crates/moqui-rtc/src/turn/mod.rs:495-503`; `crates/moqui-core/src/service/call_media.rs:424-429`; `XmppServices.xml:808-819`
Reached by: an admitted leg's user (`get#IceServers`), an admitted guest (`get#GuestIceServers`, the guest page's `iceServers` transition), or with `xmpp_turn_enabled` an XMPP user.
What happens: The two-allocation quota counts allocations whose username equals the request's. A username is `<expiry>:<leg>`, and the expiry is the second the credential was made plus the lifetime, so each new request for ICE servers gives a new username with a fresh quota. One caller can hold `turn_max_allocations` (1,000) relays and their UDP ports, after which every other allocation is refused. An XMPP user gets 30 credentials an hour, each good for 4 hours: up to 240 allocations.
Evidence: `mod.rs:497-499` `let mine = self.allocations.values().filter(|a| a.username == username).count(); if !self.allocations.contains_key(&(listen, from)) && (mine >= self.config.max_per_user || self.allocations.len() >= self.config.max_allocations)`; `call_media.rs:428-429` `let expiry = now + hours * 3600; let username = crate::edge::media::turn_username(expiry, &leg, None);`; `XmppServices.xml:808` `const perHour = Math.max(1, Number(System.getProperty('xmpp_turn_per_hour') || 30) || 30)`.
Not confirmed: any rate limit on the `iceServers` transitions (`BasicComms/Calls.xml:286`, `CallGuest.xml:51`) was not traced. Not run.
Suggested fix: Count allocations by leg (`a.leg`), not by username.

### C18. An XMPP user's TURN credential can relay to the host's own public addresses  severity: Low  confidence: likely
Where: `crates/moqui-rtc/src/turn/mod.rs:340-358`; `crates/moqui-host/src/rtc/turn.rs:341-343, 383`
Reached by: a signed-in XMPP user who is not external, with `xmpp_turn_enabled` true.
What happens: For an `xmpp.<userId>` leg a peer is allowed when it is public, is not an `allowed_peers` address, and is not the address a listener is bound to. The listeners' addresses are the bound ones (`turn_host`, by default `rtc_media_host`), which are a wildcard or a private address on a host behind NAT. A public address of the same host that is not the media node's public address then passes, and UDP sent to it comes from the host itself, past a firewall rule that only keeps outside sources off a UDP port (SIP on UDP, another node's ports).
Evidence: `mod.rs:351-357` `leg.is_some_and(|leg| leg.starts_with(XMPP_LEG) && self.pairing(leg).is_none()) && is_public(ip) && !media_node && !self.servers.iter().any(|s| s.listen_address().ip().to_canonical() == ip)`; `turn.rs:341` `UdpSocket::bind((s.bind, p))`.
Not confirmed: needs a host with a second public address or a TURN public address that differs from the media one; whether the kernel delivers such a packet locally depends on the network. Not run.
Suggested fix: Also refuse `public_ip`, the HTTP and SIP public addresses and every address of the host's interfaces (read at start) for an XMPP leg.

### C19. One user can close another user's XMPP sessions with routed stanzas  severity: Low  confidence: likely
Where: `crates/moqui-xmpp/src/registry.rs:182-190`; `crates/moqui-xmpp/src/conn.rs:281`; `crates/moqui-xmpp/src/session/iq.rs:138-170`
Reached by: any signed-in XMPP user (not external unless they share a room with the target), sending `presence`, bodyless `message` or `iq` stanzas of up to 256 KiB to another local user.
What happens: Routed stanzas go straight into the target session's queue of 512. When the queue is full the target session is failed with `policy-violation` and closed; a detached session past 1,000 unacknowledged stanzas loses resumption and ends. There is no per-sender rate limit, and the target's block list is applied when the stanza is taken from the queue, so blocking the sender does not stop the queue from filling.
Evidence: `registry.rs:185-187` `Err(mpsc::error::TrySendError::Full(_)) => { entry.overflow.notify_one(); false }`; `conn.rs:281` `() = overflow.notified() => session.fail("policy-violation", Some("too many stanzas waiting")),`; `iq.rs:158` `self.server.registry.send(&entry, Inbound::Stanza(stanza.clone()));` then `iq.rs:163-169` (the block check in `on_routed`, on the receiving side).
Not confirmed: how fast a target session drains its queue against a sender on a fast link. Not run.
Suggested fix: Check the target's block list before queueing, and hold routed stanzas to a rate per sender and target.

### C20. Per-user storage over XMPP has no total bound  severity: Low  confidence: confirmed in code
Where: `XmppServices.xml:507-514` (PEP), `592-598` (block list), `611-626` (push), `660-667` and `738-750` (uploads)
Reached by: any signed-in XMPP user.
What happens: A PEP item may be 262,144 characters, with 256 items a node and 200 nodes a user: about 13 GiB of `XmppPepItem.payloadXml` for one user. `block#Jids` takes 500 JIDs a call with no total. `enable#Push` replaces only the row of the same `pushJid` and `node`, so other names add rows, each with an options form of up to a stanza. Uploads are limited by the hour (ten times `xmpp_upload_max_bytes`, 200 MB by default) and a completed upload is never removed, so a user can add that much to the database every hour; nothing counts toward a drive quota.
Evidence: `XmppServices.xml:507` `if (String(payloadXml).length > 262144)`; `:514` `const MAX_NODES = 200, MAX_ITEMS = 256`; `:592` `for (const jid of Array.from(jidList).slice(0, 500)) {`; `:620` `.condition('userId', me).condition('pushJid', pushJid).condition('node', node || null).disableAuthz().deleteAll()`; `:667` (quoted in A18).
Not confirmed: whether the database resource store has a quota of its own for `dbresource://xmpp-upload` (not traced).
Suggested fix: A total byte bound for a user's PEP, a row cap for blocked JIDs and push registrations, and count XMPP uploads against the user's drive quota or expire unattached ones.

### C21. Chat apps makes a long-lived, unscoped credential with no recent sign-in  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/basic-comms/screen/BasicComms/Settings/ChatApps.xml:22-27`; `crates/moqui-core/src/service/user_keys.rs:382-409`
Reached by: whoever holds a signed-in web session of a user with the BasicComms app (the same service is on mr-boss `Commons/Settings/Sync.xml`).
What happens: `createXmppPassword` makes an app password that never expires, skips the second factor by design, and is taken by XMPP, DAV, SSH and SFTP, git over HTTP, the LLM gateway and A2A, though the dialog calls it "for XMPP". The service asks for no sign-in in the last five minutes, which the chat key services do ask for (`reauthRequired`). The new password is held in the web session (`newXmppPassword`) until the screen renders again.
Evidence: `ChatApps.xml:23` and `:25` (quoted in A16); `user_keys.rs:386-405` (the whole of `create_app_password`: the current user, a name, the row; no other check).
Not confirmed: where session attributes are stored (memory only, or a shared store) was not traced. The transition's CSRF token is the framework's default (not traced here).
Suggested fix: Require a recent sign-in for `create#UserAppPassword`, and give the row a scope (the protocols it may be used with) that each taker checks.

### C22. SCRAM and FAST sign-ins leave no login history and no last-used date  severity: Low  confidence: confirmed in code
Where: `crates/moqui-xmpp/src/session/auth.rs:411-421`; `crates/moqui-core/src/service/user_keys.rs:462-523`
Reached by: anyone signing in to XMPP with a user's app password or FAST token.
What happens: Only the PLAIN path calls `login_app_password`, which writes `UserLoginHistory` and `UserAppPassword.lastUsedDate`. A SCRAM or FAST sign-in writes neither, and a failed one is a WARN line with no username. Settings, Chat apps shows "Not used yet" for an app password that is used every day over SCRAM, so a user cannot see that a stolen one is in use; `use#FastToken` stamps only the token row.
Evidence: `auth.rs:419` `tracing::info!("XMPP sign-in of {} from {}", account.username, self.peer);` (the only record in `succeed`); `ChatApps.xml:44` `lastUsedText: row.lastUsedDate ? when(row.lastUsedDate) : L('Not used yet')`; `XmppServices.xml:150` `row.lastUsedDate = ec.user.nowTimestamp` (on `XmppFastToken`).
Not confirmed: nothing.
Suggested fix: On every XMPP sign-in write the history row and the app password's `lastUsedDate` (at most once a minute), with the source address.

### C23. `is_public` leaves out some non-public IPv6 ranges  severity: Info  confidence: to check
Where: `crates/moqui-rtc/src/turn/mod.rs:84-122`
Reached by: an XMPP user's TURN credential (`xmpp_turn_enabled`), naming an IPv6 peer.
What happens: The IPv6 arm refuses unspecified, loopback, multicast, `::/96`, `fc00::/7`, `fe80::/10`, `2001:db8::/32`, `2001::/32`, `64::/16`, and maps `::ffff:a.b.c.d` and `2002::/16` to their IPv4 address. It does not refuse site-local `fec0::/10`, the IPv4-translated form `::ffff:0:a.b.c.d` (RFC 2765), `2001:10::/28`, `2001:2::/48` or `3fff::/20`. A network that still routes one of these inside would be reachable through a relay bound to an IPv6 address.
Evidence: `mod.rs:113-120` `|| segments[..6].iter().all(|segment| *segment == 0) || (first & 0xfe00) == 0xfc00 || (first & 0xffc0) == 0xfe80 || first == 0x2001 && segments[1] == 0x0db8 || first == 0x2001 && segments[1] == 0 || first == 0x0064)`.
Not confirmed: whether relays are ever bound to an IPv6 address (`bind_relay` uses `turn_host`); which of these ranges a real deployment routes.
Suggested fix: Allow only `2000::/3` for IPv6 peers, minus the ranges already listed.

### C24. The SCRAM decoy differs from a real user by one service call  severity: Info  confidence: to check
Where: `crates/moqui-xmpp/src/session/auth.rs:242-248`
Reached by: anyone connecting to an XMPP listener, timing the server-first message.
What happens: For a name that is no account, `credentials()` returns after `get#Account`. For an account it then calls `get#ScramCredentials` (two more queries) before the challenge is sent. The answers are the same in form (same iteration count, a stable salt), so only the time differs. The same holds for FAST (`get#FastToken` stops after `get#Account` for an unknown name).
Evidence: `auth.rs:244` `let username = self.account_of(&jids::unescape_node(&first.username)).await?.username;` then `:245-248` `self.call_internal(services::SCRAM, json!({"username": username}))`.
Not confirmed: whether the difference is measurable over a network through the worker pool. Not run.
Suggested fix: Call `get#ScramCredentials` for every name (it answers nothing for an unknown one), or fold both lookups into one service.

### C25. A forged-source digest failure blocks a trunk's or a phone's address  severity: Medium  confidence: likely
Where: `crates/moqui-sip/src/ua.rs:1871-1888` (failure counting), `ua.rs:469` (the block), `crates/moqui-lib/src/source_guard.rs:121-146`
Reached by: anonymous, over UDP (`sip_port` set), from a network that lets it forge source addresses. Five REGISTER datagrams (registrar on) or INVITE datagrams (source not a trunk's) that carry any `Authorization` / `Proxy-Authorization` header, sent with the victim's address as source.
What happens: A failed answer is counted against the datagram's source address with no proof the source sent it: the nonce need not be one this server issued, and a nonce is not bound to an address. After `authFailureLimit` (5) the address is blocked for `authBlockSeconds` (an hour), on every transport, since the block is by address. With the registrar on, the victim can be a provider trunk's signaling address (a REGISTER is authenticated whatever its source), which drops the trunk's inbound INVITEs and its responses to this server's REGISTER and INVITE, also over the trunk's TLS connection. A phone's NAT address or a PBX that signs in by digest can be blocked the same way with the registrar off (INVITE). The block is written to `VoiceAuthFailure` and reloaded after a restart.
Evidence: `ua.rs:1873-1875` `let blocked = match source { Some(source) => { let failure = lock(&self.guard).failure(source.ip(), Instant::now());`; `ua.rs:1759-1762` `if method == Method::Register { if self.phones.is_some() { ... self.register_phone(tx, source).await;` (no trunk-address test before it); `ua.rs:1827` `None => Some((lock(&self.nonces).verify(auth, &method, None, now_secs()), None)),`; `digest.rs:396-398` `let Some(issued) = self.issued_at(&auth.nonce) else { return Verdict::Invalid; };` (a nonce this server never issued is a counted failure); `digest.rs:334-338` `mac.update(&time.to_be_bytes()); mac.update(salt); mac.update(self.realm.as_bytes());` (no address in the MAC); `ua.rs:469` `if lock(&self.guard).is_blocked(addr.ip(), now) { return None; }` (all transports, trunk addresses included); `source_guard.rs` has no exemption list (grep `exempt|trusted|trunk`: nothing).
Not confirmed: not run. Whether rsipstack drops a datagram whose Via does not match its source before the transaction is made was not read. The map already says a UDP source can be forged (old line 965-966) but only for a trunk taken by address.
Suggested fix: Count a failure only when the answer's nonce was issued by this server to that same source (put the source address in the nonce MAC), so a forged source cannot answer; and never block an address that is a trunk's target or listed inbound address.

### C26. Unauthenticated connections can hold every SIP TCP and TLS slot  severity: Low  confidence: likely
Where: `crates/moqui-sip/src/ua.rs:492-499`, `crates/moqui-lib/src/source_guard.rs:214-215`
Reached by: anonymous, TCP or TLS to `sip_port` / `sip_tls_port`, from five addresses (or five IPv6 /64s).
What happens: The caps are 500 connections in all and 100 a source. A connection that never sends a valid request is kept until it is silent for 300 seconds (rsipstack's idle timeout), and a CRLF keepalive resets that. Five sources that each hold 100 connections fill the 500, and each new connection, a registered phone's or a trunk's, is then closed. A source blocked for failed digests keeps its connections.
Evidence: `source_guard.rs:214-215` `max_connections: 500,` / `max_connections_per_source: 100,`; `ua.rs:492-498` `if !lock(&self.gate).connection_opened(remote_ip(connection)) { tracing::warn!("SIP: too many connections, {} closed", ...)`; rsipstack `transport_layer.rs:32` `DEFAULT_STREAM_IDLE_TIMEOUT_MS: u32 = 300_000`; `stream.rs:210-211` `SipCodecType::KeepaliveRequest => { self.send_raw(KEEPALIVE_RESPONSE).await?;`
Not confirmed: not run; whether the keepalive read resets the idle timer was read only from `read_stream_chunk` (any bytes read return before the timeout). The XMPP listener closes a connection not signed in within a minute (map line 1065); no such rule was found for SIP.
Suggested fix: Close a stream connection that has not completed an authenticated REGISTER, or is not a trunk's, within a short deadline, and lower the per-source cap for sources with no binding.

### C27. RTP is sent to whatever address an SDP names, with no address check  severity: Low  confidence: confirmed in code
Where: `crates/moqui-sip/src/media.rs:149-150,264-266`, `crates/moqui-host/src/sip/leg.rs:334`
Reached by: a registered phone's user (its INVITE's or its answer's SDP), a trunk (its SDP), or, on a UDP listener, anyone who can forge a trunk's source address for an INVITE.
What happens: A leg sends its RTP to the SDP's connection address and port until a packet from an allowed source latches it. Nothing refuses loopback, private, link-local or the server's own addresses, so a caller can aim 50 UDP packets a second at an internal host and port for as long as the call lasts. The TURN server refuses such peers; the SIP media path has no equivalent. A phone behind NAT legitimately names a private address, so the check cannot simply refuse private ranges.
Evidence: `media.rs:149-150` `remote: settled.remote,` / `signaled: settled.remote.ip(),`; `leg.rs:334` `if let Err(err) = self.socket.send_to(&packet, media.remote()) {`; `media.rs:264-266` `if from != self.remote && (self.rx.is_some() || !self.latched) { self.remote = from; }`
Not confirmed: whether a leg sends before it is answered (early media) was not read in `leg.rs`; `sdp.rs` was not read for any filter on the `c=` address (grep for loopback or private tests in `crates/moqui-sip/src` found none besides `stun.rs`).
Suggested fix: Send no RTP until the first packet arrives from the signaling address or the SDP's address (latch first), or refuse loopback, link-local, multicast and the server's own listener addresses as media targets.

### C28. The digest answer's `uri` is not compared with the request  severity: Low  confidence: confirmed in code
Where: `crates/moqui-sip/src/digest.rs:472-486`
Reached by: someone on the path of a phone's or a PBX trunk's SIP over UDP or TCP (not TLS).
What happens: HA2 is computed from the `uri` parameter inside the Authorization header, and no code compares that parameter with the Request-URI of the INVITE or REGISTER. A valid answer can be moved onto a request for another number before it reaches the server (the original must be kept from arriving, since a nonce count is taken once). RFC 7616 section 3.4.6 asks the server to check that the two match.
Evidence: `digest.rs:483` `ha2: algorithm.hash(&format!("{method}:{}", auth.uri)),`; grep `auth\.uri|uri ==|uri !=` over `ua.rs`, `ua_phones.rs`, `registrar.rs`, `digest.rs` finds only that line.
Not confirmed: an on-path attacker on a plain transport can also change the SDP; the dialed number then goes through `place#PhoneCall` as the phone's user, so the gain is a call within that user's limits.
Suggested fix: Refuse an answer whose `uri` is not the request's Request-URI.

### C29. The phone-access answers tell an existing box from a number with none  severity: Info  confidence: likely
Where: `call/Voicemail.js:625-637`, `crates/moqui-host/src/sip/voicemail.rs:371-374`
Reached by: anonymous caller of the voicemail access number (`PnrVoicemail`), about six PIN attempts over two or three calls.
What happens: Failures for a number with a box count on the box (`box:<id>`), whatever suffix of the number named it; failures for digits with no box count on those digits (`number:<digits>`). The engine ends the call at the first refusal when the answer says `blocked`, and asks again when it does not. After five failures on one suffix of a number, a longer suffix of the same number is refused at once when the box exists and asked again when it does not. The map and `docs/interfaces/Voicemail.md` say the answers tell nothing of which boxes exist.
Evidence: `Voicemail.js:634` `boxKey = box ? 'box:' + box.voicemailBoxId : 'number:' + digits`; `Voicemail.js:637` `const blocked = blockedUntil(failureRow(sourceKey)) > now || (box ? (ms(box.pinBlockedUntil) || 0) > now : blockedUntil(failureRow(boxKey)) > now)`; `voicemail.rs:373` `if blocked || self.tries >= MAX_TRIES {`
Not confirmed: not run. A box's existence for a number is also shown by calling the number itself and hearing a greeting, so the leak is small.
Suggested fix: End the call after the same number of refusals whether or not the answer is `blocked`.

### C30. The emergency call email has no subject  severity: Info  confidence: confirmed in code
Where: `call/Voice.js:302-309`
Reached by: any user who places an emergency call (`place#PhoneCall` to a number in `emergencyNumbers`).
What happens: `notifyEmergency` builds the email to the location's `notifyEmailAddress` from a variable `title` that the function never declares. An unset name is null in these scripts, so the `EmailMessage` is created with a null subject and a body that begins with the text "null". The notification to the voice administrators uses its own title and is not affected. This is a defect in a safety notice, not an access weakness.
Evidence: `Voice.js:305` `email.setFields({ statusId: 'ES_READY', subject: title, toAddresses: location.notifyEmailAddress, emailServerId: 'SYSTEM',`; `Voice.js:307` `body: title + '\n' + [location.address1, ...`; the only other `title` in the function is the method call at line 298 `.title('Emergency call by ${who} from ${place}').send()`; `docs/dev/JS-Globals.md:24` `An unset name is null. It does not throw a ReferenceError.`
Not confirmed: not run; `runtime/components/base/framework/test/Voice.spec.js:369,389` counts the email row (`email == 1`) and does not read its subject.
Suggested fix: Build the subject from `who` and `place` with `ec.resource.expand` and use it for the subject and the first body line.

## D. Not settled

**Part: BasicComms, chat, chat keys, notifications, calls and guests; bridges, SMS, push, recording and captions sampled.**

- Whether the `PublicOnly` resolver is used when the process has an HTTP proxy in its environment (reqwest then leaves the lookup to the proxy): `crates/moqui-lib/src/http.rs:547-557` builds the client with no `no_proxy()` in the lines read. Stopped at the builder; it matters for link previews, Web Push and inbound bridge media alike.
- Which user and authorization `ec.service.async()` gives `deliver#AgentMessage` (C7). Stopped at `ChatServices.xml:2486`.
- Who reads a stored caption (`CallTranscript`, with `call_captions_store`): `store#CallTranscript` was read, no reader was traced. Stopped at `CallCaptionServices.xml:91-120`.
- Whether a guest who waits in the lobby longer than `call_ring_seconds` can still be admitted: `expire#Calls` closes an offered leg after that time (`Calls.js:1222-1224,1300-1302`) and `admitOrDeny` answers only legs still `ClsOffered` (`:1628`). Not followed to the client.
- Whether `web-protection` matches `/call/*/joinGuest` against the token route's path as written (the guard's matcher was not read).
- Whether an account that holds `EXTERNAL_USER` can also hold `BASIC_COMMS_USERS` or an app's Comms root (it decides how far C1 reaches). Not traced past `BasicCommsSetupData.xml`.
- `Chat.qvue`, `Call.qvue` and `CallGuest.qvue` were not read: what the clients do with relayed frames, guest names and `forwardOf.body` (`v-html` at `Chat.qvue:388`; the server builds that body from a cleaned message, `ChatServices.xml:2326`) was not checked on the client side.
- `ChatScreenServices.lookup#Records`, `createFrom` and `fileOnRecord` hand `recordEntityName` and `recordId` of the request to the apps' providers (`Chat.xml:327-355`); the providers are the apps' and were not read.
- The docs `Chat-Keys.md`, `WebRTC.md` and `SMS.md` were not compared with the code statement by statement.

**Part: XMPP and TURN.**

- Whether `turn-server-proto` compares MESSAGE-INTEGRITY in constant time, limits its user table, or answers an
  unauthenticated request with a reply larger than the request (reflection from a forged source): the crate was not
  read. Stopped at `crates/moqui-rtc/src/turn/mod.rs:450-460` (`server.recv`).
- Whether `rxml` refuses DTDs, entity declarations and processing instructions in every position: taken from the
  comment and one test (`crates/moqui-xmpp/src/framing.rs:16-17, 269-273`).
- Whether the address given to an XMPP session over an edge tunnel (`serve_tunneled`, `crates/moqui-host/src/xmpp/mod.rs:547-573`)
  can be chosen by anyone but the paired edge node: `edge_link` was not read.
- Whether the XMPP session's chat pushes can name a user who may no longer read the room (the `userIds` of a
  `notification-message`): built in `ChatServices`, not read. `event_out` trusts the push (`session/chat.rs:803-812`
  checks only the cached room).
- Whether `send#Message` checks that each `chatAttachmentIdList` id is the sender's own unsent file of that room
  (`attach#Upload` makes one per link, up to 20 a stanza): `ChatServices.xml:2329-2370` not read. Settled by the main part: it does, `ChatServices.xml:2353` `if (!row || row.chatRoomId !== chatRoomId || (row.uploadedByUserId ?? null) !== (sender ?? null) || row.eventSeq != null) {`.
- `get#IceServers` in `XmppServices` counts the hour's credentials with a cache `get` then `put`
  (`XmppServices.xml:811-813`); two requests at once can both pass the limit. Not checked whether the session can run
  two at once (a session works its stanzas one at a time; several sessions of one user can).
- `docs/interfaces/XMPP.md:98-100` says Chat apps shows each app password "saying whether it works with XMPP apps"; the
  screen's list has the name, made and last used only (`ChatApps.xml:95-104`). Not checked which is intended.
- What `check_plain_password` does for a row made before the SCRAM fields existed, and whether such rows exist in seed
  data: not looked for.

**Part: SIP, voice services and voicemail.**

- Whether rsipstack sends a dialog's later requests (ACK, BYE, re-INVITE) to the Contact a phone or a trunk put in its INVITE or 200, or back over the flow. `ua_phones.rs:575-579` sends the first INVITE to `binding.flow.source`; the dialog layer was not read. If it follows the Contact, a registered phone can make the server send SIP to an address of its choosing.
- `secret_parameter` (`crates/moqui-core/src/context/identity.rs:3-41`) does not list `pin`, `ha1` or `response`. `setPin` posts `pin` (`bc/screen/BasicComms/Settings/Phone.xml:53`), and `compute#SipDigestResponse` takes `ha1`. Where request or service parameters are recorded was traced only to `request_details()` (`web/mod.rs:544`, one caller, `script/host/tools.rs:2208`); the callers of that script function were not found. No `ArtifactHit.parameterString` writer exists in `crates/` (grep).
- `VoicemailServices.expire#VoicemailTrash` is `authenticate="anonymous-all"` with no `allow-remote="false"` (`call/VoicemailServices.xml:438`). It takes no input and deletes only trash past `voicemail_trash_days`. Whether any route calls a service by name for an anonymous caller is the service-facade slice's question.
- `receive#DeviceCall` and `refer#Call` call `ec.user.internalLoginUser` inside a request-pool job of the SIP engine (`crates/moqui-host/src/sip/mod.rs:741-761`). Whether each job gets a fresh execution context, so the signed-in user does not carry to the engine's next service call, was not traced.
- The Opus, G.722 and WAV decoders take untrusted input: RTP from phones and trunks, uploaded greetings and prompts (`crates/moqui-host/src/sip/audio.rs:112-121`, `opus-rs` in `crates/moqui-rtc/Cargo.toml:18`). Whether `opus-rs` is Rust or a C binding, and its limits, were not read.
- `sdp.rs` (parser limits, the `c=` address), `srtp.rs` (replay window), `registrar.rs` (Contact parsing, the 10-binding cap at line 343 seen only by grep), `dial.rs` (the engine's class check) and `resolve.rs` (SRV targets as trunk addresses) were not read; the map's statements about them were not rechecked beyond the constants.
- `CallHandling.js` `evaluate` (line 473) builds any user's call plan with no ownership check. Its service is `allow-remote="false"` and no screen or script names it (grep over `runtime/components/base` and `crates`). Whether an addon component calls it was checked only by grep under `runtime/components/{base,addon,dev}` (nothing found).
- A voicemail box's `notifyEmail` is any address the box's user types, with no confirmation (`call/Voicemail.js:895-896`); with `attachAudio` each message's audio is mailed there. Whether the framework rate-limits or audits `EmailMessage` rows made this way was not read.
- Every DTMF digit of an ordinary phone leg is a `note#PhoneLeg` service call and a debug log line with the digit (`crates/moqui-host/src/sip/mod.rs:1581-1586`). Whether debug logging is ever on in production configurations was not checked.

## E. For other slices

**Part: BasicComms, chat, chat keys, notifications, calls and guests; bridges, SMS, push, recording and captions sampled.**

- Mail: the BasicComms Inbox, Compose, MessageDetail (`resend`, `downloadEml` with authorization disabled for system mail, `attachment`) and Settings/MailAccounts screens and `InboxServices`, `ComposeServices`, `MailSettingsServices` were only listed here; `InboxServices.run#Operation` dispatches by a fixed table (`InboxServices.xml:61-88`).
- AI: `/chatAssistCard` calls `org.moqui.agent.AgentServices.decide#ChatCard` with authorization disabled (`webroot.xml:212`); `agentRef` and `handle#ChatMessage` (C7).
- Web: the default `Content-Security-Policy` has no `img-src` or `script-src` (`MoquiDefaultConf.xml:827`); `/notws` takes 16 MiB messages from any signed-in user (`notws.rs:261`); `ec.web.sendResourceResponse` is what keeps uploaded HTML and SVG from running in the origin for every download in this slice (`web/mod.rs:1418-1420`).
- Outbound: an HTTP proxy in the environment and the `PublicOnly` resolver (D, first item).
- Files: `FilePickerServices` (Attach from Files, Save to Files) and whether any route serves `dbresource://upload/` or `dbresource://chat/` directly were not read.
- Edge: `chat_bridge_edge.rs` (a webhook and media through an edge node) and the edge pairing's TURN credentials were not read.
- Apps-BOSS: mr-boss mounts these screens at `/qapps/Comms` and overrides `searchUsers` only for `Inbox/Mail.xml`; its Chat and Calls pickers use `CommsServices.search#Users` (C1).

**Part: XMPP and TURN.**

- Identity and sign-in: `gate_account` counts a failed login for an internal login of a locked account and restarts the lock (`crates/moqui-core/src/user/login.rs:1305-1309`); this also runs for DAV app passwords and queued work (C12).
- Identity: `create#UserAppPassword` needs no recent sign-in and its password is taken by DAV, SSH and SFTP, git HTTP, the LLM gateway and A2A (C21); `UserAppPassword.scram*` are not encrypted fields.
- Map as a whole: no code reads `allow-remote`; every map sentence that gives it as the control should name what does keep the service from callers (B11).
- HTTP listener: `/xmpp-upload/{token}/{name}` carries its capability in the path; check that the access log and the web protection's logs do not record it. The route is `any` and exempt from the request deadline (`crates/moqui-host/src/http/serve.rs:536`).
- Chat part: `clear#MessageContent` and `clean#PendingAttachments` delete a file only under `chat_attachment_root` (`ChatServices.xml:2809, 3235`), so a `ChatAttachment` whose location is elsewhere (an XMPP upload) is never deleted (C14).
- Calls part: the guest page's `iceServers` transition (`CallGuest.xml:51`) and Calls `iceServers` (`BasicComms/Calls.xml:286`) give a new TURN username each second; check their rate limit (C17).
- Edge slice: an edge node names the client address of a tunneled XMPP stream (`serve_tunneled`), which is what the failure block and the 20-connection cap count.

**Part: SIP, voice services and voicemail.**

- Edge slice: the `_edge_` delegate may call `VoiceServices.record#AuthFailure` with any `sourceAddress` and `blocked: true` (`runtime/components/base/framework/data/EdgeSetupData.xml:84`, `call/Voice.js:944-972`); the block is then loaded by the local node's own SIP engine (`Voice.js:900-901`).
- Edge slice: `crates/moqui-host/src/sip/fallback.rs`, `edge.rs`, `owners.rs`, `trunk_lock.rs` were not reviewed here beyond their headers.
- Framework (logging and secrets) slice: `secret_parameter` has no `pin`, `ha1`, `response`, `nonce` names (`crates/moqui-core/src/context/identity.rs:3-18`).
- Calls slice (parent): a phone's internal call goes through `Calls.js` `start` (`call/Calls.js:2268-2279`), so the `call-target` and `EXTERNAL_USER` checks at `Calls.js:729-739` apply to it; `CallTransfers.js` `myCall` and `externalRefusal` (lines 110-135) guard transfer, add and merge in the service.
- BasicComms slice (parent): `template/VoiceTransitions.xml` `searchUsers` and `searchTargets` call `org.moqui.comms.CommsServices.search#Users`, which was not read here.
- Mail slice: `Voice.js:303-309` and `Voicemail.js:535-549` create `EmailMessage` rows on `emailServerId: 'SYSTEM'` with caller-supplied text (a caller's display name) in the subject.
