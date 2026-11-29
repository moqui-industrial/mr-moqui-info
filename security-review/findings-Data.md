## For other map files

### Attack-Surface-Process.md (slice-12 A13, not re-checked by the Data writer)

### A13. Dependency policy  [LOCAL]
Draft: `deny.toml` checks the default feature graph on `x86_64-unknown-linux-gnu` only (`all-features = false`). A
vulnerability advisory fails the check; one is ignored, `RUSTSEC-2023-0071` (Marvin timing in `rsa`, through `russh`
and `huskarl`). A yanked crate fails; an unmaintained crate fails only when the workspace names it. `openssl`,
`openssl-sys`, `native-tls`, `libz-sys`, `libssh2-sys`, `ssh2`, `servo` and `ring` are banned; `aws-lc-sys` may appear
once. Unknown registries and git sources are denied; three git sources are allowed (`moqui/IronCalc`,
`moqui/quickjs-oxide`, `moqui/rust-mysql-simple`). Wildcard versions are denied except for path dependencies.
Evidence: `deny.toml:6-8` `[graph] targets = ["x86_64-unknown-linux-gnu"] all-features = false`; `:10-18` `yanked = "deny" ... unmaintained = "workspace" ... { id = "RUSTSEC-2023-0071", ...}`; `:53-66`; `:73-82`
Goes in: a "Supply chain" paragraph (the map does not name `deny.toml`).

### Attack-Surface-Tools.md (slice-12 A6: the screen transitions and jobs; the data-layer part is written in Data, "Export, snapshots and EntitySync"; lines re-read and hold)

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

### Attack-Surface-Tools.md (slice-12 A12: the EditDbView screen; the data-layer part is written in Data, "Entity definitions from database rows"; lines re-read and hold, except that "the built view is never cached" means its finds are not read from the entity cache)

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

### Attack-Surface-Routes.md, Attack-Surface-Outbound.md, Attack-Surface-Tools.md Jobs (slice-12 A7: the REST routes, the outbound post, the job; lines re-read and hold; the data facts are written in Data)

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

### Attack-Surface-Routes.md (slice-12 B10: the REST paragraph and its open question are in Routes; `query_rest.rs:564-571` re-read and holds)

### B10. REST page size open question
Map says (old line 624): "The page size applied after `pageNoLimit` is removed was not read."
Code says: `crates/moqui-entity/src/entity/query_rest.rs:564-570` `None => find.limit(100), Some(limit) if limit > max_page_size() => { let index = ...; find.offset(index.saturating_mul(max_page_size())).limit(max_page_size()) }`
Corrected text: "With no `pageIndex` or `pageSize` a list is 100 rows. A `pageSize` above `rest-max-page-size` is replaced by it, and the offset is `pageIndex` times it."

### Attack-Surface-Routes.md (slice-12 B9, the Service REST part; verified, see the first finding)

Service REST entity resources: `list`, `one` and `count` refuse identity-admin and audit entities only; a secret-config entity (`EmailServer`, `SystemMessageRemote`) is readable on a declared resource, and results omit only the five `UserAccount` password fields, so encrypted fields are returned decrypted (`crates/moqui-core/src/service/rest.rs`, `run_entity`, `find_entity`).

## For other slices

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
