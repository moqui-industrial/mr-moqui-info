# Fixes D1, agent F2: git and XMPP limits (SEC-GIT-18, SEC-GIT-19, SEC-COM-20)

Worktree branch `worktree-agent-aed31f74b3aca5b33`, from master `ce42f442c`. Decisions: `decisions-L.md`; proposals:
`fixes-L2.md` (GIT-18, GIT-19), `fixes-L3.md` (COM-20). No test budget raised (the new framework spec feature takes
0.06 s).

## SEC-GIT-18. Unauthenticated requests take a git worker; one call walks every repository; webhooks and mirrors uncapped
- **Status:** fixed, d1a622f26.
- **Fix:** Fixed 2026-11-17: a repository has at most `git-server` `max-webhooks` (20) webhooks and `max-mirrors` (10)
  push mirrors, one more refused by `store#GitWebhook` (through the new `get#GitWebhookLimits`) and
  `service::mirror::store_mirror`; a pass of `retry#GitWebhookDeliveries` and of `run#GitRepositoryMirrors`
  (`mirror::push_due_mirrors_until`) starts no send after `queue-pass-seconds` (300), the rest left due for the next
  run; the REST `find#MergeRequests` pages at most `merge-requests-max-page` (100, was 200) and, naming no repository,
  looks in the first `merge-requests-max-repositories` (500) the caller may view, by id (`rest::first_visible`, the walk
  stops there; no repository is required); git and LFS requests with credentials over plain HTTP (403), an
  `Authorization` header in no form the server takes, or an empty `api_key` (401, a failed sign-in) are answered by the
  host before they take a git pool worker (`moqui_git::server::early_refusal`, `git_http.rs` `early_answer`). Tests
  `server::access_tests::credentials_that_cannot_be_taken_are_answered_before_a_git_worker`,
  `service::rest::tests::a_call_that_names_no_repository_looks_in_so_many`,
  `server::hosting_tests::webhooks_are_capped_and_a_pass_of_the_retries_is_bounded_by_time`,
  `mirror::tests::mirrors_are_capped_and_a_pass_of_the_queue_is_bounded_by_time`.
- **Test, before/after:** the webhook test failed with the old `GitServices.xml` put back (a second webhook stored,
  line 1561); the REST test failed with the walk bound switched off (`(["Beta"], "2")` for `(["Alpha"], "1")`); the
  early-refusal and mirror tests name new functions (`early_refusal`, `push_due_mirrors_until`; before, the plain-HTTP
  and malformed-header answers came only from inside a pool job, and a third mirror was stored, read in the code).
  All pass after.
- **Behaviour:** such a request gets its 401/403 even when the git server is off (was 503); a REST caller who sees more
  than 500 repositories names them (`repositoryId`, `repositoryIdList`) to see the rest; existing webhooks and mirrors
  past a cap are kept (only a new one is refused).
- **Note for the lead:** the plan's F2 text says "queue passes at least 5 minutes apart"; the decision ("5-min queue
  passes", "as proposed") and the proposal (d) are "a pass stops after 5 minutes and leaves the rest for the next run",
  which is what is built. The jobs still run each minute.
- **Map:** `Attack-Surface-Git.md` git-server defaults line: add `max-webhooks="20"`, `max-mirrors="10"`,
  `queue-pass-seconds="300"`, `merge-requests-max-page="100"`, `merge-requests-max-repositories="500"`, and that
  malformed or plain-HTTP credentials are answered before a git worker; the webhooks paragraph: at most 20 a repository.

## SEC-GIT-19. Runner tokens never expire; a registered pool may take untrusted runs
- **Status:** fixed (the deferred part), 347fd4290.
- **Fix:** Fixed 2026-11-17: an untrusted run is given from a pool of registered runners only to a runner that runs its
  steps as another user: `ci-run poll` says `{"stepUser": true}` in each claim when started with `--step-user`, and
  `registered::claim_for` gives a pool with `trusted` N no job otherwise, so the run waits, queued, for such a runner; the
  claim's answer carries a `notice` (`registered::needs_step_user`), which `poll` prints once. Test
  `ci::claim_tests::an_untrusted_run_goes_only_to_a_runner_that_runs_its_steps_as_another_user`;
  `docs/interfaces/Pipelines.md` (registered runners, `POST claim`).
- **Test, before/after:** with the claim check switched off the runner without `stepUser` got J1 (failed at
  `claim_tests.rs:372`); passes after.
- **Behaviour:** an untrusted registered pool whose runners lack `--step-user` gets no jobs until they are restarted
  with it. The step user is the runner's own report (a runner token holder could lie; it is the same machine's root
  process that holds the token). `store#RunnerPool` still accepts `registered` + `trusted` N.
- **Map:** `Attack-Surface-Git.md` (or the CI map) on registered pools: untrusted runs only to `--step-user` runners.

## SEC-COM-20. Per-user storage over XMPP has no total bound
- **Status:** fixed, c967951cc.
- **Fix:** Fixed 2026-11-17: `publish#PepItem` keeps an item only while the user's PEP items stay within
  `xmpp_pep_max_bytes` (20 MiB) of UTF-8 (`XmppPepItem.payloadBytes`, summed by the view `XmppPepItemBytes`, the
  replaced item not counted); `block#Jids` blocks nothing past `xmpp_block_max_jids` (1,000) and `enable#Push` keeps no
  registration past `xmpp_push_max_registrations` (50, a replacement not counted); past a cap each answers
  `resourceConstraint` and the session refuses the IQ with `resource-constraint` (type wait); the daily `clean#Uploads`
  deletes a completed upload no chat file has `xmpp_upload_unattached_hours` (24) after it was put. 0 is no cap for
  each. Tests: `XmppServices.spec.js` "PEP bytes, blocked JIDs and push registrations stop at their caps; an unattached
  upload goes after a day"; `moqui-xmpp` `session::tests::a_request_past_a_users_cap_is_a_resource_constraint`.
- **Test, before/after:** the spec feature failed with the old `XmppServices.xml` put back (8 of 9 passed); passes
  after. The session test's fake answers `resourceConstraint`; before, the session answered those IQs as results (read
  in the code).
- **Behaviour:** PEP items stored before the new field count as 0 bytes (pre-0.1.0 data; a reload fixes it); a file
  shared only inside an OMEMO-encrypted message, whose URL the server never sees attached, is deleted a day or two
  after its upload, so a recipient offline longer cannot fetch it; the 200-node cap still answers
  internal-server-error, as before (not part of the decision).
- **Map:** `Attack-Surface-Comms.md` XMPP (line ~428, "there is no total per user"): the three caps and the 24-hour
  expiry of unattached uploads.

## Test results
- Touched tests: the moqui-git `ci::`, `mirror::`, `rest::`, webhook and early-refusal tests, moqui-xmpp lib, the host's
  `git_http` tests, `./moq test framework --spec XmppServices` (9/9): pass. In a parallel run of the `ci::` tests
  `claim_tests::registrations_at_once_do_not_pass_the_pools_runner_cap` failed once (a lease race under load) and
  passed alone; not touched here.
- `cargo lint` and `cargo lint-min`: clean.
- `./moq test-framework`: every suite passed but `cargo test --workspace`, which failed on moqui-core
  `service::chat_tests::an_agent_member_gets_each_message_through_its_entry_point` (a flake; moqui-core is not touched;
  passes alone). Cargo stops after that binary, so `cargo test --workspace --no-fail-fast` was run after: 76 binaries,
  5,630 passed, 0 failed. Specs: framework 649/649, demo 11/11, the rest 476/476, 49/49, 159/159; feature time
  framework 3.4 s of 6 s in the served client suite.
