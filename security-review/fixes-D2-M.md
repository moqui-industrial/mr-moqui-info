# Batch 2, agent M (mail): SEC-MAIL-06, SEC-MAIL-07

Branch `worktree-agent-a82f8156c0d5c016b`, from master 7d6b5ef79.

## SEC-MAIL-06. Delivered notices only after SPF or aligned DMARC
- **Status:** fixed, 451c9d781.
- **Fix:** Fixed 2026-11-17: `delivery::send_delivered_notice` sends a "delivered" DSN only when
  `notice_authenticated` holds: `smtp_authserv_id` is set (so the kept `Authentication-Results` are only this server's
  or its gateway's) and they show `spf=pass`, or `dmarc=pass` whose `header.from` is aligned with the envelope sender's
  domain (`relaxed_aligned`: the same domain or one a subdomain of the other); comments in a result are not read as
  properties (`first_entry`, `without_comments`). Tests
  `delivery_tests::a_delivered_report_goes_to_the_sender_for_notify_success`,
  `delivery_tests::text::a_delivered_notice_needs_an_authenticated_sender`.
- **Behaviour:** a sender with no SPF, or whose mail is forwarded (SPF fails, DKIM-only DMARC pass with a header From
  of another domain), gets no delivered notice; a node with no authserv-id sends none (behind a gateway set
  `smtp_authserv_id`; internet mode always has one). A notice not sent is logged at info.
- **Design note:** relaxed alignment is done without DNS: sibling subdomains under one organizational domain
  (`a.example.com` / `b.example.com`) are not counted aligned (no public suffix walk at notice time), so it errs
  toward no notice. `spf=pass` is taken from the first trusted `spf` result as the plan says (mail-auth checks the
  MAIL FROM for a non-empty one; a gateway's result is trusted as written).
- **Map (Mail):** updated `docs/security/Attack-Surface-Mail.md` ("Mail sent because a message arrived", item 1).
- **Test:** failed before (with the gate turned off the case loop failed at `spf=fail; dmarc=pass
  header.from=bank.example`: 4 notices, 3 expected), passes after.

## SEC-MAIL-07 (part 1). Hourly limits per client address and per sender
- **Status:** fixed, bd52bf5de.
- **Fix:** Fixed 2026-11-17: in internet mode the listener keeps the last hour of stored mail (`Hourly`, minute
  steps) per client address (`PerIp.hour`, by `limit_key`, IPv6 /64) and per envelope sender (`Shared.per_sender`,
  lower case; the null reverse path only by address). A `MAIL` that with one more message and its `SIZE` would pass
  `smtp-server` `internet-messages-per-hour` (1000) or `internet-bytes-per-hour` (1073741824) on either key is
  answered `451 4.7.1` (`hourly_refusal`); a stored message is charged once whatever its recipients
  (`charge_hourly` in `finish_message`). Tests
  `smtp::tests::internet_mode_limits_the_mail_of_an_hour_by_address_and_by_sender`,
  `smtp::tests::an_hourly_window_forgets_mail_older_than_an_hour`.
- **Behaviour:** none behind a gateway. In internet mode a busy legitimate sender past 1000 messages or 1 GiB an hour
  waits (451). The 451 is not an error count.
- **Design notes:** the window is bucketed by minute (at most 61 entries per key) instead of one entry per message, so
  memory per key is bounded whatever the traffic; the window is therefore an hour to within a minute. The sender map
  is swept, like the address map, once it passes 10,000 entries; an entry is only made when a message is stored. A
  bounce (empty MAIL FROM) is not counted per sender, else all bounces from everywhere would share one key.
- **Conf:** `internet-messages-per-hour`, `internet-bytes-per-hour` on `smtp-server` (MoquiDefaultConf.xml element and
  comment, moqui-conf-3.xsd), Mail-Inbound.md ("Mail in"), Run-Deploy.md (`smtp_internet` row). The edge example confs
  were left on the defaults.
- **Map (Mail):** "Listener limits" updated.
- **Test:** failed before (check turned off: the third MAIL was `250`, expected `451 4.7.1`), passes after.

## SEC-MAIL-07 (part 2). Mailbox quota
- **Status:** fixed, d8e340b0e.
- **Fix:** Fixed 2026-11-17: `EmailAccount.quotaBytes` (empty: `email-client` `mailbox-quota`, 10737418240) is held
  against the sum of the account's `EmailMessage.messageSize` (view `EmailAccountBytes`) by `delivery::over_quota`; an
  account at or over it answers `RcptAnswer::OverQuota`, `452 4.2.2 Mailbox full` (not an error count), in
  `FactoryBackend::recipient` and for the server's own accounts in `SplitBackend` (`own_account_answer`), and
  `deliver_one` holds its message with a temporary error (451; an edge-queued item is retried). A warning names the
  account the first time it is found over (again after it has been under). Tests
  `delivery_tests::a_full_account_takes_no_more_mail_until_it_has_room`,
  `smtp::tests::a_recipient_over_its_quota_is_answered_452_and_not_counted_an_error`, it
  `smtp::the_smtp_listener_stores_gateway_mail_for_hosted_and_shared_accounts`,
  `edge_allinone::mail_to_recipients_on_both_sides_is_delivered_once_to_each`.
- **Behaviour:** a hosted or shared account past 10 GiB (or its quotaBytes) stops taking mail from the listener; the
  sender's MTA keeps it and retries. The quota applies only to the listener's delivery (not to IMAP/POP sync or the
  user's own drafts and sent copies, which still count toward the size).
- **Left for later (owner):** telling the account's owner (a user notification) is not done; only the log warning.
  The "warned once" set is process memory (a restart warns again). No UI sets `quotaBytes` yet (entity field only;
  `create#EmailAccount`/`update#EmailAccount` do not take it).
- **Cost:** `over_quota` runs a SUM over the account's messages at each RCPT and each delivery (index
  `EMAIL_MSG_ACCT_FLDR` leads with `emailAccountId`); fine for normal mailboxes, worth a cached counter if mailboxes
  of hundreds of thousands of messages are expected.
- **Edge node:** on an edge node (QueueBackend) the paired node's quota is not known (not in the replicated set
  `mailRecipients`), so RCPT is not refused there; the local node's `deliver_one` holds the item, which the queue
  retries until `queue-max-attempts`/retention, then fails it. Replicating the over-quota state would be a later
  change.
- **Conf/docs:** `mailbox-quota` on `email-client` (MoquiDefaultConf.xml element and comment, moqui-conf-3.xsd),
  BasicEntities.xml, Mail-Inbound.md ("Mailbox quota" and the settings table).
- **Map (Mail):** "Listener limits" updated (quota sentence).
- **Test:** each failed before with its check taken out: the delivery test (deliver stored the message), the it smtp
  test (`250`, expected `452 4.2.2`), the all-in-one test (`250`), and pass after.

## Tests, lint, budgets
- No `test/budget` changed; no spec added. New Rust tests are unit tests (well under a second) plus a few lines in two
  existing integration tests.
- `cargo lint`: clean (final state); `cargo clippy -p moqui-mail -p moqui-host --all-targets -D warnings` clean at
  each of the three commits.
- `cargo test -p moqui-mail --lib delivery`: 18 passed. `cargo test -p moqui-host --lib smtp`: 24 passed. it
  `smtp::` 2 passed, `edge_allinone::mail_to_recipients_on_both_sides_is_delivered_once_to_each` passed.
- `./moq test-framework` (once, on d8e340b0e): all seven suites passed, no flakes: `cargo test --workspace` (76
  `test result: ok`), `scripts/moq-test.sh`, `moqui test (framework)` 655/655 in 122 specs, `moqui test demo` 12/12,
  `test-client webroot --offline` 479/479, `test-client dev-aide --offline` 49/49, `test-client --serve (framework)`
  162/162; budgets within (framework 4.1 s of 6 s, basic-comms 8.3 s of 9 s, example 4.6 s of 7 s).

## New (not fixed)
- none.
