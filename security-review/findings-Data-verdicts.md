# Data writer's verdicts on slice-12's C list (returned in its reply; saved here by the lead)

### REST entity reads return stored credentials decrypted
- Source: slice-12 C3
- Severity: Medium
- Verdict: confirmed
- Re-check: Confirmed for Service REST, likely for Entity REST (which groups hold entity view on entities with encrypted fields was not traced). Read `run_entity`, `find_entity`, the `sensitive.rs` lists and `query_rest.rs` `rest`: neither REST path uses `field.encrypt`; only the five `UserAccount` password fields are stripped. `SecurityRest.spec.js:337-346` shows a non-ADMIN fixture with the `MOQUI_API` grant listing `/rest/s1/moqui/email/servers`. The public demo keeps `ADMIN` view on `/moqui`.

### A find by request parameters takes conditions and order on password-hash and encrypted fields
- Source: slice-12 C1
- Severity: Medium
- Verdict: confirmed
- Re-check: The mechanism is confirmed: no field filter in `search_form.rs`, `sensitive.rs` or the REST callers, which pass an empty skip list; `grid.rs` `hidden_value` is the one caller that refuses. On an encrypted field `equals` confirms a guessed value; a `begins` pattern is sealed whole and is no prefix test. Who other than `ADMIN` holds view on a `UserAccount` entity or view was not traced.

### An encrypted field in a data document is decrypted into the document and the search feed
- Source: slice-12 C2
- Severity: Medium
- Verdict: likely
- Re-check: `crates/moqui-report/src/business.rs:790-820` refuses an encrypted field for a report dataset only; nothing does so for a document or the feed. The index write in `crates/moqui-core/src/search/` and who may query the index were not read.

### A view alias function from a database row may be any one-word SQL function
- Source: slice-12 C4
- Severity: Medium
- Verdict: likely
- Re-check: The Dashboards dataset path is refuted (`business.rs:889-892` accepts only its `FUNCTIONS` list). The Tools Data Views and Data Documents paths stand: no allow list in `derived.rs`, `document.rs` or `model/view.rs`. Who is authorized for those Tools screens, and whether Postgres runs a non-aggregate function there, were not tested.

### export#EntityDataSnapshot writes to a path built from an unchecked baseFilename
- Source: slice-12 C5
- Severity: Low
- Verdict: confirmed
- Re-check: Read the whole service and the four other snapshot transitions (import, download, upload and delete check `isSafeSinglePathSegment`); the export has no check. The job parameter layer was not read.

### Files with secrets are created with the process umask
- Source: slice-12 C6
- Severity: Low
- Verdict: confirmed
- Re-check: `ls -la` on this machine: `runtime/db/embedded/pgpass` and `runtime/log/moqui.log` are `-rw-rw-r--`, the data directory `drwx------`, `.env` `-rw-------`. The socket is inside the `0700` data directory, so the password alone opens nothing on Unix. `backup.rs:193-197` sets `0600` only after a dump ends.

### The fallback socket directory under the temp directory is accepted when it already exists
- Source: slice-12 C7
- Severity: Low
- Verdict: likely
- Re-check: The code lines hold; Postgres's behaviour with a directory it does not own was not tested.

### get#EntitySyncData reads any entity; put#EntitySyncData takes UserAccount and job rows
- Source: slice-12 C8
- Severity: Low
- Verdict: likely
- Re-check: `entity_sync.rs:274-275` finds with no restricted-entity check; whether the loader's writes run under the caller's own entity authorization for a partner that is not `ADMIN` was not traced.

### No upper bound on pageSize
- Source: slice-12 C9
- Severity: Low
- Verdict: confirmed
- Re-check: Confirmed for Service REST (`rest.rs:731-735`); a cap in the form-list renderer was not read. Entity REST caps the page.

### Stored text that is not ciphertext is read as a valid value
- Source: slice-12 C10
- Severity: Low
- Verdict: confirmed
- Re-check: `field_rw.rs:191-192`; no conf switch around it. The map states it in the tamper row and in Known gaps.

### Row filters are skipped when applyCond is false or the set has allowMissingAlias
- Source: slice-12 C11
- Severity: Low
- Verdict: confirmed
- Re-check: Confirmed in `crates/moqui-core/src/user/filter.rs`. One more case: a filter matches only a direct member of a view (`filter.rs:283-290`), so a view over a view of the filtered entity is not filtered and raises no missing-alias error. Which Party views lack the `privateOwnerUserId` alias, and how `activeOrgId` is set, were not traced.

### Regulated identifiers stored in clear
- Source: slice-12 C12
- Severity: Info
- Verdict: confirmed
- Re-check: `BankAccount.accountNumber` and `.routingNumber` and the other fields named are plain `text-medium` fields in the entity definitions.

### The advisory check covers one target and the default features
- Source: slice-12 C13
- Severity: Info
- Verdict: not confirmed
- Re-check: `deny.toml` was not read again in the second check.
