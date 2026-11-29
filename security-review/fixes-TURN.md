# TURN nonce table (new weakness, SEC-COM-13 follow-up)

## stun-proto fork (`../stun-proto`)
- **Status:** fixed, commit `051ca03ff92d04998cfec70a735d23369117b9c9` on branch `moqui-nonce-bound` (on upstream's
  `v2.0.5`, `b950baa`). Not pushed.
- **Fix:** `LongTermServerAuth` bounds its nonce table: before storing a nonce for a new address, once the table reaches
  a high-water mark, expired nonces are removed and the mark set to twice what remains (at least 1024); at 100000 still
  stored, every nonce of an address that has not authenticated is removed; an authenticated client's nonce is always
  kept (`stun-proto/src/auth.rs` `LongTermNonce::validate_nonce`, `remove_unused_nonces`).
- **Tests:** `auth::tests::long_term_server_unauthenticated_nonces_expire` (3000 forged sources per round over five
  rounds, the clock past expiry between rounds: the table never passes 6002, the first round's addresses gone, the
  authenticated client's expired nonce kept and its messages still signed) and
  `long_term_server_unauthenticated_nonces_maximum` (the cap set to 100 in the test, 1000 forged sources with no
  expiry: the table peaks at exactly 100, the client kept and still authenticates). Failed before / passes after:
  with the sweep switched off both FAILED (`auth.rs` the `max_len` asserts); with it on both pass.
- **Runs (upstream CI's checks):** `cargo fmt --all -- --check` clean (upstream CI runs it); `cargo test` (68 + 176 +
  2 + 96 passed) and `cargo test --no-default-features` (68 + 174 + 2 + 95 passed); `cargo clippy --all-targets --
  -Dwarnings` clean; `RUSTDOCFLAGS=-Dwarnings cargo doc --no-deps` clean.

## moqui-rtc `asked`
- **Status:** fixed, commit `7e8ad621b` on branch `worktree-agent-ae4d0e9ca63048a32`.
- **Fix:** `Turn::admit_message` remembers an ALLOCATE in `asked` only when its MESSAGE-INTEGRITY holds for its
  username (checked for a name the server already knows too, not only on first sight), and `Turn::handle_client`
  forgets the entry when the server answers the request without asking for a relay (an error, a stale nonce),
  restoring what an earlier request still waiting for its relay had left; so `asked` holds only requests about to
  allocate.
- **Test:** `turn::tests::an_allocate_is_remembered_only_while_the_server_allocates_for_it`: 1000 ALLOCATEs with a
  known username and no integrity from forged sources, 20 clients with the known name and the wrong password, and one
  with the right password but a transport the server refuses (442) leave `asked` empty; a real client allocates after.
  Failed before / passes after: against the old `mod.rs` it FAILED with `1000 remembered`; with only the integrity half
  (the error-answer removal switched off) it FAILED with `1 remembered`; with both it passes.

## With the fork (temporary `[patch.crates-io]` path pin, removed before commit)
- `cargo tree -i stun-types`: one `stun-types` (the fork's), under stun-proto, turn-types, turn-server-proto and
  turn-client-proto; `Cargo.lock` had one `stun-types` and one `stun-proto`.
- `cargo test -p moqui-rtc`: 68 passed (1 ignored), 3 and 0 in the other targets.
- `cargo test -p moqui-host --lib rtc::turn`: 7 passed (turn and turn_probe).
- `cargo test -p moqui-host --test it rtc::ice_tcp_and_a_turn_relay_carry_a_call_when_udp_does_not`: 1 passed.
- The acceptance test `edge_domains_comms::two_local_nodes_comms_stay_apart` was not run (acceptance).
- `cargo clippy -p moqui-rtc --all-targets -- -D warnings`: clean.

## Pin to add once the fork branch is pushed
```toml
[patch.crates-io]
stun-proto = { git = "https://github.com/moqui/stun-proto", rev = "051ca03ff92d04998cfec70a735d23369117b9c9" }
stun-types = { git = "https://github.com/moqui/stun-proto", rev = "051ca03ff92d04998cfec70a735d23369117b9c9" }
```
Then `cargo update -p stun-proto -p stun-types`, and a row in `docs/Build-Test.md` Forks.

## Behaviour changes
- A TURN server under a flood of forged sources sends 438 (stale nonce) to an unauthenticated client mid-handshake
  whose nonce was dropped at the 100000 cap; it retries with the new nonce.
- An ALLOCATE for a known name whose integrity fails is answered by the server as before (401) but no longer
  remembered.

## New
- None found. (turn-server-proto 0.8.0 queues a second pending allocation for a retransmitted ALLOCATE before the first
  is answered; unchanged, and `asked` keeps one entry per client either way.)
