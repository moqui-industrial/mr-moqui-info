# Slice 12: the data layer

Paths are relative to `<mr-moqui>`. Tree at commit `a8565206c`.

## Read

Read whole: `crates/moqui-entity/src/entity/crypto.rs`, `search_form.rs`, `sensitive.rs`, `data_writer.rs`,
`derived.rs`; `crates/moqui-core/src/user/filter.rs`; `crates/moqui-core/src/entity_hooks.rs`;
`crates/moqui-db/src/sql/ident.rs`; `deny.toml`;
`runtime/components/base/framework/service/org/moqui/impl/EntityServices.xml` (snapshot, rewrite, feed parts);
`runtime/components/base/tools/screen/Tools/Data/Snapshots.xml` (transitions).

Read in part (the lines cited below, and their surroundings): `field_rw.rs` 1-650, `find.rs` (authorization, filters,
cache lookup, decrypt points), `facade.rs` 455-520, `value.rs` 1960-2030, `query_rest.rs` (`rest`, `find_rest`,
`list_find`, `PreparedView`, `xml_element`), `crates/moqui-db/src/sql/condition.rs` (types, `OrderBy::parse`,
`order_by`, `Column::plain`), `sql/statement.rs` (`entity_column`), `sql/view.rs` (`function_prefix`),
`crates/moqui-drivers/src/embedded.rs` (settings, socket directory, `pgpass`, tools), `backup.rs` (outline, `dump_one`,
`run_bounded`), `pgwire.rs` (`authenticate`), `pg_tls.rs` (outline), `mysql.rs` (`ssl_opts`),
`crates/moqui-entity/src/entity/datasource.rs` (`tls_wanted`, `tls_verify`),
`crates/moqui-core/src/context/factory.rs` (secret generator, `log_property`, `is_secret`),
`crates/moqui-lib/src/env.rs` (`update_dotenv_file`), `crates/moqui-core/src/context/conf_reload/view.rs` (masking),
`crates/moqui-core/src/telemetry/mod.rs` (`redact_text`, `sensitive_key`), `telemetry/sdk.rs` (`error_message`),
`crates/moqui-entity/src/entity/exec.rs` (`redact_sql`), `crates/moqui-tools/src/grid.rs` (header, masking
functions, line 1093), `crates/moqui-core/src/service/tools.rs` 780-880, `crates/moqui-core/src/service/rest.rs`
640-760, `crates/moqui-core/src/service/system_sync/entity_sync.rs` (`put_data`, `get_data`, `call_remote`),
`crates/moqui-core/src/edge/replica.rs` (header, `note_write`, `fields_json`, `read_changes`),
`crates/moqui-core/src/cluster/mod.rs` (`note_write`, `invalidation_body`),
`crates/moqui-core/src/script/host/tools.rs` (`write_data`), `script/host/entities.rs` (`searchFormInputs`),
`crates/moqui-entity/src/entity/load_feed/loader.rs` 440-470, `load_feed/zip.rs` (constants), the entity XML files for
the counts, `BossSetupData.xml` 2150-2186, `MantleSetupData.xml` 420-560, `MantleDocumentData.xml` 31-56 and 376-392,
`moqui.rest.xml` 98-200. One vendored file outside the repository was read for one fact:
`~/.cargo/registry/.../postgresql_embedded-0.22.0/src/postgresql.rs` 248-275. File modes were read with `ls` in the
local `runtime/`.

Not reached: `cache.rs` and `cache/` (only the two lines that seal or decrypt), `transaction/`, `meta.rs`, `schema.rs`,
`dbresource.rs`, `document.rs` beyond three places, `load_feed/` parsers (`xml.rs`, `json.rs`, `csv.rs`, `feed.rs`,
`pull.rs`, `check.rs`), `crates/moqui-db/src/dialect.rs` and `sql/view.rs` beyond the function check,
`crates/moqui-drivers/src/postgres.rs`, `mysql.rs` beyond TLS, `statement_lru.rs`, `sim.rs`,
`crates/moqui-core/src/search/` (every file: who may query, what `index#DataDocuments` writes),
`crates/moqui-core/src/telemetry/` beyond the redaction functions, `crates/moqui-host/src/logging.rs` beyond the header
and the file opens, `grid.rs` beyond the masking, the SQL runner (`info::run_sql`), `Cargo.lock` (advisory state not
checked; `cargo` not run).

## A. Missing from the map

### A1. Row filters (`EntityFilterSet`): when one applies and when it does not  [USER]
Draft: A find adds `EntityFilter` conditions only when all of these hold: an execution context is entered, the entity
name does not start with `moqui.`, authorization is not disabled on the context, `AT_ENTITY` authorization is enabled,
and the artifact frame on top of the stack was authorized by an `ArtifactAuthz` record that has `ArtifactAuthzFilter`
rows (`crates/moqui-core/src/user/filter.rs`). A find with authorization disabled, a find of a `moqui.*` entity, and a
find authorized by no record get no filter. A filter set whose `applyCond` (on `ArtifactAuthzFilter` or on
`EntityFilterSet`) evaluates false is skipped: that is fail open. An error while evaluating an `applyCond` or a
`filterMap` adds `1 = 0`: that is fail closed. A filter on a member entity of a view applies through the view's aliases
of the filtered field; with no such alias the find gets `1 = 0`, unless the set has `allowMissingAlias="Y"`, and then
that field's condition is left out. A null value in a `filterMap` renders `IS NULL`, and an empty list renders `1 = 0`.
Filters apply to finds only (list, one, count, iterator); an update or delete by primary key is not filtered. A cached
find is not read from the entity cache while a filter may apply. `COMMERCE_STORE`
(`applyCond="ec.user.context.commerceStoreIds != null"`, `allowMissingAlias="Y"`) and `MANTLE_ACTIVE_ORG`
(`applyCond="activeOrgId"`, `allowMissingAlias="Y"`) are skipped while their user-context value is unset;
`MANTLE_USER_ORG` has no `applyCond`.
Evidence: `crates/moqui-core/src/user/filter.rs:74-78` `context_entered() && !entity_name.starts_with("moqui.") && !ExecutionContext::with_current(|ctx| ctx.authz_disabled()).unwrap_or(true) && authz_enabled_for("AT_ENTITY")`
Evidence: `filter.rs:146-151` `let Some(authz_id) = ExecutionContext::with_current(|ec| ec.top_authz_info()).flatten().and_then(|info| info.aacv)... else { return Ok(Vec::new()); }`
Evidence: `filter.rs:155` `if !condition_passes(&set.authz_apply_cond)? || !condition_passes(&set.set_apply_cond)? { continue; }`
Evidence: `filter.rs:89-90` `tracing::error!(... "entity filter failed closed on {}: {err}" ...); combine(condition, vec![false_constraint()])`
Evidence: `filter.rs:376-381` `if allow_missing { continue; } return Err(... "authorized data filter is missing an alias for {field} on {}" ...)`
Evidence: `crates/moqui-entity/src/entity/find.rs:454` `if authorization_filters() && (crate::hooks::get().entity_filters_apply)(&self.entity_name) { return Ok(None); }` (cache bypass); `find.rs:473-475` the `AT_ENTITY` frame is pushed, then `self.combined()`.
Evidence: `runtime/components/addon/mr-boss/data/BossSetupData.xml:2160-2161` `entityFilterSetId="COMMERCE_STORE" ... allowMissingAlias="Y" applyCond="ec.user.context.commerceStoreIds != null"`; `runtime/components/addon/mr-mantle/data/MantleSetupData.xml:491` `entityFilterSetId="MANTLE_ACTIVE_ORG" ... applyCond="activeOrgId" allowMissingAlias="Y"`
Goes in: a new "Entity authorization and row filters" paragraph beside the REST entity paragraph (old line 624), or the authorization section.

### A2. Entity find from request parameters (`search_form_map`)  [USER]
Draft: `EntityFind::search_form_map` (`crates/moqui-entity/src/entity/search_form.rs`) turns a parameter map into
conditions, order and paging. For every field of the entity (every alias of a view) it reads `<field>`, `<field>_op`
(`equals`, `like`, `contains`, `begins`, `empty`, `in`), `<field>_not`, `<field>_ic`, `<field>_period` with
`_poffset` and `_pdate`, and `<field>_from` and `<field>_thru`. `orderByField` is a comma list of field names with
`-`, `+`, `^`, `UPPER()`, `LOWER()`, `ASC`, `DESC`, `NULLS FIRST`, `NULLS LAST`. `pageIndex` and `pageSize` page the
find, and `pageSize` has no upper bound here. `pageNoLimit=true` removes the limit and the offset. Values are bound
parameters. A field name is resolved to its column; a name that is not a field is written as a quoted identifier, so
the database refuses it. Callers: a screen's `<search-form-inputs>` (`searchFormInputs`, whose default input is the
whole script context, request parameters included, with no skip list), generic entity REST (`query_rest.rs`), Service
REST entity resources (`service/rest.rs`), and the Tools data grid (`grid.rs`). Entity REST removes `pageNoLimit`,
reads 100 rows when no page is asked for, and clamps a page above `rest-max-page-size` (1000). Service REST reads 100
rows unless `pageNoLimit=true`, and then has no limit. Only the grid refuses a sort, filter or condition on a
`UserAccount` password field or an encrypted field.
Evidence: `search_form.rs:189-195` `for field in fields { ... if input.contains_key(name) || input.contains_key(&op_key) { if let Some(condition) = text_condition(name, field, input)`
Evidence: `search_form.rs:100-103` `let size = whole(input.get("pageSize")).or(self.limit).unwrap_or(DEFAULT_PAGE_SIZE).max(0);`; `:108-113` `.get("pageNoLimit") ... self.offset = None; self.limit = None;`
Evidence: `crates/moqui-core/src/script/host/entities.rs:194-197` `const context = globalThis.ec.context; const inputs = inputFieldsMapName ? (context.get(String(inputFieldsMapName)) || {}) : context; ... return this.searchFormMap(inputs, null, null, second, third === true);`
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:225` `parameters.remove("pageNoLimit");`; `:564-570` `None => find.limit(100), Some(limit) if limit > max_page_size() => { ... .limit(max_page_size()) }`
Evidence: `crates/moqui-core/src/service/rest.rs:731-737` `let no_limit = params.get("pageNoLimit").is_some_and(|value| to_plain_string(value) == "true"); let find = if find.limit_value().is_none() && !no_limit { find.limit(100) } else { find };`
Evidence: `crates/moqui-db/src/sql/statement.rs:316-324` `match entity.field(&field.name) { Some(definition) => Column { sql: quote_column(dialect, &definition.column_name), ... }, None => Column::plain(dialect, field) }`; `sql/ident.rs:86-98` `quote_ident` doubles the quote character.
Evidence: `crates/moqui-tools/src/grid.rs:26-27` (module comment) "they and encrypted fields take no sort, filter or condition, so a count is no oracle of their values"; `grid.rs:316-318` `fn hidden_value ... is_secret(field) || entity.field(field).is_some_and(|field| field.encrypt)`
Goes in: REST (old line 624, replacing "The page size applied after `pageNoLimit` is removed was not read") and the screens section.

### A3. Where a decrypted field value goes  [ADMIN]
Draft: The entity facade decrypts on every read and encrypts on every write (`field_rw.rs`). A find condition on an
encrypted field is encrypted before SQL, so a condition by value matches.

| Place | Form | Evidence |
| --- | --- | --- |
| Entity cache (shared and transaction) | plaintext, in process memory | `find.rs:994` `let adjusted = field_rw::decrypt_stored(&facade, entity, mapped)?;` |
| `EntityAuditLog.oldValueText`, `newValueText` | ciphertext (the deterministic `:<base64>` form), cut at 4,000 characters; plaintext when `crypt-pass` is empty | `field_rw.rs:404-409` `if encrypt_field { if let Some((primary, _)) = facade.crypt() { encrypt(&plain, &primary)? } else { plain } }`; `:413` `clip_text(&text)` |
| Entity export and snapshots (`makeDataWriter`: XML, JSON, CSV, zip) | plaintext, and `UserAccount` password hashes as stored | `data_writer.rs:455-459` `let mut cursor = find.iterator()?; ... rows.push(value.fields().clone())`; `find.rs:1524` `field_rw::after_read(&hook, entity, mapped)` |
| Data documents and the search index | plaintext: a document view's alias keeps `encrypt` and its rows are decrypted | `crates/moqui-db/src/model/view.rs:549` `alias.encrypt = source.encrypt;`; `query_rest.rs:1414` `let row = field_rw::after_read(facade, &self.view, mapped)?;` |
| `get#EntitySyncData` reply and an EntitySync push | plaintext in `entity-facade-xml` text | `entity_sync.rs:390-395` `xml.push_str(&crate::entity::query_rest::xml_element(facade, entity_name, value.fields(), levels)?)` |
| Generic entity REST and Service REST entity resources | plaintext; only the five `UserAccount` password fields are removed | `query_rest.rs:228-231`, `service/rest.rs:691-694` `sensitive::strip_fields(sensitive::strip_user_account_secrets(result), &renamed)` |
| Cluster cache invalidation | not carried: entity name and primary key only | `cluster/mod.rs:1422-1432` `serde_json::json!({ "entityName": entity_name, "primaryKey": primary_key })` |
| Edge replication | plaintext JSON of the set's fields in the link message; encrypted again on the edge node as `EdgeReplicaValue.fieldsJson`. `VoiceTrunk.authJson` is in the `voiceTrunks` set | `edge/replica.rs:501-506` `fn fields_json ... row.get(field).map_or(serde_json::Value::Null, to_json)`; `MoquiDefaultConf.xml:1470` `<entity name="moqui.call.VoiceTrunk" fields="...,authJson,..."/>`; `EdgeEntities.xml:279` |
| Tools data grid | masked as `********`; not editable, sortable or filterable | `grid.rs:1093` `Some(value) if field.encrypt && !matches!(value, Value::Null) => Value::string(MASK)` |
| LLM data tools | not carried: encrypted, `ai-opt-out` and secret-named fields are hidden | `crates/moqui-llm/src/tools/catalog.rs:653` `.filter(|field| field.encrypt || field.ai_opt_out || super::data::secret_name(&field.name))` (how `hidden` is applied was not traced) |
| SQL spans and the slow-statement log | not carried: values are bound, and quoted literals in SQL text become `?` | `entity_hooks.rs:220` `span.set_attribute("db.query.text", Value::String(crate::telemetry::redact_sql(sql)))`; `exec.rs:369` `tracing::warn!(sql = %redact_sql(sql), duration_ms, "slow statement")` |
| `pg_dump` and physical backups | ciphertext, as stored | `backup.rs:186-200` (the dump is of the database) |
| A read that fails to decrypt | the placeholder `_DECRYPT_FAILED_`, which a write refuses | `field_rw.rs:194-197` |

Goes in: Threat model: stored secrets, after Assets.

### A4. The encrypted fields  [ADMIN]
Draft: `encrypt="true"` is on 65 field elements outside XML comments in `runtime/`: 47 in `runtime/components/base`,
13 in `addon/mr-mantle` (12 fields: `PartyIdentification.idValue` is declared in the entity and again in an
`extend-entity`), 5 in `dev/dev-aide`. No other component has one. One more, `UserLoginHistory.passwordUsed`
(`SecurityEntities.xml:565`), is inside a comment.
- `base/framework/entity/AgentEntities.xml`: `AgentPushConfig.token` (702), `.authenticationJson` (703), `AgentRemoteA2a.authJson` (737), `AgentMcpServer.authJson` (777), `AgentMcpUserToken.tokenJson` (804).
- `BasicEntities.xml`: `EmailServer.mailPassword` (722), `.smtpPassword` (726), `.oauthRefreshToken` (737), `EmailServerAccessToken.accessToken` (793), `EmailOAuthProvider.clientSecret` (811).
- `ChatEntities.xml`: `ChatBridge.configJson` (469). `DatabaseEntities.xml`: `DatabaseConnection.password` (156).
- `EdgeEntities.xml`: `EdgeReplicaValue.pkJson` (278), `.fieldsJson` (279), `EdgeReplicaConflict.itemKey` (317), `.pkJson` (319), `.fieldsJson` (320).
- `EntityEntities.xml`: `EntitySync.targetPassword` (282). `GitCiEntities.xml`: `GitCiSecret.secretValue` (201), `GitCiEnvironment.targetToken` (222). `LlmEntities.xml`: `LlmEndpoint.apiKey` (41). `MonitorEntities.xml`: `ScrapeTarget.bearerToken` (20).
- `ResourceEntities.xml`: `GitRepository.accessToken` (96), `GitWebhook.secret` (306), `GitRepositoryMirror.credential` (332).
- `SecurityEntities.xml`: `UserAuthcFactor.factorOption` (335), `WebPushSubscription.authSecret` (838), `OauthFlow.secret` (966), `OidcFlow.secret` (1001), `SamlFlow.keystorePassword` (1057), `.privateKeyPassword` (1058).
- `ServerEntities.xml`: `DeployedComponent.accessToken` (128), `InstanceHost.password` (177), `.tlsClientKey` (183), `InstanceImage.password` (245), `InstanceImageTypeEnv.envValue` (314), `DatabaseHost.adminPassword` (354), `AppInstanceEnv.envValue` (411), `AcmeCertificate.privateKeyPem` (1049).
- `ServiceEntities.xml`: `SystemMessageRemote.password` (393), `.privateKey` (397), `.sharedSecret` (406), `.sendSharedSecret` (408).
- `VoiceEntities.xml`: `VoiceTrunk.authJson` (41), `SipDeviceVerifier.ha1` (347). `XmppEntities.xml`: `XmppFastToken.token` (33), `XmppPushRegistration.optionsJson` (81).
- `addon/mr-mantle/entity/AccountingAccountEntities.xml`: `FinancialAccount.finAccountCode` (85), `.finAccountPin` (86), `CreditCard.cardNumber` (1211), `.cardSecurityCode` (1217), `GiftCard.cardNumber` (1259), `.pinNumber` (1260), `GiftCardFulfillment.cardNumber` (1272), `.pinNumber` (1273).
- `EventRegistrationEntities.xml`: `EventRegistrationPolicy.entryCodeKey` (76). `PartyEntities.xml`: `Person.mothersMaidenName` (189), `PartyIdentification.idValue` (462; again `InvoiceWorkflowEntities.xml:83`). `WorkEffortEntities.xml`: `CalendarShare.publishToken` (82).
- `dev/dev-aide/entity/DevAideEntities.xml`: `DevAideServer.envPriorJson` (86), `.gatewayKey` (89), `.pendingVerifier` (93), `DevAideCredential.token` (110), `DevAideTaskSource.token` (124).

Seven of them also have `enable-audit-log="update"`, so each change writes the old and new ciphertext to
`EntityAuditLog`: `SystemMessageRemote.password`, `.privateKey`, `.sharedSecret`, `.sendSharedSecret`,
`EmailServer.mailPassword`, `.smtpPassword`, `PartyIdentification.idValue`.
Evidence: counted with a comment-aware scan of `runtime/**/*.xml` (65 active, 1 commented); `ServiceEntities.xml:393` `<field name="password" type="text-medium" encrypt="true" enable-audit-log="update">`; `BasicEntities.xml:722`; `InvoiceWorkflowEntities.xml:83`.
Goes in: Threat model: stored secrets, Assets (replaces "46 in `runtime/`").

### A5. Fields that hold a secret or a regulated identifier and are not encrypted  [ADMIN]
Draft: Stored as a hash, by name or description (the hashing code was not read): `UserAccount.currentPassword`,
`.resetPassword`, `UserPasswordHistory.password`, `UserLoginKey.loginKey` ("one way hash", `SecurityEntities.xml:422`),
`LlmApiClient.loginKey` ("The hash a UserLoginKey is stored under"), `WebPushSubscription.loginKey`,
`UserAppPassword.passwordHash`, `DeviceCredential.credentialHash`, `ResourceShare.linkTokenHash`, `.passwordHash`,
`CalendarShare.passwordHash`, `EmailServerAccessToken.refreshTokenDigest`, `ChatBridge.inboundTokenHash`,
`CallLink.tokenHash`, `CallGuest.credentialHash`, `SqlRunToken.tokenHash`, `GitJobRun.tokenHash`,
`GitRunnerPool.registrationTokenHash`, `GitRunner.tokenHash`, `RecoveryAction.callbackTokenHash`,
`RegistrationChallenge.tokenHash`, `DelegatedSession.tokenHash`, `SsoHandoff.verifierHash`, `XmppUpload.tokenHash`,
and in mr-mantle the `tokenHash` and `tokenDigest` fields, `CreditCard.cardNumberLookupHash`,
`EventRegistration.credentialDigest`, `StoreCartAccess.recoveryTokenDigest`. Stored in clear, neither encrypted nor
hashed: `BankAccount.routingNumber` and `.accountNumber` (`AccountingAccountEntities.xml:1144-1145`),
`TaxAuthorityParty.partyTaxId` (`AccountingOtherEntities.xml:249`), `Employee.taxAccountNumbers` and
`Employment.taxAccountNumbers` (`HumanResourcesEntities.xml:386`, `468`), `PartyCarrierAccount.accountNumber`
(`ShipmentEntities.xml:666`), `ShipmentRouteSegment.thirdPartyAccountNumber` (`:515`),
`PayPalAccount.expressCheckoutToken` (`AccountingAccountEntities.xml:1289`), `UserAccount.passwordHint`
(`SecurityEntities.xml:263`), `UserAccount.passwordSalt`, `UserAppPassword.scramSalt`, `HttpSession.sessionToken`
(`ServerEntities.xml:80`), `ResourceLock.lockToken` (`ResourceEntities.xml:509`), `RecoveryAction.leaseToken`
(`MonitorEntities.xml:227`), `MonitorScopeLock.claimToken`, `AlertRuleLock.claimToken`.
Evidence: name scan of `<field>` elements in `runtime/components/base/*/entity/*.xml` and `addon/mr-mantle/entity/*.xml` without `encrypt="true"`; `AccountingAccountEntities.xml:1144` `<field name="routingNumber" type="text-short"/>`, `:1145` `<field name="accountNumber" type="text-medium"/>`.
Goes in: Threat model: stored secrets, Assets or Known gaps.

### A6. Entity data export and snapshots  [ADMIN]
Draft: `ec.entity.makeDataWriter()` (`crates/moqui-core/src/script/host/tools.rs`, `write_data`) writes entities as
XML, JSON or CSV to text, a file, a directory, or a zip. It reads through the entity facade, so encrypted fields are
written in plaintext and `UserAccount` rows carry their password hashes. A target file is created new
(`File::create_new`) with the process umask; a zip target's missing parent directories are created.
`org.moqui.impl.EntityServices.export#EntityDataSnapshot` writes `runtime/db/snapshot/<baseFilename>.zip`; with no
entity list it writes every entity that is not a view. The Tools screen `Tools/Data/Snapshots.xml` starts it as the
`ExportEntityDataSnapshot` job (`exportSnapshot`, `authz-action="update"`), downloads and deletes a snapshot by a
single safe path segment, uploads a `.zip` into the same directory, and imports one (`importSnapshot`, POST,
`authz-action="all"`). `import#EntityDataSnapshot` checks `zipFilename` with `isSafeSinglePathSegment`; the export does
not check `baseFilename`. A zip data file is read entry by entry; a nested zip is at most 256 MiB and four levels
deep. The data loader refuses identity-admin, secret-config and audit entities only when `restrictSensitiveEntities`
is set; `put#EntitySyncData` sets it, and a snapshot import does not.
Evidence: `data_writer.rs:594` `let file = File::create_new(path)`; `:591` `std::fs::create_dir_all(parent)`
Evidence: `EntityServices.xml:282` `recordsWritten = edw.zipDirectory(baseName, ec.factory.getRuntimePath() + "/db/snapshot/" + baseName + ".zip")`; `:302` `<if condition="!WebUtilities.isSafeSinglePathSegment(zipFilename)">`
Evidence: `Snapshots.xml:19` `<transition name="exportSnapshot" begin-transaction="false" authz-action="update">`; `:60` `<transition name="importSnapshot" method="post" begin-transaction="false" authz-action="all">`
Evidence: `load_feed/zip.rs:31` `const MAX_NESTED_ZIP: u64 = 256 * 1024 * 1024;`, `:33` `const MAX_ZIP_DEPTH: u32 = 4;`; `script/host/tools.rs:1845` `restrict_sensitive_entities: flag("restrictSensitiveEntities")`
Goes in: Tools (Data Snapshots, Export, Load), and Jobs (`ExportEntityDataSnapshot`, `ImportEntityDataSnapshot`).

### A7. EntitySync  [ADMIN | PEER]
Draft: `/rest/s1/moqui/entity/syncs/data/get` and `.../put` (`runtime/components/base/tools/service/moqui.rest.xml`)
run `org.moqui.impl.EntitySyncServices.get#EntitySyncData` and `put#EntitySyncData` (`allow-remote="true"`, a signed-in
user, the `/moqui` REST path authorization). `get` takes `entityIncludeList` from the caller, with any entity name and
filter maps, and returns the records as `entity-facade-xml` text; it has no restricted-entity check, and
`recordThreshold` and `syncSplitMillis` are the caller's. `put` loads `entityData` with
`restrict_sensitive_entities: true`: identity-admin, secret-config and audit entities and service elements are
refused; `UserAccount` and every other entity are taken. `run#EntitySync` and `run#EntitySyncAll` are
`authenticate="anonymous-all"`. An outbound sync posts JSON to `<targetServerUrl>/rest/s1/moqui/entity/syncs/data/<op>`
with `Authorization: Basic` of `targetUsername` and the decrypted `targetPassword`; the scheme of `targetServerUrl` is
not checked and the request is sent with `deny_internal: false`. `GET /rest/s1/moqui/entity/syncs` and
`/syncs/{entitySyncId}` return `EntitySync` rows.
Evidence: `moqui.rest.xml:193-197` `<resource name="data"><resource name="put">...put#EntitySyncData.../<resource name="get">...get#EntitySyncData`
Evidence: `entity_sync.rs:274-275` `let entity_name = map_text(entry, "entityName"); let mut find = facade.find(&entity_name)?`; `:234` `restrict_sensitive_entities: true,`
Evidence: `entity_sync.rs:490-494` `let credentials = format!("{username}:{}", map_text(sync, "targetPassword")); headers.push(("Authorization".to_string(), format!("Basic {}", STANDARD.encode(credentials))))`; `:502` `deny_internal: false,`
Evidence: `EntitySyncServices.xml:20` `<service verb="run" noun="EntitySyncAll" transaction="ignore" authenticate="anonymous-all">`
Goes in: REST (`/rest/s1/moqui`), and Jobs (`run_EntitySyncAll_frequent`).

### A8. Embedded Postgres: authentication and files  [LOCAL]
Draft: The cluster directory is `runtime/db/embedded`; the data directory is `runtime/db/embedded/data` (mode `0700`).
The superuser password is the text of `runtime/db/embedded/pgpass`, written once by `postgresql_embedded` with
`File::create` (process umask) and read back on each start. `initdb` runs with `--auth password`, so `pg_hba.conf` has
method `password` for local and loopback connections. The Unix socket is in the data directory when the data
directory path has only `[A-Za-z0-9/._+@%:,-]`; otherwise it is `moqui-pg-<FNV-1a of the path>` under the temp
directory (`/tmp` when the temp path is not shell-safe), created with mode `0700` if missing.
`unix_socket_permissions` is not set (Postgres default `0777`). The wire client (`pgwire.rs`) answers cleartext, MD5
and SCRAM-SHA-256 requests and uses no channel binding. `pg_dump`, `pg_restore`, `pg_basebackup` and `pg_verifybackup`
get the password in `PGPASSWORD` with `--no-password`. A dump file is set to `0600` after `pg_dump` ends; published
backup directories are `0700` and files `0600`.
Evidence: `embedded.rs:136` `let data_dir = dir.join("data");`; `:769` `settings.password_file = super::plain_path(dir.join("pgpass"));`; `:843-850` `fn reuse_password`
Evidence: `postgresql_embedded-0.22.0/src/postgresql.rs:255-257` `if !self.settings.password_file.exists() { let mut file = std::fs::File::create(&self.settings.password_file)?; file.write_all(self.settings.password.as_bytes())?; }`; `:268` `.auth("password")` (vendored crate, outside the repository)
Evidence: `embedded.rs:913-926` `if shell_safe(data_dir) { return data_dir.to_path_buf(); } ... base.join(format!("moqui-pg-{hash:016x}"))`; `:596-599` `std::fs::DirBuilder::new().recursive(true).mode(0o700).create(socket_dir)`
Evidence: `pgwire.rs:577-581` `Message::AuthenticationCleartextPassword => { ... frontend::password_message(password.as_bytes(), &mut self.write)`; `:603` `ScramSha256::new(password.as_bytes(), ChannelBinding::unsupported())`
Evidence: `backup.rs:638` `.env("PGPASSWORD", password)`; `embedded.rs:1080` `.env("PGPASSWORD", &cluster.server.settings().password)`; `backup.rs:197` `if let Err(err) = set_mode(&partial, 0o600)`; `backup.rs:744-763`
Goes in: Database (old line 1144).

### A9. External database TLS modes  [PEER]
Draft: For `postgres`, `mysql` and `mysql8`, `entity_ds_sslmode` empty, `verify-full`, `allow`, `prefer` and any
unknown value check the certificate's authority and host name. `verify-ca` checks the authority only. `require`
encrypts and accepts any certificate, unless `entity_ds_sslrootcert` is set, and then it checks as `verify-ca`.
`disable` or `disabled` connects without TLS. There is no fallback from TLS to a plain connection. Without
`entity_ds_sslrootcert` the trusted authorities are the `webpki-roots` set. The same password is sent to a server that
asks for cleartext or MD5 authentication.
Evidence: `crates/moqui-entity/src/entity/datasource.rs:634` `!matches!(mode.to_ascii_lowercase().as_str(), "disable" | "disabled")`; `:652-657` `"require" | "required" => TlsVerify::Encrypt, "verify-ca" => TlsVerify::Ca, _ => TlsVerify::Full`
Evidence: `crates/moqui-drivers/src/pg_tls.rs:52` `(TlsVerify::Encrypt, Some(_)) => TlsVerify::Ca`; `crates/moqui-drivers/src/mysql.rs:126-130` `(TlsVerify::Encrypt, false) => opts.with_danger_accept_invalid_certs(true).with_danger_skip_domain_validation(true)`
Goes in: Database (old line 1146).

### A10. What `is-secret` controls  [ADMIN]
Draft: A `default-property` is a secret when `is-secret="true"`, or when its name contains `pass`, `pw` or `key` and
`is-secret` is not `false`. A secret whose value ends in `CHANGEME` is generated at boot and on a conf reload. The boot
log names a secret property without its value and prints every other property with its value. The System
configuration view masks the `value` of a secret property, any attribute named or ending in `password`, `pass`,
`secret`, `api-key`, `token-key`, `state-key` or `private-key`, and the expansion of any `${name}` whose name is a
secret by the name rule. `llm_xai_api_key`, `llm_anthropic_api_key`, `llm_gemini_api_key`, `llm_glm_api_key` and
`llm_deepseek_api_key` are read by `${}` in `MoquiDefaultConf.xml` (lines 1148-1212) and are not declared as
`default-property`; they are not logged at boot, and their `api-key` attributes are masked by the attribute name and by
`key` in the property name. `component_deploy_attestation_key` (line 23) has no `is-secret` attribute and is a secret
by its name.
Evidence: `factory.rs:1954-1957` `flag != "false" && (flag == "true" || name.contains("pass") || name.contains("pw") || name.contains("key"))`
Evidence: `factory.rs:1932-1946` `if secret { ... tracing::info!("Found secret property {name}"); return; } ... tracing::info!("Found property {name} with value [{value}]");`
Evidence: `conf_reload/view.rs:454` `let secret = (property_secret && name == "value") || secret_attribute(&name);`; `:463-464` `if secret || refers_to_secret(&value) { MASKED.to_string() }`; `:635-650` `secret_attribute`
Goes in: Secrets (old line 1173).

### A11. Redaction in logs and spans  [ADMIN]
Draft: `crates/moqui-host/src/logging.rs` writes each event as given; it has no redaction of its own. `moqui.log` and
`moqui-error.log` are opened with `OpenOptions::create(true).append(true)` and the process umask. SQL text in a span
(`db.query.text`) and in the slow-statement warning goes through `redact_sql`: quoted literals become `?`, comments are
dropped, and the text is cut near 4 KiB. A span's error text is cut at 4,096 characters and passed through
`redact_text`, which replaces the value after `password`, `authorization`, `api_key`, `access_token`, `refresh_token`,
`token` or `secret` followed by `:` or `=`. A Postgres error becomes `postgres <context>: <message>`; the `DETAIL` and
`HINT` stay in the error's source.
Evidence: `logging.rs:258` `let file = std::fs::OpenOptions::new().create(true).append(true).open(&path)?;`
Evidence: `crates/moqui-entity/src/entity/exec.rs:378-388` `pub fn redact_sql ... redact_sql_to(sql, 4096)`; `:410-411` `if ch == '\'' { output.push('?');`
Evidence: `telemetry/sdk.rs:578-580` `super::redact_text(&clip_text(message, 4096)).chars().take(4096).collect()`; `telemetry/mod.rs:1585` the credential pattern
Evidence: `pgwire.rs:236-238` `Error::new(format!("postgres {context}: {}", self.message)).with_source(self)`
Goes in: a "Logging and telemetry" paragraph (the map uses `redact` nine times; `moqui.log` and `redact_sql` are not named).

### A12. DB view entities and data document views  [ADMIN]
Draft: An entity name the file model does not have is looked up as a `moqui.entity.view.DbViewEntity` row or as
`DataDocument.<dataDocumentId>` (`crates/moqui-entity/src/entity/derived.rs`). The definition rows are read with
authorization disabled, outside the caller's transaction, and the built view is never cached. A `DbViewEntityAlias`
row gives the alias name, member alias, field and `functionName`; a `DataDocumentField` row gives a `functionName`
too. A view alias function is written into SQL as `<FUNCTION>(<column>)` after a check that it is one word of ASCII
letters, digits and `_`; there is no list of allowed functions. Tools `Data/Views/EditDbView.xml` writes
`DbViewEntityMember`, `DbViewEntityKeyMap` and `DbViewEntityAlias` rows from `ec.web.parameters` (`field_<n>`,
`functionName_<n>`). A find of a view pushes one `AT_ENTITY` frame with the view's name.
Evidence: `derived.rs:207` `let _authz = (crate::hooks::get().disable_authz)();`; `:295-296` `if let Some(function) = text(alias.get("functionName")) { alias_node.set_attribute("function", function); }`
Evidence: `crates/moqui-db/src/sql/view.rs:1195-1209` `check_word(function)?; Ok(format!("{}(", function.to_ascii_uppercase()))` ... `function.chars().all(|ch| ch.is_ascii_alphanumeric() || ch == '_')`
Evidence: `EditDbView.xml:61` `const functionName = params["functionName_" + parameterIndex]`; `:117` `if (functionName) aliasValue.functionName = functionName`
Evidence: `crates/moqui-entity/src/entity/document.rs:627` `function: text(row.get("functionName")),`
Goes in: Tools (Data Views, Data Documents).

### A13. Dependency policy  [LOCAL]
Draft: `deny.toml` checks the default feature graph on `x86_64-unknown-linux-gnu` only (`all-features = false`). A
vulnerability advisory fails the check; one is ignored, `RUSTSEC-2023-0071` (Marvin timing in `rsa`, through `russh`
and `huskarl`). A yanked crate fails; an unmaintained crate fails only when the workspace names it. `openssl`,
`openssl-sys`, `native-tls`, `libz-sys`, `libssh2-sys`, `ssh2`, `servo` and `ring` are banned; `aws-lc-sys` may appear
once. Unknown registries and git sources are denied; three git sources are allowed (`moqui/IronCalc`,
`moqui/quickjs-oxide`, `moqui/rust-mysql-simple`). Wildcard versions are denied except for path dependencies.
Evidence: `deny.toml:6-8` `[graph] targets = ["x86_64-unknown-linux-gnu"] all-features = false`; `:10-18` `yanked = "deny" ... unmaintained = "workspace" ... { id = "RUSTSEC-2023-0071", ...}`; `:53-66`; `:73-82`
Goes in: a "Supply chain" paragraph (the map does not name `deny.toml`).

## B. Stale or wrong in the map

### B1. Count of encrypted fields
Map says (old line 1193): "Entity fields with `encrypt="true"` (46 in `runtime/` here: ..."
Code says: 65 active `encrypt="true"` attributes (47 base, 13 mr-mantle, 5 dev-aide), e.g. `runtime/components/base/framework/entity/ServerEntities.xml:1049` `<field name="privateKeyPem" type="text-very-long" encrypt="true"`; one commented at `SecurityEntities.xml:565`. Full list in A4.
Corrected text: "Entity fields with `encrypt="true"` (65 in `runtime/` here: 47 in `base`, 13 in `addon/mr-mantle`, 5 in `dev/dev-aide`: OAuth refresh and access tokens, client secrets, mail and SMTP passwords, private keys and their passwords, API keys, bearer tokens, shared secrets, auth JSON, card and gift-card numbers, party identification values, edge replica rows)".

### B2. `derived_cookie_key` line
Map says (old line 1195): "`derived_cookie_key`, `crates/moqui-core/src/user/session.rs:2955`"
Code says: `crates/moqui-core/src/user/session.rs:3050` `pub fn derived_cookie_key(label: &str) -> Result<Vec<u8>, Error> {`
Corrected text: "(`derived_cookie_key`, `crates/moqui-core/src/user/session.rs:3050`)".

### B3. `session_cookie_key` line in Known gaps
Map says (old line 1232): "`session.rs:2963`"
Code says: `session.rs:3058-3059` `fn cookie_key() -> Result<Vec<u8>, Error> { let raw = moqui_lib::env::get_prop_or_env("session_cookie_key");`
Corrected text: "`session.rs:3058`".

### B4. Desktop key store line
Map says (old line 1197): "`crates/moqui-desktop/src/client/keystore.rs:101`, `crates/moqui-client/src/keys.rs:48`"
Code says: `keystore.rs:101` is inside `fn chosen` (`if dev {`); the file store is chosen at `keystore.rs:131` `(Box::new(FileKeyStore::new(dir)), "file")`. `keys.rs:48` `pub struct FileKeyStore {` is still right; the mode is set in `files::write_private` (`keys.rs:78`), which was not read.
Corrected text: "(`crates/moqui-desktop/src/client/keystore.rs:131`, `crates/moqui-client/src/keys.rs:48`)".

### B5. Embedded data directory and socket directory
Map says (old line 1144): "The data directory is `runtime/db/embedded`. On Unix there is no TCP: `listen_addresses` is empty, and the socket directory is the data directory."
Code says: `crates/moqui-drivers/src/embedded.rs:136` `let data_dir = dir.join("data");`; `:913-926` `if shell_safe(data_dir) { return data_dir.to_path_buf(); } ... base.join(format!("moqui-pg-{hash:016x}"))`
Corrected text: "The cluster directory is `runtime/db/embedded` and the data directory is `runtime/db/embedded/data`. On Unix there is no TCP: `listen_addresses` is empty. The socket directory is the data directory, or `moqui-pg-<hash>` under the temp directory when the data directory path has a character outside `[A-Za-z0-9/._+@%:,-]`."

### B6. Embedded client and `pg_hba.conf`
Map says (old line 1144): "The client uses the bootstrap superuser, the password in the cluster `pgpass` file, and `NoTls`. This tree does not set `unix_socket_permissions` or `pg_hba.conf`."
Code says: `embedded.rs:740-742` `PostgresDriver::unix_socket(BOOTSTRAP_SUPERUSER, database, socket).port(settings.port).password(password)`; the vendored `postgresql_embedded-0.22.0/src/postgresql.rs:268` `.auth("password")`.
Corrected text: "The client uses the bootstrap superuser and the password in the cluster `pgpass` file, over the Unix socket with no TLS. This tree does not set `unix_socket_permissions`. `pg_hba.conf` is what `initdb --auth password` writes (`postgresql_embedded`): method `password` for local and loopback connections."

### B7. `.env` mode
Map says (old line 1173): "A new file is mode `0600`."
Code says: `crates/moqui-lib/src/env.rs:221-232` `options.mode(0o600); let mut file = options.open(&partial)?; ... file.set_permissions(std::fs::Permissions::from_mode(0o600))?; ... std::fs::rename(&partial, path)?;`
Corrected text: "Each write replaces the file through a sibling of mode `0600`, so the file is `0600` after any write, new or not."

### B8. Generated secrets list is partial
Map says (old line 1173): "The same path fills `ssh_host_key`, `session_cookie_key`, `git_lfs_token_key` and `acme_account_key`." (and old line 1194 lists five)
Code says: the loop generates every secret `default-property` whose value ends in `CHANGEME` (`factory.rs:1823`). `MoquiDefaultConf.xml` has these: `acme_account_key` (62), `ssh_host_key` (153), `git_lfs_token_key` (164), `chat_store_key_secret` (237), `turn_auth_secret` (280), `channels_media_key` (337), `xmpp_upload_secret` (378), `xmpp_scram_decoy_key` (384), `entity_ds_crypt_pass` (431), `session_cookie_key` (450), `web_push_vapid_key` (455), `cluster_tls_cert`, `cluster_tls_key` (466-467), `edge_link_key` (500).
Corrected text: "The same path fills every secret `default-property` that ships as `CHANGEME`: `acme_account_key`, `ssh_host_key`, `git_lfs_token_key`, `chat_store_key_secret`, `turn_auth_secret`, `channels_media_key`, `xmpp_upload_secret`, `xmpp_scram_decoy_key`, `session_cookie_key`, `web_push_vapid_key` and `edge_link_key`." (Whether each consumer accepts 32 random bytes in base64 was not traced.)

### B9. "REST and screen JSON omit password fields", "a secret as write-only"
Map says (old line 1207): "Admin services treat a secret as write-only: a read answers only whether it is set, and the audit row of a change holds no value. REST and screen JSON omit password fields"
Code says: `crates/moqui-entity/src/entity/sensitive.rs:23-29` the omitted names are `currentPassword`, `resetPassword`, `passwordSalt`, `passwordHashType`, `passwordBase64`. `runtime/components/base/tools/service/moqui.rest.xml:123` `<method type="get"><entity name="moqui.basic.email.EmailServer" operation="list"/></method>` and `:179` `<entity name="entitySyncs" operation="list"/>` return rows through `service/rest.rs:717-721` `row.fields().iter().filter(|(_, value)| !value.is_null())`, decrypted. `BasicEntities.xml:722` `mailPassword ... encrypt="true" enable-audit-log="update"` writes old and new ciphertext to `EntityAuditLog` (`field_rw.rs:356-358`).
Corrected text: "The admin connection services treat a secret as write-only. REST and screen JSON omit the five `UserAccount` password fields only. Entity REST and Service REST entity resources return every other field as the facade reads it, encrypted fields in plaintext: `GET /rest/s1/moqui/email/servers` returns `mailPassword`, `smtpPassword` and `oauthRefreshToken`, and `GET /rest/s1/moqui/entity/syncs` returns `targetPassword`. The entity audit log holds the old and new ciphertext of the seven encrypted fields that have `enable-audit-log`."

### B10. REST page size open question
Map says (old line 624): "The page size applied after `pageNoLimit` is removed was not read."
Code says: `crates/moqui-entity/src/entity/query_rest.rs:564-570` `None => find.limit(100), Some(limit) if limit > max_page_size() => { let index = ...; find.offset(index.saturating_mul(max_page_size())).limit(max_page_size()) }`
Corrected text: "With no `pageIndex` or `pageSize` a list is 100 rows. A `pageSize` above `rest-max-page-size` is replaced by it, and the offset is `pageIndex` times it."

### B11. Stolen-dump row: the search index
Map says (old line 1203): "Stolen database dump or database backup, without `.env` | Encrypted fields are ciphertext; the stored text and its bytes do not hold the plaintext."
Code says: a data document's rows are decrypted (`query_rest.rs:1414`) and `MantleParty` includes `identifications:idValue` (`runtime/components/addon/mr-mantle/data/MantleDocumentData.xml:55`), fed to `index#DataDocuments` (`:380-383`). `embedded.rs:149` (a comment) says the dump is "of the whole `moqui` database, including a `search` schema".
Corrected text: add to "What is not protected": "A value of an encrypted field that a data document includes is in the search index in plaintext (`PartyIdentification.idValue` in the `MantleParty` document), and so in a dump that includes the `search` schema. A snapshot or export file holds every encrypted field in plaintext." (See C2; the index write itself was not traced.)

Checked and still right: `crypto.rs:28`, `:35`, `:36`, `:50`, `:61`, `:104`; `factory.rs:1823`, `:1954`, `:1959`, `:1974`; `env.rs:147`; `facade.rs:478`; the `crypt-salt`, `crypt-iter`, `crypt-algo` and `decrypt-alt` values (`MoquiDefaultConf.xml:1507-1513`); `rest-max-page-size="1000"` (`:1506`); the `MoquiDevConf.xml` facts of old line 17; `entity_ds_db_conf` default `h2` (`:416`).

## C. Suspected weaknesses

### C1. A find by request parameters takes conditions and order on password-hash and encrypted fields  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-entity/src/entity/search_form.rs:189-195`, `:86-92`; callers `crates/moqui-entity/src/entity/query_rest.rs:561-563`, `crates/moqui-core/src/service/rest.rs:708-711`, `:752-755`, `crates/moqui-core/src/script/host/entities.rs:193-197`
Reached by: a signed-in user with view authorization on `moqui.security.UserAccount`, on a view that aliases its fields (`UserAccountAndGroup`), or on any entity with an encrypted field, through `GET /rest/e1/<entity>?currentPassword_op=begins&currentPassword=<prefix>`, a Service REST entity `list` or `count`, or a screen with `<search-form-inputs>` (Tools `System/Security/UserAccount/UserAccountList.xml:39-40`).
What happens: The result omits the password fields, but the condition is applied, so the row count answers whether a user's stored hash starts with the given text. Repeating it reads the whole argon2 string, or a `resetPassword` or `passwordSalt`. `orderByField=currentPassword` sorts by the hash. On an encrypted field an `equals` condition is sealed with the constant IV, so it confirms a guessed value.
Evidence: `search_form.rs:189-193` `for field in fields { let name = field.name.as_str(); if skip.contains(name) { continue; } ... if input.contains_key(name) || input.contains_key(&op_key) {`; `entities.rs:197` `return this.searchFormMap(inputs, null, null, second, third === true);` (no skip list); `query_rest.rs:228-231` strips the result only; `grid.rs:316-318` is the one caller that refuses (`hidden_value`).
Not confirmed: which groups other than `ADMIN` hold view authorization on a `UserAccount` entity or view in a shipped component (the base seed gives entity REST none; mr-boss screens were not searched beyond a grep of `search-form-inputs`).
Suggested fix: In `search_form_map`, skip `sensitive::secret_fields` of the entity and its encrypted fields for conditions and order, as `grid.rs` `hidden_value` does, unless the caller names the field explicitly.

### C2. An encrypted field in a data document is indexed in plaintext  severity: Medium  confidence: likely
Where: `runtime/components/addon/mr-mantle/data/MantleDocumentData.xml:55`; `crates/moqui-entity/src/entity/query_rest.rs:1414`; `crates/moqui-db/src/model/view.rs:549`
Reached by: anyone who can search the `mantle` index for parties, and anyone who reads the search store or a dump that includes it.
What happens: `MantleParty` lists `identifications:idValue`, which is `PartyIdentification.idValue` (`encrypt="true"`, a party's identification number). The document's view alias inherits `encrypt`, the feed reads the view with authorization disabled, and each row is decrypted before the document is built. The `MantleSearch` feed pushes it to `index#DataDocuments` in real time. Nothing in `document.rs` or `sensitive.rs` leaves an encrypted or password field out of a document.
Evidence: `MantleDocumentData.xml:55` `<fields fieldSeqId="18" fieldPath="identifications:idValue"/>`; `PartyEntities.xml:462` `<field name="idValue" type="text-medium" encrypt="true"/>`; `query_rest.rs:1414` `let row = field_rw::after_read(facade, &self.view, mapped)?;`; `document.rs:864` `let _authz = (crate::hooks::get().disable_authz)();`; `MantleDocumentData.xml:380-383`.
Not confirmed: `crates/moqui-core/src/search/` was not read, so whether the index writer drops any field, and who may query the index, are not traced. `grep` finds no `encrypt` in `document.rs`, `search/feed.rs`, `search/mod.rs` or `search/query.rs`.
Suggested fix: Leave encrypted fields and `sensitive::secret_fields` out of a document when it is built, or refuse a `DataDocumentField` on one; remove `identifications:idValue` from `MantleParty`.

### C3. REST entity reads return stored credentials in plaintext  severity: Medium  confidence: confirmed in code
Where: `runtime/components/base/tools/service/moqui.rest.xml:123-126`, `:179-183`; `crates/moqui-core/src/service/rest.rs:714-723`; `crates/moqui-entity/src/entity/query_rest.rs:499-544`
Reached by: a member of `ADMIN` (the `/moqui` REST path grant) with `GET /rest/s1/moqui/email/servers`, `GET /rest/s1/moqui/entity/syncs`; and any caller with `AT_ENTITY` view on an entity that has an encrypted field, with `GET /rest/e1/<entity>`.
What happens: The reply holds `EmailServer.mailPassword`, `.smtpPassword`, `.oauthRefreshToken` and `EntitySync.targetPassword` decrypted. Entity REST refuses the restricted entities (`EmailServer`, `SystemMessageRemote`, `DatabaseConnection`, `UserAuthcFactor`) but has no check of `encrypt`, so the other encrypted fields (`LlmEndpoint.apiKey`, `GitRepository.accessToken`, `OauthFlow.secret`, `InstanceHost.password`, `AcmeCertificate.privateKeyPem`, `CreditCard.cardNumber`) come back in plaintext. The map says an administrator reads only whether a secret is set.
Evidence: `service/rest.rs:660-666` only identity-admin and audit entities are refused for `list`, `one`, `count`, with the comment "secret-config reads are allowed on a declared resource"; `:717-721` `row.fields().iter().filter(|(_, value)| !value.is_null()).map(...)`; `query_rest.rs` has no occurrence of `encrypt`.
Not confirmed: whether the `default` master of `EmailServer` or `EntitySync` narrows the fields (the `list` methods use no master).
Suggested fix: Mask or drop `encrypt` fields in `render_record` and in `find_entity`, as the grid does, and answer a `<field>IsSet` flag.

### C4. A view alias function from a database row may be any SQL function name  severity: Medium  confidence: likely
Where: `crates/moqui-db/src/sql/view.rs:1195-1209`; `crates/moqui-entity/src/entity/derived.rs:295-296`; `crates/moqui-entity/src/entity/document.rs:627`; `runtime/components/base/tools/screen/Tools/Data/Views/EditDbView.xml:61`, `:117`
Reached by: a user who can write `DbViewEntityAlias` or `DataDocumentField` rows (Tools Data Views and Data Documents; `Dashboards/DatasetFields.xml:20` also passes `functionName`), then any find of that view.
What happens: `functionName` is checked to be one word and is written as `<NAME>(<column>)`. On the embedded cluster the connection is the bootstrap superuser, so a function such as `pg_read_file` or `pg_ls_dir` runs on a column the same user can fill. The SQL runner has its own permission (`DATABASE_ADMIN`) and audit; this path has neither.
Evidence: `view.rs:1204-1206` `fn check_word ... function.chars().all(|ch| ch.is_ascii_alphanumeric() || ch == '_')`; `:1200` `Ok(format!("{}(", function.to_ascii_uppercase()))`; `EditDbView.xml:117` `if (functionName) aliasValue.functionName = functionName`.
Not confirmed: who is authorized for `EditDbView.xml`, the Dashboards dataset screen and `create#DataDocumentField` (only `ADMIN` was assumed); whether a later check rejects a non-aggregate function on a plain column.
Suggested fix: For views built from rows (`derived.rs`), accept only a fixed list (`min`, `max`, `sum`, `avg`, `count`, `count-distinct`, `upper`, `lower`).

### C5. `export#EntityDataSnapshot` writes to a path built from an unchecked `baseFilename`  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/framework/service/org/moqui/impl/EntityServices.xml:252`, `:276-284`; `runtime/components/base/tools/screen/Tools/Data/Snapshots.xml:19-30`; `crates/moqui-entity/src/entity/data_writer.rs:354`, `:591-594`
Reached by: a user with `update` on Tools `Data/Snapshots` (`exportSnapshot`), or a caller of the service or the `ExportEntityDataSnapshot` job.
What happens: `baseFilename` goes into `runtime/db/snapshot/<baseFilename>.zip` with no path check, and the writer creates missing parent directories. A value with `../` writes a new `.zip` of every entity, decrypted secrets and password hashes included, anywhere the server can write, such as a directory a web route serves. The import, download and delete paths check `isSafeSinglePathSegment`; the export does not.
Evidence: `EntityServices.xml:282` `edw.zipDirectory(baseName, ec.factory.getRuntimePath() + "/db/snapshot/" + baseName + ".zip")`; `data_writer.rs:591` `std::fs::create_dir_all(parent)`; `Snapshots.xml:27-28` `.parameters({fromDate: fromDate, thruDate: thruDate, baseFilename: baseFilename, ...`.
Not confirmed: whether the job runner or the service parameter layer rejects `/` in a text parameter (no `matches` on the parameter).
Suggested fix: Check `WebUtilities.isSafeSinglePathSegment(baseFilename)` in the service.

### C6. Files with secrets are created with the process umask  severity: Low  confidence: confirmed in code
Where: `postgresql_embedded-0.22.0/src/postgresql.rs:256` (reached from `crates/moqui-drivers/src/embedded.rs:769`); `crates/moqui-entity/src/entity/data_writer.rs:594`; `crates/moqui-host/src/logging.rs:258`; `crates/moqui-drivers/src/backup.rs:193-197`
Reached by: another local user on the host.
What happens: `runtime/db/embedded/pgpass` holds the embedded superuser password and is `-rw-rw-r--` in this runtime. Snapshot and export files hold decrypted fields and are created with `File::create_new`. `moqui.log` is `-rw-rw-r--`. A `pg_dump` file is `0600` only after the dump ends. On Unix the socket is inside the `0700` data directory, so the password alone does not open the database; on Windows the cluster listens on `127.0.0.1` (`embedded.rs:837`).
Evidence: `ls -la runtime/db/embedded` `-rw-rw-r-- 1 ... 16 ... pgpass`; `ls -la runtime/log` `-rw-rw-r-- ... moqui.log`; `backup.rs:193-197` `run_bounded(&bin, &args, &target.password, timeout) ... set_mode(&partial, 0o600)`.
Not confirmed: the modes of `runtime/db/snapshot` files on a deployed host (depends on the umask); the Windows ACLs.
Suggested fix: Create `pgpass` with mode `0600` before `setup`, open export, snapshot, dump and log files with mode `0600`, and create their directories `0700`.

### C7. The fallback socket directory under the temp directory is accepted when it already exists  severity: Low  confidence: likely
Where: `crates/moqui-drivers/src/embedded.rs:590-603`, `:906-927`; `crates/moqui-drivers/src/pgwire.rs:577-581`
Reached by: a local user on a Unix host where the data directory path has a space or another character outside the shell-safe set and the temp directory is shared (`/tmp`).
What happens: The socket directory is `/tmp/moqui-pg-<FNV-1a of the data directory path>`, a name anyone can compute. `DirBuilder::recursive(true).mode(0o700).create` returns success for an existing directory and checks neither owner nor mode. A user who made that directory first can put their own listener on `.s.PGSQL.5432`; the client then sends the superuser password in clear, because the cluster's method is `password` and the client answers a cleartext request.
Evidence: `embedded.rs:596-599` `std::fs::DirBuilder::new().recursive(true).mode(0o700).create(socket_dir)`; `:925-926` `let base = if shell_safe(temp) { temp } else { Path::new("/tmp") }; base.join(format!("moqui-pg-{hash:016x}"))`; `pgwire.rs:577-580`.
Not confirmed: whether Postgres refuses to start with a socket directory it does not own (it does not check, to my knowledge; not tested). On macOS the temp directory is per user.
Suggested fix: After creating the directory, check that its owner is the current user and its mode is `0700`, and fail otherwise; or put the socket under a `0700` directory in the runtime.

### C8. `get#EntitySyncData` reads any entity, and `put#EntitySyncData` takes `UserAccount` and job rows  severity: Low  confidence: to check
Where: `crates/moqui-core/src/service/system_sync/entity_sync.rs:246-299`, `:220-240`; `crates/moqui-entity/src/entity/sensitive.rs:113-117`
Reached by: a user authorized for `/rest/s1/moqui/entity/syncs/data/get` or `/put` (`ADMIN` by the seed), or a sync partner given that grant.
What happens: `get` returns the rows of any entity the caller names, with `UserAccount` password hashes, `UserLoginKey` rows and decrypted fields, as one in-memory XML string whose size the caller sets with `recordThreshold`. `put` refuses the restricted list, but the list leaves out `UserAccount` (so `currentPassword` can be set), `moqui.service.job.ServiceJob` (a job runs with authorization disabled) and every other entity. The code comment says "A sync partner is not an admin".
Evidence: `entity_sync.rs:274-275` `let entity_name = map_text(entry, "entityName"); let mut find = facade.find(&entity_name)?`; `:232-234` `// A sync partner is not an admin ... restrict_sensitive_entities: true,`; `sensitive.rs:113-114` (comment) "`UserAccount` stays available there".
Not confirmed: whether the loader runs entity writes under the caller's own `AT_ENTITY` authorization (the `/moqui` grant is `inheritAuthz="Y"`), which would bound a partner who is not in `ADMIN`.
Suggested fix: Apply the restricted-entity check and the password-field strip in `get_data`, cap `recordThreshold`, and add `UserAccount` password fields and the job entities to what `put_data` refuses.

### C9. No upper bound on `pageSize`, and `pageNoLimit=true` is honored, for screens and Service REST  severity: Low  confidence: confirmed in code
Where: `crates/moqui-entity/src/entity/search_form.rs:98-113`; `crates/moqui-core/src/service/rest.rs:731-737`
Reached by: any signed-in user who can open a screen with `<search-form-inputs>` or call a Service REST entity `list`, with `pageNoLimit=true` or a large `pageSize`.
What happens: The find reads every matching row into memory and the response renders them. Entity REST caps this (`rest-max-page-size`); these two paths do not.
Evidence: `search_form.rs:108-113` `.is_some_and(|value| matches!(value, Value::Bool(true)) || to_plain_string(value) == "true") { self.offset = None; self.limit = None; }`.
Not confirmed: a cap in the form-list renderer or a response size limit (not read).
Suggested fix: Clamp the page size in `search_form_map` to a conf maximum and ignore `pageNoLimit` unless the caller's code passes it.

### C10. Stored text that is not ciphertext is read as a valid value  severity: Low  confidence: confirmed in code
Where: `crates/moqui-entity/src/entity/field_rw.rs:187-198`; `crates/moqui-core/src/service/tools.rs:873-878`
Reached by: a writer to the database with no key.
What happens: A stored value with no colon that is not hex fails to decrypt and is then returned as it is, with no log line. A database writer can so set `SystemMessageRemote.sharedSecret`, `OauthFlow.secret` or `EmailServer.smtpPassword` to a value of their choice. `rewrite#EntityEncryptedFields` then seals that value under the current key. This is the same class as the map's "value sealed under the public default pass", by a shorter road.
Evidence: `field_rw.rs:191-192` `// A value with no colon that is not hex was stored as plaintext. Err(_) if !stored.contains(':') && !is_hex_ciphertext(&stored) => {}`.
Not confirmed: nothing.
Suggested fix: Accept stored plaintext only behind a conf switch for migration, and log each such read.

### C11. Row filters fail open when the set has `allowMissingAlias="Y"` or its `applyCond` is false  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/user/filter.rs:155`, `:376-378`; `runtime/components/addon/mr-mantle/data/MantleSetupData.xml:491`, `:555`; `runtime/components/addon/mr-boss/data/BossSetupData.xml:2160-2161`
Reached by: a user whose authorization carries `MANTLE_ACTIVE_ORG`, `MANTLE_PRIVATE_CONTACT` or `COMMERCE_STORE`.
What happens: With `activeOrgId` unset the `MANTLE_ACTIVE_ORG` set is skipped, so every organization's rows are read (the seed comment says so). With `allowMissingAlias="Y"` a find of a view over `mantle.party.Party` that does not alias `privateOwnerUserId` is not filtered, so another user's personal contacts are read through that view. A find with authorization disabled, a write by primary key, and the search index are not filtered at all.
Evidence: `filter.rs:376-378` `if allow_missing { continue; }`; `MantleSetupData.xml:555` `entityFilterSetId="MANTLE_PRIVATE_CONTACT" ... allowMissingAlias="Y"`; `BossSetupData.xml:2154-2158` (comment) "the filters miss a store's child records, its orders, reads with authorization disabled, REST and the search indexes".
Not confirmed: which Party views lack the alias (not listed); how `activeOrgId` is set and by whom (`setup#UserOrganizationInfo`, not read).
Suggested fix: Set `allowMissingAlias="N"` on `MANTLE_PRIVATE_CONTACT`, and log a find where a set was skipped for a missing alias.

### C12. Regulated identifiers stored in clear  severity: Info  confidence: confirmed in code
Where: `runtime/components/addon/mr-mantle/entity/AccountingAccountEntities.xml:1144-1145`; `AccountingOtherEntities.xml:249`; `HumanResourcesEntities.xml:386`, `:468`
Reached by: a reader of the database, a dump, or any entity read.
What happens: `BankAccount.routingNumber` and `.accountNumber`, `TaxAuthorityParty.partyTaxId` and `Employee.taxAccountNumbers` are neither encrypted nor hashed, while `CreditCard.cardNumber` and `PartyIdentification.idValue` are encrypted.
Evidence: `AccountingAccountEntities.xml:1145` `<field name="accountNumber" type="text-medium"/>`.
Not confirmed: whether a service looks a bank account up by number, which would need the deterministic form.
Suggested fix: Mark them `encrypt="true"` and run `rewrite#EntityEncryptedFields`.

### C13. The advisory check covers one target and the default features  severity: Info  confidence: confirmed in code
Where: `deny.toml:6-8`, `:10-18`
Reached by: not a runtime path.
What happens: A crate linked only on Windows or macOS, or only by a non-default feature of a server package, is outside the graph `cargo deny check` reads, so an advisory on it does not fail the check. `RUSTSEC-2023-0071` is accepted for `rsa`.
Evidence: `deny.toml:7-8` `targets = ["x86_64-unknown-linux-gnu"]` `all-features = false`.
Not confirmed: which features the release packages (Dev, Lite, Maximal) turn on beyond the default; `cargo` was not run.
Suggested fix: Run the advisories check with `--all-features` and without the target filter in CI.

## D. Not settled

- Who may query the search index and with what filters: `crates/moqui-core/src/search/` was not read.
- Whether Tools `Data/Browse/AutoEdit` screens and the entity auto forms show an encrypted field's value: not read.
- Whether a database error's text reaches an HTTP client (the `postgres <context>: <message>` form can quote a bad input value): the error rendering of screens and REST was not traced.
- The entity cache's size limits, its keys under row filters beyond `find.rs:454` and `:476`, and what a `distributed` cache type means for entity values: `cache.rs` was not read.
- How `ec.top_authz_info()` behaves for an entity find below an inherited authorization with several matching records (which record's filters apply): `user/authz.rs` was not read.
- `filterOrgIds` unset under `MANTLE_USER_ORG`: whether the JavaScript evaluation throws (closed) or yields null (`IS NULL`): `crate::script::eval_map` was not traced.
- A data document expression field (`pq-expression`) is evaluated on read (`field_rw.rs:547-549` hides encrypted and password fields from it): which engine and sandbox run it, and who may write `DataDocumentField.fieldPath` expressions, were not traced.
- `Cargo.lock` against the advisory database: not checked.
- `web_push_vapid_key` and the other generated secrets: whether each consumer treats 32 random bytes as its key was not traced.
- Whether any System screen lists process properties or the environment unmasked (only the conf view was read).

## E. For other slices

- Services: `org.moqui.impl.EntityServices.rewrite#EntityEncryptedFieldsAll` is `authenticate="false"` and `rewrite#EntityEncryptedFields` is `anonymous-all` (`EntityServices.xml:321`, `:350-351`); no route to them was found, the service-call surface should confirm.
- Services: `send#DataDocumentNotifications` is `authenticate="false"` (`EntityServices.xml:182-183`).
- Script host: `ec.entity.makeDataWriter().file|directory|zipFile|zipDirectory` take a server path from the script (`script/host/tools.rs:1792-1795`); which scripts may call the tools shim, and `run_sql_statement` (`:1688`), were not read here.
- REST: Service REST `find_entity` honors `pageNoLimit=true` (`service/rest.rs:731-737`); `/rest/s1/moqui/email/servers` and `/moqui/entity/syncs` return decrypted secrets (C3).
- Jobs: `exportSnapshot` runs `ExportEntityDataSnapshot` as a job, so the export reads every entity with authorization disabled for a caller who has only `update` on the Snapshots screen.
- Outbound HTTP: EntitySync posts with `deny_internal: false` and Basic credentials to any scheme of `targetServerUrl` (`entity_sync.rs:487-503`).
- Edge link: `VoiceTrunk.authJson` crosses the link as plaintext JSON inside the replication batch (`edge/replica.rs:501-506`, `MoquiDefaultConf.xml:1470`); the link's own protection decides.
- Tools: `EditDbView.xml` writes `DbViewEntity*` rows with direct entity writes from `ec.web.parameters`; `Dashboards/DatasetFields.xml:20` passes `functionName` (C4).
- Login: `UserLoginHistory.passwordUsed` is commented out (`SecurityEntities.xml:563-565`); nothing stores a tried password.
- Client keys: the map's `keystore.rs:101` reference has moved (B4); `files::write_private` was not read.
- Telemetry: `redact_text` matches `token`, `secret`, `password` followed by `:` or `=` only; a bare value in an error text is not masked (`telemetry/mod.rs:1585`).
