# L2 fixes: AI, git hosting, mail (Low findings)

Branch `worktree-agent-a7002af31710125a0` (worktree `.claude/worktrees/agent-a7002af31710125a0`), off master
`55dd15d65`. Commits are listed per finding (see "Commits" at the end for the order).

## SEC-AI-04. An external link in an answer carries whatever the model put in its URL
- **Status:** fixed, adb7b60a0.
- **Fix:** Fixed 2026-11-16: `WebrootAssist.js` `renderMarkdown` marks an external link whose URL carries data past
  its host and path (a query, a fragment, or a user and password: `assist.externalCarries`) as
  `m-assist-external-data` with its whole address as its title; a click on it (`m-assist-markdown` `onClick`) opens
  nothing until the user OKs a dialog that shows the whole URL and the host it goes to (`assist.confirmExternal`), then
  opens it `noopener,noreferrer`. `assist.hostOf` names the host after any `user:password@` (a link
  `https://docs.example.org@evil.example.com/` was titled `docs.example.org@evil.example.com`). Links without a query
  open as before. Client test `WebrootAssist.page.js` "an external link that carries data shows its whole address and
  asks before it opens (SEC-AI-04)".
- **Map (AI):** an external link with a query, fragment or user info shows its whole URL and opens only on the user's
  OK of a dialog naming it; the host shown is the one the browser goes to.
- **Test:** the new client test calls `externalCarries` and checks the rendered title/class; before the fix neither
  existed and the title was the host. Not done: the finding's other option (external links only to hosts a tool result
  returned) needs the server to name those hosts per message.

## SEC-AI-06. One user can hold every Assist event stream
- **Status:** fixed, e2c5bcd0b.
- **Fix:** Fixed 2026-11-16: `GET /assist/runs/{runId}/events` (`moqui-host` `llm/sse.rs`) counts its streams per user
  as `llm/a2a.rs` `Open::take(user_id)` does: at most `MAX_STREAMS_PER_USER` (16) of one user on a node, the next 429
  with `Retry-After`; the node's 256 stay (503). Test `llm::sse::tests::one_user_holds_at_most_their_share_of_the_event_streams`.
- **Map (AI):** the Assist event streams: 256 a node, 16 a user (429 past them).
- **Test:** new API (`Open::take(user_id)`); before, `Open::take()` had no user part, so a 17th stream of one user was
  taken. Passes after.

## SEC-AI-07. `/find/rank` sends caller text to the embedding model with no quota or external-user check
- **Status:** fixed, 092541ccd.
- **Fix:** Fixed 2026-11-16: `LlmFacade::embed_batches` (`moqui-llm` `embed.rs`), for a call with a current user,
  refuses an `EXTERNAL_USER` ("the models are not available to this user", as `complete` does), checks the user's
  `api` quota (`usage::check_quota`) and counts an AT_LLM tarpit hit `embed:<modelId>` (`count_hit`; new
  `ArtifactGroup` `LlmEmbedCalls`, `embed:.*`, ALL_USERS 120 a minute, 60 s, in `AgentTypeData.xml`). Work with no
  user (the embedding worker, jobs) is unchanged; a call with nothing left to embed (all cached) makes no check. Test
  `members_tests::an_embedding_call_for_an_external_or_over_quota_user_is_refused`.
- **Behaviour:** this is the embedder of every semantic use, so an external user's hybrid or semantic search on a
  hosted embedding model now fails (as their `ec.llm.complete` does), and a user past their api quota cannot embed a
  search query either. No component in the tree gives external users semantic search; say so in the release notes.
- **Map (AI):** `/find/rank` and every embedding call of a user: refused for an external user, within the api quota,
  counted against the AT_LLM tarpit (`embed:<modelId>`).
- **Test:** failed before (the external user's and the spent user's calls went on to the endpoint), passes after.

## SEC-AI-09. Three agent services check nothing in their bodies
- **Status:** fixed, 092541ccd.
- **Fix:** Fixed 2026-11-16: `rollup#LlmUsage` and `clean#LlmCallContent` (`moqui-llm` `services.rs`
  `rollup_usage`, `clean_call_content`) run only with authorization disabled (the jobs) or for an AgentAdmin
  (`internal_or_admin`), else "this needs the AgentAdmin permission"; the System > LLM > Usage transition is ADMIN's,
  which holds AgentAdmin. `record#AgentRunUsage` (`record_agent_run_usage`) records a run's usage only with
  authorization disabled or for the run's own user; anyone else is told the run is not found. Test
  `members_tests::the_usage_services_take_internal_work_their_admin_or_the_runs_user`.
- **Map (AI), `Attack-Surface-AI.md:114`:** replace "`rollup#LlmUsage` and `clean#LlmCallContent` are
  `authenticate=\"false\"`, check no permission ..." and "... it compares no user" with: they need authorization
  disabled (the jobs) or AgentAdmin; `record#AgentRunUsage` takes only the run's own user or internal work.
- **Test:** failed before (the plain user's rollup had no error), passes after.

## SEC-AI-10. The MCP public documents are cacheable without `Vary: Host`
- **Status:** fixed, 8c03adf04.
- **Fix:** Fixed 2026-11-16: `mcp::server::public_reply` (server-card, mcp.json, ai-catalog.json, setup) sends
  `Vary: Host, X-Forwarded-Host, X-Forwarded-Proto`, as the A2A card sends `Vary: Host`. Test
  `mcp::tests::the_documents_name_the_endpoint`.
- **Map (AI):** the MCP public documents vary by host and forwarded host and scheme.
- **Test:** failed before (no `vary` header), passes after.

## SEC-AI-11. Loopback counts as a secure transport for credentials (A2A, MCP, gateway)
- **Status:** fixed, 49984767c (one shared rule with SEC-GIT-09).
- **Fix:** Fixed 2026-11-16: a new host rule `http::secure_transport` (TLS, a believed proxy's
  `X-Forwarded-Proto: https`, or a client on this machine; behind a believed proxy the client is the address the proxy
  names in `client-ip-header`, never the socket peer, and a request the proxy passes without naming a client is not
  local) decides `HttpRequest.secure` for `/a2a` (`llm/a2a.rs`), `/mcp` (`llm/mcp.rs`) and `/llm/v1`
  (`llm/gateway.rs`); `moqui_llm::a2a::secure` (https or loopback peer) is removed. Test
  `http::tests::a_loopback_peer_is_secure_only_when_it_is_the_client`.
- **Behaviour:** behind a reverse proxy on the same host, a client that reaches the proxy over plain HTTP (and the
  proxy names its address) can no longer send credentials; a proxy that does not send `client-ip-header` while it is
  configured gets its requests refused credentials unless it says `X-Forwarded-Proto: https`.
- **Map (AI, Git):** "loopback" in the credential rule is now "a client on this machine; behind a believed proxy, the
  client it names".
- **Test:** the old rule (`https || peer.is_loopback()`) answers true for the proxied plain-HTTP case the test refuses;
  passes after. Docs: `docs/ai/A2A.md`, `docs/ai/Gateway.md`.

## SEC-GIT-08. Secret masking misses what is not one log batch
- **Status:** fixed (log batches, result message, unreadable secrets); artifacts and reports not masked (see below);
  982c70d82.
- **Fix:** Fixed 2026-11-16: `ci::log::append` stores nothing while the job's secrets cannot be read (`patterns` is now
  an error, not an empty list, and the failure is not cached); each batch is masked with `trust::mask_batch`, which also
  masks at the batch's end a start of a secret, and at its start an end of one when the batch goes on a line the last
  stored chunk left open (each part of at least 4 bytes, as `MASK_MIN`), so a secret a runner cut between two batches
  is not stored whole in two chunks; `POST jobs/<id>/result`'s message is masked with the job's secrets
  (`log::masked`), and left out (logged) when they cannot be read, so the job still ends. Test
  `ci::trust::tests::a_secret_cut_between_two_batches_is_masked_on_both_sides`.
- **Behaviour:** a runner whose log post comes while the secrets cannot be read gets an error and sends it again; a job
  whose secrets can never be read (a row that does not decrypt) keeps no log until that is fixed.
- **Not done:** artifacts and reports are files the job made (binary or not), not masked; a secret cut into three
  batches (the middle one wholly inside the secret) is not caught; a value under 4 bytes is never masked (as before).
- **Map (Pipelines/Git CI):** the log is masked across batch boundaries and not stored while the secrets cannot be read;
  the result message is masked.
- **Test:** `mask_batch` is new; with `mask` (the old path) the first batch kept `key=s3cr3t-to` and the second
  `ken-value`. Masking of the result message has no test of its own (it is `trust::mask`, tested); checked by reading.

## SEC-GIT-09. A loopback socket peer counts as a secure transport (git, LFS, runner)
- **Status:** fixed, 49984767c.
- **Fix:** Fixed 2026-11-16: `git_http::secure` uses `http::secure_transport` (above) with `allow-http` on top, for
  git, LFS and the runner REST; and a request that is not secure gets no login challenge: `serve_http` and `serve_lfs`
  answer what would be a 401 (`Refusal::Unauthenticated`, an LFS `logged_in` 401) as 403 "this needs a sign-in, which
  is taken only over HTTPS; use HTTPS" (`Refusal::over`, `INSECURE_SIGN_IN`), with no `WWW-Authenticate` or
  `LFS-Authenticate`, so git does not send a password over plain HTTP after the challenge. Test
  `server::tests::credentials_and_rights_are_checked` (the insecure part: the test server marks a request insecure by a
  header).
- **Behaviour:** an anonymous clone of a public repository over plain HTTP still works; a private one over plain HTTP
  is a 403 that says to use HTTPS instead of a password prompt.
- **Map (Git):** "credentials over plain HTTP": behind a proxy on this host only the client it names counts as local;
  no challenge over plain HTTP.
- **Test:** failed before (401 with `WWW-Authenticate` for the insecure request), passes after. Docs:
  `docs/interfaces/Git-Hosting.md`.

## SEC-GIT-16. A webhook URL may be plain http and carry a user and password; `remoteUrl` is shown to every viewer
- **Status:** fixed, 4fb0e7208.
- **Fix:** Fixed 2026-11-16: a webhook URL is checked as a mirror's is (`smart_http::check_url`: https, http only with
  `git-server` `webhook-private-network`, no user or password), by `store#GitWebhook` through the new internal
  `check#GitWebhookUrl` (`hosting::check_webhook_url`) and by each delivery (`hosting::deliver`,
  `webhook_url_allowed`); `find#GitRepositories` answers `remoteUrl` only to who may delete the repository, with a URL's
  user, password and query left out (`shown_remote_url`); `FileServices.create#Drive` (mirror) and
  `WikiServices.make#WikiSpaceStorage` (remote) refuse a `remoteUrl` with a password, or with any user for http(s)
  (an ssh user such as `git@` is kept). Tests `server::hosting_tests::webhooks_are_signed_logged_and_retried`,
  `branch_rules_refuse_pushes_and_an_archived_repository_refuses_all`, `service::files_tests::a_mirror_url_with_a_user_or_password_is_refused`,
  `service::wiki_tests::spaces_are_made_and_cloned_on_a_git_repository_with_or_without_history`.
- **Behaviour:** an existing webhook to a plain http public URL (without `webhook-private-network`) or with a user and
  password in its URL now fails each delivery with the reason (deliveries are retried and then given up); its owner
  must change the URL. A `GitRepository.remoteUrl` stored before with a credential keeps working (not refused at
  fetch) but is no longer shown.
- **Not done:** the Tools `GitRepositoryDetail` form (an ADMIN's entity form) can still store a `remoteUrl` with a
  credential; `FileServices.get#Drive` still answers a mirror drive's `remoteUrl` to its members (not cited).
- **Map (Git):** webhook URL rule as a mirror's; `remoteUrl` only with the delete right, redacted; mirror URLs refuse a
  credential where the services store them.
- **Test:** each failed before (the user:password webhook was stored; the reader saw the remote URL; the drive and wiki
  mirror with a password were stored), passes after. Docs: `docs/interfaces/Git-Hosting.md` (webhooks).

## SEC-GIT-18. Unauthenticated requests take a git worker; one call walks every repository; webhooks and mirrors uncapped
- **Status:** deferred.
- **Why:** each of its four parts is a new limit or a new path whose defaults are the owner's call, and the cheap part
  buys little: (a) a request with malformed credentials, or credentials over plain HTTP, could be answered in the host
  before it takes a pool worker (the same answers as now, with the guard's auth-failure count), but such requests
  already cost a worker only a moment and are counted by the per-client limits; the costly ones (a wrong password, an
  argon2 check) need the database and so the pool. (b) `find#MergeRequests` without a repository walks every
  repository; bounding it means either refusing that call for REST callers or capping the walk (which changes results
  on a large server). (c) a cap of webhooks and mirrors per repository is a new limit. (d) bounding each retry/mirror
  pass by time changes the job's behaviour.
- **Proposed fix:** (a) `moqui_git::server::early_refusal(authorization, api_key, secure)` used by `git_http.rs`
  before `try_submit` for git and LFS; (b) `find#MergeRequests` caps `pageSize` at 100 and, for a REST caller without
  `repositoryId`, walks at most the first 500 visible repositories (or requires `repositoryId`); (c) `store#GitWebhook`
  refuses a 21st webhook and the mirror store a 11th mirror of one repository (`git-server` `max-webhooks` 20,
  `max-mirrors` 10); (d) `retry#GitWebhookDeliveries` and `run#GitRepositoryMirrors` stop a pass after 5 minutes and
  leave the rest for the next run.
- **Question for the owner:** the defaults (20 webhooks, 10 mirrors, 5-minute pass, 100 page size, 500 repositories),
  and whether REST callers of `find#MergeRequests` must name a repository.

## SEC-GIT-19. Runner tokens never expire; a registered pool may take untrusted runs
- **Status:** partly refuted (already fixed), partly deferred.
- **Refuted part:** runner tokens expire since SEC-GIT-02 (Medium): `git-ci` `runner-token-days` (90; 0 never),
  rotated halfway (`POST /ci/runner/rotate`), `token::runner_token` answers `Expired`; allowed addresses per pool
  (`allowedAddresses`). Code: `crates/moqui-git/src/ci/token.rs` `runner_token`, `ci/registered.rs`; test
  `server::ci_tests` (SEC-GIT-02 block at `ci_tests.rs:2678`); docs `Pipelines.md:350`.
- **Deferred part:** `store#RunnerPool` still accepts `poolKind` `registered` with `trusted` false. Refusing it would
  stop a setup the docs now allow: a registered runner started with `--step-user` runs each step as another user,
  keeps its token file root's, and kills that user's processes after the job (`Pipelines.md:341-348`), which is the
  isolation an untrusted run needs on a kept machine.
- **Proposed fix:** refuse `registered` + `trusted=false` unless the pool says its runners run steps as another user
  (a new `GitRunnerPool.stepUserRequired` flag that the runner reports at registration, and the claim refuses a runner
  without `--step-user`); or at least a warning on `store#RunnerPool`.
- **Question for the owner:** refuse untrusted runs on registered pools outright, or allow them only for runners that
  report `--step-user`?

## SEC-MAIL-06. The "delivered" notice is backscatter with the sender's headers
- **Status:** partly fixed (the header cut), partly deferred (the SPF/DMARC gate); 6710609a2.
- **Fix:** Fixed 2026-11-16: `delivery::delivered_report` returns only the whole header fields that fit in 4 KiB
  (`MAX_RETURNED_HEAD`, `returned_head`), so a notice no longer carries megabytes of the peer's text. Test
  `delivery_tests::text::a_delivered_report_names_each_recipient_and_returns_the_header`.
- **Deferred:** sending the notice only when trusted `Authentication-Results` show `spf=pass` or `dmarc=pass` for the
  envelope sender changes what senders get: a sender whose domain publishes no SPF, or whose mail is forwarded, stops
  getting delivered notices it asked for. Proposed: in `send_delivered_notice`, skip unless `options.authserv_id` is set
  and `report.authentication` has `spf=pass` or `dmarc=pass` (internet mode always writes its own results).
- **Question for the owner:** gate delivered notices on SPF/DMARC pass (at the cost above), or keep them for any
  sender with only the 4 KiB cut and the existing per-address connection limits?
- **Map (Mail):** a delivered notice returns at most 4 KiB of the message's header fields.
- **Test:** failed before (the 1 MB field was returned), passes after.

## SEC-MAIL-07. Internet mode has no cap on messages a session, refused recipients, or stored bytes
- **Status:** partly fixed, partly deferred; 02250ac58.
- **Fix:** Fixed 2026-11-16: in internet mode an unknown recipient's 550 counts as an error (`Session::rcpt`), so
  `MAX_ERRORS` (20) of them close the connection with 421 (`RSET` does not clear the count); a connection brings at
  most `MAX_INTERNET_MESSAGES` (100) messages and `MAX_INTERNET_BYTES` (256 MiB), after which the next `MAIL` is 421
  "connect again" (`Internet.max_messages`, `max_bytes`; `End::TooManyMessages`). Behind a gateway nothing changes.
  Test `smtp::tests::internet_mode_counts_unknown_recipients_and_messages_a_connection`.
- **Deferred:** a per-address-per-hour message/byte cap and a per-account storage quota answering 452 need a quota
  design (where the quota is set, what counts, how a full mailbox is told to its owner).
- **Proposed fix:** `smtp-server` `internet-messages-per-hour` and `internet-bytes-per-hour` per client address (kept
  beside the per-address connection counts in `Shared.per_ip`), and `EmailAccount.quotaBytes` checked in `rcpt` (452
  4.2.2 when the account is over it).
- **Question for the owner:** per-account mailbox quotas (default, where set) and per-address hourly limits.
- **Map (Mail):** internet mode: an unknown recipient counts as an error; 100 messages and 256 MiB a connection.
- **Test:** checked each half with its check turned off: the rcpt half failed at the 421 "Too many errors" assertion,
  the message cap at the 421 "connect again" one; passes after.

## SEC-MAIL-08. A message is dropped when its Message-ID is already in the account
- **Status:** fixed, 6710609a2.
- **Fix:** Fixed 2026-11-16: `delivery::deliver_one` takes a message as one already stored (`Outcome::Duplicate`) only
  when a received message of the account with its Message-ID also has the same envelope sender (its `Return-Path`, the
  first trace field) and the same subject, From address, body and text (`same_message`); another message with a known id
  is stored beside the first. Test `delivery_tests::a_message_is_stored_once_per_account_with_files_rules_and_ecas`.
- **Map (Mail):** a duplicate is the same Message-ID, envelope sender and content; a different message with a known id
  is stored.
- **Test:** failed before (the forged message was answered Duplicate and not stored), passes after; the gateway's
  re-send is still a duplicate.

## SEC-MAIL-65. Reset passwords and verification tokens are kept in clear in EmailMessage.body
- **Status:** fixed, 98b9d160f.
- **Fix:** Fixed 2026-11-16: `reset#Password` (PASSWORD_RESET), `send#AuthcCode` and the sign-in code send
  (SINGLE_USE_CODE, both in `UserServices.xml`) and the registration verification mail (`public/Account.js`) call
  `send#EmailTemplate` with `createEmailMessage: false`, so no `EmailMessage` row keeps the secret. Tests
  `senders_tests::password_reset_mails_a_reset_password_that_changes_the_password`,
  `rest_login_with_an_email_code_sends_it_and_verify_otp_takes_it_once` (no stored body holds the password or code).
- **Behaviour:** these mails leave no row, so a failed send is not retried by the queue (the user asks again) and does
  not show in the mail admin screens.
- **Not done:** rows stored before stay; the registration mail has no test of its own (no test drives
  `Account.js` registration).
- **Map (Mail/Web):** mails that carry a secret (reset password, sign-in code, registration token) are sent without a
  stored copy.
- **Test:** both failed before (the body held the password and the code), pass after.

## Tests and budgets
- No `test/budget` changed; no spec added (one client page test added to `WebrootAssist.page.js`).
- Each new test was checked to fail with its fix taken out (source reverted, tests kept) and to pass with it; the
  SMTP test with each half of the check turned off in turn.
- `cargo lint`: clean. `cargo lint-min`: clean.
- `./moq test-framework` (release package): `cargo test --workspace` FAILED once on
  `moqui-git service::hosting::tests::a_webhook_to_an_internal_address_is_refused_by_default` (an inline test that sent
  to `http://127.0.0.1`, now refused as plain http first; updated in 2c9ca9934); `scripts/moq-test.sh`, `moqui test
  (framework)` (644/644, framework 15.9 s of 21 s), `moqui test demo`, `moqui test-client webroot --offline` (476/476),
  `test-client dev-aide --offline`, `test-client --serve (framework)` (159/159) all passed.
- Since `cargo test --workspace` stops at the first failing crate, it was run again after the fix with
  `--no-fail-fast`: every test binary passed (76 `test result: ok`, none failed).
- `./moq test-client webroot --offline --spec WebrootAssist`: 59/59.

## Commits
- 8c03adf04 SEC-AI-10
- 092541ccd SEC-AI-07, SEC-AI-09
- 49984767c SEC-AI-11, SEC-GIT-09
- e2c5bcd0b SEC-AI-06
- 982c70d82 SEC-GIT-08
- 4fb0e7208 SEC-GIT-16 (and the Git-Hosting doc line of SEC-GIT-09)
- 6710609a2 SEC-MAIL-06 (part), SEC-MAIL-08
- 02250ac58 SEC-MAIL-07 (part)
- 98b9d160f SEC-MAIL-65
- 6d382b5e9 SEC-AI-07 doc (Gateway.md)
- adb7b60a0 SEC-AI-04
- 2c9ca9934 SEC-GIT-16 test follow-up

## New (not fixed)
- `crates/moqui-git/src/ci/runner_http.rs:603` is not rustfmt-clean on master (left as it was).
