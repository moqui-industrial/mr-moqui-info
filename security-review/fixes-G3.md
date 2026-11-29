# G3 fixes: generic data access and stored secrets

Branch `worktree-agent-aed14ede3f66f38dc` (worktree `.claude/worktrees/agent-aed14ede3f66f38dc`), rebased on master
`f2473156d` (the G1 merge) without conflicts; hashes below are after the rebase. Follow-ups after the lead's answers:
`7aa5c142e` (DAT-01 split for screens, AI-08 order), `a1c1aacd9` (DAT-08 job entities). Commits, in order:
`c1f623e33` (RTE-03, TLS-11), `e5057b98e` (DAT-01, AI-08), `c3f114bc1` (DAT-02, DAT-04), `a50e72ace` (RTE-06, DAT-03,
MAIL-04, TLS-05, RTE-14/DAT-09, TLS-07/DAT-05, DAT-08), `c35a6a2b9` (DEV-01), `368c49e5d` (follow-up: business datasets still refuse an encrypted document field through
the new `DocumentInfo::omitted`; the typegen golden d.ts).

## The shared rule
`crates/moqui-entity/src/entity/sensitive.rs`: `generic_access(facade, entity)` gives a `GenericAccess` with `read`
(not restricted, nor a view over one), `write` (also not in the new `SERVICE_WRITTEN_ENTITY_KEYS`), `secret`
(`secret_fields`) and `encrypted` (`encrypted_fields`: every `encrypt="true"` field, and a view's aliases of one).
`GenericAccess::hidden(field)` (password or encrypted), `is_secret(field)`, `conceal(fields)` (password fields dropped,
each encrypted field answered as `<field>IsSet`, a boolean), `drop_hidden(fields)` (both dropped, for a file of
records). New name checks `is_service_written_entity`, `is_generic_write_refused`; script host
`WebUtilities.isGenericWriteRefused` (JS-Globals.md and moqui-host.d.ts updated).
`query_rest.rs`: `RecordGuard` { Full, Answer (REST), File (export), Replica (entity sync) } carried in `RenderCtx`, so
every record of a graph (dependents, master details) is guarded: a related entity that is not `read` is skipped, and the
fields of each record are concealed or dropped. `guarded_master_value`, `guarded_xml_element`, `rest_max_page_size` are
new public functions.

## SEC-RTE-03
- **Status:** fixed, `c1f623e33`.
- **Fix:** `EntityAuditLog` loses `authorize-skip="create"` and is in `sensitive.rs` `SERVICE_WRITTEN_ENTITY_KEYS`: entity
  REST, Service REST entity resources, the Tools record and auto-edit write transitions
  (`WebUtilities.isGenericWriteRefused`), the data grid's save, ETL targets and request loads refuse it; reads stay.
  Test `entity_rest_does_not_write_the_audit_log_or_the_monitor_rows` (moqui-entity), and the classification in
  `sensitive.rs` `entity_names_are_classified_as_java_does`.
- **Confirmed:** the framework's own audit write (`field_rw.rs` `insert_audit`) calls `create#moqui.entity.EntityAuditLog`
  with authorization off (`hooks::call(.., true)`); `term/services.rs` disables authz; `UnitPolicy.js` calls with
  `disableAuthz()`. `admin/Access.js` and `ConfigurationLib.js` call it without, inside the AdminAccessServices /
  configuration services, which are `inheritAuthz="Y"` ALLOW ALL for ALL_USERS (SecurityTypeData.xml:120-124), so the
  entity create is authorized by inheritance. If the full framework run shows an audit write refused, that is where.
- **Map:** Admin / Data: the entity audit log is written only by the framework and its own services; generic REST and
  the generic tools read it and never write it.
- **Test:** failed before the fix (checked by restoring `query_rest.rs` from HEAD: the POST was accepted), passes after.

## SEC-TLS-11
- **Status:** fixed, `c1f623e33`.
- **Fix:** `RecoveryAction`, `RecoveryAdapter`, `RecoveryPolicy`, `RecoveryControl`, `InstanceDrain` and `IngestKey` are
  in `SERVICE_WRITTEN_ENTITY_KEYS` (refused to generic writes, as RTE-03). `recovery/execute.rs` `advance` re-checks a
  Persisted action before each attempt (`refused_by_decision`): its decision must exist, match the action's incident,
  action, target and adapter, and be `Approved` (or `Blocked` for an action that changes nothing, escalation); else the
  action is Failed without running. While the emergency stop is on, an action that changes the system waits.
- **Map:** Monitor: a recovery action runs only on its approved decision; the recovery, drain and ingest-key rows are
  written only by Monitor's services.
- **Test:** `monitor_recovery::recovery_decides_waits_for_approval_acts_through_its_adapters_and_verifies` (moqui-host
  it, embedded Postgres) now writes a forged Persisted action on the AwaitingApproval decision and checks that a
  `run#Recovery` pass fails it and drains nothing. Passes; not run against the old code (the old `advance` attempts any
  Persisted row, so the drain assertion would fail).

## SEC-DAT-01 (and SEC-AI-08)
- **Status:** fixed, `e5057b98e`.
- **Fix:** `search_form_map` skips the fields `GenericAccess::hidden` names (password fields by name or origin, every
  encrypted field) for conditions and for `orderByField` from the input; the caller's `defaults` and `default_order_by`
  still may. One place for entity REST, Service REST, `searchFormMap` and every `search-form-inputs`. Test
  `request_input_takes_no_condition_or_order_on_a_secret_or_encrypted_field` (search_form_tests.rs) and the condition
  check in `entity_resources_answer_encrypted_fields_as_set_and_read_a_page_at_most` (rest_tests.rs).
- **AI-08:** the content fields are not encrypted, so the rule does not cover them: `skip-fields` added on CallList
  (errorText, requestJson, responseJson), ConversationList (title, summary, searchText, systemText, compactionSummary,
  screenStateJson, skillCatalog), RunList (statusReason, resultJson, errorText, capsText), ApprovalList (argumentsJson,
  snapshotJson, recordRefsJson, previewJson, feedback, resultJson). No test of its own (declarative); `skip-fields` does
  not stop an `orderByField` on those fields; it does since `7aa5c142e`.
- **Follow-up `7aa5c142e` (lead's rule):** a password field takes no condition or order from request input anywhere.
  An encrypted field takes no order and no pattern, range or period; an `equals` stays on a screen's or script's own
  find, and is refused on a generic find, `EntityFind::generic_input` (set by entity REST, Service REST entity
  resources, the grid, `searchFormMap`'s new 6th argument `genericInput`, and XmlActions.js for an `entity-find` whose
  `entity-name` is expanded, as Tools Browse AutoFind's `${aen}`). A `skip-fields` field is refused as an `orderByField`
  from the input too (AI-08). So mr-marble FindFinancialAccount's `finAccountCode` equals search works again. Tests
  `request_input_takes_no_condition_or_order_on_a_secret_or_encrypted_field` (search_form_tests) and
  `a_generic_finds_search_form_takes_no_condition_on_an_encrypted_field` (actions_tests; fails with the XmlActions flag
  forced off, checked).
- **Map:** Data: a find by request parameters takes no condition or order on a password or encrypted field.

## SEC-DAT-02
- **Status:** fixed (framework side), `c3f114bc1`.
- **Fix:** `document.rs` `document_info` leaves a `DataDocumentField` on an encrypted or `UserAccount` password field out
  of the document (and so of its view, the feed and the index), with a warning naming it, rather than refusing the whole
  document. Test `a_document_leaves_out_encrypted_fields_and_takes_only_the_listed_functions` (moqui-core
  document_tests.rs).
- **G9:** mr-mantle `MantleDocumentData.xml:55` `identifications:idValue` is now left out with a warning at each build of
  MantleParty; G9 should remove the line. Not edited here.

## SEC-DAT-04
- **Status:** fixed, `c3f114bc1` (its DbViewEntity test landed in `a50e72ace`).
- **Fix:** `derived.rs` `ROW_VIEW_FUNCTIONS` (min, max, sum, avg, count, count-distinct, upper, lower) and
  `check_row_function`: a `DbViewEntityAlias` or `DataDocumentField` `functionName` outside it refuses the view (logged,
  not found) or the document. `crates/moqui-report/src/business.rs` `FUNCTIONS` now is that list. XML-defined views
  keep `view.rs` `check_word` (code, not rows). Tests `a_db_view_alias_takes_only_the_listed_functions` (moqui-entity
  tests.rs) and the document test above.

## SEC-DAT-03 and SEC-MAIL-04
- **Status:** fixed (secrets), `a50e72ace`; the `email/servers` limit goes to G8 (lead).
- **Fix:** entity REST (`find_rest`, `RecordGuard::Answer`) and Service REST `find_entity` (plain rows through
  `GenericAccess::conceal`, masters through `guarded_master_value`) answer no encrypted field: `<field>IsSet` (true or
  false) instead. Tests `generic_reads_leave_out_restricted_related_rows_and_answer_encrypted_fields_as_set`
  (moqui-entity), `entity_resources_answer_encrypted_fields_as_set_and_read_a_page_at_most` (moqui-core rest_tests).
- **Map:** Data, Administrator row: no REST result holds an encrypted field's value; an administrator reads whether it
  is set (`<field>IsSet`).

## SEC-RTE-06
- **Status:** fixed, `a50e72ace`.
- **Fix:** `query_rest.rs` `push_related` skips a related entity that `generic_access(..).read` refuses (UserLoginKey,
  UserAuthcFactor, UserPasswordHistory below UserAccount), for dependents and masters, and each nested record is
  concealed as the top one. Test: the dependents part of `generic_reads_leave_out_...`.

## SEC-TLS-05
- **Status:** fixed, `a50e72ace`.
- **Fix:** `EntityDataWriter` without `full(true)` skips the restricted entities (one message naming them) and writes no
  password or encrypted field (XML, JSON, CSV, and in dependents and masters, `RecordGuard::File`). The script host's
  `makeDataWriter` sets `full` when the user holds the sealed `ADMIN_BACKUP_DOWNLOAD` (the backup archive permission).
  `AutoEditMaster` `export` checks `WebUtilities.isRestrictedGenericEntity(aen)` as `update` does. Tests: the data
  writer part of `generic_reads_leave_out_...`; `EntityExport.spec.js` "a record export refuses a restricted entity ...".
- **Note for the lead:** in the seed `ADMIN` holds `ADMIN_BACKUP_DOWNLOAD`, so an ADMIN's Tools Export and Snapshots are
  still whole; the change matters where Tools is granted without it (and for Dev AIDE, whose writer is never full). A
  snapshot taken without the permission does not restore secrets.

## SEC-RTE-14 and SEC-DAT-09
- **Status:** fixed for Service REST, `a50e72ace`; screens' page size deferred (lead).
- **Fix:** `find_entity` drops `pageNoLimit` from the request and caps a page at `rest-max-page-size`
  (`query_rest::rest_max_page_size`), with 100 when no page is asked for. Test: the 120-row part of
  `entity_resources_answer_encrypted_fields_as_set_and_read_a_page_at_most`.

## SEC-TLS-07 and SEC-DAT-05
- **Status:** fixed, `a50e72ace`.
- **Fix:** `export#EntityDataSnapshot` refuses a `baseFilename` that fails `WebUtilities.isSafeSinglePathSegment`.
  Test: `EntityExport.spec.js` "a record export refuses a restricted entity, and a snapshot name with a path is refused".

## SEC-DAT-08
- **Status:** fixed, `a50e72ace`.
- **Fix:** `get#EntitySyncData` skips a restricted entity (logged), writes records with `RecordGuard::Replica` (no
  password field, no restricted related records; encrypted fields stay, a replica needs them) and caps
  `recordThreshold` at 10,000. `put#EntitySyncData` loads with the new `LoadOptions::refuse_password_fields`, so a
  `UserAccount` record that sets a password field is refused; it already refused the restricted and (now) the
  service-written entities. Test `entity_sync_data_keeps_login_keys_and_password_hashes_from_a_partner` (moqui-core
  system_sync tests).
- **Follow-up `a1c1aacd9`:** `put#EntitySyncData` refuses `moqui.service.job.*` (new `LoadOptions::refused_packages`,
  set only there). Status now fixed.

## SEC-DEV-01
- **Status:** fixed, `c35a6a2b9`.
- **Fix:** dev-aide `export#Records` (`entities.rs` `export_refused`) refuses a restricted entity for everyone, and a
  `moqui.security` entity, `DevAideCredential`, `DevAideServer`, `DevAideTaskSource` or any entity with an encrypted
  field below the full tier with `ADMIN`; its writer is never full, so the text holds no password or encrypted field.
  Test `EntityModeler.spec.js` "Export refuses credential entities below ADMIN and never writes a password field".
- **Not changed:** `try#Snippet` at the extend tier reads the same rows; it is code execution by design.

## New (found, not fixed)
- The host-config entities of SEC-TLS-02 (`InstanceImage` and the others) were refused to the generic tools but not to
  entity REST or Service REST writes (their write checks listed identity, audit and secret-config only). They are now,
  by the shared `is_generic_write_refused`; say so in the TLS-02 line if wanted.

## Lead's decisions
- `email/servers`: GET methods stay; the "servers no account owns" limit goes to G8.
- DAT-09 for screens: deferred, no `pageSize` cap in `search_form_map`.

## Tests run
- After the rebase and follow-ups: `./moq test-framework` exit 0 (cargo test --workspace, moq-test.sh, every spec suite
  pass: 628, 11, 475, 49 and 158 features).
- `./moq test-framework`: specs all pass after the follow-up (the one spec failure, BusinessDatasets "an encrypted
  field", came from DAT-02 and is fixed in `368c49e5d`; rerun passes). Its `cargo test --workspace` stopped at the
  typegen golden file (fixed); the crates after it were then run with `--no-fail-fast`: all pass except
  `moqui-host` it `xmpp::xmpp_clients_sign_in_chat_with_the_web_page_the_archive_upload_publish_and_resume` (failed
  twice on the pre-rebase branch; after the rebase it passes on master `f2473156d` and four times on the branch, so
  not this group's change; most likely timing under the parallel builds then running) and `edge_cluster::a_local_node_links...` (a port in use; passes alone).
- `cargo test -p moqui-entity` (all, 385 passed), moqui-core lib tests of service::rest, system_sync, entity:: and
  document_tests, `monitor_recovery` (moqui-host it, embedded Postgres): pass.
- `./moq test tools --spec EntityExport`, `./moq test dev-aide --spec EntityModeler`: pass.
- Failing before the fix: checked for the RTE-03 REST test (query_rest.rs restored from HEAD: failed). The others assert
  output the old code produced (a decrypted value, a nested UserLoginKey, a hash-prefix condition, a 120-row list, a
  file outside runtime/db/snapshot, a drained instance) and were not run against it.

## Test budget
No budget raised.
