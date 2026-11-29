# G8 fixes: comms, chat, mail sending and AI approvals

Branch `worktree-agent-ab207f175aa4845ea` (worktree `.claude/worktrees/agent-ab207f175aa4845ea`), off master `26a2e1882`
(G1-G6, G9 and the integration fix merged). Commits, oldest first: `00abaacbe` (COM-01), `c0a2c3a0a` (COM-02),
`1803d5aa2` (COM-14), `df1a609a7` (COM-03), `aa4115dd5` (COM-07), `470a7c5d2` (COM-15), `fbc5d8716` (MAIL-64),
`227443f5f` (MAIL-04 rest), `70ff18dcf` (AI-01), `3955da084` (AI-02), `c071d9975` (AI-03), `c4ac278de` (AI-02 docs:
Assist.md canvasAction and the canvas script's comments), `ee482aff7` (COM-02: the desktop shell's precompiled Chat
screen regenerated, `bundled-screens.js`).

## SEC-COM-01 (people search, new rooms, added members, public-room mentions ask a reach hook)
- **Status:** fixed (framework), `00abaacbe`; the mr-boss registration is the lead's (below).
- **Fix:** Fixed 2026-11-16: a new provider hook `chat-target` (`PROVIDER_HOOKS`, the screen XSD, the interface
  `ProviderInterfaces.chat#Target`, with `call#Target`'s parameters so one service answers both) is asked by the new
  internal `ChatServices.get#RefusedUsers`, which `CommsServices.search#Users`, `create#Room`, `add#Member` and a public
  room's mention of a non-member use. A refused user is left out of the search and answered "User X not found", as a user
  that does not exist; a provider that fails refuses them all (as `call-target` in `Calls.js`). `search#Users` leaves out
  every `EXTERNAL_USER` account, and an external caller reaches (search, new direct room, add) only the people of their
  own rooms. The Calls pickers (`Calls.xml`, `Calls/History.xml`) and `VoiceTransitions.xml` pass `purpose` `call` and
  ask `call-target`. A caller with authorization disabled (internal work) is refused no one. The example gallery
  registers its `get#GalleryCallTarget` as `gallery.chatTarget`. Test: basic-comms `ChatReach.spec.js`.
- **Lead must merge (mr-boss, not edited here):** in `runtime/components/addon/mr-boss/screen/Comms.xml`
  `shell-providers`, beside the `call-target` line, add
  `<chat-target name="boss.parties" service="ironstone.comms.ComposeServices.get#CallTarget"/>` (its parameters fit
  `chat#Target`; its description could say it answers both hooks). Until then IronStone's chat reaches any enabled user
  of the framework search as before (the external-user rules already apply). mr-boss's own
  `ironstone.shared.ChatterServices.search#Users` (the `Inbox/Mail.xml` extension) is not covered by this.
- **Map:** Comms map, "The people search" and "Members": `search#Users`, `create#Room` and `add#Member` ask the apps'
  `chat-target` providers (`ChatServices.get#RefusedUsers`; the Calls pickers ask `call-target`), a refused user is not
  found, no external user is found by anyone, an external user reaches only the people of their own rooms, and a public
  room's mention of a non-member asks the same hook.
- **Test:** `ChatReach.spec.js` failed with HEAD's `CommsServices.xml` and `ChatServices.xml` put back (the search listed
  the off-limits and the external user) and passes now.

## SEC-COM-02 (external images in chat bodies)
- **Status:** fixed, `c0a2c3a0a` (its moqui-core test came in `1803d5aa2`).
- **Fix:** Fixed 2026-11-16: chat bodies are cleaned with `moqui_lib::safe_html::clean_chat` (script host
  `StringUtilities.cleanChatHtml`) in `send#Message`, `edit#Message` and a forward's copy: an `<img>` keeps its `src` only
  when it is `/richTextImage/<id>`; any other image loses it, and an image with no `src` is no body. The client matches:
  `moqui.chat.clean` (an encrypted room's decrypted HTML, a DOMPurify `uponSanitizeAttribute` hook) and
  `moqui.chat.ownImages` (a plain room's stored body and a forward in `Chat.qvue`, parsed in an inert template) drop
  other image sources. Tests: moqui-lib `safe_html::tests::a_chat_message_keeps_only_this_servers_images`, moqui-core
  `chat_tests::a_message_keeps_only_this_servers_images`, client `WebrootChat.page.js` (the encrypted-room cleaning
  test).
- **Map:** Comms map, chat bodies: a chat body keeps an image only of `/richTextImage/<id>`, on the server
  (`cleanChatHtml`) and in the client (the DOMPurify hook, `ownImages`).
- **Test:** the moqui-core test failed with HEAD's `ChatServices.xml` put back (the outside image stayed) and passes now.
- **Host member:** `StringUtilities.cleanChatHtml` is in `docs/dev/JS-Globals.md`, `moqui-host.d.ts` and the typegen
  golden.
- **Not done:** no `img-src` Content-Security-Policy (the finding's third option); messages stored before keep their
  `src` in the database, and the client drops it when it shows them.

## SEC-COM-14 (XMPP upload outlives its message)
- **Status:** fixed, `1803d5aa2`.
- **Fix:** Fixed 2026-11-16: `clear#MessageContent` and `clean#PendingAttachments` remove each chat file's stored file
  through the new internal `ChatServices.remove#AttachmentFile`: under the chat root as before; under the XMPP upload root
  (`xmpp_upload_root`) when no other `ChatAttachment` has its location, with the `XmppUpload` rows of that location; and
  always the `XmppUpload` rows made to serve this chat file to XMPP clients (`get#AttachmentUrls`, by
  `chatAttachmentId`). Test: moqui-core `chat_tests::a_file_put_over_xmpp_goes_with_the_last_message_that_has_it`.
- **Map:** XMPP map, uploads: a file put over XMPP goes with the last message that has it (deletion or retention), with
  its upload URLs; a chat file's XMPP URL goes with the chat file.
- **Test:** failed with HEAD's `ChatServices.xml` put back (the upload row stayed) and passes now.

## SEC-MAIL-64, framework half (send#EmailMessage sends any stored message)
- **Status:** fixed, `fbc5d8716`.
- **Fix:** Fixed 2026-11-16: `send#EmailMessage` (`moqui_mail` `send_message`, `may_send`) answers a message the caller
  may not send as one that does not exist: with authorization on, system mail (no `emailAccountId`) only when Ready or
  Bounced, or any as an ADMIN (the message page's Resend), and an account's message only when Ready or Bounced and the
  caller has send level on that account (`get#EmailAccountAccess` `canSend`, the mail client's own rule). Internal work
  (authorization disabled: the queue, its retries, the client's delivery) is unchanged. Test: moqui-mail
  `implementation::tests::a_user_sends_again_only_a_message_they_may_send`.
- **Map:** Mail map, sending: `send#EmailMessage` checks the caller: Ready or Bounced system mail (any for ADMIN), or an
  account's Ready or Bounced message with send level on it.
- **Test:** new; before the fix each refused case was sent (there was no check). AdminMailOutcomes (the queue's
  resend) still passes.

## SEC-MAIL-04 rest (email/servers answers account-owned servers)
- **Status:** fixed for the reads, `227443f5f`; PATCH left as it was (see Not done).
- **Fix:** Fixed 2026-11-16: the tools `email/servers` GET and `email/servers/{emailServerId}` GET are services
  (`EmailServices.find#RelayServers`, `get#RelayServer`): a server a mail account owns (`EmailAccount.ownsEmailServer`
  Y, the Admin screens' `accountOwned` rule) is neither listed nor answered (not found), and no answer carries an
  encrypted field, only `<field>IsSet`. The answers take the service REST shape: `{emailServerList: [...]}` (at most
  100) and `{emailServer: {...}}`. Test: framework `RelayServers.spec.js`; client `SecurityRest.spec.js` A01 now reads
  `emailServer.storeHost`.
- **Not done (lead):** `PATCH email/servers/{id}` is still the entity update, ADMIN only (the secret-config write gate);
  it does not refuse an account-owned server as the Admin screens do. A service in its place would answer a non-ADMIN
  400 rather than the 401/403 the client spec expects (no way for a script service to answer 403 was found). Also the
  response shape change of the two GETs is a REST API change.
- **Map:** Mail/Admin map, the tools REST resource: `email/servers` answers only servers no account owns, without
  secrets.

## SEC-AI-01 (a room member approves a write that runs as another user)
- **Status:** fixed (the user's decision), `70ff18dcf`.
- **Fix:** Fixed 2026-11-16: `approval::decide_in` lets a room member who is not the requester approve only when
  `decider_may_write`, run as the decider (`moqui_core::user::as_user`), passes: a screen write's path
  (`path_permitted`), a service's own permission (`tools::catalog::user_permitted`); another system's tool, an add-on
  tool or a change set (no check of the decider's) only its requester approves. A member's rejection is unchanged. The
  write runs as the requester; the approval keeps both (`userId` the requester, `decisionUserId` the decider, as
  before). `docs/ai/Assist.md` (Who decides, question 12) and the comments in `approval/mod.rs` and `chat.rs` say so.
  Tests: `approval::tests::a_member_approves_only_a_write_they_may_make_themselves`;
  `members_tests::an_agent_member_replies_in_the_thread_and_a_room_member_approves_its_card`.
- **Map:** AI map, chat approvals: a member approves only a write they may make themselves (the screen path or the
  service's permission, checked as that member); a tool's write or a change set only its requester.
- **Test:** the members test failed before (another member's approval of the tool write went through); it now asserts
  the refusal and has the requester approve from the room.
- **Behavior change to note:** in a room, a member can no longer approve an add-on tool's or another system's tool's
  write (the seed agents' tools that go through `TargetKind::Tool`); only the requester.

## SEC-AI-02 (an OpenUI Button runs a model-written write on one click)
- **Status:** fixed, `3955da084`.
- **Choice:** the held write is shown and confirmed (the first suggestion), not "a Mutation whose arguments are not all
  bound to visible inputs is a card": the server already evaluates and holds the exact request with its hash
  (`ui::write::hold`), so a second phase that names that hash is small, covers literal and bound arguments alike, and
  also covers the Vue SFC path, which posts through the same `canvasAction`; the OpenUI evaluator does not track which
  arguments come from visible inputs.
- **Fix:** Fixed 2026-11-16: a canvas Mutation click (`assist/canvas.rs` `mutation`) holds the write and answers
  `{ok: false, confirm: {method, path, transition, parameters, argsHash}}`, running nothing; it runs only when a second
  click, with a new nonce, posts `confirm` equal to the write's hash, so a write the model or the values changed has
  another hash. The client (`WebrootAssist.js` `canvasAction`, `confirmCanvasWrite`) shows the transition, the path and
  every parameter in a dialog and on Save arms a nonce and posts the confirm. Test: moqui-host it
  `assist::the_canvas_over_http_on_postgres`.
- **Map:** AI map, canvas: a canvas Button's write is shown (path and parameters) and runs only on the user's OK of that
  held write (its hash).
- **Test:** see Tests run (the it test asserts that the first click runs nothing, a wrong hash runs nothing, the
  confirmed write runs); before the fix the first click ran the write.

## Low findings
- **SEC-AI-03:** fixed, `c071d9975`. `WebrootAssist.js` `siteImage` keeps an image only of a static path (an image
  extension, no query or fragment, not under `/apps`, `/qapps`, `/rest`, `/assist`, `/vapps`, `/s1`, `/e1`, `/m1`; the
  canvas rule) or `/richTextImage/<id>`; `imagePlaceholders` uses it. Client test `WebrootAssist.page.js` (the thread's
  Markdown test; it kept `/apps/static/logo.png` before).
- **SEC-COM-03:** fixed, `df1a609a7`. `upload#Attachment` refuses a file over `chat_attachment_max_bytes` (25 MB
  default, the chunked path's) and a user's uploads over `chat_attachment_daily_bytes` in 24 hours (1 GB default). Not
  the drive quota the finding mentions: a per-user daily bound. Test: in `chat_tests::files_go_with_their_message_and_go_away_with_it`.
- **SEC-COM-07:** fixed, `aa4115dd5`. `add#Member` and `set#MemberRole` take an `agentRef` only from
  `chat_agent_entry_services` (default `org.moqui.agent.AgentServices.handle#ChatMessage`). Test: in
  `chat_tests::an_agent_member_gets_each_message_through_its_entry_point`.
- **SEC-COM-15:** fixed, `470a7c5d2`. `XmppServices.get#Account` (`canLogin`) and `check#Credential` refuse an account
  past its `terminateDate`, so a session ends at its next minute check. Test: `XmppServices.spec.js` "a session ends when
  its account passes its terminate date" (failed with HEAD's `XmppServices.xml`).
- **SEC-COM-19:** deferred. A per-sender, per-target rate and a block-list check before queueing (moqui-xmpp
  `registry.rs` `send`, `session/iq.rs`) is a design of its own: the block list is the target session's, read when the
  stanza is taken off the queue.

## Budgets
- No budget raised. In the full run: framework 20.5 s of 21 (near its budget; this group added RelayServers and one
  XmppServices feature, each under 0.01 s), basic-comms 3.3 s of 9 (ChatReach 0.05 s).

## Tests run
- `cargo test -p moqui-core --lib -- service::chat_tests` 23 pass; `-p moqui-lib safe_html` pass; `-p moqui-llm --lib
  approval:: members_tests` pass; `-p moqui-mail --lib a_user_sends_again a_send_that_begins a_captured_send` pass;
  `-p moqui-devkit --lib typegen` 8 pass.
- `./moq test basic-comms framework example --nobuild --spec ChatReach RelayServers XmppServices BasicComms Chat Transfer
  AdminMailOutcomes`: 35 of 35.
- `./moq test-client webroot --offline --spec WebrootChat --spec WebrootAssist`: 80 of 80.
- moqui-host it `assist::the_canvas_over_http_on_postgres`: pass.
- `./moq test-framework --nobuild`: every suite passed but `cargo test --workspace`, which stopped at moqui-core's
  `bundled_screens_are_precompiled` (Chat.qvue changed; regenerated in `ee482aff7`). Then `cargo test --workspace
  --no-fail-fast`: all pass but moqui-host it `edge_work::work_crosses_the_link_once_and_in_order_and_survives_a_cut`
  ("a new epoch"), which passed twice run alone: a timing flake under load, not this group's. Specs: framework 639 of
  639 (20.5 s of its 21 s budget), demo, webroot client (39.7 s of 48), client --serve (basic-comms 6.1 s of 7).
- `cargo clippy -p moqui-lib -p moqui-mail -p moqui-llm -p moqui-core --all-targets`: nothing in the touched files.

## New
- `search#Users` callers in mr-boss (`ironstone.shared.ChatterServices.search#Users`) have their own people search; not
  read here.
- The Vue SFC canvas's own confirm (`WebrootAssistCanvas.js` `save`) shows the frame's values, not the server's
  evaluated parameters; with SEC-AI-02 the server's confirm dialog follows it, so a user is asked twice on that path.
