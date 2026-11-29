# Slice 20: plans/Sealed-Secrets.md and plans/Vault-Instances.md against the code

Paths are relative to `<mr-moqui>`. `core/` is `crates/moqui-core/src/`, `host/` is
`crates/moqui-host/src/`, `ent/` is `crates/moqui-entity/src/entity/`, `fw/` is `runtime/components/base/framework/`,
`conf` is `fw/conf/MoquiDefaultConf.xml`. SS is Sealed-Secrets, VI is Vault-Instances.

## Read

- Read whole: both plans; the old map lines 324-329 and 1171-1272; `ent/crypto.rs`; `systemd/moqui.service`.
- Read in part (the lines quoted): `ent/field_rw.rs` 133-306 and 395-421, `ent/find.rs` 955-1010, `ent/facade.rs` 466-500,
  `ent/value.rs` 936-950, `core/context/factory.rs` 330-392, 1010-1036, 1780-1870, 1928-2010, `core/user/session.rs`
  3020-3070, `core/user/login.rs` 1300-1312, 1508-1522, 1730-1745, `core/pass_authority.rs` 380-398 and 664-690,
  `core/cluster/mod.rs` 862-875 and 950-960, `host/acme/store.rs` 396-440, `host/edge_link/member_key.rs` 14-60,
  `fw/entity/ServerEntities.xml`, `GitCiEntities.xml`, `EdgeEntities.xml` 262-282, `fw/service/org/moqui/dev/InstanceServices.xml`
  (services list, 376-404, 748-830), `fw/service/org/moqui/public/Account.js` 30-62, `fw/service/org/moqui/impl/EntityServices.xml`
  264-283 and 318-356, `crates/moqui-git/src/ci/deploy.rs` head, `ci/trust.rs` 255-290, `crates/moqui-drivers/src/backup.rs`
  and `embedded.rs` (greps and the ranges quoted).
- Section 3 (sign-in paths) and section 4 plus the `/opt/moqui` write list in D17 were read by two sub-passes of this
  reviewer, each returning quoted lines. I re-read and confirm these of theirs: `login.rs:1303-1309`, `:1512-1520`,
  `:1736-1742`, `sso.rs:226-228`, `XmppServices.xml:41-52`, `EntityServices.xml:321` and `:350`, `:268` and `:282`,
  `acme/store.rs:408-436`, `member_key.rs:21-23` and `:39`, `core/web/mod.rs:1570-1571`, `ent/query_rest.rs:228-231`. The
  other lines in sections 3 and 4 are theirs, quoted, not re-read by me; they are marked (sub-pass).
- Not reached: `crates/moqui-db`; the entity authz rules that gate entity REST, Export and the Auto screens; the edge
  queue payload storage; `issue_device_key`; the `/termws` ticket; the host web guard; `Edge-Node.md` §4a (only checked
  that the heading exists); `docs/tools/Component-Deploy.md`; the desktop and mobile key stores (taken from the map).

## 1. Claims checked

### 1.1 Sealed-Secrets §2 rows

| # | Row | Verdict | Code today | Corrected sentence |
|---|---|---|---|---|
| K1 | Field encryption | True | `ent/crypto.rs:17` `use aes::Aes128;`, `:28` `const CONSTANT_IV`, `:36` `const AES_KEY_LEN: usize = 16;`, `:35` `const DES_ALGO: &str = "PBEWithMD5AndDES";`; `conf:1507` `crypt-salt="20201202" crypt-iter="10" crypt-algo="PBEWithHmacSHA256AndAES_128"` | Add: a stored value may carry its own IV (`crypto.rs:162-168` `let iv = if prefix.is_empty() { constant_iv(scheme).to_vec() } else { URL_SAFE.decode(prefix)`), so only writes use the constant IV |
| K2 | Public alternate pass | True | `conf:432` `entity_ds_crypt_pass_old" value="MoquiDefaultPassword:CHANGEME"`; `conf:1512-1513` two `decrypt-alt` with `${entity_ds_crypt_pass_old}`; `factory.rs:1959` `pub(super) fn leave_sentinel(name: &str) -> bool { name == "entity_ds_crypt_pass_old" }` | – |
| K3 | Empty pass | True, line right | `ent/facade.rs:477-479` `let pass = …expand(&facade.attribute("crypt-pass")…)?; if pass.is_empty() { return Ok(()); }` | Add: the audit copy is then plaintext too (`field_rw.rs:400-404` `if let Some((primary, _)) = facade.crypt() { encrypt(&plain, &primary)? } else { plain }`) |
| K4 | One key (46 uses) | Stale count | 47 live `encrypt="true"` fields in `fw/entity` (a 48th is inside a comment, `SecurityEntities.xml:565` `<field name="passwordUsed" … encrypt="true"/> -->`), 13 declarations in mr-mantle (12 fields; `PartyIdentification.idValue` twice), 5 in dev-aide (list in 2.2) | "`entity_ds_crypt_pass` encrypts every `encrypt="true"` field: 47 in the framework, 12 in mr-mantle, 5 in dev-aide" |
| K5 | Lookup by value | Incomplete | `mr-mantle/service/mantle/GeneralServices.xml:134-135` `<entity-find-one entity-name="mantle.party.PartyIdentification" …><field-map field-name="idValue" from="lookupId"/>`; `party/DuplicateServices.xml:44` `.condition(cf.makeCondition('idValue', 'in', idValues))`, `:105` `<econdition field-name="idValue" operator="in" …>`; `order/OrderBulkServices.xml:90` `<econdition field-name="idValue" from="party.idValue"/>` | "`CalendarShare.publishToken` and `PartyIdentification.idValue` are found by their ciphertext (equals and `in`), so they need deterministic encryption" |
| K6 | Secrets on disk | True, lines right; incomplete | `factory.rs:1020` `pub(crate) fn set_conf_property`, `:1026-1028`; boot `:1823-1827`. A property is a secret by name too: `factory.rs:1954-1957` `flag != "false" && (flag == "true" \|\| name.contains("pass") \|\| name.contains("pw") \|\| name.contains("key"))`. Other writers of `.env`: pairing (`host/edge_link/hook.rs:632`, sub-pass), the edge setup (`core/edge/setup.rs:538`, sub-pass), the DKIM key (`crates/moqui-mail/src/auth.rs:206`, sub-pass) | Add "or a name with `pass`, `pw` or `key` in it" and "pairing, the edge setup and the first DKIM use also write secrets to `.env` at runtime" |
| K7 | Secret properties | Incomplete | Missing with `is-secret`: `conf:62` `acme_account_key" value="CHANGEME" is-secret="true"`. Secret by name only: `conf:23` `component_deploy_attestation_key`, `conf:184` `smtp_tls_key_file` (a path). Read as secrets and not declared: `pass_client_<id>_secret` (`fw/service/org/moqui/public/Account.js:47` `System.getProperty('pass_client_' + clientId + '_secret')`), `pass_client_secret` (`host/pass_authority/client.rs:122`), `front_node_key` (`core/edge/mod.rs:77`), `llm_anthropic_api_key` (`runtime/conf/MoquiDevConf.xml:24`) and any `api-key-env` name (`crates/moqui-llm/src/conf.rs:200-202`), the property a `RecoveryAdapter.secretProperty` names (`fw/entity/MonitorEntities.xml:185`) | Add them; change the "Where" cell to "`is-secret="true"`, or secret by name (`factory.rs:1954`), or read by code with no declaration" |
| K8 | Derived keys | Lines stale | `core/user/session.rs:3049` `pub fn derived_cookie_key(label: &str)` (plan: 2949); `core/pass_authority.rs:391` `derived_cookie_key(HANDLE_LABEL)` (plan: 383; the label is at `:385`). Third user: `crates/moqui-llm/src/mcp/state.rs:139` | "`user/session.rs` (about line 3049), `pass_authority.rs` (about line 391), `moqui-llm/src/mcp/state.rs` (about line 139)" |
| K9 | Rotation | True | `conf:165` `git_lfs_token_key_previous`; `crates/moqui-git/src/server/lfs.rs:238-239` | – |
| K10 | Memory | True | No `zeroize`, `secrecy` or `subtle` line in the workspace `Cargo.toml` (only `curve25519-dalek … features = ["alloc", "zeroize"]`, `:389`); a grep of `crates/` for `mlock`, `PR_SET_DUMPABLE`, `RLIMIT_CORE`, `Zeroiz`, `secrecy::` gives nothing | – |
| K11 | Sandbox | True | `systemd/moqui.service:33` `ProtectSystem=strict`, `:35` `ReadWritePaths=/opt/moqui` | Add `:24` `EnvironmentFile=-/etc/moqui/environment` (a second place an operator puts secrets) and `:28` `Restart=on-failure` (see D14) |
| K12 | Sign-in paths | Stale line, one path that does not exist, many missing | App password: `core/user/login.rs:718` `if !account_username.eq_ignore_ascii_case(username.trim())` (plan: 652). SAML: `core/service/sso.rs:226-228` `"AuthFlow {auth_flow_id} is SAML, which is not available in this port"`. Missing paths: section 3 | See E-SS-8 |
| K13 | Backups | Incomplete | `crates/moqui-drivers/src/backup.rs:17` "This module runs `pg_dump` or `pg_basebackup`"; the superuser password goes to the child's environment: `backup.rs:638` `.env("PGPASSWORD", password)`, `embedded.rs:1080` | "`pg_dump` or `pg_basebackup` archives, without `.env`; an optional mirror to SFTP or S3. A backup alone gives no key. An entity snapshot (`runtime/db/snapshot/*.zip`) is not a backup: it holds decrypted fields" |
| K14 | Instance credentials | Incomplete, and differs from VI §2 | `fw/entity/ServerEntities.xml:314` `InstanceImageTypeEnv … <field name="envValue" … encrypt="true"/>` is missing here and present in VI §2. Same file: `:128` `DeployedComponent.accessToken`, `:1049` `AcmeCertificate.privateKeyPem` | Use VI §2's list of six |

### 1.2 Sealed-Secrets "about line N" references

| Ref | Plan | Today | Quote |
|---|---|---|---|
| §3.1 `embedded.rs` | 751 | 769 | `settings.password_file = super::plain_path(dir.join("pgpass"));` |
| §3.1 `context/factory.rs` | 339, 387 | 339, 387 (right) | `:339 let applied = apply_default_properties(&conf_node, &runtime_dir.join(".env"))?;`, `:387 conf_properties: std::sync::Mutex::new(set_by_boot.values()),` |
| §3.1 `session.rs` plain `Vec<u8>` | 2963 | 3057-3064 | `fn cookie_key() -> Result<Vec<u8>, Error> { let raw = moqui_lib::env::get_prop_or_env("session_cookie_key");` |
| §3.2 `entity/find.rs` | 964 | 964 (right) | `let fields: Vec<FieldRef> = entity.fields.iter().filter(\|field\| wanted(&field.name))` |
| §3.2 `field_rw.rs` view alias | 262 | 263 | `fn encrypted_names(entity: &EntityDefinition) -> Vec<&str>` |
| §3.2 `field_rw.rs` plaintext fallback | 191 | 192 | `Err(_) if !stored.contains(':') && !is_hex_ciphertext(&stored) => {}` |
| §3.4 `cluster_edge/mod.rs` | 525 | 525 (right) | `fn load_material() … require_configured("cluster_tls_cert")?; … require_configured("cluster_tls_key")?;` |
| §3.4 `cluster/mod.rs` | no line | 958 | `return Err(Error::new("session_cookie_key does not match a live cluster member"));` |
| §3.5 `entity/find.rs` | 994 | 994 (right) | `let adjusted = field_rw::decrypt_stored(&facade, entity, mapped)?;` |
| §3.5 `entity/value.rs` | no line | 126 | `fields: Arc<FieldMap>,` |
| §3.10 `AccessCapabilities.js` | 460, 510 | 460, 515 | `:460 // get#GrantReview: … Sealed permissions are left out and` / `:461 // counted; an app gate carries no dates, so it is shown as it is now.` |
| §3.11 `session.rs` `sign_session` | 2932 | 3026 | `fn sign_session(id: &str) -> Result<String, Error> {` |
| §3.11 `field_rw.rs` `audit_text` | no line | 397 | `fn audit_text(facade: &EntityFacade, encrypt_field: bool, value: Option<&Value>)` |
| §3.3 `TimeoutStartSec=300` | – | `systemd/moqui.service:26` (right) | `TimeoutStartSec=300` |
| Status, §2, §1 links | `../docs/security/Attack-Surface.md#threat-model-stored-secrets`, `#field-encryption` | Moved | `docs/security/Attack-Surface-Data.md:13` `## Field encryption`, `:23` `## Threat model: stored secrets`. `#heavy-lock-down` is still `docs/security/Attack-Surface.md:41` |
| Status | "`known_gap_*` tests (`crates/moqui-entity/src/entity/crypto_tests.rs`)" | Two are elsewhere | `core/user/session_tests.rs:243` `known_gap_a_new_session_cookie_key_ends_every_session_cookie`, `ent/tests.rs:442` `known_gap_an_empty_crypt_pass_turns_field_encryption_off` |

Other statements in SS checked: `check#RecentAuth` exists (`fw/service/org/moqui/sso/RecentAuthServices.xml:24`);
`get#GrantReview`, `get#Capabilities` (`fw/service/org/moqui/admin/AccessServices.xml:347`, `:283`);
`get#AccountCredentials`, `revoke#AccountAccess` (`IdentityServices.xml:89`, `:105`); `ADMIN_ACCESS_VIEW`
(`fw/data/SecurityTypeData.xml:81`); `instance_purpose` defaults to `production` (`conf:11`). Not in the code:
`revoke#AllAccess`, `VAULT_RECOVERY`, `runtime/moqui.sock`, any `moqui operator` command, `seal.json`, `SecretKeyring`,
`SecretValue` (greps give nothing), which matches "nothing built".

### 1.3 Vault-Instances §2 rows

| # | Row | Verdict | Code today | Corrected sentence |
|---|---|---|---|---|
| V1 | Instance tables | True | `ServerEntities.xml:170-426` the entities named; `:301` `imageName="moqui/moquidemo:latest"`, `:291` `/opt/moqui/runtime/txlog`, `:294` `runtime/elasticsearch`, `:371-373` `DatabaseHost databaseHostId="LocalMySQL" … adminUser="root" adminPassword="moquiroot"` | Add: the `LocalMySQL` password is the literal `moquiroot` in entity seed data |
| V2 | Instance services | True | `InstanceServices.xml:219-235` `provision#AppInstance` calls `create#AppDatabase`, `init#AppInstance`, `start#AppInstance`; `:384-385` `.protocol(instanceHost.hostProtocol \|\| "http") … .port(… : 2375)`; `:402` `envList.push(\`${env.envName}=${env.envValue}\`)` | Add: `get#AppInstanceEnv` returns the database host's admin password in its `adminMap` out-parameter (`:763-764` `entity_ds_password:databaseHost.adminPassword`) |
| V3 | CI driver | True | `crates/moqui-git/src/ci/driver/docker.rs:16-18`, `:90-103`; `ServerEntities.xml:214` `hostTypeId="fake"` | – |
| V4 | Instance screens | True | `fw/../tools/screen/System/Instance/InstanceList.xml`, `InstanceDetail.xml` exist | – |
| V5 | Secrets in instance rows | True | `ServerEntities.xml:177`, `:183`, `:245`, `:314`, `:354`, `:411` | – |
| V6 | CI secrets and environments | **Stale**: "Nothing queues or performs a deploy yet" | `crates/moqui-git/src/ci/deploy.rs:14-23` "A `GitDeployment` is a branch's head asked to be deployed … then the deploy step posts an attestation of the passed run … signed with the token the target issued, to the target instance's Component-Deploy REST"; `GitCiEntities.xml:222-224` `targetToken … (its component-deploy attestation-secret): it signs each deployment's attestation`; `:326` `decide#GitDeployment` | "A deployment is queued, gated on the environment's pipeline, approved (`decide#GitDeployment`) and performed as an attested call, signed with `targetToken`, to the target's Component-Deploy REST (`ci/deploy.rs`, `ci/attest.rs`). The target holds the same secret as `component_deploy_attestation_key`. A CI job's secrets reach its container as environment variables (`ci/trust.rs:281`)" |
| V7 | Deploy plan | Stale with V6 | as V6 | "Built for a component repository; an owner's environment and managed instances are not" (check against `docs/interfaces/Pipelines.md:733-735`) |
| V8 | Component deploy | Not read (doc claim) | – | – |
| V9 | Monitor | True for the entities | `fw/entity/MonitorEntities.xml:3` `IngestKey`, `:13` `ScrapeTarget`, `:147` `RecoveryPolicy`, `:174-180` `RecoveryAdapter … adapterType … in-process, webhook or manual`, `:216` `RecoveryAction`, `:262` `InstanceDrain` | – |
| V10 | Edge link | True | `host/edge_link/pair.rs:225` "ALPN `moqui-edge-pair/1` with WebPKI, `moqui-edge/1` with the pinned" | Add: each cluster member also has an Ed25519 key in `runtime/db/edge_member_key` (`host/edge_link/member_key.rs:39`), and the pairing key is in the `.env` the members share (`member_key.rs:15-16`) |
| V11 | Client crypto | True | `core/service/chat_keys.rs:42-45` `store_key(secret, user_id, device_id, revision)` is an HMAC under `chat_store_key_secret` | – |
| V12 | Device key stores | Not read here (the map has it) | – | – |
| V13 | Crypto crates | True, incomplete | `Cargo.toml:240` `argon2`, `:385` `hkdf`, `:386` `aes-gcm`, `:389` `curve25519-dalek`, `:390` `chacha20poly1305` | Add: no HPKE, Shamir, `zeroize`, `secrecy` or `subtle` crate is a workspace dependency; `crates/moqui-lib/src/age.rs` already implements age X25519 recipients (`:128`), used for backup mirrors |
| V14 | Passkeys | Not checked | – | – |

VI has no "about line N" references.

## 2. Secret and key inventory

Zone: B = BOSS, O = PASS or edge node, C = client. "§2" and "§3.11" say whether Sealed-Secrets names it there.
**MISS** marks one that neither names.

### 2.1 Properties

| Secret | Kind | Stored | Zone | §2 | §3.11 |
|---|---|---|---|---|---|
| `entity_ds_crypt_pass` (`conf:431`), `_old` (`:432`, public sentinel kept) | generated / fixed | `.env` | B, O | yes | yes |
| `session_cookie_key` (`:450`) | generated | `.env`; its SHA-256 in `ClusterMember.sessionKeyFingerprint` (`core/cluster/mod.rs:873` `session: sha256_hex(session_key.as_bytes())`) | B, O | yes | yes; the fingerprint row **MISS** |
| `ssh_host_key` (`:153`) | generated | `.env` | B, O | yes | yes |
| `git_lfs_token_key`, `_previous` (`:164-165`) | generated | `.env` | B | yes | yes |
| `acme_account_key` (`:62`) | generated seed; the P-256 key is derived from it (`host/acme/order.rs:64-88`) | `.env` | O (the node that faces the web) | **MISS** | **MISS** |
| `cluster_tls_cert`, `cluster_tls_key` (`:466-467`) | generated pair (`factory.rs:1883`) | `.env` | B | yes | yes |
| `edge_link_key` (`:500`) | generated | `.env` | O | yes | yes |
| `edge_node_key` (`:494`), `edge_node_pin` | written by pairing | `.env` | B | key yes | **MISS** |
| `front_node_key`, `front_node_pin` (`core/edge/mod.rs:76-78`) | written by pairing; not a `default-property` | `.env` | B, O | **MISS** | **MISS** |
| `mail_dkim_key` (`:205`) | generated at first need (RSA-2048) | `.env`; on an edge node when it is the MTA (`core/edge/setup.rs:973`) | B or O | yes | yes |
| `web_push_vapid_key` (`:455`) | generated | `.env` | B | yes | yes |
| `chat_store_key_secret` (`:237`) | generated | `.env` | B | yes | yes |
| `turn_auth_secret` (`:280`) | generated | `.env`; a per-pairing secret is derived from it and sent to the local node (`host/edge_link/accept.rs:982-992`) | O | yes | **MISS** |
| `channels_media_key` (`:337`) | generated | `.env` | B, O | yes | **MISS** |
| `xmpp_upload_secret` (`:378`), `xmpp_scram_decoy_key` (`:384`) | generated | `.env` | B or O | yes | **MISS** |
| `mcp_request_state_key` (`:597`) | external, else derived (2.4) | `.env` | B | yes | **MISS** (§3.1 names the purpose only) |
| `entity_ds_password` (`:423`, default `sa`), `content_ds_password` (`:446`), `entity_ds_c1_password` (`:558`) | external | `.env`, or the conf (`runtime/conf/MoquiDevConf.xml:30`, `:37`) | B, O | yes | **MISS** (bootstrap secrets have no rotation row) |
| `elasticsearch_password` (`:569`) | external | `.env` | B | yes | **MISS**; also not in §3.1's bootstrap list (it is not needed before the database) |
| `email_oauth_google_client_secret`, `email_oauth_microsoft_client_secret` (`:117`, `:119`) | external | `.env` | B | yes | yes (external) |
| `fcm_service_account` (`:462`) | external | `.env` | B | yes | yes (external) |
| `llm_openai_api_key` (`:586`) | external | `.env` | B | yes | yes (external) |
| `llm_anthropic_api_key` (`runtime/conf/MoquiDevConf.xml:24`), any `api-key-env` property (`crates/moqui-llm/src/conf.rs:200-202`) | external | `.env`, environment | B | **MISS** | by class only |
| `component_deploy_attestation_key` (`:23`) | external (issued by hand to a source server; the same value is that server's `GitCiEnvironment.targetToken`) | `.env` | B (target) | **MISS** | **MISS** |
| `pass_client_<id>_secret` (`Account.js:47`) | external, stored in clear on the authority and compared by digest (`Account.js:34-35`) | `.env` | B | **MISS** | **MISS** |
| `pass_client_secret` (`host/pass_authority/client.rs:122`) | external | `.env` | O | §1 only | **MISS** |
| The property a `RecoveryAdapter.secretProperty` names (`MonitorEntities.xml:185`; `crates/moqui-report/src/recovery/execute.rs:434`) | external | `.env` | B | **MISS** | **MISS** |
| `smtp_tls_key_file` (`:184`) | a path to a key file | disk | O | **MISS** | **MISS** |

Every property above is readable by any script: `core/script/host/globals.rs:562-564`
`fn get_property … let found = moqui_lib::env::get_prop_or_env(&call.text_or_empty(0));` (`System.getProperty(name)`), with
no secret-name filter. SS §3.1 "Secret handles" does not name this copy.

### 2.2 Encrypted fields (all under the one field key)

Framework, 47 (`fw/entity/`): `AgentPushConfig.token`, `.authenticationJson`, `AgentRemoteA2a.authJson`,
`AgentMcpServer.authJson`, `AgentMcpUserToken.tokenJson` (`AgentEntities.xml:702-804`); `EmailServer.mailPassword`,
`.smtpPassword`, `.oauthRefreshToken`, `EmailServerAccessToken.accessToken`, `EmailOAuthProvider.clientSecret`
(`BasicEntities.xml:722-811`); `ChatBridge.configJson` (`ChatEntities.xml:469`); `DatabaseConnection.password`
(`DatabaseEntities.xml:156`); `EdgeReplicaValue.pkJson`, `.fieldsJson`, `EdgeReplicaConflict.itemKey`, `.pkJson`,
`.fieldsJson` (`EdgeEntities.xml:278-320`); `EntitySync.targetPassword` (`EntityEntities.xml:282`);
`GitCiSecret.secretValue`, `GitCiEnvironment.targetToken` (`GitCiEntities.xml:201`, `:222`); `LlmEndpoint.apiKey`
(`LlmEntities.xml:41`); `ScrapeTarget.bearerToken` (`MonitorEntities.xml:20`); `GitRepository.accessToken`,
`GitWebhook.secret`, `GitRepositoryMirror.credential` (`ResourceEntities.xml:96`, `:306`, `:332`);
`UserAuthcFactor.factorOption`, `WebPushSubscription.authSecret`, `OauthFlow.secret`, `OidcFlow.secret`,
`SamlFlow.keystorePassword`, `.privateKeyPassword` (`SecurityEntities.xml:335`, `:838`, `:966`, `:1001`, `:1057-1058`);
`DeployedComponent.accessToken`, `InstanceHost.password`, `.tlsClientKey`, `InstanceImage.password`,
`InstanceImageTypeEnv.envValue`, `DatabaseHost.adminPassword`, `AppInstanceEnv.envValue`, `AcmeCertificate.privateKeyPem`
(`ServerEntities.xml:128-1049`); `SystemMessageRemote.password`, `.privateKey`, `.sharedSecret`, `.sendSharedSecret`
(`ServiceEntities.xml:393-408`); `VoiceTrunk.authJson`, `SipDeviceVerifier.ha1` (`VoiceEntities.xml:41`, `:347`);
`XmppFastToken.token`, `XmppPushRegistration.optionsJson` (`XmppEntities.xml:33`, `:81`).

mr-mantle, 12 fields: `FinancialAccount.finAccountCode`, `.finAccountPin`, `CreditCard.cardNumber`,
`.cardSecurityCode`, `GiftCard.cardNumber`, `.pinNumber`, `GiftCardFulfillment.cardNumber`, `.pinNumber`
(`AccountingAccountEntities.xml:85-1273`); `EventRegistrationPolicy.entryCodeKey` (`EventRegistrationEntities.xml:76`);
`PartyIdentification.idValue` (`PartyEntities.xml:462`, and again in an `extend-entity`, `InvoiceWorkflowEntities.xml:83`,
with `enable-audit-log="update"`); `Person.mothersMaidenName` (`PartyEntities.xml:189`); `CalendarShare.publishToken`
(`WorkEffortEntities.xml:82`).

dev-aide, 5: `DevAideServer.envPriorJson`, `.gatewayKey`, `.pendingVerifier`, `DevAideCredential.token`,
`DevAideTaskSource.token` (`dev/dev-aide/entity/DevAideEntities.xml:86-124`).

SS §2 names six of these (K14, K5). SS §3.11 covers them as "Field key" in one row. **MISS** as classes the plan's
design has to treat differently: the mr-mantle business fields (card numbers, PINs, government ids; searched by value,
K5); the seven audited ones (`EmailServer.mailPassword`, `.smtpPassword`, the four `SystemMessageRemote` fields,
`PartyIdentification.idValue`); the TLS private key that is also written to disk (`AcmeCertificate.privateKeyPem`);
the replica rows (`EdgeReplicaValue`), which hold other entities' fields.

### 2.3 Hashed credentials and tokens in rows

| Credential | Field | §2 / §3.11 |
|---|---|---|
| Account password, reset password, history | `UserAccount.currentPassword`, `.resetPassword` (`SecurityEntities.xml:252`, `:254`), `UserPasswordHistory.password` (`:574`) | threat model only; **MISS** in §3.11 |
| Login keys, API keys, device keys, gateway keys | `UserLoginKey.loginKey` (`:422`, SHA-256); copies of the hash in `LlmApiClient.loginKey` (`LlmEntities.xml:149`), `WebPushSubscription.loginKey` (`SecurityEntities.xml:833`) | threat model; **MISS** |
| App passwords | `UserAppPassword.passwordHash` (`:456`), `.scramStoredKeys`, `.scramServerKeys` (`:466-467`) | **MISS** |
| App SSO codes | `UserAppCode.codeHash` (`:439`) | **MISS** |
| Shared-device credentials | `DeviceCredential.registrationCodeHash`, `.credentialHash`, `.previousHash` (`:519-524`) | **MISS** |
| PASS registration, delegation, hand-off | `RegistrationChallenge.tokenHash`, `DelegatedSession.tokenHash`, `SsoHandoff.verifierHash`, `.codeHash` (`PublicAccountEntities.xml:13`, `:33`, `:49`, `:52`) | **MISS** |
| Call links and guests | `CallLink.tokenHash`, `CallGuest.credentialHash` (`CallEntities.xml:284`, `:318`) | **MISS** |
| Share links | `ResourceShare.linkTokenHash`, `.passwordHash` (`ResourceEntities.xml:700`, `:704`) | **MISS** |
| CI | `GitJobRun.tokenHash`, `GitRunnerPool.registrationTokenHash`, `GitRunner.tokenHash` (`GitCiEntities.xml:101`, `:272`, `:285`) | **MISS** |
| Monitor | `IngestKey.keyId` (the hash is the key, `MonitorEntities.xml:4`), `RecoveryAction.callbackTokenHash` (`:226`) | **MISS** |
| Chat bridge inbound, XMPP upload, SQL run, edge pairing | `ChatBridge.inboundTokenHash` (`ChatEntities.xml:470`), `XmppUpload.tokenHash` (`XmppEntities.xml:95`), `SqlRunToken.tokenHash` (`DatabaseEntities.xml:136`), `EdgePairingCode.codeHash` (`EdgeEntities.xml:27`) | **MISS** |
| Voicemail PIN | `VoicemailBox.pinHash` (`VoiceEntities.xml:238`); the hash function was not read | **MISS** (low entropy: a candidate for a keyed hash) |
| Mail refresh token digest | `EmailServerAccessToken.refreshTokenDigest` (`BasicEntities.xml:795`) | **MISS** |
| In clear, not hashed | `HttpSession.sessionToken` (`ServerEntities.xml:80`), `RecoveryAction.leaseToken` (`MonitorEntities.xml:227`), a DAV `lockToken` (`ResourceEntities.xml:509`) | **MISS** |

None needs the keyring, but §3.11's "emergency rotation … ends every session" and §3.12's `revoke#AllAccess` need the
list, and a database dump gives every one of them to an offline guesser.

### 2.4 Derived keys

| Derived key | From | Where | §2 / §3.11 |
|---|---|---|---|
| Field AES key | PBKDF2 of `entity_ds_crypt_pass` | `ent/crypto.rs:229-230` | yes |
| Session MAC | `session_cookie_key`, direct | `core/user/session.rs:3026-3031` | yes |
| PASS session handle | HMAC-SHA256(`session_cookie_key`, `"moqui pass authority session handle v1"`) | `core/pass_authority.rs:385-394` | yes |
| MCP `requestState` | `mcp_request_state_key`, else HMAC(`session_cookie_key`, `"moqui mcp requestState v1"`), else a random key of the process | `crates/moqui-llm/src/mcp/state.rs:128-142` | partly; the process-key fallback **MISS** |
| Chat store passphrase per device | HMAC-SHA256(`chat_store_key_secret`, `user\|device\|revision`), sent to the browser | `core/service/chat_keys.rs:42-45` | yes |
| ACME account key | SHA-256 of the `acme_account_key` seed as a P-256 scalar | `host/acme/order.rs:64-88` | **MISS** |
| TURN credentials, and a per-pairing TURN secret | HMAC-SHA1 under `turn_auth_secret` | `core/service/call_media.rs:467`, `crates/moqui-rtc/src/turn/mod.rs:127`, `host/edge_link/accept.rs:982-992` | **MISS** |
| Media URL signatures | HMAC-SHA256 under `channels_media_key` | `core/service/chat_bridge_web.rs:356`, `:411`, `chat_bridge_edge.rs:582` | **MISS** |
| LFS tokens | HMAC-SHA256 under `git_lfs_token_key` | `crates/moqui-git/src/server/lfs.rs:200`, `:264` | yes |
| Deploy attestation signature | HMAC-SHA256 under `targetToken` / `component_deploy_attestation_key` | `crates/moqui-git/src/ci/attest.rs:95-97` | **MISS** |
| Cluster session-key fingerprint | SHA-256 of `session_cookie_key`, stored in `ClusterMember` | `core/cluster/mod.rs:867-875` | §3.4 replaces it; not in §3.11 |
| Web Push content keys | HKDF of a subscription's `authSecret` and an ECDH secret | `core/notify/push_crypto.rs:169-185` | not a server key |

### 2.5 Key files on disk and other copies

| File or copy | Holds | Evidence | §2 / §3.11 |
|---|---|---|---|
| `runtime/.env` | every generated and pairing secret; shared by the members of a cluster | `factory.rs:1028`; `member_key.rs:15-16` "The members of a local cluster share the pairing's key, from the `.env` they share" | yes |
| `/etc/moqui/environment` | whatever the operator sets | `systemd/moqui.service:24` | **MISS** |
| `runtime/db/embedded/pgpass` | the embedded superuser password | `crates/moqui-drivers/src/embedded.rs:769` | §3.1 yes |
| `PGPASSWORD` of `pg_dump`, `pg_basebackup` and the embedded tools | the same password, in a child's environment | `backup.rs:638`, `embedded.rs:1080` | **MISS** |
| `runtime/cert/<name>/privkey.pem`, `<domain>.key` | TLS private keys of the web, SMTP, SIP, XMPP and TURN listeners; the ACME ones are written from the encrypted row | `host/acme/store.rs:429-431` `crate::tls::write_private(&staged, key_pem)?; std::fs::rename(&staged, sub.join("privkey.pem"))`; `host/tls.rs:89`; `host/usage.rs:59` | **MISS** |
| `runtime/db/edge_member_key` | a cluster member's Ed25519 link key | `host/edge_link/member_key.rs:39` `const KEY_FILE: &str = "db/edge_member_key";` | **MISS** |
| `runtime/conf/qz-private-key.pem`, `runtime/classes/qz-private-key.pem` | the QZ Tray signing key | `core/web/mod.rs:1570-1571` | **MISS** |
| `runtime/db/snapshot/*.zip`, an Export file | decrypted fields of every entity | `EntityServices.xml:268` `edw.allEntities()`, `:282` `edw.zipDirectory(baseName, … "/db/snapshot/" + baseName + ".zip")` | **MISS** |
| Container environments | `AppInstanceEnv.envValue`; a CI job's secrets | `InstanceServices.xml:402`; `crates/moqui-git/src/ci/trust.rs:281` `given.push(Given { env, value });` | first yes; CI **MISS** |
| Client key stores | device keys | the map: `crates/moqui-desktop/src/client/keystore.rs:101`, `crates/moqui-client/src/keys.rs:48`; Android `KeyVault.kt` (not read) | VI §2 |

## 3. Sign-in paths

Read by a sub-pass (see Read). The shared core today: `gate_account` (`core/user/login.rs:1303`) checks the lock and
`terminateDate`; `check_ip_allowed` runs only when a client address is bound (`login.rs:1454`
`if client_ip.is_empty() { return Ok(()); }`); the second factor is asked for in one place (`login.rs:198`, the password
path); the username lookup is exact (`login.rs:1634` `.eq("username", Value::string(username))`).

| # | Path | Where | Username form | Lockout count | disabled / end date / ipAllowed | Second factor | In SS §2 |
|---|---|---|---|---|---|---|---|
| 1 | Web password, `/rest/login` | `core/screen/dispatch.rs:210`; `login.rs:54` | exact | shared account count; web guard | all three | required (`login.rs:198`) | yes |
| 2 | Second-factor code | `dispatch.rs:227`, `:272`; `core/user/factor.rs:258` | session's pre-auth name | a wrong code counts (`UserServices.xml:632`) | core | is the factor | "TOTP" only |
| 3 | HTTP Basic on any screen or REST request | `core/screen/mod.rs:1147` | exact | shared | all three | an account with a factor is left signed out | yes |
| 4 | `authUsername` / `authPassword` parameters | `core/screen/mod.rs:1162` | exact | shared | all three | as 3 | **no** |
| 5 | `api_key` / `login_key` header | `screen/mod.rs:1123`; `login.rs:595` | none (SHA-256 of the key) | none; web guard only | core | skipped | yes |
| 6 | Device key (desktop, mobile) | as 5, `LoginKeyKind::Device` (`login.rs:579`) | as 5 | as 5 | as 5 | skipped | **no** |
| 7 | Scoped gateway key | `login.rs:524`; `crates/moqui-llm/src/gateway.rs:694` | as 5 | as 5 | core, with address | skipped | **no** |
| 8 | App password | `login.rs:693` | `:718` `eq_ignore_ascii_case(username.trim())` | none (`login.rs:662` "guesses cannot lock the account") | core; `revokedDate` | skipped | yes |
| 9 | SSO OIDC / OAuth | `core/service/sso.rs:403`, `:689` | linked external id, else exact (`:728`) | none | `sso.rs:735`, then core | skipped | yes |
| 10 | SSO SAML | `sso.rs:226-228` refuses | – | – | – | – | listed; **not available** |
| 11 | App SSO for installed apps | `core/service/sso_app.rs:465` | none (code hash, PKCE) | none | at exchange not read; at use as 6 | skipped | **no** |
| 12 | SSH password | `host/ssh/server.rs:916` | exact | shared; 6 attempts a connection (`:268`) | all three | refused (`:918`) | **no** |
| 13 | SSH app password, SFTP | `ssh/server.rs:912`; `ssh/sftp_fs.rs:252` | as 8 | none | core; SFTP's later logins have no address | skipped | partly |
| 14 | SSH public key | `ssh/server.rs:969`, `:1286` | exact | none | disabled, end date; **ipAllowed not checked** (no `with_client_ip` at `:969`) | skipped | yes |
| 15 | SSH keyboard-interactive, then the login dialog | `ssh/server.rs:990-1007`; `host/tui.rs:569` | exact | shared | all three | required in the dialog | **no** |
| 16 | SSH cluster peer | `ssh/server.rs:940`; `ssh/cluster.rs:64` | fixed name | none | no account | – | **no** |
| 17 | Git over HTTP | `crates/moqui-git/src/server/mod.rs:506-558` | password exact; token `:535` `eq_ignore_ascii_case` | account password shared; others none | core | account with a factor refused (`:545-548`) | **no** |
| 18 | Git over SSH | `moqui-git/src/server/mod.rs:903` | SSH's | none | disabled, end date; no address | skipped | **no** |
| 19 | Git LFS token | `moqui-git/src/server/lfs.rs:399` | name in the token | none | core | skipped | **no** |
| 20 | DAV | `crates/moqui-dav/src/dav/mod.rs:272-300` | app password as 8; owner `:232` `eq_ignore_ascii_case` | app password none; account password (off by default) shared | core, with address | account with a factor refused | **no** |
| 21 | XMPP SCRAM | `crates/moqui-xmpp/src/session/auth.rs:242`; `core/service/user_keys.rs:462` | `XmppServices.xml:43-46` trim, exact, then SQL `ignoreCase` and `toLowerCase()` | none; per source | `disabled == "Y"` only; end date and ipAllowed not checked | skipped | "XMPP" |
| 22 | XMPP PLAIN | `auth.rs:308`; `user_keys.rs:526` | as 8 | none; per source | core, no address | skipped | "XMPP" |
| 23 | XMPP FAST token | `auth.rs:343`; `XmppServices.xml:93` | as 21 | none; per source | `canLogin` only (see S-b1) | skipped | **no** |
| 24 | SIP digest | `host/sip/phones.rs:192`; `SipDevices.js:272`, `:314` | `SipDevice.username`, exact; not a `UserAccount.username` | none; per source (`crates/moqui-sip/src/lib.rs:26`) | `SipDevices.js:276` `account.disabled === 'Y'` only | none | yes |
| 25 | Shared-device cookie | `core/user/device.rs:513` | none (device id and secret) | none; a stale secret stops the device (`:552`) | the device's own dates and `ipAllowed` (`:587`) | none | yes |
| 26 | PASS client secret | `core/pass_authority.rs:667`; `Account.js:38`; header `x-pass-client-secret` | client id exact | none; per address on gRPC (`host/pass_authority/mod.rs:63`, `:195`) | no account | – | yes |
| 27 | PASS public account sign-in | `Account.js:255` → `UserServices.login#UserAccount` | exact | shared, plus `AccountAttempt` per requester | core | required | **no** |
| 28 | PASS delegation | `Account.js:327` | none (token hash, client, site) | none | `Account.js:341` disabled and end date; ipAllowed not checked | skipped | **no** |
| 29 | PASS authority session handle | `pass_authority.rs:410` | – | none | – | – | **no** |
| 30 | `/rest/sm` | `core/service/system_sync/message.rs:259-399` | remote id from the path | none | no account | – | "HMAC" only; also `SmatLogin`, `SmatUrlToken`, `SmatNone` |
| 31 | Token routes | `core/screen/token_route.rs:300` | none | none | each token service decides (not read) | – | yes |
| 32 | Call guests `/callws` | `host/notws/rtc.rs:670`, `:184` | credential in the first frame | none | no account | – | **no** |
| 33 | Notification socket by login key | `host/notws.rs:362` | as 5 | none | disabled, end date; no address | skipped | under "login key" |
| 34 | `/termws` | `host/termws.rs:329` | – | none | disabled, end date | skipped | **no** |
| 35 | Monitor ingest key | `crates/moqui-report/src/monitor.rs:215-258` | none (`keyId` is the hash) | none; 600 a minute per key | key dates; owner disabled, end date | skipped | **no** |
| 36 | CI job, runner, pool tokens | `crates/moqui-git/src/ci/token.rs:106`, `:150`, `:163` | none (`tokenHash`) | none | no account; token state and expiry | – | **no** |
| 37 | MCP and A2A | `crates/moqui-llm/src/a2a/mod.rs:211`; `mcp/server.rs:426` | key none; `:243` `eq_ignore_ascii_case` | none | core, with address | skipped | **no** |
| 38 | LLM gateway | `moqui-llm/src/gateway.rs:733-755`; `:740` `login_app_password(facade, None, token)` | none | none | core, with address | skipped | **no** |
| 39 | Edge link, user `_edge_` | `host/edge_link/pair.rs:225-260`; `core/edge/delegate.rs:207` | fixed | none | `_edge_` through the core gate | – | **no** |
| 40 | Cluster TLS | `host/cluster_edge/mod.rs:556-584` | – | none | no account | – | **no** |
| 41 | First administrator | `fw/service/org/moqui/impl/UserServices.xml:487` `authenticate="anonymous-all"` | new name, as typed | – | – | – | **no** |
| 42 | Anonymous login | `login.rs:1005`; `core/context/anonymous.rs:63` | – | – | – | – | **no** |
| 43 | Internal run-as; the script members `loginUser`, `internalLoginUser` | `login.rs:403`, `:425`; `core/script/host/user.rs:235`, `:268` | exact | none | disabled, end date; no address | skipped | **no** |

Paths that skip a check the others make:

- **S-b1. XMPP reads the lock differently.** `fw/service/org/moqui/xmpp/XmppServices.xml:51-52`
  `const until = account.disabledDateTime ? Number(account.disabledDateTime) : null` /
  `canLogin = account.disabled !== 'Y' || (until != null && until < Number(ec.user.nowTimestamp))`. `disabledDateTime` is
  when the lock was set (`login.rs:1742` `let when = if disable { now_value() }`), so it is always in the past and
  `canLogin` is true for a locked account. `still_disabled` (`login.rs:1512-1520`) adds `disable-minutes`.
- **S-b2. No end-date check** in XMPP sign-in or SIP (`SipDevices.js:276`).
- **S-b3. `ipAllowed` is skipped where no address is bound**: SSH public key (`ssh/server.rs:969`; the password at
  `:916` is wrapped), git over SSH, SFTP's later logins, XMPP, SIP, the notification socket, ingest keys, PASS
  delegations.
- **S-b4. A locked account's count grows on any path**, valid credential or not: `login.rs:1305-1307`
  `if still_disabled(account, now) { … increment_failed(facade, &user_id)?;` runs inside `internal_login`.
- **S-b5. Username comparison differs**: exact (password, SSH, SSO); ASCII case-insensitive plus trim (app passwords,
  token as password); SQL `ignoreCase` plus `toLowerCase()` (XMPP). None applies NFKC.
- **S-b6. Comparisons that are not constant time** (sub-pass): `SipDevices.js:323`
  `expected !== String(p.response || '').toLowerCase()`; `Account.js:35` `digest(given) === digest(expected)`;
  `sso_app.rs` `challenge_of(&verifier) != field("codeChallenge")`.
- **S-b7. `/rest/sm` `SmatNone`** signs a caller in as anonymous with no credential (`message.rs:394-396`).

The lock today (for §3.6): `conf:912` `<login max-failures="3" disable-minutes="5" history-store="true"/>`;
`login.rs:1736` `let disable = next > policy::max_failures();`; the window restarts on each attempt during the lock
(`:1305-1307` with `:1742`); only a successful login resets the count. An anonymous caller raises a named account's
count through the login form, `/rest/login`, Basic and `authUsername` on any request, SSH password and the SSH dialog,
git Basic, and PASS `account.session`. SIP, XMPP, A2A, MCP, the gateway, login keys and app passwords do not count, on
purpose (`crates/moqui-sip/src/lib.rs:26` "counted and blocked per source address, never per account";
`XmppServices.xml:70`; `login.rs:662`).

## 4. Where plaintext leaves the entity facade

Decrypt is at row read: `ent/find.rs:994`, `:1524` (iterator), `ent/cache.rs:2295`, `ent/query_rest.rs:1414`
(the last three sub-pass). An `EntityValue` in memory holds plaintext.

| # | Copy | Carries | Evidence | Plan |
|---|---|---|---|---|
| L1 | Entity one/list cache | plaintext | `find.rs:994`; `field_rw.rs:137` "Decrypt a row for the find cache" | covered, §3.5 |
| L2 | Transaction write-through cache; sim session copies | plaintext in memory, sealed at flush | `ent/cache/tx.rs:1042-1049`; `ent/cache.rs:1909-1913` (sub-pass) | not covered (§3.5 says only "the entity cache") |
| L3 | `EntityAuditLog.oldValueText`, `newValueText` | ciphertext made again from the plaintext, then clipped to 4,000 characters; plaintext with an empty pass | `field_rw.rs:400-409`; `:34` `const TEXT_LIMIT: usize = 4000;`; `:416-421` `clip_text` | partly, §3.11 row 2. Not covered: a clipped value cannot be decrypted or rewrapped. `SystemMessageRemote.privateKey` is `text-long`, encrypted and audited (`ServiceEntities.xml:397`) |
| L4 | Tools › Data › Export | plaintext, to the browser or to a server path typed in the form | `ent/data_writer.rs:431` (no `encrypt` reference in the file); `tools/screen/Tools/Data/Export.xml:68-71` (sub-pass) | not covered |
| L5 | Entity snapshot | plaintext of every entity in `runtime/db/snapshot/<base>.zip`, downloadable | `EntityServices.xml:268`, `:282`; `tools/screen/Tools/Data/Snapshots.xml:42` (sub-pass) | not covered; the §1 row "BOSS, disk or backup only" is false while one exists |
| L6 | Data documents, search index | plaintext if a document names an encrypted field; no shipped document does | `ent/document.rs` has no `encrypt` reference (sub-pass) | not covered |
| L7 | EntitySync `get#EntitySyncData` | plaintext XML to an authenticated remote caller | `core/service/system_sync/entity_sync.rs:273-275`; `EntitySyncServices.xml:69-70` `allow-remote="true"`; `put` restricts sensitive entities (`:234`), `get` does not (sub-pass) | not covered |
| L8 | Cluster cache invalidation | not carried (entity name and keys) | `core/cluster/mod.rs:732` (sub-pass) | – |
| L9 | Edge replication, sent | plaintext JSON inside the link's TLS | `core/edge/replica.rs:501-506`, `:526` (sub-pass) | covered, §3.4 |
| L10 | Edge replication, stored | ciphertext under the edge node's own field key, the whole JSON as one value | `fw/entity/EdgeEntities.xml:278-279`, `:317-320` | covered in substance (§1 rule 2); it exists today |
| L11 | Which replicated sets hold an encrypted field | only `VoiceTrunk.authJson` | `conf:1469-1470`; the `chatBridges` set carries `webhookPublicKey`, not `configJson` (`conf:1425-1429`, sub-pass) | §1 rule 2 names a "chat bridge's webhook secret": wrong |
| L12 | SQL and slow-statement logs | not carried; a bound value of an encrypted field is ciphertext | `ent/exec.rs:369` `redact_sql`, `:377` (sub-pass); `crates/moqui-db` not searched | – |
| L13 | Decrypt failure log | entity and field name only | `field_rw.rs:195` `tracing::error!(error = %err, "Error decrypting field {name} of entity {}", …)` | – |
| L14 | `ServiceJobRun.parameters`, queued-call JSON | whatever the caller passed, unmasked | `core/service/jobs.rs:1376`, `:743` (sub-pass) | not covered |
| L15 | Request details, telemetry attributes | dropped by parameter name, not by the `encrypt` flag | `core/context/identity.rs:24` `secret_parameter` (sub-pass) | – |
| L16 | LLM data tools | not carried | `crates/moqui-llm/src/tools/data.rs:538` `.filter(\|(name, encrypted, _)\| !encrypted && …)` (sub-pass) | – |
| L17 | Backups | ciphertext | `backup.rs:17` | covered, with K13's correction |
| L18 | Tools grid | masked | `crates/moqui-tools/src/grid.rs:1093` (sub-pass) | – |
| L19 | Generic entity REST | plaintext, except fields on a name list | `ent/query_rest.rs:228-231` `sensitive::secret_fields … strip_user_account_secrets`; `ent/sensitive.rs:63`, `:150` (sub-pass) | not covered |
| L20 | Tools AutoFind / AutoEdit | plaintext for an entity that is not restricted | `Tools/Data/Browse/AutoFind.xml:26` (sub-pass; field masking by name not traced) | not covered |
| L21 | Scripts and services | plaintext; also every secret property through `System.getProperty` | `ent/value.rs:522`; `core/script/host/globals.rs:562-564` | entity reads: §3.10; properties: not covered |
| L22 | ACME key file | plaintext PEM from `AcmeCertificate.privateKeyPem` | `host/acme/store.rs:429-431` | not covered |
| L23 | Container environments | plaintext | `InstanceServices.xml:402`; `ci/trust.rs:281` | first: VI §4.2; CI jobs: not covered |
| L24 | The re-encrypt service | reads and writes every encrypted field | `EntityServices.xml:321` `rewrite#EntityEncryptedFieldsAll authenticate="false"`, `:350` `rewrite#EntityEncryptedFields … authenticate="anonymous-all"` | not named; it is the rewrap job's forerunner |

## 5. Design review

Weight: High, a stated goal of the plan does not hold; Medium, a gap that changes the build; Low, wording or a limit to
state.

### D1. A lease's public key is not bound to anything the approver can check  (High; VI §3.7, §3.3 `VaultLease`)
The server makes the lease key pair and writes the public half to the lease row. The approver's client seals item keys
to whatever key the row holds. A database writer (the threat model's "Database write access, no key") replaces the
public key, waits for the approval, then reads the sealed item keys and the item bodies from the same database. That
gives the plaintext of the leased items with no code execution on the server, which VI §3.12 does not list. HPKE base
mode cannot help: it authenticates nobody. Fix: the server signs the lease (id, vault, item ids and bindings, operation,
cluster member, expiry, public key) with a `vault-lease` signing key from the keyring; clients pin that key's
fingerprint at first use and show a change; the client refuses an unsigned lease.

### D2. The bindings and names the approver sees are not tied to the ciphertext  (High; VI §3.2, §3.3, §3.7)
An operational item's `itemTypeEnumId` and `bindingKey` are "in the clear", and §3.2's associated data names only the
vault id, the item id, the key version and the purpose. §3.7 says "the member sees what the lease names: each item's
name and binding". Those come from the server's columns. A database writer points the binding
`AppInstance:7:dbPassword` at the item id of the production admin login; the dialog shows the harmless name and the
client seals the other item's key. Fix: put the binding and the type in the associated data of the body and of the
item-key wrap, and have the client decrypt the item's header (name, binding) and show that, not the column.

### D3. HPKE base mode leaves every wrap and delivery without a sender  (High; VI §3.2, §3.3, §3.9, §3.10)
Anyone who has a public key can write a valid wrap to it. So:
- A server or database writer wraps a vault key of its own choice to a member (a new `VaultMember` row at a new
  `keyVersion`). The member's client opens the vault under it and writes new items under a key the attacker knows.
- The deposit public key is "stored in the clear on the vault". A database writer swaps it; each credential the server
  generates afterwards is wrapped to the attacker.
- The organization recovery public key comes from the server. A server that hands out its own recovery key gets the
  vault key of every vault made with recovery on.
- A `VaultDelivery` "from a user or an instance" is forgeable by anyone who knows the recipient's public key; the
  "from" is a column.
Fix: a personal key is two key pairs (X25519 to receive, Ed25519 to sign). Every member wrap, key-version change,
deposit key, recovery-key enrolment and delivery is signed by its maker, and a client accepts a vault key version only
when a member with the manage role, whose signing key it has checked or which chains from the vault's maker, signed it.

### D4. "Remembered, signed by the checker's key" cannot be built as written  (High; VI §3.5)
The personal key is "an X25519 key pair", which does not sign, and §3.3 has no table for a checked-key record. The
fingerprint check is also one-off: §3.5's third bullet (a user "makes a new personal key" and "another member … wraps
the vault key to the new personal key") is the path a server uses to swap a key, and nothing says the fingerprint is
checked again then. Fix as D3, plus a `VaultKeyCheck` row (checker, checked key, signature) and a rule that a member's
changed key must be checked again before any wrap to it.

### D5. Recovery shares: the manager chooses the holders' keys  (High; VI §4.5, SS §3.3)
"The instance takes each holder's public key, with its fingerprint, over the link." The manager (or a writer of its
database) supplies those keys, and nobody is present on the instance to compare a fingerprint. A manager that supplies
five keys of its own gets all five shares, so "No place then holds two shares, and the manager sees none" holds only for
an honest manager. §4.5 also says, for `shamir`, "the holders' shares are entered through the manager's screen": the
manager then sees them, and they travel over HTTP, against SS §6 "never HTTP". Fix: the holders' keys are signed by the
environment's approvers (D3) and the instance pins the approvers' signing keys at pairing; each holder's client
confirms its share back to the instance before init completes; shares are entered on the instance's operator socket or
by `moqui vault` on the holder's machine, sealed to the instance, never typed into the manager.

### D6. One recovery holder opens every vault with recovery on  (High; VI §3.10, §1)
The recovery private key is "wrapped to each holder's personal key". Any one holder who also reads the database opens
every such vault; the `VAULT_RECOVERY` permission, the recent sign-in, the event and the notice are server rules. For a
personal shared-key vault (a family's) this contradicts §1 "its administrators cannot open it". Fix: split the recovery
private key k of n across holders (the Shamir code SS S3 needs), keep recovery off by default for personal vaults, and
say in §3.12 what a single holder plus a database copy gets.

### D7. Vault-key rotation on removal  (Medium; VI §3.9, §3.12, §3.3 `VaultItemHistory`)
- Concurrency. "Done in one transaction" by the remover's client. Nothing says the server checks `Vault.revision` and
  `keyVersion` when it commits, so two managers, or a writer at the old version, interleave. State a compare-and-swap on
  `Vault.revision` for the whole change, and that a commit must rewrap every current item.
- A malicious remover commits wraps of a different key to some members, or garbage. Other clients cannot tell (D3). Keep
  the previous version's wraps until each remaining member has opened the new one, so a bad rotation can be undone.
- Item keys do not change. Rotation "rewraps the item keys, not the bodies", and `VaultItemHistory` keeps old wrapped
  keys. A removed member who kept the old vault key and later gets a database copy reads every item not edited since,
  and every later edit made under the same item key. §3.9 offers credential rotation for operational vaults; a personal
  shared vault has no such remedy. Add: an item gets a new item key at its first write after a key-version change, and a
  removal offers to re-encrypt all bodies now.
- Rollback. §3.12 warns only in the apps and only on item revisions. The server can also restore a removed member's
  wrap or an old `keyVersion`. Have clients remember the vault's highest `keyVersion` and a hash of the signed member
  list, and say that a browser with no memory cannot detect it.

### D8. Machine access under today's field key cannot keep its own rule  (Medium; VI §3.8, §6 last bullet, V2's test)
Until S1 the item keys are "an `encrypt="true"` field under today's field key": AES-128-CBC, constant IV, no MAC, no
associated data, the key in `.env`. Then: a writer copies env B's `VaultMachineAccess` ciphertext into env A's row and it
decrypts (V2's "machine access opens only its items for its environment" fails); the item keys are plaintext in the
entity cache, in Export and snapshot files, in entity REST and EntitySync (L1, L4, L5, L7, L19), so any administrator
with Tools access reads them; an audit-log copy is possible. SS §4 says the opposite order ("moves onto S1's keyring
once S1 is built") but VI §6 says "Machine access waits for nothing". Fix: either machine access needs S1, or until S1
it is sealed by the vault crate's own AEAD under HKDF(`entity_ds_crypt_pass`, `"vault-machine"`) with the environment,
vault and item ids as associated data, in a column that is not an entity `encrypt` field and that Export, REST and
EntitySync leave out.

### D9. Leased values leave the lease  (Medium; VI §3.7 step 4, §4.2, §4.7)
"Nothing stored can open them again" is about keys. The values themselves go to `ALTER ROLE` statements, to Podman
secrets and container files, over the manager link, and into service calls. `ServiceJobRun.parameters` stores a job's
parameters unmasked (L14). Add a rule: a leased value is never a service parameter of a queued or scheduled call and
never a log field; the lease's host member gives it only to the driver and the link. Also say what a restart of the
member does to an open lease (the key is in memory only: the operation fails and asks again).

### D10. Associated data needs rules the plan does not give  (Medium; SS §3.2, §3.11 row 2)
- **Audit copies can be replayed into the live row.** §3.11 gives an audit value "the source entity, field and key as
  associated data". That is the live value's associated data, so a database writer copies an old `oldValueText` (a
  revoked password, a rotated token) back into the live field and it authenticates. Give the audit copy its own domain:
  a label and the audit row's id in the associated data.
- **Rollback in place.** Associated data does not stop a writer from restoring an older ciphertext of the same row. State
  it as a limit in §7.
- **Clipped audit values** (L3): refuse to clip a ciphertext; store a marker and the length instead.
- **A changed primary key.** An update may change the key (`ent/value.rs:944-946` "a value that was not read, or a
  changed primary key … writes every field `values` holds"). The rule: a key change re-encrypts every encrypted field of
  the row, and a raw SQL key change is not supported for such an entity.
- **Ciphertext in the cache and `cloneValue`.** With §3.5 a cached value holds ciphertext and decrypts on a field read.
  It must keep the entity and key it was read under, since a caller may set new key fields on a clone before reading the
  field.
- **`EdgeReplicaValue.fieldsJson` and `EdgeReplicaConflict`** hold other entities' fields. Their associated data is the
  replica row's own key (`pairedNodeId`, `setName`, `entityName`, `pkHash`), not the source row's.
- **Conditions.** Today every bound value of an encrypted field is encrypted "whatever the operator"
  (`field_rw.rs:203-205`). With `v2` only equals and `in` can work, through the index; `like`, ranges, order-by and
  group-by on an encrypted field must be refused with a named error. `PartyIdentification.idValue` uses `in` (K5).
- **The latch "once its entity holds no old-format value".** If that state is a count of rows, a database writer inserts
  one old-format row and the plaintext fallback returns. The latch must be a stored flag that the keyring authenticates
  (in the wrapped keyring metadata), set once and never cleared by data.
- **The keyring rows themselves** are in the database a writer can change. Their state (`active`, `decrypt-only`,
  `retired`), purpose and generation belong in the associated data of the wrap, with the highest generation also in
  `seal.json`, so a writer cannot bring back a retired key or drop a new one unseen.

### D11. The blind index and the nonce limit  (Medium; SS §3.2, §6)
- The index is "HMAC-SHA256 under … the `field-index` key". Add the entity and field name to the HMAC input, or equal
  values in two fields give equal indexes.
- `publishToken` is random. `PartyIdentification.idValue` is not (tax and government ids, a few digits). With the index
  key, the values are guessable offline; without it, the index still shows which rows hold equal values, which is
  today's leak kept. Say both in §3.2, and consider no index (a scan, or a keyed hash of a normalized value with a
  per-organization salt) for low-entropy fields.
- One `field` key encrypts every field, every audit copy and every rewrap. §6 gives "about 2^32 values" and says
  rotation keeps under it, but rotation is by hand and nothing counts writes. Derive a key per entity and field
  (HKDF label `field:<entity>.<field>`) and add a write counter or a time policy to the Keys screen.
- §3.1 is unclear on whether each purpose has its own keyring row or all purposes derive from one data key. If one,
  refusing a signing key in an emergency also rotates the field key. Say "one data key per purpose".

### D12. Sealed start: the socket, attempts, `READY=1`, the `dev` seal  (Medium; SS §3.3, §3.8, §6)
- **Who may connect.** `runtime/moqui.sock` is "mode 0600, owned by the service user". Every process of that user can
  connect: the Chromium child, the OpenSearch child, a host terminal session an `ADMIN_ADV` user opens, a job, a script
  that opens a socket. They can then `seal` (an outage), `secret put` (replace a credential), `rotate`, `export-seal`.
  Check `SO_PEERCRED`; keep read-only commands for the service user; require root, or a member of an operator group on a
  socket in `/run/moqui` (`RuntimeDirectory=`), for commands that change state. "A new root token" appears once in
  §3.3 and is defined nowhere.
- **Attempts.** S3's test says a wrong share is "refused and counted"; §3.3 gives no limit. Add one attempt at a time
  (Argon2id at 256 MiB each), a delay that doubles, and an alert.
- **`READY=1` while sealed.** Units ordered after `moqui.service`, and `systemctl start`, see success for a server that
  serves nothing. For `tpm`, `kms` and `transit`, send `READY=1` after the unseal, and fall back to sealed-and-ready with
  `STATUS=sealed: auto-unseal failed` only then. `seal` "ends the process; systemd starts it again sealed" needs an exit
  status that `Restart=on-failure` (`systemd/moqui.service:28`) restarts on, and the wait must fit `TimeoutStopSec=60`
  (`:27`).
- **The `dev` seal** is refused "when `instance_purpose` is `production`". The purpose comes from the conf, `.env` or the
  environment (`factory.rs:1781-1791`), and the server writes `.env` and, with `CONF_EDIT`, the conf. Record the seal
  method in `seal.json` at init and ignore a conf that names another; changing it is `rekey`.
- **§6 contradicts §3.3.** §6: the operator talks while sealed on "a Unix socket and the SSH admin shell". §3.3: "No
  HTTP, SSH … listener" while sealed. Say "the host's own sshd running `moqui operator`", as VI §4.4 has it.
- **Children.** Nothing says what the embedded Postgres and OpenSearch children do on `seal` and on a sealed start (the
  keyring is in the database, so embedded Postgres must run to unseal).

### D13. Keys the start order and the zones do not place  (Medium; SS §3.1, §3.4, §1)
- **TLS private keys.** The listeners open after the unseal, so they can take their keys from the database. Today ACME
  writes each key to `runtime/cert/<name>/privkey.pem` in clear (L22), and an operator's own `<domain>.key` and
  `smtp_tls_key_file` are files. The goal "No usable key is on disk" and S4's test "runtime directory hold no secret" fail
  until the plan says: ACME keys stay in the row and go to rustls from memory; an operator's key goes in by
  `operator secret put`; or these files are a named exception.
- **`acme_account_key`** is a generated secret with no row in §2 or §3.11.
- **Cluster.** The cluster transport starts after the database opens (`host/lib.rs:1847` `moqui_core::cluster::start`,
  `:1880` `cluster_edge::listen`), so its TLS key can be a `SecretValue` shared by the database. §3.4 makes it a
  bootstrap secret in every member's `seal.json`, which then must be kept the same on each. Per-member secrets do
  belong in `seal.json`: `runtime/db/edge_member_key` is per member by design (`member_key.rs:21-23` "Not in `.env`,
  which every member and a standby share; not in the database").
- **A member that joins.** §3.4: each member has "its own copy of `seal.json` and the same root key". A `seal.json`
  wrapped by one host's TPM does not open on another. The plan has no step for a new member (unseal by shares, then
  `rekey` to its own TPM) or for a standby.
- **The edge and manager link keys.** VI §4.4: the link key "cannot be under the root key. It sits in `runtime/` with
  mode 0600". SS S4's test says the runtime directory holds no secret, and the goal says no usable key is on disk. With
  the "automatic" unseal policy (VI §4.5) a stolen disk with the link key and `seal.json` gets the root key from the
  manager until someone revokes it: for that window it is a key on disk. Say so in SS §1's table, bind the link key to
  the TPM where there is one, and have the manager alert on an unseal from a new address.
- **§1 rule 4** ("The BOSS unseal method … never crosses the link") is false for a managed BOSS instance on `transit`:
  its root key crosses the manager link, and VI §4.4 routes that link through the manager's edge node as a passthrough.
  Reword to "never crosses the edge link in a form the edge node can read".
- **What the outer zone holds** is more than rule 2 lists: the DKIM key when the edge node is the MTA
  (`core/edge/setup.rs:973`), `turn_auth_secret` and the per-pairing TURN secrets, `acme_account_key` and the web TLS
  keys, `ssh_host_key`, mail in its queue. The chat bridge example is wrong (L11).
- **PASS.** The authority stores each client's secret in clear (`pass_client_<id>_secret`) though it only compares it;
  store a hash until S6's mTLS. A visitor's password and second-factor code pass through the PASS process on their way
  to the authority (`Account.js:255`), so §1's row "PASS / edge node, running process" must add "each visitor password
  typed while it is compromised". The handle key is derived on the authority from its own `session_cookie_key`
  (`pass_authority.rs:391`), which fits the inner zone.

### D14. The sign-in core  (Medium; SS §3.6, S7)
- **The shared lockout is a denial of service.** Today four wrong passwords lock an account for five minutes and each
  further attempt restarts the window (section 3). "One lockout count … across HTTP, SSH, SIP, XMPP and gRPC" adds SIP
  (UDP, where the source address is forgeable, so a per-address count does not help) and XMPP as ways to lock any named
  account, and reverses two choices the code states. A valid key used during a lock also adds to the count (S-b4), so a
  user's own devices keep a shared lock alive. Change the rule: the shared count is for guessable secrets (a password, a
  PIN, a digest of one); a lock stops that class of credential, not the account; high-entropy credentials are limited by
  source and by credential, never by account; a success with any credential does not clear a password lock.
- **Canonical identity.** Lookups are exact today (`login.rs:1634`), so `Admin` and `admin` can both exist. "Start
  refuses the new lookup until an administrator renames or merges them" must not mean the server does not start:
  PASS visitors register names themselves, so anyone could block it. Say: the old lookup stays until the check passes,
  and the unique column is enforced on create from S7 on. Use PRECIS `UsernameCaseMapped` (RFC 8265), which XMPP and SIP
  clients already apply, instead of NFKC plus case fold of our own.
- **SIP identities are not accounts** (`SipDevice.username`). The core needs "identity kinds" or SIP stays outside the
  canonical rule.
- **Checks the core must make fail closed:** `ipAllowed` with no address bound (S-b3), the end date on XMPP and SIP
  (S-b2), the lock read one way (S-b1).
- **"Factor required for this path?"** has three answers in the code: ask (web), refuse (SSH password, git Basic, DAV),
  skip (every key, app password, SSO, FAST, delegation). The plan should write the table.
- **Constant time** in scripts: the lint is for Rust; `SipDevices.js:323` and `Account.js:35` compare in JavaScript. Add
  a host member for it.
- **The list of paths** in §2 misses 26 of 43 (section 3) and S7's `SignInPaths` matrix is built from that list.

### D15. The decrypt log and lazy decrypt  (Medium; SS §3.5, §3.10)
Decrypt is at row read today (`find.rs:994`), for every find, whether or not the caller reads the field. Rows with an
encrypted field are read on hot paths: `UserAuthcFactor` at sign-in, `SipDeviceVerifier` on each REGISTER,
`WebPushSubscription` on each push, `XmppFastToken` on each connect, `EmailServer` on each send. "Each decrypt … writes
one line" is then one line per request. State that a decrypt happens when the field is read from the value, which
§3.5 implies but never says, and give the per-minute counting of §3.10's use log to named high-rate fields. The HMAC of
a value in the log is guessable for low-entropy fields (PINs, card security codes) by anyone with the `audit` key, and
shows equal values to anyone without it.

### D16. Other places a secret is copied that "secret handles" must close  (Medium; SS §3.1, S4)
`System.getProperty(name)` gives any script any property (`globals.rs:562-564`), and `Account.js:47` reads a secret that
way. Export, snapshots, entity REST, EntitySync, the Auto screens and job parameters hand out decrypted fields in bulk
(L4, L5, L7, L14, L19, L20). The plan logs decrypts but has no rule that a bulk path carries ciphertext or leaves the
field out. `PGPASSWORD` in a child's environment (K13) outlives S4's "no `pgpass`".

### D17. Code and data apart, and the refusals  (Medium; SS §3.7, §3.8)
What the server writes under `/opt/moqui` today (sub-pass, lines quoted there):

| Path | Writer | Path chosen by |
|---|---|---|
| `runtime/.env` | `factory.rs:1027-1028`; `moqui-mail/src/auth.rs:206`; `core/edge/setup.rs:538`; `host/edge_link/hook.rs:632`, `:824` | fixed; values from an administrator or a peer at runtime |
| `runtime/conf/*.xml` | `crates/moqui-devkit/src/deploy/conf_edit.rs:234` `save_conf_file`, sealed `CONF_EDIT` | a fixed set of files; content from an administrator |
| `runtime/components/addon/<name>`, `.staging-<name>` | `moqui-devkit/src/deploy/git.rs:57` `const DEPLOYED_DIR: &str = "components/addon";` | fixed; name, URL and branch from an administrator or an attestation |
| `runtime/git/<id>`, or any path | `crates/moqui-git/src/lib.rs:475-480` `Some(path) if Path::new(&path).is_absolute() => PathBuf::from(path)` | a row: `GitRepository.localPath` |
| `runtime/db/backup`, or any path | `backup.rs:522-526` | a service parameter, `backupDir` |
| An Export file or directory | `ent/data_writer.rs:240`, `:594` | a screen parameter, `path` |
| `runtime/cert`, `runtime/db/edge_member_key`, `runtime/db/snapshot`, `runtime/db/embedded`, `runtime/log`, `runtime/tmp`, `runtime/db/search`, `runtime/opensearch`, `runtime/chromium` | see section 2.5 and the sub-pass | fixed |
| The binary | no write found (not read in full) | – |

- "No setting that an administrator can change at runtime names a path the server writes to" is false today for
  `GitRepository.localPath`, `backupDir`, and the Export and data-document `path`. Each needs a rule.
- "Conf is read-only at runtime" removes System › Conf's Edit tab and the runtime secret generator
  (`set_conf_property`). Say so.
- "A second administrator approves" a component deploy: the attested deploy (V6) has no second person; its gate is a
  passed run and a signature under `component_deploy_attestation_key`. Say how the two relate, and add the sealed
  `COMPONENT_DEPLOY` permission and `component_deploy_enabled` (`conf:17-20`), which exist.
- §3.7's data-directory list leaves out `cert`, `db/snapshot`, `db/backup`, `db/edge_member_key`, `db/instance_id`,
  the staging directories and `chromium`.

§3.8, refusal by refusal: `webapp_allow_origins=*` is checkable. "A secret still at `CHANGEME` that the generator cannot
replace" is today exactly `entity_ds_crypt_pass_old` (`factory.rs:1959`), so as written every production start is
refused until S1 skips that alternate; and `instance_purpose` is `production` by default (`conf:11`). "The tarpits off":
the shipped conf has `tarpit-enabled="false"` for `AT_ENTITY` and `AT_GIT_REPOSITORY` (`conf:893-901`, sub-pass), so name
the artifact types. "A public bind with no TLS": the HTTPS listener stands by when `runtime/cert` is empty
(`host/tls.rs:80-82`, sub-pass), so the conf alone does not say. "`create#InitialAdminAccount` reachable from other than
loopback": no address check exists (`UserServices.xml:487`, `authenticate="anonymous-all"`; guarded only by "no account
yet"); the refusal needs new code in the service, not a start check.

### D18. The manager holds more than "a transit key for each instance"  (Medium; VI §4.5, §4.9, SS §1 rule 6, §3.12)
At each unseal the manager "sees the root key". The recovery bundle (`seal.json`) is kept on the manager "beside the
instance's backups". A manager process that is compromised therefore gets, at each instance's next restart, its root
key, and with the bundle and a backup every bootstrap secret and every row, with no lease. VI §3.7's "a server that is
compromised during a lease gets that lease's items and no others" is true of vault items and not of managed instances.
Say it in VI §4.9 and SS §3.12, keep backups off the manager, and prefer the "approval" unseal policy for production.

### D19. The web vault  (Low; VI §3.6, §3.12)
"With integrity hashes": the hashes come from the same server, so they guard against a cache or CDN, not the server.
"Script in a page of the same origin … can ask the worker for items": every screen of every app shares the origin, so a
script injection anywhere in BOSS reaches an open vault. Serve the vault screens from their own origin, or state the
limit as "any screen of this server". §3.5's "an online guess needs a sign-in first": name which sign-ins may fetch the
wrapped personal key (a password and factor session, not an app password or a key; SS §3.6 scope).

### D20. Argon2id parameters  (Low; VI §3.2, V0's test)
§3.2: a client that finds parameters "under the current minimum wraps again … on the next open". V0's test: "KDF
parameters under the minimum are refused". Both cannot hold. Use two numbers: a floor that is refused, and a current
target that is re-wrapped to. Add a ceiling, since the server stores the parameters and a huge value stalls a phone.

### D21. Secrets as files, and the pairing token  (Low; VI §4.2)
"No secret goes into a container's environment, labels or command", then "the pairing token in the start command". A
command is visible in `docker inspect` as the environment is. Pass the token as a file too, or name the exception. CI
job secrets are environment variables today (`ci/trust.rs:281`) and §4.2 does not say whether that changes.

### D22. Features the plans lean on that the code does not have, and code the plans do not know
- Not in the code: an HPKE crate, a Shamir crate, `zeroize`/`secrecy`/`subtle` as direct dependencies, a Unicode
  normalization crate, the operator socket and `moqui operator`, `moqui vault`, Podman secrets in the driver, passkeys,
  SAML (refused, K12; yet `SamlFlow` has two encrypted fields).
- In the code and not in the plans: the attested deploy and its shared secret (V6); `rewrite#EntityEncryptedFields`
  (L24), which the rewrap job replaces and which today needs no sign-in; an age implementation
  (`crates/moqui-lib/src/age.rs`) that already does X25519 recipient wraps for backup mirrors, beside which HPKE would
  be a second public-key construction; a per-member Ed25519 link key (`member_key.rs`); `revoke#AccountAccess`'s kinds
  (`IdentityServices.xml:105-115`: sessions, loginKeys, appPasswords, sshKeys, sipDevices, agents), which
  `revoke#AllAccess` in SS §3.12 only half lists.
- Between the plans: K14 (five fields against six); VI §4.9 gives the manager `tpm`, `passphrase` or `shamir` and omits
  `kms`, which SS §3.3 has; `seal.json` is at `runtime/seal.json` in SS §3.1 and under `/var/lib/moqui` in SS §3.7, and
  `runtime/moqui.sock` is under the code directory by §3.7's own rule.

## 6. Proposed edits

### Sealed-Secrets

- **E-SS-1, header.** Change the two links to `../docs/security/Attack-Surface-Data.md#threat-model-stored-secrets` and
  `#field-encryption`. Change "(`crates/moqui-entity/src/entity/crypto_tests.rs`)" to "(`crypto_tests.rs`, `entity/tests.rs`,
  `user/session_tests.rs`)". Why: 1.2.
- **E-SS-2, §1 rule 2.** Replace "(a chat bridge's webhook secret, a trunk's `authJson`)" with "(today only a trunk's
  `authJson`; a chat bridge sends its webhook public key)". Add to the list of what the outer zone holds: "its ACME
  account key and web TLS keys, its SSH host key, the TURN secret, and the DKIM key when it is the MTA". Add: "The edge
  node already stores a replica as one encrypted value under its own key (`EdgeReplicaValue.fieldsJson`)". Why: L10,
  L11, D13.
- **E-SS-3, §1 rule 4.** "…never crosses the edge link in a form the edge node can read. A managed instance on `transit`
  sends its wrapped root key to its manager over the manager link." Why: D13.
- **E-SS-4, §1 table.** Row "PASS / edge node, running process": add "each visitor password and code typed while it is
  compromised". Row "BOSS, disk or backup only": add "unless an entity snapshot or export file is on the disk, or a TLS
  key file in `runtime/cert`". Add a row "Managed instance, disk with its link key": "the root key, while its manager
  answers automatically and has not revoked it". Why: L5, D13.
- **E-SS-5, §2 "One key".** "(47 in the framework, 12 in mr-mantle, 5 in dev-aide)". Why: K4.
- **E-SS-6, §2 "Lookup by value".** Add `PartyIdentification.idValue` (equals and `in`). Why: K5.
- **E-SS-7, §2 "Secret properties".** Add `acme_account_key`, `component_deploy_attestation_key`,
  `pass_client_<id>_secret`, `pass_client_secret`, `front_node_key`, `llm_*_api_key` and `api-key-env` names, and the
  property a recovery adapter names. Change "Where" to "`is-secret="true"`, or a name with `pass`, `pw` or `key`
  (`factory.rs:1954`), or read by code with no declaration". Add a sentence: "Any script reads any of them with
  `System.getProperty`." Why: K7, D16.
- **E-SS-8, §2 "Sign-in paths".** Replace the list with section 3's 43 rows by class, drop SAML ("not available in this
  port"), and change the example's line to 718. Add: "The lock is read three ways, the end date is not checked on XMPP
  and SIP, and `ipAllowed` is skipped where no address is bound." Why: K12, S-b1 to S-b3.
- **E-SS-9, §2 new rows.** "Key files": `runtime/cert/<name>/privkey.pem` (ACME writes it from the encrypted row),
  `runtime/db/edge_member_key`, `runtime/db/embedded/pgpass`, `qz-private-key.pem`, `/etc/moqui/environment`.
  "Plaintext copies": snapshots and exports, entity REST, EntitySync, job parameters, `PGPASSWORD`, container
  environments. "Hashed credentials": the list of 2.3. Why: 2.3, 2.5, section 4.
- **E-SS-10, §2 line numbers.** 2949 → 3049, 383 → 391, 652 → 718; §3.1 751 → 769, 2963 → 3057; §3.2 191 → 192;
  §3.10 510 → 515; §3.11 2932 → 3026. Why: 1.2.
- **E-SS-11, §2 "Backups".** Use K13's sentence.
- **E-SS-12, §3.1.** Add "One data key per purpose; a purpose key is HKDF of its own data key." Add to "Secret handles":
  "`System.getProperty` refuses a secret name." Add to bootstrap secrets: "a member's own link key
  (`runtime/db/edge_member_key`)". Say which bootstrap secrets are per member and which every member shares. Why: D11,
  D13, D16.
- **E-SS-13, §3.2.** Add the rules of D10: the audit copy's own associated data; a changed primary key re-encrypts; a
  cached value keeps the key it was read under; a replica row uses its own key; `like`, ranges, order-by and group-by on
  an encrypted field are refused, `in` goes through the index; the "no fallback" latch is a flag the keyring
  authenticates; keyring rows carry state and generation in their associated data; a ciphertext is never clipped. Add to
  the blind index: the entity and field name are in the HMAC input; a low-entropy field's index is guessable with the
  key and shows equal values without it. Name `PartyIdentification.idValue` as the second blind-index field. Why: D10,
  D11.
- **E-SS-14, §3.3.** Add: peer credentials and who may run which command; one unseal attempt at a time with a doubling
  delay; `READY=1` after the unseal for the auto methods; the seal method is fixed in `seal.json`; what the embedded
  Postgres and OpenSearch children do; how a new cluster member gets the root key. Define or delete "a new root token".
  Put the socket in `/run/moqui`. Why: D12, D13.
- **E-SS-15, §3.4.** "The cluster transport starts after the database opens, so the cluster's TLS key and certificate are
  `SecretValue` rows." Or keep them in `seal.json` and say how the copies stay equal. Why: D13.
- **E-SS-16, §3.5.** "A decrypt happens when the field is read from the value." Add the transaction cache and sim
  copies. Why: L2, D15.
- **E-SS-17, §3.6.** Replace "One lockout count for the identity and for the client address, across HTTP, SSH, SIP, XMPP
  and gRPC" with D14's rule. Replace "Unicode NFKC, trim, then case fold" with PRECIS `UsernameCaseMapped`. Add: "Until
  the collision check passes the old lookup stays; the server starts." Add the factor table (ask, refuse, skip) and
  "the core refuses when `ipAllowed` is set and the path gives no address". Add SIP device names as an identity kind.
  Why: D14.
- **E-SS-18, §3.7.** Add the four runtime-set paths and a rule for each; say the Conf editor and the runtime secret
  generator go; relate "a second administrator approves" to the attested deploy; complete the data-directory list;
  `seal.json` in one place. Why: D17.
- **E-SS-19, §3.8.** "A secret still at `CHANGEME`, other than a `decrypt-alt` pass that is skipped"; "the tarpits off
  for screens, transitions and services"; "`create#InitialAdminAccount` answers only loopback (new code in the
  service)". Why: D17.
- **E-SS-20, §3.10.** Per-minute counting for named high-rate fields; the bulk paths (Export, snapshot, entity REST,
  EntitySync) leave an encrypted field out or carry its ciphertext; a job parameter is never a secret. Why: D15, D16.
- **E-SS-21, §3.11 table.** Add rows: `acme_account_key`; web, SMTP, SIP, XMPP and TURN TLS keys; `turn_auth_secret`;
  `channels_media_key`; `xmpp_upload_secret` and `xmpp_scram_decoy_key`; `mcp_request_state_key`; `edge_node_key`,
  `front_node_key` and the member key; the deploy attestation secret (both ends); the PASS client secret (both ends);
  the database passwords (bootstrap); password and credential hashes (no key; ended by `revoke#AllAccess`). Why:
  section 2.
- **E-SS-22, §3.12.** `revoke#AllAccess` ends "sessions, login and device keys, app passwords, SSH keys, SIP devices,
  FAST tokens, shared-device credentials, PASS delegations, runner and job tokens, ingest keys, share and call links".
  In "A manager": add D18's sentence. Why: D22, D18.
- **E-SS-23, §4.** S1's work: "replaces `rewrite#EntityEncryptedFields`, which needs a sign-in from then on". S3's and
  S4's tests: name the exceptions or drop "runtime directory hold no secret". S7: the matrix is built from section 3's
  list. Why: L24, D13.
- **E-SS-24, §6.** "A Unix socket, and the host's own sshd running `moqui operator`". AEAD row: "a key per entity and
  field, and a write count on the Keys screen". Why: D12, D11.
- **E-SS-25, §7.** Add: "Rollback of a row to an older ciphertext of itself by a database writer." Why: D10.

### Vault-Instances

- **E-VI-1, §2 "CI secrets and environments", "Deploy plan".** Use V6's and V7's sentences. Why: V6.
- **E-VI-2, §2 "Crypto crates".** Add V13's sentence.
- **E-VI-3, §2 "Edge link".** Add the member key and the shared `.env`. Why: V10.
- **E-VI-4, §3.2.** "Public-key wraps use HPKE … and every wrap is signed by its maker's signing key." Associated data
  adds "the item's type and binding (operational)". Argon2id: a floor that is refused, a target that is re-wrapped to,
  a ceiling. Why: D2, D3, D20.
- **E-VI-5, §3.3.** `VaultPersonalKey`: "the public keys (X25519 and Ed25519)". `VaultMember`, `VaultDelivery`,
  `VaultLease`, the deposit key and `VaultRecoveryKey`: add "and its maker's signature". Add `VaultKeyCheck`.
  `VaultMachineAccess`: "wrapped by the vault crate's AEAD … not an entity `encrypt` field". Why: D1, D3, D4, D8.
- **E-VI-6, §3.5.** "an X25519 key pair to receive and an Ed25519 key pair to sign". "A changed key is checked again
  before anything is wrapped to it." Name the sign-ins that may fetch the wrapped key. Why: D4, D19.
- **E-VI-7, §3.7.** Step 1: "The server signs the lease with its `vault-lease` key." Step 2: "The client checks the
  signature, opens each named item's header and shows the name and binding from it." Add D9's rule and the restart
  sentence. Why: D1, D2, D9.
- **E-VI-8, §3.8, §6 last bullet.** Either "Machine access needs Sealed-Secrets S1" or E-VI-5's wrap; delete "the screen
  says so" as the only guard. Why: D8.
- **E-VI-9, §3.9.** Add the compare-and-swap, the kept previous wraps, a new item key at the first write after a
  key-version change, and the offer to re-encrypt bodies. Why: D7.
- **E-VI-10, §3.10.** "Its private half is split k of n across the holders." "Recovery is off by default for a personal
  vault." "A client takes the recovery public key only with a signature it can check." Why: D6, D3.
- **E-VI-11, §3.12.** Add limits: a database writer cannot redirect a lease or a deposit once D1 to D3 are built, and
  what one can do before; a removed member with a later database copy; rollback of membership; "any screen of this
  server" for the same-origin limit; integrity hashes do not guard against the server. Why: D7, D19.
- **E-VI-12, §4.2.** The pairing token as a file, or a named exception. Say whether CI job secrets stay environment
  variables. Why: D21.
- **E-VI-13, §4.4.** "The link key on the instance" bullet: add "This is a key on disk; with the automatic policy a
  stolen disk unseals until the manager revokes it", and the TPM binding. Why: D13.
- **E-VI-14, §4.5.** Recovery shares: holders' keys signed by the environment's approvers, pinned at pairing; each
  holder confirms. Replace "the holders' shares are entered through the manager's screen" with "on the instance's
  operator socket, or sealed to the instance by `moqui vault`". Why: D5.
- **E-VI-15, §4.9.** Add D18's sentence and `kms` to the manager's seal methods. Why: D18, D22.
- **E-VI-16, §6 V1, V2 tests.** Add: a lease with a changed public key is refused by the client; a wrap not signed by a
  manager is refused; a binding moved to another item fails; machine-access ciphertext moved to another environment
  fails. Why: D1 to D3, D8.

## Not settled

- Whether a `pg_basebackup` archive includes `pgpass`: it is at `dir.join("pgpass")` (`embedded.rs:769`); `dir` against
  the data directory was not traced.
- Which entity authz rules gate entity REST, Export, Snapshots and the Auto screens (decides who gets L4, L5, L19, L20).
- How `rewrite#EntityEncryptedFieldsAll` (`authenticate="false"`) is reached remotely; `allow-remote` is not set, the
  default was not checked.
- The hash behind `VoicemailBox.pinHash` and `ResourceShare.passwordHash`.
- What an edge node stores of queued mail, voicemail and recordings, and in what form.
- Whether `GitRepository.localPath` is limited by a service before the row is written.
- `Edge-Node.md` §4a against today's replicated sets (SS §1 rule 2 cites it).

## For other slices

- `EntityServices.xml:321`, `:350`: `rewrite#EntityEncryptedFieldsAll` is `authenticate="false"` and
  `rewrite#EntityEncryptedFields` is `anonymous-all`.
- `XmppServices.xml:51-52`: `canLogin` is true for a locked account (S-b1); FAST sign-in and `check#Credential` use it.
- `core/script/host/globals.rs:562-564`: `System.getProperty` returns `entity_ds_crypt_pass`, `session_cookie_key` and
  every other secret property to any script.
- `EntitySyncServices.xml:69-70`: `get#EntitySyncData` is `allow-remote="true"` and returns decrypted fields; only `put`
  restricts sensitive entities.
- `InstanceServices.xml:763-764`: `get#AppInstanceEnv` returns `DatabaseHost.adminPassword` as an out-parameter;
  `ServerEntities.xml:371-373` seeds `adminPassword="moquiroot"`.
- `host/ssh/server.rs:969`: SSH public-key login is not under `with_client_ip`, so `ipAllowed` is skipped.
- `crates/moqui-llm/src/gateway.rs:740`: a Bearer app password signs in with no username.
- `crates/moqui-git/src/lib.rs:475-480`: an absolute `GitRepository.localPath` is used as given.
- `tools/screen/Tools/Data/Export.xml:68-71`: the export `path` is a server path from the form; the file holds decrypted
  fields.
- `UserServices.xml:487`: `create#InitialAdminAccount` is `anonymous-all` with no address check.
- The map's threat model (old lines 1183-1185, 1234): "46" fields is 64; `session.rs:2955` and `:2963` are 3049 and
  3057; the "Generated secrets" asset row leaves out `acme_account_key`, `edge_link_key`, `chat_store_key_secret`,
  `turn_auth_secret`, `channels_media_key`, `xmpp_upload_secret`, `xmpp_scram_decoy_key`, `web_push_vapid_key`.
