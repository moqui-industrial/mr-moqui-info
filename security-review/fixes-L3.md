# L3 fixes: calls, chat, XMPP, cluster and edge (Low)

Branch `worktree-agent-a621fde10a3cb8c7b`, from master 55dd15d65. Commits are listed per finding.

## SEC-COM-04. A few anonymous connections keep every guest out of `/callws`
- **Status:** fixed, 6fff4a61e.
- **Fix:** `/callws` holds its waiting places in a `SourceSlots` (`notws/rtc.rs` `guest_waiting`): 64 on a node, 4 from
  one client address (web protection's client), and a socket has 5 seconds (was 10) to send its credential. A socket
  refused for its first frame (none, not a `guestAuth`, or a credential that does not work) is recorded as an
  `AuthFailure` of its client for web protection. Test: host it
  `rtc::a_guest_by_link_joins_over_its_own_socket_and_revoking_the_link_ends_it` (a fifth waiting socket from one
  client is answered 503; the places come back when the sockets close).
- **Test, before/after:** before, the 64 places were global, so the fifth socket from 127.0.0.1 upgraded (the assert
  `a fifth waiting socket from one client is refused` fails). Passes after.
- **Not done:** taking the credential in the upgrade request itself (a header or protocol): it changes the guest page
  and the client; the per-source share and the shorter wait close the finding's attack.
- **Map:** Comms.md `/callws` line updated (64, 4 per client, 5 seconds, counted failures).

## SEC-COM-05. Fifty guest joins fill a link's meeting until it ends
- **Status:** fixed, 88d1777f7.
- **Fix:** `Calls.js` `guestJoin` counts the meeting's guest places by open guest legs (`CltGuest` legs `ClsOffered` or
  `ClsAnswered`), not by admission status, so a guest who left, whose credential ran out or whose offered leg timed out
  frees its place; and a link takes at most `call_guest_joins_per_minute` (new default property, 20) joins a minute
  whatever the client (`CallGuest.createdDate` of the link in the last minute), refused with `tooManyJoins`. Test:
  `framework` `Calls.spec.js` "a link's places are held by guests with an open leg, and a link takes only so many joins
  a minute".
- **Test, before/after:** before, 50 seeded admitted guests with closed legs made the next join `callFull` (the
  `freed.admission == "admitted"` check fails) and nothing limited joins per link (`rushed.reasonCode` fails). Passes
  after.
- **Behaviour:** a meeting's guests joining by one link faster than 20 a minute get "Many people are joining by this
  link: try again in a minute". Operators can raise it.
- **Not done:** "take a waiting guest out when its page's socket is gone": a waiting guest's leg is offered
  (`ClsOffered`) and `expire#Calls` times it out after `call_ring_seconds`, so with the open-leg count a gone waiting
  guest frees its place within about a minute already. (Side note for the owner: that same timeout also ends a waiting
  guest's leg in a lobby after 45 seconds even when the page is still open; admitting that guest then finds no offered
  leg. Pre-existing behaviour, not changed here.)
- **Map:** Comms.md guest lines updated.

## SEC-COM-06. An invisible user's last activity and call state are still answered
- **Status:** fixed, e991f254b.
- **Fix:** `ChatServices.get#UserStatuses` answers another user who is offline (invisible included) with
  `lastActiveDate` null and `inCall` false; the caller's own item and `myStatus` keep both. `publish#UserStatus` pushes
  `inCall` false to co-members while the user is offline, and the user's own tabs get `inCall` from the row. Test:
  `moqui-core` `service::chat_tests::presence_follows_the_heartbeat_the_status_and_its_clear_at_time` (an invisible user
  in a call: another user sees no `lastActiveDate` and `inCall` false; the user sees their own).
- **Test, before/after:** before, the other user's item carried `inCall: true` and the last activity (the new asserts
  fail). Passes after.
- **Not done:** limiting other users' statuses to those the caller shares a room with (the "consider" part): presence is
  shown on every avatar, a product decision.
- **Map:** Comms.md Presence line updated.

## SEC-COM-08. Relayed call frames have no rate limit and reach every leg
- **Status:** fixed, 6fff4a61e.
- **Fix:** the media node relays a leg's `mute`, `hand`, `reaction` and `unpublish` as a new frame of only that frame's
  fields (`rtc/driver.rs` `relayed_frame`: booleans, an emoji of at most 64 bytes, a short `mid`/`source`), with `from`
  and `callLegId` the sender; and a leg relays at most 20 at once and 5 a second after (`RelayBucket` on the leg's
  route), the rest answered `rateLimited`. Tests: host lib `rtc::tests::a_relayed_frame_keeps_only_its_own_short_fields_and_names_its_sender`,
  `rtc::tests::a_leg_relays_a_burst_and_then_a_few_frames_a_second`, and host it
  `rtc::a_guest_by_link_joins_over_its_own_socket_and_revoking_the_link_ends_it` (a guest's reaction with a 10 KB
  extra field reaches the host without it; 40 reactions get `rateLimited`).
- **Test, before/after:** before, the relayed frame was the sender's whole frame (the `padding` assert fails) and no
  frame was refused (`limited` fails). Passes after.
- **Behaviour:** a client sending more than 20 of these at once gets `rateLimited` errors.
- **Map:** Comms.md (or the media node's section) could say: relayed frames carry only their own fields, at most 20 at
  once and 5 a second per leg.

## SEC-COM-16. An upload URL with its token is written to the log
- **Status:** fixed, f5181b5a2.
- **Fix:** the XMPP session logs an upload it could not attach by its file name (`session/chat.rs`
  `upload_file_name`), not the URL whose token reads the file. Test: `moqui-xmpp`
  `session::tests::an_upload_is_logged_by_its_file_name_not_its_token`.
- **Test, before/after:** the test names a new function; before, the log line formatted the whole URL (read in the
  code; no log capture). Passes after.

## SEC-COM-20. Per-user storage over XMPP has no total bound
- **Status:** deferred.
- **Why:** each part needs a limit value and a policy the owner should choose, and the upload part a change in what
  happens to completed uploads: a total byte bound for a user's PEP (what total? the 200 nodes x 256 items x 256 KiB
  shape exists for OMEMO bundles and avatars), a row cap for blocked JIDs and push registrations (refuse past the cap,
  or drop the oldest?), and counting XMPP uploads against the drive quota or expiring unattached ones (SEC-COM-14 made
  an attached upload go with its message; an unattached completed upload stays).
- **Proposed fix:** `xmpp_pep_max_bytes` per user (default 20 MiB) checked in `XmppServices` `publish#PepItem` by a sum
  of `payloadXml` lengths; 1,000 blocked JIDs and 50 push registrations per user (refused past it); an expiry job that
  removes a completed upload not attached within 24 hours. Question: those values, and whether uploads should count
  against the drive quota instead.

## SEC-COM-27. RTP is sent to whatever address an SDP names
- **Status:** fixed (the address-check half of the suggested fix), e761bdc24.
- **Fix:** a SIP leg sends no RTP to an address no phone can be (`moqui-sip` `media::media_target_allowed`, used by
  `moqui-host` `sip/leg.rs`): an unspecified, multicast or broadcast address, port 0, the leg socket's own address, and
  loopback or link-local unless the socket is bound in that scope (loopback-to-loopback for a phone on the same machine
  in development). A private address stays allowed (a phone behind NAT names one). The first refusal per target is
  logged. Test: `moqui-sip` `media::tests::rtp_goes_to_no_address_a_phone_cannot_be`.
- **Test, before/after:** the test names a new function; before, `leg.rs` sent to `media.remote()` whatever it was
  (read in the code). Passes after.
- **Not done:** "latch first" (send nothing until the first packet arrives): a far end on hold or with a one-way stream
  that waits for media first would get none; a behaviour change for real phones and trunks. Other internal hosts on a
  private network stay reachable, as the finding says they must for NAT.
- **Behaviour:** a server whose `sip_rtp_host` is a public or private address no longer sends RTP to loopback or
  link-local targets.

## SEC-CLU-01. The address an edge node names passes the member's loopback rules
- **Status:** fixed, acf76c086.
- **Fix:** one rule, `http::local_peer(peer, via)`: a loopback peer is this machine only when the request did not come
  through an edge link (`RequestVia::Edge`). `/health` and `/metrics` (`status_allowed` now takes the request's
  `RequestVia`), git's and DAV's `secure` (credentials from loopback over plain HTTP) and the terminal's `Facts::place`
  use it. An SSH connection an edge tunnel hands over is marked (`ssh/server.rs` `Connection.via_edge`, `serve_stream`
  passes it), and `Facts::over_ssh(peer, via_edge)` places it remote (`via_edge: true` in the audit). Tests: host lib
  `http_tests::status_routes_allow_loopback_only` (Edge loopback refused), `term::access_tests::an_ssh_tunnel_from_the_edge_naming_loopback_is_remote`.
- **Test, before/after:** before, a loopback address was allowed whatever the path (`status_allowed` had no `via`) and
  `over_ssh` gave `Place::Local` for a loopback peer from a tunnel; the new asserts fail on the old logic. Pass after.
- **Not done:** web protection's exempt rules and limits still take the address the edge node names (they must, to
  limit the edge's clients); an edge node is trusted to name the client.
- **Merge note:** `git_http.rs` is also L2's file: here only `secure()` and its three calls changed (`&parts` instead
  of `&parts.headers`).
- **Map:** Cluster-Edge.md / Web.md: "a loopback client an edge node names is not local for `/health`, `/metrics`,
  git and DAV credentials over HTTP, or the terminal's place".

## SEC-CLU-02. A paired node can fill the other end's database through Replicate and PutContent
- **Status:** partly fixed, 9dc9b1b4c; the totals deferred.
- **Fix:** the edge node refuses a `Replicate` batch (`invalid_argument`, logged) with more than 500 records (`BATCH`,
  where the sender splits), of a set its own `<replicate>` conf does not name, or with an entity that set does not have
  (`moqui-core` `edge::replica::batch_refused`, called in `edge_link/accept.rs` `replicate`). Test: `moqui-core`
  `edge::replica::tests::the_edge_node_takes_only_the_sets_and_entities_of_its_conf_in_batches_a_sender_makes`.
- **Test, before/after:** the test names a new function; before, `apply_batch_rows` took any set and entity (read in
  the code). Passes after.
- **Deferred:** a total of rows and bytes per pairing, and counting received `PutContent` content against the pairing's
  queue cap. Both need a value and a policy: what a pairing may hold (a real local node may replicate many rows), and
  what happens at the cap (refuse the batch and leave the set unsynced? fail the oldest content?). Proposal: a conf
  `<edge replica-max-rows>` (default 100,000 per pairing and set) checked by a count before a batch that adds rows; and
  `receive_content` summing the sizes under `CONTENT_IN<node>/` against `node_cap`, refusing with `resource_exhausted`.
- **Map:** Cluster-Edge.md line updated.

## SEC-CLU-03. The cluster login is accepted on the SSH port whatever the transport
- **Status:** fixed, acf76c086.
- **Fix:** the SSH server takes the `moqui-cluster` login only when this member takes the SSH channel
  (`cluster_transport=ssh` or a `cluster_base_url` of `ssh://`, `ssh::cluster::takes_ssh_channel`), not through an edge
  tunnel, and from an address a member's `clusterBaseUrl` resolves to (`cluster_edge::member_addresses`, moved from the
  listener so both use it); `ssh::cluster::login_refused` decides, the refusal is logged. Tests: host lib
  `ssh::cluster::tests::the_cluster_login_is_taken_only_on_the_ssh_transport_from_a_member`; host it
  `ssh::...` (the SSH cluster channel test) still logs in from the member's own address.
- **Test, before/after:** the test names a new function; before, `auth_publickey` accepted the cluster key from any
  source on any transport (read in the code). Passes after.

## SEC-CLU-04. A `ClusterMember` row decides where cluster messages go
- **Status:** partly fixed, 5040094ff; the `ssh://` host authentication deferred.
- **Fix:** the fan-out and `send_to` go only to a member row whose `sessionKeyFingerprint` and `certFingerprint` are this
  member's (`cluster::same_material`, in `live_peer_urls` and `direct::member_url`); a row with others is left out with
  a warning. Test: `moqui-core` `cluster::tests::messages_go_only_to_a_row_of_this_members_material`.
- **Test, before/after:** new function; before, `live_peer_urls` took every live row (read in the code). Passes after.
- **Limit:** the fingerprints are on every member's row, so whoever can write a `ClusterMember` row can copy them; this
  stops a row of another cluster's material (a shared database, a hand-written row), not a writer of the table.
- **Deferred:** authenticating an `ssh://` peer's host by the cluster key rather than the row's `sshHostKeyFingerprint`.
  It needs a design: the SSH host key is the one git and SFTP clients pin, so it cannot simply be derived from the
  cluster key; the server would prove the cluster key in the channel (a signed nonce after login) or the cluster channel
  would get a host key of its own. Question: which of those. The `pg-notify:` row makes every message a `NOTIFY` any
  session of the database can read: that is the notify transport's design (it needs a trusted database), a doc line.
- **Follow-up:** 104ca858d, host it `cluster_notify::a_notify_member_applies_peer_notifies_and_sends_its_own` wrote a
  peer row with no fingerprints and so stopped getting the NOTIFY; its row now copies the member's fingerprints.
- **Behaviour:** a live member row with other fingerprints is left out of the fan-out with a warning (before, a member
  with other material was only refused at its own start).

## Budgets
- No budget raised. framework specs 19.3 s of 21 s in the full run (the new Calls feature 0.19 s); basic-comms 4.0 s of
  9 s.

## Test results
- Fails-before checked by putting HEAD's file back: it `rtc::a_guest_by_link_...` failed with HEAD's `notws/rtc.rs`
  ("a fifth waiting socket from one client is refused: Ok(())") and with HEAD's `rtc/driver.rs` (the relayed reaction
  carried `padding`); `chat_tests::presence_follows_...` failed with HEAD's `ChatServices.xml` (`inCall: true`);
  `Calls.spec.js` failed with HEAD's `Calls.js` (`callFull`). The others test new functions (stated per finding).
- Touched tests: moqui-sip `rtp_goes_to_...`, moqui-xmpp `an_upload_is_logged_...`, moqui-core replica/cluster/chat
  tests, host lib `rtc::tests` (8), `cluster_edge::tests` (8), `ssh::cluster::tests` (2), `status_routes_allow_loopback_only`,
  `term::access` (2); host it `rtc::a_guest_by_link_...`, `ssh::sftp_and_the_admin_shell_...`, `sip::*` and
  `edge_sip::*` (8), `cluster_notify::*` (2): all pass. `./moq test framework --debug --spec Calls`: 19 of 19.
- `cargo lint` and `cargo lint-min`: clean.
- `./moq test-framework` (release, target/sec-runs/test-framework.log): every suite passed but `cargo test --workspace`,
  which failed on it `cluster_notify::a_notify_member_applies_peer_notifies_and_sends_its_own` (this group's CLU-04,
  fixed in 104ca858d, then 2 of 2 pass). Specs: framework 645 of 645 (19.3 s of 21), demo, webroot client 475 of 475
  (42.0 s of 48), basic-comms client 6.4 s of 7.
- Then `cargo test --workspace --no-fail-fast` (target/sec-runs/cargo-test.log): every target passed but it
  `rtc::cascade::a_call_on_two_nodes_carries_media_both_ways_and_changes_a_layer_at_the_leg_node` ("the leg node did
  not start: Ok(None)", a second server's start under load); it passed in the first full run and 3 of 3 alone: a
  timing flake, not this group's change.

## New
- Waiting call guests: `expire#Calls` times out every `ClsOffered` leg after `call_ring_seconds` (45 s), a lobby
  guest's too, so a guest who waits longer than that has no offered leg and `admit#Guest` then answers no leg. Not
  changed (seen while fixing COM-05).
