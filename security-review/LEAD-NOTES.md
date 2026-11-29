# Lead notes: Medium fixes (2026-11-16)

## Merged / committed
- G1 merged to master (merge commit after 72ecbaac5).
- G9 committed in place: mr-moqui 32883593b (podman), c61c87d7d (demo); mr-mantle, mr-boss, mr-pass, mr-marble commits per fixes-G9.md.

## Follow-ups to assign
- SEC-BAP-02 encryption of BankAccount.accountNumber: needs the test runner (crates/moqui-host/src/test_cmd/fixture.rs) to carry entity_ds_crypt_pass with the snapshot; then re-apply the entity + migration parts of mr-mantle 6095dc6e. (Rust: G4 or G7; app part: a final app follow-up agent.)
- SEC-MAIL-63-like: mr-marble OrderDetail.xml:156, ShipmentDetail.xml:141, EditInvoice.xml:83 EmailMessage view transitions serve any body by id, unsandboxed (new, from G9). App follow-up.
- get#PartyPaymentMethodInfoList returns full card/bank numbers (new, from G9; BAP-04 rest). App follow-up.
- email/servers: limit to servers no account owns (G8).
- password/@email-require-change is inert after G1: keep in conf/xsd, document as unused.
- Administrative bundles' delegablePermissionId (ADM-06 data in mr-boss): app follow-up if G2 notes it.

## Questions for the user (collect for the end)
- PSS-61: stop attaching an unverified event address to an existing directory party?
- BAP-08: what permission NACHA generation should require.
- DEV-06: demo keeps report-dataset, report-delivery, owner-change grants?
- G1: lock window now also refuses password change with old/reset password (behavior change).
- G3: exports/snapshots without ADMIN_BACKUP_DOWNLOAD carry no secrets.
- G9/BOS-02: exchange rates, shared costing rows, new-org setup now need ADMIN or ACCOUNTING_ALL_ORGANIZATIONS.

## Test notes
- G1: framework spec budget 33.7s vs 21s on a debug build; re-check on release after merges.
- G9: test-apps 2 failures (mr-boss Code, mr-pass SubmitForm) pass alone; check on master full run.

## Progress
- G3 merged to master (4e02dbaf5). Its test-framework passed clean on the rebased branch.
- Wave 2: G2 and G4 running in worktrees. G4 also carries the test-runner crypt-pass fix for SEC-BAP-02.
- Master verification (release `./moq test-framework` + `./moq test-apps`) deferred until after wave 2 merges, to keep no more than two builds at once.
- G2 merged (brings origin's #201 docs commit 3ee4c1ae3 along; worktrees branch from origin/master). G5 launched (told to merge local master first).

## More follow-ups (from G2)
- mr-boss data: administrative bundles get delegablePermissionId (ADM-06).
- mr-boss Commons/Settings/Account.xml text: "A token signs a script or an app in to the REST API" -> tokens are git-only now.
- SmithyGit.js accepts SSO-only accounts signed in within 15 min; framework requires 5 min now (check).
- New: update#UserAccount lets a session change its own emailAddress / externalUserId with no recent sign-in.
- New: mr-marble Account page refers to a missing verify#UserAuthcFactorTotp service.
- Question for user: access tokens are now git-only (REST callers need a device key or app password) — confirm. RecentAuth also for an admin acting on another account?
- G5 merged. Disk filled to 0 during wave 2/3 builds (one file truncated in G5, restored). Deleted target/ of merged worktrees G1, G2, G3, G5 (~170 GB).
- G5 did not run the whole test-framework: run on master.

## From G5
- Deferred SCR-07: ec.service.rest() default-deny on production needs an .allowInternal() opt-in (ProxyServlet.js proxyTo, InstanceServices Docker calls).
- Deferred TLS-08 second half: fetch connects to the checked address (moqui-git API or curloptResolve) — G6.
- Deferred MAIL-66 downgrade half (require-TLS / DANE / TLS-RPT): product decision.
- Questions for user / announce: production rows with empty allowPrivateNetwork now deny (local postfix etc. need Y); recovery adapters need recovery_ properties or a conf list; clients that deny internal addresses now ignore env proxies (link previews, web push, A2A, remote agents).
- G4 merged. Master run: target/sec-runs/test-framework-1.log, test-apps-1.log.

## From G4
- RTE-02 partly: only the "names the template reads" part deferred (needs design).
- Behavior: InstanceImage.authTokenCmd now names a conf token-command entry, not a command line (release note).
- SCR-06: expression-field writes need DATABASE_ADMIN (not GROOVY_SHELL_WEB).
- Question: pass_client_secret still readable via System.getProperty (mr-pass Transport.js sends it as a header).
- New: mr-marble EditScheduledFind.xml update#ScreenScheduled in-map="context" (any field of own scheduled find). App follow-up.
- New/decision: other InstanceServices Docker calls default to plain http :2375 to any host.
- SEC-BAP-02: test-runner crypt pass fixed (8ab816bb4); re-apply mr-mantle 6095dc6e entity+migration (delete runtime/save/test-* first).
- Integration fixer (fixes-INT.md): master test-framework all pass; test-apps 4728/4729 (Code interference from SmithyGithubImport, given to G10). Tests now mark loopback fixtures allowPrivateNetwork=Y (instance_purpose defaults to production). xmpp archive test is a pre-existing flake (8/36 on 72ecbaac5).
- Checked: the qvt client requests /actions only for static components (WebrootVue.qvt.js staticComponent), consistent with G4's RTE-02 rule.
- Running: G6 (worktree), G7 (worktree), G10 app follow-ups (main tree, items 1-10 in its prompt). G8 after G6.
- G6 merged (its own base predated INT; the host it failures it saw are the INT-fixed ones). G8 launched. G10 got items 11-12 (mr-boss export path text, export#Drive targetLocation).

## From G6
- Deferred TLS-08 second half (gix resolves itself; proposal in fixes-G6.md).
- Question: export#Drive of a read-only git-db drive now needs delete right (via export#GitRepository) — view/update instead?
- pack-threads default 2 (slows gc repack too). New git-server settings: fetch-max-lines, fetch-max-request-bytes, blob-max-bytes, commit-max-diff-files, log-max-commits, max-delta-depth, review-max-object-size, review-max-delta-depth.
- New: SSH upload-pack whole conversation held to 64 MiB.
- Clippy: lints from master stop clippy (sensitive.rs:358, scrape.rs:558/714, tui.rs:216) — fix before the end.
- G10 done (fixes-G10.md): items 1-12 committed in place. test-apps 4734/4735 (mr-pass SubmitForm throttle interference, passes alone).
- Note: G10's test against the old export#Drive code wrote ../conf/files-export.zip outside the repo (<moquiwork>/conf); the agent removed the files and the conf dir it said the write created. Tell the user.

## From G10 (decisions)
- Item 3: full payment numbers to owner or CARD_NUMBER_EDIT or PAYMENT_EDIT (ADMIN lacks PAYMENT_EDIT). One permission instead?
- Item 5: BOSS_ADMIN_READ/AUDIT bundles included; sub-area admin bundles left out. On demo nobody can assign these (ADMIN_ACCESS_MANAGE ended).
- Map edits: Apps-PASS-Forum-Smithy.md:43 (5 min; token scope stale), Files.md:79,111 (drive-export), Recent-Auth.md (own email, SSO link).
- G8 merged. mr-boss Comms.xml chat-target line added (uncommitted until the final run). Records writer agent started (all but G7).

## From G8
- mr-boss ChatterServices.search#Users is not covered by chat-target (new).
- SEC-MAIL-04 PATCH email/servers/{id} still ADMIN entity update and does not refuse account-owned servers (deferred).
- SEC-COM-19 deferred (XMPP per-sender rate / block-list design).
- Behavior: room members can no longer approve tool/add-on writes (only requester); Vue SFC canvas path asks twice (own confirm + server's held-write dialog) — consider removing the SFC's own confirm.
- email/servers GET answer shape now {emailServerList}/{emailServer}.
- G7 merged. mr-mantle PassApi max-upload="11m" (uncommitted until the final run). Final master run: target/sec-runs/test-framework-3.log, test-apps-3.log.

## From G7
- SEC-COM-26 deferred (per-connection auth state in rsipstack).
- New: stun-proto keeps a TURN nonce per client address forever (forged UDP sources) — needs the fork or periodic rebuilds.
- Behavior: git over SSH by app password refused; anonymous upload >10 MiB outside /s/ gets 413; forged SIP nonce gets 401 not counted 403.
- Clippy lints on master to fix: sensitive.rs:358, scrape.rs:558/714, tui.rs:216 (plus pre-existing tui NavigationReply, screen_lint_tests.rs:401).
- Final: records c1668199e + b901af870; final master run test-framework-3 all pass; test-apps-3 4734/4735 (SubmitForm, fixed in mr-pass 1af6762, passes). Components committed: mr-boss 2f9cbd71 (chat-target), mr-mantle bd73b6ef (PassApi max-upload), mr-pass 1af6762. cargo lint clean (f7ebcb146). Nothing pushed.

## User decisions on the nine open questions (2026-11-16)
1. PSS-61: an unverified event address gets a new party; linked to the existing party only after the address is confirmed.
2. BAP-08: generate#NachaFile needs the payment-run approval authority, for direct callers too.
3. Payment numbers: one new permission PAYMENT_NUMBER_VIEW (seeded on ADMIN and the accounting groups) replaces CARD_NUMBER_EDIT/PAYMENT_EDIT for whole numbers.
4. DEV-06: demo ends the three owner changes (DRIVE_/EMAIL_ACCOUNT_/REPORT_OWNER_CHANGE); keeps REPORT_DATASETS_ADMIN and REPORT_DELIVERY_ADMIN.
5. Demo admin bundles not assignable: acceptable.
6. RecentAuth also for every admin action on another account (password, factors, keys, login-as).
7. export#Drive of a read-only git drive: view right.
8. pass_client_secret: RestClient option that has the host attach the header, only to the configured PASS URL; property then is-secret.
9. MAIL-66: conf require-TLS domain list (or all) for MX delivery, no clear-text fallback for those; opportunistic default kept.

- 2026-11-16: stun-proto nonce table: fixed in moqui/stun-proto main 051ca03 (pinned by [patch.crates-io]); details kept out of
  mr-moqui public text and in moqui-private/findings-mr/2026-11-stun-proto-nonce-table.md until upstream disclosure.
