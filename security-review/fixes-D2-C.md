# Batch 2, agent C: cluster and edge (SEC-CLU-02, SEC-CLU-04)

Branch: `worktree-agent-a5a2677f21c778608` (worktree `.claude/worktrees/agent-a5a2677f21c778608`), from master 7d6b5ef79.

## SEC-CLU-02. A paired node can fill the other end's database through Replicate and PutContent
- **Status:** fixed (the totals deferred in L3 are done), 9189aec42 (+ aae2d54b9, the registry test's list).
- **Fix:** an edge node keeps at most `<edge replica-max-rows>` replicated records per pairing (1,000,000, all its
  sets; or the pairing's new `EdgeClient.replicaMaxRows`), and the content a pairing's link sends before its
  deliveries (`PutContent`, kept under `CONTENT_IN<node>/` until each delivery is answered) counts against the
  pairing's queue cap (`queue-max-megabytes` or `EdgeClient.queueMaxMegabytes`). At either cap the pairing pauses
  (`moqui_core::edge::caps::admit_batch`, `admit_content`; `EdgeClient.capPausedDate`, `capPausedReason`): its
  `Replicate` and `PutContent` calls are refused as `unavailable` marked `moqui-edge-paused`
  (`edge_link::queue::paused_status`), which the replication sender retries with its backoff and a queue delivery
  takes as the receiver's pause (`delivery_error` gives `Applied::Paused`: uncounted, so no item fails for it), and the
  edge node's ADMIN group gets one `EdgePairingPaused` notification (new seeded `NotificationTopic`, as
  `EdgeMemberTakeover` for takeovers), plus an error log. It stays paused until an administrator presses Resume on
  System › Edge Clients › Clients (new `resume#EdgeClient`, transition `resumeClient`) or saves new caps (Queue cap
  dialog, `update#EdgeClient` now also takes `replicaMaxRows` and clears the pause); a send still over a cap pauses it
  again with a new notice. Near the cap the count is exact: an update of a kept record adds none and a delete makes
  room (`kept_in_batch`). A local node checks content its edge node sends against its own queue cap and refuses it
  for now (logged), with no pause of its own (it has no `EdgeClient` row). Tests: `moqui-core`
  `edge::caps::tests::a_pairing_at_its_record_cap_pauses_with_a_notice_until_an_administrator_resumes_it`,
  `content_kept_for_a_pairing_counts_against_its_queue_cap`; host lib
  `edge_link::tests::a_paused_pairing_s_refusal_is_a_pause_and_not_a_counted_failure`; `edge::hosts::tests::a_pairing_s_queue_cap_is_set_and_unset`
  (now `set_caps`).
- **Map:** Cluster-Edge.md line on the link's gRPC (the replication sentence) and "Limits per pairing" updated in the
  branch.
- **Test, before/after:** the tests name new functions (`admit_batch`, `admit_content`, `resume`, `paused_status`);
  before, `replicate` applied any batch that passed `batch_refused` whatever the pairing held, and `receive_content`
  kept any content up to 64 MiB a call (read in the code), and a `PutContent` refusal of `resource_exhausted` was a
  counted failure. Pass after.
- **Choices to note:**
  - The received content counts alone against the queue cap (not added to the pairing's waiting outbound items, which
    the retention pass already holds at the same cap), so a pairing's storage on the edge node is at most about twice
    its queue cap plus its records.
  - The count runs per Replicate batch that adds records (one indexed `count` of the pairing's `EdgeReplicaValue`
    rows, and near the cap one lookup of the batch's keys); a `PutContent` reads the pairing's row and the size of its
    `CONTENT_IN` folder (`tree_size`).
  - A content of 0 bytes adds 0: the number of received files is not capped (they still go at retention). Noted, not
    changed.

## SEC-CLU-04. A `ClusterMember` row decides where cluster messages go (the `ssh://` host)
- **Status:** fixed (the `ssh://` host authentication deferred in L3), 17b248269 (tests moved first in b54765bcf).
- **Fix:** each `cluster <topic>` channel on the SSH transport now starts with a proof both ways before any frame
  (`ssh::cluster::prove_server`, `prove_client`): the server sends `challenge <nonce>`, the connecting member answers
  `proof <nonce> <signature>`, and the server, once it has verified that, answers `proof <signature>` (or `403` and
  closes). Each side signs with an Ed25519 key derived from `cluster_tls_key` under its own label
  (`channel_proof_key`; the key of the certificate whose fingerprint `same_material` compares), over its role, the
  server's host key fingerprint and both nonces, so a proof cannot be relayed to another host or reused. The server
  reads no frame before the member's proof (refusal logged: "cluster channel {topic} from {peer} refused before any
  message: ..."), and the sender sends no frame to a host that does not prove the key (logged "cluster peer {address}
  is not sent {topic}: ...", the session dropped). The SSH host key is unchanged. Tests: host lib
  `ssh::cluster::tests::a_cluster_channel_proves_the_cluster_key_both_ways_before_any_frame` (a signed peer accepted;
  a peer with another key refused; a server without the key gets no frame; a proof for another host refused),
  `a_cluster_peer_that_sends_no_proof_is_refused`; host it `ssh::sftp_and_the_admin_shell_run_on_the_built_in_server`
  (the real sender's posts are taken; a peer logged in with the cluster key that sends a frame with no proof, or proves
  another key, is refused and nothing is applied).
- **Direction, for the lead:** the brief says the server challenges and the connecting peer signs. That alone adds
  nothing: the `moqui-cluster` public-key login already makes the connecting peer sign the SSH session id with a key
  derived from `cluster_tls_key`. The finding is the other way: the sender trusts the host whose key the row names.
  So the proof is both ways: the server challenges and checks the member (as asked), and the server signs back and the
  sender checks it before sending (what closes the finding).
- **Map:** Cluster-Edge.md ("For an `ssh://` row ...") and SSH.md (the cluster channel paragraph) updated in the
  branch.
- **Test, before/after:** the unit tests name new functions. The it test's new part fails on the old server (it sends
  no challenge: "the server sends a challenge first", after a 5-second wait) — by reading; the it test does not compile
  against the old code (`prove_client` is new). Pass after.
- **Interop:** a member of an older version is refused both ways (no challenge, or no proof); none is in production.
- **Refactor:** `ssh/cluster.rs`'s inline tests moved to `ssh/cluster_tests.rs` in a commit of its own.

## Budgets
- No budget raised. No spec added; the Rust tests added run in well under a second (the it test's added part is in an
  existing test).

## Test results
- Touched tests: moqui-core `edge::` (127, with caps, hosts, queue, replica, service::edge), host lib `ssh::` (20),
  `edge_link::tests::a_paused_...`; host it `ssh::sftp_and_the_admin_shell_...`, `cluster_notify::*` (2),
  `edge_mail::*`, `edge_domains::*`, `edge_setup::*`: all pass (`edge_mail::mail_crosses_...` failed once on a port
  bind race, "Address already in use", and passed alone). Spec `EdgeScreens` 11 of 11.
- `cargo lint` and `cargo lint-min`: clean.
- `./moq test-framework` (debug-free default build): every suite passed but `cargo test --workspace`, which stopped
  at `service::rust_services::tests::registry_keys_are_the_function_paths` (the new `resume_edge_client` was not in
  its list; fixed in aae2d54b9). Then `cargo test --workspace --no-fail-fast`: every target passes. Specs: framework
  655 of 655 (framework 17.9 s of 21), demo 12 of 12, webroot client 479 of 479 (44.6 s of 48), dev-aide, serve 162
  of 162 (basic-comms 7.8 s of 9).

## New
- (none)
