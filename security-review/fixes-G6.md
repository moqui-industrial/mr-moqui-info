# G6 fixes: git hosting

Branch: worktree-agent-a63c0b9a6ca7b4727 (worktree .claude/worktrees/agent-a63c0b9a6ca7b4727), merged with master
(G1, G2, G3, G5) first.

## SEC-GIT-03. A gzip request body is inflated without limit, and SSH has no request limit
- **Status:** fixed, d2b48158d.
- **Fix:** Fixed 2026-11-16: `serve_http` wraps a gzip body's decoder in `server::limited::Capped` at `max-request`
  (upload-pack) or `max-push-size` (receive-pack), an error past it rather than a cut; `serve_ssh` holds the whole
  conversation's input to the same limits; upload-pack counts its request lines (`upload::LineBudget`: `fetch-max-lines`
  1,000,000, each capability on a want line one, in `fetch-max-request-bytes` 64 MiB; a v0 conversation, a v2 command),
  else `GitFetchRequestTooLarge`. Tests `server::limited::tests`.
- **Map:** Git: `max-request` and `max-push-size` bound the body as sent and as inflated, and an SSH command's input;
  upload-pack's lines are counted (`fetch-max-lines`, `fetch-max-request-bytes`). Drop "git over SSH applies neither".
- **Test:** `a_gzip_body_and_ssh_input_are_held_to_max_request`, `an_upload_pack_request_is_held_to_fetch_max_lines`:
  both failed with `request_limit` returning `u64::MAX` and the budget check off (the old behavior), pass after.

## SEC-GIT-04. A viewer reads a whole blob or LFS object into server memory through REST
- **Status:** fixed, 841486c76.
- **Fix:** Fixed 2026-11-16: `get#GitBlob` reads the file's size first (`GitProvider::file_at`, an LFS file's content
  counted) and answers a file over `git-server` `blob-max-bytes` (16 MiB) with `size` and `tooLarge` only (a `git://`
  location streams it, as mr-boss's `raw` transition does; the framework has no streamed REST route); `commit_diffs`
  diffs the first `commit-max-diff-files` (300, as compare) and lists the rest `tooLarge`; `get#GitLog` with a path
  compares at most `log-max-commits` (10,000) commits a page. Test `service::read_limits_tests`.
- **Map:** Git "Sizes of the reads": replace "has no size parameter and reads the file whole" with the three limits.
- **Test:** `a_viewers_reads_are_held_to_their_limits`; each of its three parts failed with that part's check turned
  off (checked one at a time), passes after.

## SEC-GIT-05. A small pack of large or deeply chained objects costs far more than its bytes
- **Status:** fixed, 7e9ddc8f7.
- **Fix:** Fixed 2026-11-16: `pack_in::read_entries` reads each entry's header once with kinds and depths kept by
  offset (the N² of `check_closure` and of `store_entries`' `decode_header` is gone) and refuses a chain deeper than
  `git-server` `max-delta-depth` (4095) as `GitDeltaTooDeep`; an account with no push right is held to
  `review-max-object-size` (32 MiB) and `review-max-delta-depth` (250) (`PackLimits::of`), and its push counts
  `max(pack bytes, inflated bytes)` toward `review-max-push-bytes` and, as `packBytes`, `review-max-account-bytes`;
  `pack-threads` defaults to 2. Tests `server::pack_in::tests`.
- **Map:** Git "Pushed packs and request limits": the delta depth limit, kinds read once, the review object size and
  depth, inflated bytes counted for review; `pack-threads` 2 (not all cores).
- **Test:** `a_deep_delta_chain_is_refused_and_inflated_bytes_are_counted` and
  `a_push_for_review_counts_its_inflated_bytes` both failed with the depth checks off and the review count on pack
  bytes only; pass after. The N² is fixed by construction (no test of time).
- **Note:** the db storage amplification (an object over `db-large-object` stored inflated) is bounded for review
  pushes by the inflated count; for a user with a push right it stays as before (they may push anything).

## SEC-GIT-06. An SSH push mirror's server is read without size or total-time limits
- **Status:** fixed, f81332ade.
- **Fix:** Fixed 2026-11-16: `push::push` (both SSH mirror paths) reads the refs within `MAX_ADVERTISEMENT` (32 MiB)
  and the report within `MAX_REPORT` (1 MiB), refused past them, as `smart_http` (which now also refuses a report cut at
  its cap); the host's `RusshExec` gives the whole command a 30-minute deadline (each wait is what is left of it, at most
  120 seconds) and keeps at most 64 KiB of stderr. Test `push_tests::a_servers_refs_and_report_are_read_within_their_caps`.
- **Map:** Git "Push mirror transport": the SSH path has the HTTPS caps and the 30-minute deadline.
- **Test:** the test failed with the two `take`s at `u64::MAX` (the old reads), passes after. The deadline and the
  stderr cap in `crates/moqui-host/src/ssh/client.rs` have no test (they need an SSH server that stalls); checked by
  reading and by `cargo check -p moqui-host`.

## SEC-GIT-07. Git services that trust their caller
- **Status:** fixed, 24e1261ea (with SEC-GIT-10, -11, -14, -15: one shared change and test file).
- **Fix:** Fixed 2026-11-16: `export#GitRepository`, `fetch#GitRepository` and `push#GitMirror` need the delete right
  (`hosting::allowed`); with authorization on, export's `targetPath` is a relative path of safe segments under
  `runtime/git-export` (`EXPORT_DIR`; any path only with authorization disabled), so it writes no repository the server
  holds; `init#GitRepository` with `contentRepository` asks the update right first, as `setup#GitLfs`;
  `queue#GitWebhookPush`, `run#GitRepositoryMirrors`, `clean#GitUpdates`, `check#MergeRequest`, `sync#MergeRequest` and
  `refresh#MergeRequests` are refused unless authorization is disabled, as `queue#PushRuns` is (their framework callers
  now call them with `disableAuthz`). Test `service::trust_tests::services_that_trusted_their_caller_check_it`.
- **Map:** Git "These org.moqui.git services check no AT_GIT_REPOSITORY right": take out export, fetch, push#GitMirror,
  init (content), queue#GitWebhookPush, run#GitRepositoryMirrors, clean#GitUpdates and the three merge request
  services; say which right each needs or that it takes internal calls only; export's targetPath rule. The bullet on
  `clean#GitUpdates`/`run#GitRepositoryMirrors` needing no service authorization: they still need none, but refuse in
  their bodies without authorization disabled.
- **Test:** the test failed on master's code (every service answered without the error), passes after. Callers checked:
  gitECA rules run with authorization off (`git_eca.rs`); ServiceJobs and async calls run with it disabled
  (`jobs.rs`, `pool.rs::invoke`); the tools `GitRepositoryList/Detail` and mr-boss `Settings.xml`, `Files.xml`,
  `DriveSettings.xml` transitions are ADMIN's, which holds `AUTHZA_ALL` on `GitRepositories`; `FileServices`
  create#Drive (mirror: ADMIN or authorization off); `WikiServices` (admins); mr-boss `CodeServices.create#Repository`
  (admin path; Mantle's `create#ProjectRepository` with `disableAuthz`); `FileServices.export#Drive` is for a drive
  manager, whom `server::permitted` gives delete on a writable drive's repository.
- **App change needed:** mr-boss `screen/Projects/Code/RepositoryDetail/Settings.xml` export field ("Export to a bare
  repository at ...") should say a path under runtime/git-export: an absolute path is now refused for an admin with
  authorization on. Done for the tools screen (`GitRepositoryDetail.xml` tooltip) and the `git_resources` host test.
- **Behavior note:** a drive manager of a read-only git-db drive can no longer `export#Drive` it (delete needs a
  writable drive in `server::permitted`). Question for the lead: allow export on the view or update right instead?

## SEC-GIT-10. fork#GitRepository uses the new repositoryId as a directory name without checking it
- **Status:** fixed, 24e1261ea.
- **Fix:** Fixed 2026-11-16: `fork_repository` takes the new id only as one segment that passes
  `server::path::check_path`. Test `trust_tests::a_fork_id_is_one_safe_segment_and_only_a_branch_or_tag_is_deleted`.
- **Map:** Git fork: the new id is one safe segment.
- **Test:** failed before (no error for `../evil`), passes after.

## SEC-GIT-11. delete#GitRef deletes any ref, a merge request's head included
- **Status:** fixed, 24e1261ea.
- **Fix:** Fixed 2026-11-16: `write_refs` applies `valid_ref_name` to deletes too (`GitBadRefName`). Same test.
- **Map:** delete#GitRef deletes a branch or tag only.
- **Test:** checked alone with the old condition restored in `hosting.rs` (fork check kept): the delete assertion failed;
  passes after.

## SEC-GIT-14. The services' repository checks pass when AT_GIT_REPOSITORY authorization is off
- **Status:** fixed, 24e1261ea.
- **Fix:** Fixed 2026-11-16: `provider_and_id` refuses a call with authorization on when `AT_GIT_REPOSITORY`
  `authz-enabled` is off, as `server::provider` does; a call with authorization disabled (rules, jobs) still runs.
  Test `trust_tests::with_repository_authorization_off_the_services_refuse`. The files and wiki test fixtures now
  enable the type, as the framework conf does.
- **Map:** the services refuse as the server does with the type's authorization off.
- **Test:** failed before (no refusal), passes after.

## SEC-GIT-15. delete#GitRepository leaves the repository's push mirror rows
- **Status:** fixed (confirmed: the rows were left; the delete did not fail), 24e1261ea.
- **Fix:** Fixed 2026-11-16: `storage::delete_rows_of` deletes `GitRepositoryMirror` rows and cancels the queued
  deliveries (`SmsgProduced` to `SmsgCancelled`) of the repository's webhooks, as `delete#GitWebhook` does. Test
  `trust_tests::a_deleted_repository_takes_its_mirrors_and_queued_deliveries`.
- **Map:** the repository's rows go with it, its push mirrors and queued webhook deliveries included.
- **Test:** failed before (the mirror row stayed), passes after.

## SEC-GIT-17. The run services put their parameters into the Docker API path and remove a container by any id
- **Status:** fixed, eb502fdda.
- **Fix:** Fixed 2026-11-16: `inspect#RunDocker` and `remove#RunDocker` take `instanceRef` only as 1 to 64 hex digits
  (`container_ref`); `remove#RunDocker` removes the named container only when it carries this server's
  `moqui.ci.server` label (`DockerHost::ours`); every label listing carries this server's label whatever
  `filterLabels` says (`own_filters`). Test `docker::tests::the_run_services_speak_the_docker_api`.
- **Map:** Pipelines "The container driver": the id and label rules.
- **Test:** failed before (the inspect of the named container was not made; bad ids went into the path), passes after.
  The fake Docker API's ids are now hex and its created containers carry the server label.

## SEC-TLS-08 (second half, from G5). The deploy fetch looks the host up again after the check
- **Status:** deferred.
- **Why:** `GitProvider::fetch_branch` fetches through gix (`fs::fetch`), whose HTTP and SSH transports resolve the
  host themselves (SSH runs the `ssh` binary); gix offers no hook to connect to an address already checked. moqui-git's
  own smart HTTP client (`smart_http`, `RestClient` with the deny-internal resolver) does check at connect, but it has
  no "fetch a branch into a new bare repository" entry: it fetches into an existing repository through `fetch_refs`,
  with its definitions, events and rules. Moving the https deploy fetch to it is a new path (advertisement, fetch_pack,
  quarantine accept into a fresh `FsStore`, the ref and HEAD), not a cheap change, and ssh would stay on gix.
  Proposal: add `smart_http::fetch_branch_into(path, url, branch, credentials)` on those pieces and use it for https.

## Tests and budgets
- `cargo test -p moqui-git`: 281 passed (one run had `ci::claim_tests::of_engines_racing_for_one_queued_job_exactly_one_starts_it`
  fail under load; it passes alone and touches nothing of this group: a race test of the CI claim).
- No JS spec added; no `test/budget` changed. New Rust tests each run under 1 second.

## New (not fixed)
- `FileServices.export#Drive` of a folder drive writes its zip to `targetLocation` as given
  (`ec.resource.writeZip(targetLocation, ...)`), any location `ec.resource` writes (`file:`, `component:`,
  `dbresource:`), for any drive manager (level 3). Probably G7/Files' area.
- Over SSH, upload-pack's whole stateful conversation is now held to `max-request` (64 MiB): a very long v0
  negotiation over SSH (many rounds of haves for an unrelated history) could hit it where the same over HTTP, a
  request per round, would not. Raise `max-request` if it shows.

## Later commits
- ed3916f2e Git-Hosting.md: the SSH push mirror's limits (SEC-GIT-06).
- fbf3d0691 XSD: `max-delta-depth` was inserted into the LLM provider element by mistake; moved to `git-server`
  (caught by `runtime_conf_tests`).
- 8e834bf02 clippy fixes in the new code and tests.

## Final test results (worktree, merged master eb86dbb79)
- `cargo test -p moqui-git`: 280/281; the one failure is `ci::claim_tests::of_engines_racing_for_one_queued_job_exactly_one_starts_it`
  under full-crate load (an `unwrap` of `claim_job` in a 4-thread race); it passed 5 of 5 runs alone. Not touched here.
- `./moq test-framework`: `scripts/moq-test.sh`, `moqui test (framework)`, the three `test-client` runs passed.
  `moqui test demo` failed: `Demo.spec.js:176` "the base seed's ADMIN grants are each ended or allowed" finds
  `MONITOR_PRIVATE_NETWORK` (G5's new permission; the demo spec's lists need it). Not this group's.
- `cargo test --workspace --no-fail-fast` (after the XSD fix): every crate passed but `moqui-host --test it`, 9 failures:
  edge_chat, monitor_edge, edge_work, report_alerts, smtp, sso (2), tools_services, system_sync. Their messages are
  G5's outbound guard ("... is an internal address and is not allowed here", "127.0.0.1 is an internal address") and
  related; none is a git test (`git_resources`, `git_hosting`, `component_deploy` passed).
- `cargo clippy -p moqui-git -p moqui-host --all-targets -D warnings`: clean for this group's code. It stops first on
  master's `moqui-entity/src/entity/sensitive.rs:358` (manual_contains, G3), `moqui-core/src/telemetry/scrape.rs:558,714`
  (needless_borrow, G5) and `moqui-host/src/tui.rs:216` (large_enum_variant); those were allowed to reach this code.
