# Slice 2: host routes, screen dispatch and authorization, the root screen tree, token routes, REST

Paths are relative to `<mr-moqui>`. `core/` stands for `crates/moqui-core/src/`,
`webroot/` for `runtime/components/base/webroot/`. Nothing was run; every statement is from reading.

## Read

Read whole:
- `core/screen/mod.rs`, `core/screen/dispatch.rs`, `core/screen/token_route.rs`, `core/screen/schema.rs`,
  `core/web/reserved.rs`.
- `core/screen/public_site.rs` lines 1-415 (the code; not the last tests).
- `webroot/screen/webroot.xml`, and under `webroot/screen/webroot/`: `rest.xml`, `apps.xml`, `qapps.xml`, `Login.xml`,
  `ChangePassword.xml`, `SecondFactor.xml`, `ReAuth.xml`, `Device.xml`, `WebPush.xml`, `rum.xml`, `sso.xml`,
  `emailOAuth.xml`, `find.xml`, `echopath.xml`, `error.xml`, `error/*.xml`, `PublicShell.xml`, `apps/ScreenTree.xml`,
  `apps/ScreenTree/ScreenTreeNested.xml`, `apps/Terminal.xml`.
- `webroot/template/screen/BasicTransitions.xml`, `webroot/data/WebrootSecurityData.xml`,
  `webroot/data/WebrootSecurityDemoData.xml`, `webroot/script/AuthFilter.js`, `webroot/script/ProxyServlet.js`.
- `runtime/components/base/tools/service/moqui.rest.xml`, and the `AT_REST_PATH` groups of `ToolsSecurityData.xml`,
  `MonitoringSecurityData.xml`, `DevToolsSecurityData.xml`.
- `runtime/components/base/framework/service/org/moqui/ui/StatusServices.xml` lines 50-232 (`get#StatusBar`,
  `get#ListViewColumns`).

Read in part (the functions named in the evidence lines):
- `core/screen/render.rs`: `run_job`, `run_job_now`, `render_screens`, `path_items_available`, `check_web_settings`,
  `redirect_to_https`, `redirect_to_login`, `check_authentication`, `Frames`, `run_transition`, `run_gated_transition`,
  `run_transition_steps`, `insecure_transition`, `respond`, the redirect helpers, `csrf_rejected`. Not read: the JSON
  envelope, history, render-mode picking.
- `core/screen/url.rs`: `ScreenUrlInfo`, the walk, `prepare_screen_path`, `cleanup_path_names`, `find_subscreen_path`.
- `core/screen/static_files.rs`: `safe_segments`, `file_under`, `is_screen_source`, `respond`. Not read: ranges, ETag.
- `core/screen/statics.rs`: `serve_template`, `template_for`, `screen_package`, `unwrap_context`,
  `run_actions_transition`; `statics/prepare.rs` `prepare_screen`. Not read: `form_package`, eligibility.
- `core/screen/menu.rs` (`menu_data` head, `permitted_under`, `offered`), `core/screen/sri/sections.rs`
  (`render_single`, `write_not_offered`), `core/screen/info.rs` (`root_for_host`, `host_refuses_framework_routes`),
  `core/screen/definition.rs` (implicit transitions, `is_valid_in_current_context`), `core/screen/shell.rs` and
  `ext.rs` (only the 401/403/404 gates).
- `core/web/mod.rs`: `is_same_origin_redirect`, `send_error`, `view_email_message`, `send_resource_response`,
  `parse_body`, `client_ip`, `ip_matches`, `refused_origin`, the error functions. `core/service/rest.rs` lines 36-135
  and 181-784. `crates/moqui-entity/src/entity/query_rest.rs` (`rest`, `resolve_target`, `find_rest`, `list_find`,
  the dependents expansion), `sensitive.rs`, `search_form.rs` (`search_form_map`), `crates/moqui-db/src/sql/condition.rs`
  (`OrderBy::parse`, `order_by`, `write_field`). `core/service/sso.rs` (`login`, `callback`, `logout`),
  `core/service/system_sync/message.rs` lines 200-420, `core/service/images.rs` (rich text image),
  `crates/moqui-dav/src/elfinder.rs` (`run_command` head, `put`, `writes_restricted`).
- `crates/moqui-host/src/http.rs`: the router build (lines 330-432), `health`, `metrics`, `status_allowed`,
  `refuse_on_site_host`, `dispatch_screen`, `read_multipart`.

Not reached: `core/screen/frame.rs` (the "Parent frames" paragraph of the map was not checked against it),
`core/web/servlet.rs`, `core/web/origin.rs`, `core/web/multipart.rs`, `core/screen/shell.rs` and `ext.rs` bodies,
`core/screen/saved_finds.rs`, `core/screen/scan.rs`, `assist.xml` past its first transition, `ChatKeys.xml` past its
head, `webroot/screen/includes/*`, the JavaScript under `webroot/screen/webroot/js/`, `crates/moqui-core/src/sso.rs`
(the provider client and its state check), each service behind `/rest/s1/moqui`, and the host modules behind the
host routes (`notws`, `termws`, `git_http`, `dav_http`, `channels`, `monitor`, `llm`, `xmpp`), which other slices own.

## A. Missing from the map

### A1. What a render and a transition check, and `lastStandalone`  [ANON]
Draft: A request path is resolved to its screens before any check (`ScreenUrlInfo::parse`). The screens that render
are the path's screens from the render start (`render_defs`). The render start is the root, unless the request's
`lastStandalone` parameter (`true`, a positive N for the last N screens, a negative N), an always-standalone render
mode, or a `standalone="true"` screen on the path moves it down. `check_authentication` and the login redirect look
only at the screens that render. With `lastStandalone=1` only the last screen's `require-authentication` decides
whether a user is needed. Artifact authorization is required only of the last screen of the path, and only when that
screen requires authentication; the screens above it are pushed without a required record. A transition's frame
requires authorization only when its own screen requires authentication. A subscreens item limited to a user group
(`SubscreensItem.userGroupId`) refuses the path for a user outside the group.
Evidence: `crates/moqui-core/src/screen/render.rs:783` `let mut last_standalone = parse_last_standalone(&text_of(job.parameters.get("lastStandalone")), 0);`
Evidence: `crates/moqui-core/src/screen/url.rs:185` `pub fn render_defs(&self) -> &[Arc<ScreenDef>] { &self.path_defs[self.render_path_difference.min(self.path_defs.len())..] }`
Evidence: `crates/moqui-core/src/screen/url.rs:373` `if self.last_standalone > 0 { ... while self.render_len() > limit { self.render_start += 1; } }`
Evidence: `crates/moqui-core/src/screen/render.rs:1518` `for def in info.render_defs() { if def.authentication == Authentication::Required { return Err(...AuthenticationRequired` 
Evidence: `crates/moqui-core/src/screen/render.rs:1622` `self.push_screen(def, is_last && def.authentication == Authentication::Required)?;`
Evidence: `crates/moqui-core/src/screen/render.rs:1895` `frames.push_screen(def, false)?;` and `:1923` `Authz::required_if(screen.authentication == Authentication::Required),`
Evidence: `crates/moqui-core/src/screen/render.rs:1169` `if item.is_some_and(|item| !item.is_valid_in_current_context()) { return Err(Error::of_kind(ErrorKind::Unauthorized,`
Goes in: HTTP authentication and authorization (replacing the sentence at old line 25).

### A2. Transition request rules  [ANON]
Draft: A transition with no `method` takes any HTTP method; a method that no transition of the name takes is 405. A
transition that is not `read-only` and has actions is refused (400) when the request is not https while the webapp has
https on, or when it has a URL query parameter other than `lastStandalone` and `renderMode`, or a `~name=value` path
segment. A `path-parameter` value is not counted as a URL parameter. The session token is checked only for `POST`,
`PUT`, `PATCH` and `DELETE`, only for a transition that has actions (or the scan resolver), and only when the request
came with a session cookie and did not sign in by a key, Basic or `authUsername`. `read-only` does not turn the token
check off; `require-session-token="false"` does. A `GET` is never token-checked. The token is read from the
`moquiSessionToken` parameter, else the `moquiSessionToken`, `SessionToken` or `X-CSRF-Token` header, and compared in
constant time. A request with an `Origin` header outside the allowed list is 401 before any of this
(`web::refused_origin`); a top-level navigation sends no `Origin`. The session cookie is `SameSite=Lax`.
Evidence: `crates/moqui-core/src/screen/render.rs:2088` `.any(|(name, _)| !matches!(name.as_str(), "lastStandalone" | "renderMode"));`
Evidence: `crates/moqui-core/src/screen/render.rs:2076` `if transition.read_only || !runs_actions(transition) { return None; }`
Evidence: `crates/moqui-core/src/screen/render.rs:2668` `if !matches!(job.method.to_ascii_lowercase().as_str(), "post" | "put" | "patch" | "delete") { return Ok(false); }`
Evidence: `crates/moqui-core/src/screen/render.rs:1702` `if !job.header_authenticated && !job.new_session && csrf_rejected(job, &transition)? {`
Evidence: `crates/moqui-core/src/screen/render.rs:2700` `Ok(!constant_time_eq(presented.as_bytes(), expected.as_bytes()))`
Evidence: `crates/moqui-core/src/screen/mod.rs:222` `if let Some(origin) = web::refused_origin(factory, &request) { ... return web::early_error(factory, &request, 401, "Origin not allowed");`
Evidence: `crates/moqui-core/src/user/session.rs:3002` `let mut out = String::from("; HttpOnly; SameSite=Lax; Path=/");`
Goes in: HTTP authentication and authorization.

### A3. The automatic transitions of every screen  [ANON]
Draft: Every screen has five transitions it does not declare: `actions`, `formSaveFind`, `formSelectColumns`,
`screenDoc` and `scanResolve`. `actions` (any method, `read-only`, no session token) runs the pre-actions of the path,
the screen's actions and its sections' actions, and answers the whole context as JSON, with the credential parameter
names removed (`web::CREDENTIAL_PARAMETER_NAMES`). `actions/<form>` answers one form-list's rows. `formSaveFind` and
`formSelectColumns` are `POST` with the session token and write the caller's saved finds and columns; they look for a user first, and what they
answer without one was not read. `screenDoc` and `scanResolve` are `read-only`. Each is authorized as a transition of its screen: with no
required record when the screen does not require authentication.
Evidence: `crates/moqui-core/src/screen/definition.rs:1030` `for implicit in [Implicit::Actions, Implicit::FormSelectColumns, Implicit::FormSaveFind, Implicit::ScreenDoc, Implicit::ScanResolve] {`
Evidence: `crates/moqui-core/src/screen/definition.rs:346` `Implicit::Actions | Implicit::None => ("actions", true, true),` and `:350` `method: if read_only { "any" } else { "post" }.to_string(),`
Evidence: `crates/moqui-core/src/screen/statics.rs:768` `prepare_screen(state, def)?; let mut package = unwrap_context();`
Evidence: `crates/moqui-core/src/screen/statics.rs:547` `for (key, value) in script::context_combined() {`
Evidence: `crates/moqui-core/src/screen/statics.rs:814` `web::strip_credential_parameters(&mut body); send_json(&body, Vec::new());`
Evidence: `crates/moqui-core/src/screen/saved_finds.rs:577` `let Some(user) = user_id() else {` (the body past it was not read)
Goes in: Screen tree.

### A4. Path forms the screen walk takes  [ANON]
Draft: The request path is not percent-decoded before the walk (`WebRequest::new(method, uri.path())`). `.` and empty
segments drop, `..` pops and never goes above the root, and a `~name=value` segment becomes a parameter. A path that
starts with `//` is a search for the named screen anywhere under the root screen, to a depth of 24: `//tools` is
`/apps/tools`. A `moqui.screen.ScreenPathAlias` row for the path replaces it; the row is read with authorization
disabled. A name that is neither a subscreen nor a transition ends the walk at a file under the screen's directory, or
at the screen when it allows an extra path.
Evidence: `crates/moqui-host/src/http.rs:1097` `let mut web = WebRequest::new(parts.method.as_str(), parts.uri.path());`
Evidence: `crates/moqui-core/src/screen/url.rs:553` `if let Some(trimmed) = screen_path.strip_prefix("//") { ... find_subscreen_path(&facade, factory, &root, &names, 0);`
Evidence: `crates/moqui-core/src/screen/url.rs:654` `if path_name == ".." { clean.pop(); continue; }`
Evidence: `crates/moqui-core/src/screen/url.rs:608` `let _authz = ...disable_authz); ... entity.find("moqui.screen.ScreenPathAlias")`
Goes in: Screen tree.

### A5. Static files under a screen  [ANON]
Draft: A file under the directory beside any screen on the path (`X.xml` and `X/`) is sent when the next path name is
not a subscreen or a transition. For the root that is `webroot/screen/webroot/`: `css/`, `images/`, `js/`, `libs/`,
`favicon.ico`, `MoquiLogo100.png`, `manifest.webmanifest`, `sw.js` and `README.md`. A file is sent after
`check_authentication` of the screens that render and with no artifact authorization, so a file under a screen that
requires authentication goes to any signed-in user. A file is refused when a name is empty, starts with `.`, or holds
`/`, `\`, NUL, `:` or a control character, as written or percent-decoded once; when its extension is `xml`, `ftl`,
`fancy`, `fancy-locked`, `groovy`, `java`, `kt`, `properties` or `sql`; when it is a screen's source (`X.qvue` beside
`X.xml`, `X.tui.json`, a file a `render-mode` text names); or when its canonical path is outside the screen's
directory. Only `GET` and `HEAD` are served. `?v=` or `.min.` in the name gives `public, max-age=31536000, immutable`.
Evidence: `crates/moqui-core/src/screen/static_files.rs:30` `const BLOCKED_EXTENSIONS: [&str; 9] = ["xml", "ftl", "fancy", "fancy-locked", "groovy", "java", "kt", "properties", "sql"];`
Evidence: `crates/moqui-core/src/screen/static_files.rs:51` `!name.is_empty() && !name.starts_with('.') && !name.contains(['/', '\\', '\0', ':']) && !name.chars().any(char::is_control)` and `:57` `plain(segment) && plain(&decoded)`
Evidence: `crates/moqui-core/src/screen/static_files.rs:103` `.is_some_and(|(file, dir)| file.starts_with(dir)); if !inside { return None; }`
Evidence: `crates/moqui-core/src/screen/render.rs:799` `check_authentication(&info)?;` then `:807` `if let Some(file) = info.file_resource...{ super::static_files::respond(factory, job.request, file, versioned)?; ... return Ok(()); }` (before any `Frames` push)
Evidence: `ls runtime/components/base/webroot/screen/webroot` lists `README.md`, `MoquiLogo100.png`, `sw.js`, `manifest.webmanifest`, `favicon.ico`, `css`, `images`, `js`, `libs`.
Goes in: Screen tree (replacing "A full listing of those files was not made").

### A6. Root screens and transitions the map does not list  [ANON]
Draft: These root screens also do not require a user: `find` (`false`, standalone), `ReAuth` (`false`, standalone),
`Device` (`false`), `ChatKeys` (`false`, standalone), `WebPush` (`false`, standalone), `rum` (`false`, standalone),
`qapps` (`false`), and on a dev instance `devstatic` (`anonymous-view`, mounted by `dev-aide`'s `MoquiConf.xml`, the
static files of `runtime/components/dev/dev-aide/screen/devstatic/`). `POST /find/rank` is 401 without a `userId`; it
calls `org.moqui.search.SearchServices.rank#Texts` with authorization on, with the request's `query`, `texts` (at
most 5000) and `limit`, and the texts go to the configured embedder. `GET /ReAuth/check`, `POST /ReAuth/password` and
`POST /ReAuth/sendCode` are 401 without a `userId` and call `org.moqui.sso.RecentAuthServices` with authorization
disabled. `/Device/redeem` takes `code` with no user and calls `org.moqui.admin.DeviceServices.redeem#Device`.
`/SecondFactor/verifyUserAuthcFactor` takes `code`, calls `validate#ExternalUserAuthcCode` for the session's
pre-authenticated user and logs that user in; the screen is `anonymous-all`. `/apps/setScreenTheme` is 401 without a
`userId` and calls `set#UserScreenTheme` with authorization disabled. `GET /richTextImage/{imageId}` is 401 without a
`userId`; the id is 32 hex digits from 16 random bytes, and any signed-in user who has it gets the image inline.
Evidence: `webroot/screen/webroot/find.xml:8` `require-authentication="false" track-artifact-hit="false" standalone="true"` and `:12` `if (!ec.user.userId) { ec.web.sendJsonError(401, 'Authentication required') } else {`
Evidence: `crates/moqui-core/src/search/rank.rs:30` `pub const MAX_TEXTS: usize = 5000;`
Evidence: `webroot/screen/webroot/ReAuth.xml:10`, `Device.xml:20`, `ChatKeys.xml:17`, `WebPush.xml:8`, `rum.xml:8`, `qapps.xml:16`: each `require-authentication="false"`.
Evidence: `runtime/components/dev/dev-aide/MoquiConf.xml:25` `<subscreens-item name="devstatic" location="component://dev-aide/screen/devstatic.xml" menu-include="false"/>`; `runtime/components/dev/dev-aide/screen/devstatic.xml:18` `require-authentication="anonymous-view"`
Evidence: `webroot/screen/webroot/SecondFactor.xml:16` `require-authentication="anonymous-all"` and `:29` `<script>ec.user.internalLoginUser(validateOut.username)</script>`
Evidence: `crates/moqui-core/src/service/images.rs:316` `let mut bytes = [0u8; 16]; getrandom::fill(&mut bytes)` and `:323` `if id.len() != 32 || !id.bytes().all(|byte| matches!(byte, b'0'..=b'9' | b'a'..=b'f'))`
Goes in: Screen tree, "Public and weakly authenticated root paths" and the paragraph after it.

### A7. `SCREEN_TREE` artifact group  [USER]
Draft: `webroot/data/WebrootSecurityData.xml` grants `ALL_USERS` view (`AUTHZT_ALLOW`, `AUTHZA_VIEW`) on the group
`SCREEN_TREE`: `apps/ScreenTree.xml`, `apps/AppList.xml` and `apps/Terminal.xml`, each with `inheritAuthz="Y"`. What
those screens and their view transitions call with a view action inherits the grant. The `Terminal` transitions
`open`, `confirm`, `rename` and `close` are `POST` with `authz-action="view"`.
Evidence: `webroot/data/WebrootSecurityData.xml:25` `<moqui.security.ArtifactAuthz artifactAuthzId="SCREEN_TREE_1" userGroupId="ALL_USERS" artifactGroupId="SCREEN_TREE" authzTypeEnumId="AUTHZT_ALLOW" authzActionEnumId="AUTHZA_VIEW"/>`
Evidence: `webroot/data/WebrootSecurityData.xml:18`, `:20`, `:23`: the three members, each `artifactTypeEnumId="AT_XML_SCREEN" inheritAuthz="Y"`
Evidence: `webroot/screen/webroot/apps/Terminal.xml:32` `<transition name="open" method="post" begin-transaction="false" authz-action="view">`
Goes in: Screen tree.

### A8. The `/rest/s1/moqui` resource tree  [ADMIN]
Draft: The only `*.rest.xml` under `runtime/components/base` is `tools/service/moqui.rest.xml`, root `moqui`. REST
files are read from each component's `service/` directory; a later file with the same root name replaces an earlier
one. Its resources are `reports` (query, documents, datasets), `monitor/annotations`, `dataDocuments` (entity
list/create/one/update, clone, feed index and documents, index mappings and search), `basic` (enums, enumTypes, geos,
statuses, uoms: entity list/create/one/update), `email` (messages, templates with `send`, servers with `poll`),
`print` (printers with `print/document|resource|screen`, jobs with send/hold/release/cancel, server), `entity/syncs`
(list/create/one/update, `run`, `data/put`, `data/get`), `systemMessages` (list/one/update, send, consume, resetError,
outgoing queue/queueAck/sendAll, incoming receive/consumeAll), `users` (list, create `create#UserAccount`, one, update,
`password/update`, `password/reset`), `wiki/pages`, `git`, `hosting`, `components/deploy` and `aide/projects`. Seed
grants on `AT_REST_PATH`: `/moqui` to `ADMIN` (`MOQUI_API`), `/moqui/git` and `/moqui/hosting` to `ALL_USERS`,
`/moqui/reports` to `ADMIN` (`DASHBOARDS_APP`), `/moqui/aide` to `ADMIN` and view to `AIDE_READERS`. The path grant is
inheritable, so the service a path names runs under it. The services behind the paths were not read.
Evidence: `find runtime/components/base runtime/components/dev -name '*.rest.xml'` gives `base/tools/service/moqui.rest.xml` and `dev/template/service/@component@.rest.xml` only.
Evidence: `crates/moqui-core/src/service/rest.rs:229` `let dir = component.location.join("service"); load_dir(&mut resources, &dir);` and `:268` `"REST root resource replaced by a later file"`
Evidence: `runtime/components/base/tools/service/moqui.rest.xml:235` `<method type="post"><service name="org.moqui.impl.UserServices.create#UserAccount"/></method>`; `:194` `<resource name="put"><method type="post"><service name="org.moqui.impl.EntitySyncServices.put#EntitySyncData"/>`
Evidence: `runtime/components/base/tools/data/ToolsSecurityData.xml:64` `<artifacts artifactTypeEnumId="AT_REST_PATH" inheritAuthz="Y" artifactName="/moqui"/>`; `MonitoringSecurityData.xml:6` `artifactName="/moqui/reports"`; `DevToolsSecurityData.xml:30` `artifactName="/moqui/aide"`
Goes in: REST.

### A9. Service REST resources with no login  [ANON]
Draft: `GET /rest/s1/moqui/hosting/offer` is `anonymous-view` and calls
`org.moqui.git.GitRestServices.get#HostingOffer`. `POST /rest/s1/moqui/components/deploy` is
`require-authentication="false"` and calls `org.moqui.dev.ComponentServices.deploy#AttestedComponent`; the file's
comment says the service checks a signed attestation (the service was not read). A resource or method with `false`,
`anonymous-all` or `anonymous-view` needs no user and no `AT_REST_PATH` record; the `anonymous-*` modes log the
anonymous user in and mark the path frame inheritable.
Evidence: `runtime/components/base/tools/service/moqui.rest.xml:347` `<resource name="offer" require-authentication="anonymous-view">`; `:362` `<resource name="deploy" require-authentication="false">` `<method type="post" require-authentication="false"><service name="org.moqui.dev.ComponentServices.deploy#AttestedComponent"/>`
Evidence: `crates/moqui-core/src/service/rest.rs:765` `"false" | "anonymous-all" | "anonymous-view" => Ok(()),` and `:469` `Authz::required_if(!more && auth_required(&self.require_authentication)),`
Goes in: REST, and "Public and weakly authenticated root paths".

### A10. Service REST dispatch details  [USER]
Draft: A `POST` with `X-HTTP-Method-Override` runs as the named method, for the path authorization and the operation,
on `/rest/e1`, `/rest/m1`, `/rest/v1` and `/rest/s1`; the session token check uses the real method. A JSON array body
of objects runs the operation once per element, each with the request's other parameters; the number of elements is
bounded only by the body limit. The whole request parameter map (query, body, path ids) is the service's input. An
`<entity>` operation of a REST file (`list`, `one`, `count`, `create`, `update`, `store`, `delete`) refuses
identity-admin and audit entities, lets only `ADMIN` write secret-config entities, drops the password fields from a
`UserAccount` write and its identity fields unless the caller is in `ADMIN`, and strips the password fields from every
result. A `list` returns at most 100 rows, or the page asked for, and every row with `pageNoLimit=true`. An unknown
child resource answers 404 with the names of the resources at that level, before any user or authorization check of
that level.
Evidence: `crates/moqui-core/src/screen/dispatch.rs:363` `if method == "post" { if let Some(over) = request.header("x-http-method-override") { ... return over.to_ascii_lowercase();`
Evidence: `crates/moqui-core/src/screen/dispatch.rs:189` `for item in items { ... out.push(service_one(call.extra, &parameters, verb)?); }`
Evidence: `crates/moqui-core/src/service/rest.rs:731` `let no_limit = params.get("pageNoLimit").is_some_and(|value| to_plain_string(value) == "true"); let find = if find.limit_value().is_none() && !no_limit { find.limit(100) } else { find };`
Evidence: `crates/moqui-core/src/service/rest.rs:670` `if sensitive::is_identity_admin_entity(&full_name) || sensitive::is_audit_entity(&full_name) || (sensitive::is_secret_config_entity(&full_name) && !crate::user::is_in_group("ADMIN")?) { return refused("writable"); }`
Evidence: `crates/moqui-core/src/service/rest.rs:484` `"Resource {segment} not valid, index {index} in path {}; resources available are {names}"`
Goes in: REST.

### A11. Entity REST details  [USER]
Draft: The transition does not require authorization (the REST screen does not require authentication), so each
entity operation needs its own `AT_ENTITY` record or an `authorize-skip` on the entity. In the base components
`authorize-skip="view"` is on `LocalizedMessage`, `LocalizedEntityField` and the four `DbViewEntity*` entities, and
`authorize-skip="create"` on `moqui.entity.EntityAuditLog`. A write runs the implicit entity-auto service, which has
no service authorization of its own. A list is 100 rows with no page asked for; `pageNoLimit` is removed; a `pageSize`
above `entity-facade` `rest-max-page-size` (1000) is cut to it. `orderByField` names are kept only when they are
fields of the entity, and are written as quoted identifiers; conditions are made from the entity's own field names,
a fixed set of `_op` operators and bound values. `dependents=true` (two levels), `dependentLevels=N` and `master=name`
add the related records of each row; the restricted-entity rule is applied to the entity the path names, not to the
related entities the expansion reads. Extra path names after the key are relationship names; the entity they end at is
the one checked.
Evidence: `crates/moqui-core/src/service/define.rs:287` `authenticate: Authenticate::Off,` (in `ServiceDef::implicit`)
Evidence: `runtime/components/base/framework/entity/EntityEntities.xml:21` `<entity entity-name="EntityAuditLog" package="moqui.entity" use="transactional" authorize-skip="create" cache="never" create-only="true">`
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:564` `Ok(match find.limit_value() { None => find.limit(100), Some(limit) if limit > max_page_size() => { ... find.offset(index.saturating_mul(max_page_size())).limit(max_page_size()) }`
Evidence: `crates/moqui-entity/src/entity/find.rs:909` `.filter(|entry| entry.field.entity_alias.is_some() || entity.has_field(&entry.field.name))`; `crates/moqui-db/src/sql/condition.rs:1027` `out.push_str(&quote_ident(dialect, &field.name));`
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:208` `if sensitive::is_restricted_entity_or_view(facade, &full_name) {` (the only restricted check of a find) and `:970` `let mut find = facade.find(&target.full_name)?;` (in `related_rows`)
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:2064` `if flag(parameters, "dependents") { 2 } else { 0 }`
Goes in: REST.

### A12. `allow-remote`  [LOCAL]
Draft: No Rust code reads a service's `allow-remote` attribute; the XSD says "Kept for compatibility; nothing reads
it". A service is reachable from a request only where something names it: a `<service>` of a `*.rest.xml` method
(the path's `AT_REST_PATH` record on its last node, a user unless the method says otherwise, then the service's own
`authenticate` and `AT_SERVICE` authorization), a transition's `service-call` or script, `/rest/sm` (the message
type's receive service), a token route's token service, a `public-site` resolver or host-check service, and an agent
tool with an `AgentToolExposure` row. There is no JSON-RPC or XML-RPC route.
Evidence: `grep -rn 'allow-remote\|allow_remote\|allowRemote' crates/ --include=*.rs` finds only comments and tests (`service/speech.rs:17`, `moqui-llm/src/tools/catalog.rs:18`, `moqui-host/src/load_runner/service_call.rs:23`, test files).
Evidence: `runtime/components/base/framework/xsd/service-definition-3.xsd:122` `Kept for compatibility; nothing reads it. There is no general remote service interface (no JSON-RPC or XML-RPC).`
Evidence: `crates/moqui-core/src/service/rest.rs:604` `fn run_service(name: &str, auth: &str, params: ...) { require_user(auth, ...)?; ... let mut result = call::sync(name, params)?;`
Goes in: REST (and wherever the map cites `allow-remote="false"` as a property; see B13).

### A13. Token routes: a refused token, names, order  [ANON]
Draft: A path is under a token route only when the segment after the route's name is 8 to 128 letters, digits, `-` or
`_` (with `.qvt`, `.qvue` or `.qjs` allowed after it); any other path falls to the ordinary screens. The token service
runs first, with `token` and `routeName`. A token it does not accept, or a service that fails, answers 404 with
`Cache-Control: no-store`: a short html page for a browser, `{"errorCode":404,"errors":"This link has expired or was
not found."}` otherwise. Nothing of the screen runs and the refusal is not counted as a failed sign-in in
`token_route.rs`. A `token` or `tokenRoute` request parameter is replaced. A route named `apps`, `qapps`, `rest`,
`rpc`, `status`, `error`, `health`, `metrics`, `fop`, `js`, `css`, `libs`, `images`, `Login`, `sso`, `notws` or
`Device`, or with a `/` in its name, is left out with an error log. Token-route dispatch comes before the public-site
route of the request. A shared device's request never reaches a token route.
Evidence: `crates/moqui-core/src/screen/token_route.rs:161` `let valid = (8..=128).contains(&token.len()) && token.bytes().all(|byte| byte.is_ascii_alphanumeric() || byte == b'-' || byte == b'_');`
Evidence: `crates/moqui-core/src/screen/token_route.rs:363` `let Some(context) = check_token(&found) else { return Ok(expired(request)); };` and `:340` `let mut response = WebResponse::new(404, body.into_bytes());`
Evidence: `crates/moqui-core/src/screen/token_route.rs:112` `let reserved = ["apps", "qapps", "rest", "rpc", "status", "error", "health", "metrics", "fop", "js", "css", "libs", "images", "Login", "sso", "notws", "Device"];`
Evidence: `crates/moqui-core/src/screen/mod.rs:663` `if let Some(found) = token_route::find(factory, &request.path) {` (before `:691` `public_site::resolve(factory, request)?`)
Goes in: Token routes.

### A14. `BasicTransitions.xml`  [USER]
Draft: `webroot/template/screen/BasicTransitions.xml` is a library a screen takes transitions from with
`transition-include`; an included transition keeps its attributes and is authorized as a transition of the including
screen. `emailScreenAsync` (`read-only`) calls `org.moqui.mail.EmailServices.send#ScreenRenderEmail` asynchronously
with the request's parameters: `toAddresses`, `ccAddresses`, `bccAddresses`, `emailTemplateId`, `title`,
`screenRenderMode`, `fileName`. The screen rendered is the including screen, with `pageNoLimit=true`, and the mail
goes to the addresses given. `emailScreenUserAsync` sends to the user's own address. `getEnumRelatedByTypeList` reads
`moqui.basic.Enumeration`. In this tree `emailScreenAsync` is included by five mr-marble report screens
(`AssetStatusByReceipt`, `ShipmentPackageSummary`, `AssetOnHandSummary`, `AssetOnHand`, `FindTransactionEntry`).
Evidence: `webroot/template/screen/BasicTransitions.xml:20` `<transition name="emailScreenAsync" read-only="true">` and `:22` `in-map="Object.assign({}, context, {screenLocation: sri.getActiveScreenDef().location, bodyParameters: ec.web.requestParameters})"`
Evidence: `runtime/components/base/framework/service/org/moqui/mail/EmailServices.xml:263` `<if condition="!bodyParameters.pageNoLimit"><set field="bodyParameters.pageNoLimit" value="true"/></if>`
Evidence: `crates/moqui-core/src/screen/definition.rs:1024` `let mut included = found.clone(); included.screen_location = location.to_string();`
Evidence: `runtime/components/addon/mr-marble/screen/SimpleScreens/Accounting/Transaction/FindTransactionEntry.xml:32` `<transition-include name="emailScreenAsync" location="component://webroot/template/screen/BasicTransitions.xml"/>`
Goes in: Screen tree.

### A15. `/sso` and `/emailOAuth` transitions (resolves an open question)  [ANON]
Draft: `GET /sso/login` (`read-only`, no session token) takes `authFlowId`, `returnTo` and `reauth`; it keeps
`returnTo` in the session only when `is_same_origin_redirect` accepts it, keeps the flow's pending state in the
session and redirects to the provider. `GET /sso/callback` needs that pending state, removes it before anything else
(one callback per login), takes only `code`, `state`, `iss`, `error`, `error_description` and `error_uri` from the
request, never a return URL, signs the user in and redirects to the session's `returnTo` or the last screen.
`GET /sso/logout` (`read-only`, no session token) logs the session's user out and redirects to the provider's
end-session URL, else a same-origin `returnTo`, else `/Login`. A failure of any of the three is logged and redirects
to `/Login`. `GET /emailOAuth/callback` (`read-only`, no session token) passes `state`, `code`, `error` and
`error_description` to `org.moqui.mail.EmailClientServices.complete#OAuthSignIn` with authorization on; the service
was not read.
Evidence: `crates/moqui-core/src/service/sso.rs:300` `match safe_return_to(&param_text(parameters, "returnTo")) { Some(url) => set_session_attribute(RETURN_TO, Some(&url)), None => set_session_attribute(RETURN_TO, None), }`
Evidence: `crates/moqui-core/src/service/sso.rs:325` `let stored = session_attribute(PENDING).ok_or_else(|| LibError::new("no SSO login is in progress"))?; set_session_attribute(PENDING, None);`
Evidence: `crates/moqui-core/src/service/sso.rs:346` `matches!(name.as_str(), "code" | "state" | "iss" | "error" | "error_description" | "error_uri")`
Evidence: `crates/moqui-core/src/service/sso.rs:577` `crate::user::logout()...?; crate::web::send_redirect(provider_url.as_deref().unwrap_or(&after));`
Evidence: `webroot/screen/webroot/emailOAuth.xml:24` `<transition name="callback" read-only="true" require-session-token="false" begin-transaction="false">`
Goes in: Screen tree ("Public and weakly authenticated root paths"); remove from Open questions.

### A16. Error answers  [ANON]
Draft: A failed request answers JSON `{errorCode, errors}`, or the webapp's `error-screen` for the status when the
client accepts `text/html` and the first path segment is not `rest`, `rpc`, `status`, `error`, `health` or `metrics`.
In production a 500 carries only an error id; any other status carries the error's message. A 404 of the screen walk
says `screen path not found: <name> under <screen location>`, so it names the component and file of the last screen
found. The error screens escape what they show (`html(...)`); `showErrorDetail` is true only outside production for a
signed-in user. The path is resolved before the user is checked, so a path that does not exist is 404 and one that
exists is a login redirect or 401. `ec.web.sendError` writes the request path and message html-escaped.
Evidence: `crates/moqui-core/src/web/mod.rs:2469` `if status != 500 { crate::context::client_text(err.message()) } else if is_production() { format!("internal error, id {}", log_error_id(&err.diagnostic())) }`
Evidence: `crates/moqui-core/src/screen/url.rs:502` `format!("screen path not found: {name} under {}", under.location),`
Evidence: `crates/moqui-core/src/screen/mod.rs:897` `if ["rest", "rpc", "status", "error", "health", "metrics"].contains(&first) { return None; }` and `:934` `Value::Bool(!production && signed_in)`
Evidence: `crates/moqui-core/src/screen/render.rs:788` `let mut info = ScreenUrlInfo::parse(factory, job.root, job.path, last_standalone)?;` (before `:799` `check_authentication(&info)?;`)
Goes in: HTTP authentication and authorization, or Screen tree.

### A17. Request bodies before dispatch  [ANON]
Draft: The host reads the whole body before the request reaches a worker, a screen or a sign-in check. A body that is
not multipart stops at `webapp_max_body` (10 MiB). A `multipart/form-data` body stops at `webapp_max_upload`
(2147483648 bytes), is spooled as it arrives under the runtime directory (`runtime/tmp/upload`, a file over 256 KiB),
and is cut off when nothing arrives for `webapp_upload_idle_timeout` (60 s). This holds for any path, a path that
does not exist included. A JSON object body (`application/json`, `text/json`, `+json`) becomes request parameters
whose values may be objects and lists; a name the query already set stays. Every request parameter is put in the
screen context under its name, except `context`.
Evidence: `crates/moqui-host/src/http.rs:1109` `let limit = moqui_core::web::body_limit_for(Some(&state.factory), &web);` and `:1121` `match read_multipart(&state, body, limit, &content_type).await {` (in `dispatch_screen`, before the job is queued)
Evidence: `crates/moqui-host/src/http.rs:1217` `let spool = Spool::under(state.factory.runtime_dir());`
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:79` `<default-property name="webapp_max_upload" value="2147483648"/>`
Evidence: `crates/moqui-core/src/web/mod.rs:1973` `Ok(Value::Map(map)) => { for (key, value) in map { parameters.entry(key).or_insert(value); } }`
Evidence: `crates/moqui-core/src/screen/render.rs:822` `for (name, value) in job.parameters { if name == "context" { continue; } script::set_context_name(name, value.clone())?; }`
Goes in: HTTP container, or the uploads paragraph (old line 290).

### A18. `/rest/login` key and `/rest/logout`  [ANON]
Draft: `POST /rest/login` with `createLoginKey=true` answers a new `loginKey` for the `login_key` header with
`loggedIn`; with `deviceName` the key is that device's. `/rest/logout` takes any method; with `revokeLoginKey=true` it
also ends the key of the request's `login_key` header.
Evidence: `crates/moqui-core/src/screen/dispatch.rs:207` `let key = truthy(call.parameters.get("createLoginKey")).then(|| text_param(call.parameters, "deviceName"));`
Evidence: `crates/moqui-core/src/screen/dispatch.rs:340` `if truthy(call.parameters.get("revokeLoginKey")) { if let Some(key) = call.request.header("login_key") { if let Err(err) = user::revoke_login_key(key) {`
Evidence: `webroot/screen/webroot/rest.xml:101` `<transition name="logout" begin-transaction="false">` (no `method`)
Goes in: REST table.

### A19. A screen's own `condition`  [USER]
Draft: A screen with a `condition` and no `fail-widgets` is left out of menus when the condition fails
(`menu::offered`). Asked for by its path it is authorized as any screen, then writes "<title> is not offered here."
in place of its widgets and does not run its actions. The condition is not part of authorization: the screen's
transitions and the screens below it do not evaluate it.
Evidence: `crates/moqui-core/src/screen/sri/sections.rs:527` `if fail && section.fail_widgets.is_none() && std::ptr::eq(section, &def.root) && named_target(state, def) { write_not_offered(state, def); return Ok(()); }`
Evidence: `crates/moqui-core/src/screen/menu.rs:103` `target.root.condition.is_some() && target.root.fail_widgets.is_none()`
Evidence: `crates/moqui-core/src/screen/render.rs:1934` `if let Some(condition) = &transition.condition {` (the transition's own condition is the only one a transition run evaluates)
Goes in: Screen tree.

### A20. The Login page  [ANON]
Draft: Each render of `/Login` reads `UserAccount` `EX_JOHN_DOE` with authorization disabled and, when the row exists,
verifies the password `moqui` against it. When it matches, the page shows a "Test Login (John Doe)" form that posts
`john.doe` and `moqui`. The row is in `WebrootSecurityDemoData.xml` (type `demo`), in `ADMIN` and `ADMIN_ADV`. The
page also lists the `moqui.security.sso.AuthFlow` rows that are not inbound or disabled, read with authorization
disabled.
Evidence: `webroot/screen/webroot/Login.xml:191` `<set field="testUserAccount" from="ec.entity.find('moqui.security.UserAccount').condition('userId', 'EX_JOHN_DOE').disableAuthz().one()"/>` and `:192` `ec.user.passwordsMatch('moqui', testUserAccount.get('currentPassword'), ...`
Evidence: `webroot/screen/webroot/Login.xml:253` `<input type="hidden" name="username" value="john.doe"> <input type="hidden" name="password" value="moqui">`
Evidence: `webroot/data/WebrootSecurityDemoData.xml` `<moqui.security.UserGroupMember userGroupId="ADMIN" userId="EX_JOHN_DOE" fromDate="1265184000000"/>`
Goes in: Screen tree (the `Login` paragraph).

## B. Stale or wrong in the map

### B1. Which screens the user check covers
Map says (old line 25): "A render requires a user when any screen in the chain is required."
Code says: `crates/moqui-core/src/screen/render.rs:1518` `for def in info.render_defs() {` and `crates/moqui-core/src/screen/url.rs:373` `if self.last_standalone > 0 { ... self.render_start += 1; }`
Corrected text: A render requires a user when any screen that renders is required; the screens that render are the whole path unless the request's `lastStandalone` parameter, an always-standalone render mode or a `standalone` screen starts the render lower.

### B2. Where authorization is required
Map says (old line 27): "Artifact authorization runs as each screen, transition, service, REST path, entity, git repository, and LLM call is pushed."
Code says: `crates/moqui-core/src/screen/render.rs:1622` `self.push_screen(def, is_last && def.authentication == Authentication::Required)?;`; `:1923` `Authz::required_if(screen.authentication == Authentication::Required)`; `crates/moqui-core/src/service/rest.rs:469` `Authz::required_if(!more && auth_required(&self.require_authentication))`
Corrected text: Each is pushed on the artifact stack. A record is required of the last screen of a path when it requires authentication, of a transition when its screen requires authentication, of the last node of a REST path when it requires authentication, of a service by its `authenticate`, and of an entity unless its `authorize-skip` covers the operation.

### B3. `/health` and `/metrics` allowed peers
Map says (old line 383): "TCP peer in `webapp_status_ips` (default `127.0.0.1`) plus `127.0.0.1`, `::1`, and `0:0:0:0:0:0:0:1`"
Code says: `crates/moqui-host/src/http.rs:1680` `configured.split(',').map(str::trim).any(|item| !item.is_empty() && item == ip) || ip.parse::<IpAddr>().is_ok_and(|address| address.to_canonical().is_loopback())`
Corrected text: TCP peer equal to an entry of `webapp_status_ips` (default `127.0.0.1`), or any loopback address (`127.0.0.0/8`, `::1`).

### B4. `/status` allowed list and refusal
Map says (old line 405): "client IP in the same loopback list as `/health`, compared with `getClientIp()`"
Code says: `webroot/screen/webroot.xml:30` `...split(',') : []).concat(['127.*.*.*','0:0:0:0:0:0:0:1','::1'])` and `:34` `<log message="Rejecting /status from ${ec.web.getRequest().getRemoteAddr()}"/>` with `<default-response type="none"/>`
Corrected text: `webapp_status_ips` plus `127.*.*.*`, `0:0:0:0:0:0:0:1` and `::1`, matched with `WebUtilities.ipMatches` against `ec.user.getClientIp()` (the proxy-named client when a trusted proxy is configured). A refused caller gets an empty 200 and a log line.

### B5. The framework routes of a restricted host
Map says (old line 412): "(the `FRAMEWORK_ROUTES` of `screen/public_site.rs`: `/apps`, `/qapps`, `/rest`, `/Login`, `/sso`, the token routes, the servlets, `/status`...)"
Code says: no `FRAMEWORK_ROUTES` exists (`grep -rn FRAMEWORK_ROUTES crates/` is empty); `crates/moqui-core/src/screen/public_site.rs:29` `crate::web::reserved::is_reserved_path(path) || ...`; `crates/moqui-core/src/web/reserved.rs:114` `screen("s"), screen("u"), screen("cal"), screen("r"),` (no `i`, no `call`); `runtime/components/addon/mr-boss/MoquiConf.xml:26` `<token-route name="i"`; `runtime/components/base/basic-comms/MoquiConf.xml:11` `<token-route name="call"`
Corrected text: the reserved first segments of `moqui_core::web::reserved` (`/apps`, `/qapps`, `/rest`, `/Login`, `/sso`, `/status`, the token routes `s`, `u`, `cal` and `r`, and the others listed there) and the servlets. The token routes `i` and `call`, and the root transitions of `webroot.xml` (`/menuData`, `/shellData`, `/resources`, `/email` and the rest) and the `find` screen, are not in that list and are not refused by this check.

### B6. Root screens that do not require a user
Map says (old line 452): "Other root screens that do not require a user: `Login` ... and `rest` (`false`)."
Code says: `webroot/screen/webroot/find.xml:8`, `ReAuth.xml:10`, `Device.xml:20`, `ChatKeys.xml:17`, `WebPush.xml:8`, `rum.xml:8`, `qapps.xml:16`: each `require-authentication="false"`.
Corrected text: add `find`, `ReAuth`, `Device`, `ChatKeys`, `WebPush`, `rum` and `qapps` (each `false`), and `devstatic` (`anonymous-view`, dev instances) to the list.

### B7. `/richTextImage` GET
Map says (old line 442): "The GET transition is `read-only`; its body was not read past the tag."
Code says: `webroot/screen/webroot.xml:242` `if (!ec.user.userId) { ec.web.sendJsonError(401, 'Authentication required') } else { ... get#RichTextImage ... .disableAuthz().call() ... ec.web.sendResourceResponse(out.location, true)`
Corrected text: `GET /richTextImage/{imageId}` is 401 without a `userId`, then sends the image at `dbresource://moqui/rich-text/<id>.<ext>` inline for a 32-hex id; the id is the only check of which image.

### B8. `/robots.txt`
Map says (old line 449): "Disallows `apps`, `qapps`, `rest`, `status`, `menuData`, `shellData`, `shellSearch`, `shellCounts`, the user-status and chat paths, `richTextImage`, `resources`, `llm`, `a2a`, `mcp`."
Code says: `webroot/screen/webroot.xml:284` `const disallowList = [..., 'resources', 'llm', 'a2a', 'mcp', 'rum', 'find']`
Corrected text: add `rum` and `find`.

### B9. `ScreenTreeNested` (old lines 458 and 1336)
Map says (old line 458): "Whether a direct URL's render chain always includes the parent was not traced."
Code says: `crates/moqui-core/src/screen/url.rs:373` (`lastStandalone` moves the render start) and `crates/moqui-core/src/screen/render.rs:1518` (the check reads `render_defs()`); `webroot/screen/webroot/apps/ScreenTree/ScreenTreeNested.xml:20` `<set field="parentScreenDef" from="currentScreenDef"/>`
Corrected text: A direct URL includes `ScreenTree` in the checked screens unless the request adds `lastStandalone`. With `?lastStandalone=1` only `ScreenTreeNested` is checked and it does not require a user; its actions then read `currentScreenDef`, which only `ScreenTree`'s actions set.

### B10. Token route failure (old lines 549 and 1337)
Map says (old line 549): "The failure status of a bad token was not read."
Code says: `crates/moqui-core/src/screen/token_route.rs:363` `let Some(context) = check_token(&found) else { return Ok(expired(request)); };`, `:331` `return crate::web::json_error(404, message);`
Corrected text: A token the service does not accept, or a service that fails, is 404 "This link has expired or was not found." (html for a browser, JSON otherwise), `no-store`, with nothing of the screen run.

### B11. RAML and Swagger answers
Map says (old lines 617-618): "404 text `RAML is not built`" and "404 text `Swagger is not built`"
Code says: `crates/moqui-core/src/screen/dispatch.rs:58` `web::send_json_error(404, "RAML is not built");`
Corrected text: 404 JSON `{"errorCode":404,"errors":"RAML is not built"}` (and `Swagger is not built`).

### B12. `AT_REST_PATH` and the roots
Map says (old line 619): "`AT_REST_PATH` on each path node. ... Other roots were not listed." and (old line 1338) "Service REST `*.rest.xml` roots were not listed."
Code says: `crates/moqui-core/src/service/rest.rs:469` `Authz::required_if(!more && auth_required(&self.require_authentication))`; one file, `runtime/components/base/tools/service/moqui.rest.xml`.
Corrected text: Each path node is pushed as `AT_REST_PATH`; a record is required only of the last node, when its `require-authentication` is empty or `true`. The base components have one root, `moqui` (A8); `/moqui/reports` and `/moqui/aide` have their own groups.

### B13. `allow-remote` cited as a control
Map says (old line 191, and 35 other lines): "both `allow-remote="false"`"
Code says: `runtime/components/base/framework/xsd/service-definition-3.xsd:122` `Kept for compatibility; nothing reads it.`; no Rust code parses the attribute (A12).
Corrected text: Drop `allow-remote="false"` wherever it is given as a reason a service cannot be called from a request, and say what does name the service (a REST file, a transition, a token route), or that nothing does.

### B14. Entity REST page size and write refusals (old lines 624 and 1342)
Map says (old line 624): "Writes of identity-admin entities and of `UserAccount` are refused. ... The page size applied after `pageNoLimit` is removed was not read."
Code says: `crates/moqui-entity/src/entity/query_rest.rs:214` `} else if sensitive::is_identity_admin_entity(&full_name) || sensitive::is_user_account_entity(&full_name) || sensitive::is_audit_entity(&full_name) || (...secret_config... && !in_group("ADMIN"))`; `:564` (A11)
Corrected text: Writes of identity-admin entities, of `UserAccount` and of the audit entities (`DatabaseAudit`, `SqlRunToken`, `DatabaseConnection`, the ETL entities) are refused. A list is 100 rows when no page is asked for, and a `pageSize` above `rest-max-page-size` (1000) is cut to it.

### B15. `listViewColumns` and `statusBar` (old line 1341)
Map says (old line 1341): "Whether artifact authorization on the root transition still wraps those scripts was not read."
Code says: `crates/moqui-core/src/screen/render.rs:1923` `Authz::required_if(screen.authentication == Authentication::Required)` (the root is `false`); `StatusServices.xml:62` and `:171` `authenticate="false"`; each find in them `.disableAuthz()`.
Corrected text: No authorization applies: the root transition's frame needs no record, the two services are `authenticate="false"` and their finds run with authorization disabled. An anonymous caller reads `StatusItem` descriptions, types and colors, `Enumeration` descriptions by id (up to 500 ids a request), `StatusFlowItem` rows and `StatusFlowTransition` rows; a transition with a `userPermissionId` is left out for a caller without the permission.

### B16. `/rest/sendOtp` and `/rest/verifyOtp` token
Map says (old lines 612-613): "session token required."
Code says: `crates/moqui-core/src/screen/render.rs:1702` `if !job.header_authenticated && !job.new_session && csrf_rejected(job, &transition)? {`
Corrected text: session token required when the request comes with a session cookie and did not sign in by a key, Basic or `authUsername`.

### B17. `/sso` and `/emailOAuth` open question (old line 1335)
Map says (old line 1335): "`emailOAuth.xml` `callback` and `sso.xml` `login`, `callback`, and `logout` were not fully read."
Code says: see A15.
Corrected text: remove the line; A15 states what the four transitions do. What remains open is the provider client's state check (`crate::sso::client().complete`) and `complete#OAuthSignIn`.

## C. Suspected weaknesses

### C1. `GET /email/{id}` lets anyone move mail to Viewed  severity: High  confidence: likely
Where: `crates/moqui-core/src/web/mod.rs:1306` (`mark_email_message_viewed`); `runtime/components/base/webroot/screen/webroot.xml:277`
Reached by: anonymous, `GET /email/<emailMessageId>` (or `<id>.png`), one request per id.
What happens: The id is the only check, and `emailMessageId` is a plain `type="id"` key (a sequenced id). Any `EmailMessage` not already `ES_VIEWED` is updated to `ES_VIEWED` with `receivedDate` set to now, with authorization disabled. The entity-auto status check allows it from `ES_READY` (the Outbox), `ES_SENT` and `ES_RECEIVED`, so a caller who walks the id range takes queued mail out of `ES_READY` and rewrites the status and received date of received mail.
Evidence: `crates/moqui-core/src/web/mod.rs:1322` `.eq("emailMessageId", Value::string(&id)).disable_authz().one()?;` and `:1334` `("statusId".to_string(), Value::string("ES_VIEWED")), ("receivedDate".to_string(), crate::user::now_effective_value()),` and `:1341` `disable_authz: true,`
Evidence: `runtime/components/base/framework/entity/BasicEntities.xml:670` `<moqui.basic.StatusFlowTransition statusFlowId="Default" statusId="ES_READY" toStatusId="ES_VIEWED" transitionName="View"/>` (and `:673` from `ES_SENT`, `:675` from `ES_RECEIVED`)
Evidence: `runtime/components/base/framework/entity/BasicEntities.xml:538` `<field name="emailMessageId" type="id" is-pk="true"/>`
Not confirmed: that ids are in fact sequential in every create path; whether the mail client still sends a message that left `ES_READY` this way (the send code in `crates/moqui-mail` was not traced); whether a rate limit of web protection covers `/email`.
Suggested fix: Put a keyed MAC of the id in the pixel URL and refuse without it, and apply the change only from `ES_SENT` without touching `receivedDate` of other statuses.

### C2. `GET <screen>/actions` answers the screen's whole context  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/statics.rs:767` (`screen_package`), `:545` (`unwrap_context`); `crates/moqui-core/src/screen/definition.rs:1030`
Reached by: any caller who may run a transition of the screen: anonymous for a screen that does not require authentication (`GET /Login/actions`), a signed-in user for a screen they may view.
What happens: Every screen has an `actions` transition, whether or not it is a server-static qvt screen. It runs the screen's actions and sends every name in the context as JSON. Only thirteen credential names are removed. Anything a screen's actions put in the context for a check, and never show, is in the answer. For `/Login/actions` an anonymous caller gets the `AuthFlow` rows (`defaultUserGroupId`, `testedByUserId`, `systemMessageRemoteId`) and, where the demo row exists, the `EX_JOHN_DOE` `UserAccount` row without its password fields.
Evidence: `crates/moqui-core/src/screen/statics.rs:768` `prepare_screen(state, def)?; let mut package = unwrap_context();` and `:814` `web::strip_credential_parameters(&mut body);`
Evidence: `crates/moqui-core/src/screen/render.rs:1951` `super::Implicit::Actions => { in_transaction(transition.begin_transaction, None, || { super::statics::run_actions_transition(state) })?;` (no check of the screen's render modes or `server-static`)
Evidence: `webroot/screen/webroot/Login.xml:164` `authFlowList = ec.entity.find("moqui.security.sso.AuthFlow").disableAuthz().orderBy("sequenceNum").list()` and `:191` (the `testUserAccount` find)
Evidence: `crates/moqui-core/src/web/mod.rs:2330` `pub const CREDENTIAL_PARAMETER_NAMES: [&str; 13] = ["password", "oldpassword", ...];` (no `sharedSecret`, `loginKey`, `factorOption`, token or key names)
Not confirmed: which application screens hold a secret in their context; that is each application slice's to check with this in mind. No test of `/Login/actions` was run.
Suggested fix: Serve `actions` only for a screen that is eligible as a static template, and send only the names its template reads, or an allow-list the screen declares.

### C3. Any signed-in user can write `EntityAuditLog` rows through entity REST  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-entity/src/entity/query_rest.rs:214`; `runtime/components/base/framework/entity/EntityEntities.xml:21`
Reached by: any signed-in user (a session with its token, a key or Basic), `POST /rest/e1/moqui.entity.EntityAuditLog` with any field values.
What happens: The entity has `authorize-skip="create"`, the implicit `create#` service needs no service authorization, and the generic REST write refusal lists do not name the entity (a test asserts it is not an audit entity). A user with no grant at all can add rows saying any user changed any field of any record at any time. The audit log is the evidence the map's Admin section relies on.
Evidence: `runtime/components/base/framework/entity/EntityEntities.xml:21` `authorize-skip="create"`
Evidence: `crates/moqui-entity/src/entity/value.rs:2024` `list => matches!(action, "create" | "view") && list.split(',').any(|part| part.trim() == action),`
Evidence: `crates/moqui-entity/src/entity/sensitive.rs:370` `assert!(!is_audit_entity("moqui.entity.EntityAuditLog"));`
Evidence: `crates/moqui-entity/src/entity/field_rw.rs:471` `crate::hooks::call(&format!("create#{AUDIT_ENTITY}"), &row, true)?;` (the framework's own write already runs with authorization off, so the skip is not needed for it)
Not confirmed: not run; a service ECA rule on the create that would refuse it was not looked for. The same create is reachable from any screen transition that takes an entity-auto service name from its own definition only, so REST is the one generic way found.
Suggested fix: Remove `authorize-skip="create"` from `EntityAuditLog` and add it to the entities generic REST and the generic tools never write.

### C4. `emailScreenAsync` mails a full report to a request-given address by `GET`  severity: Medium  confidence: confirmed in code
Where: `runtime/components/base/webroot/template/screen/BasicTransitions.xml:20`
Reached by: a signed-in user who may view one of the including screens and follows a link such as `/apps/.../FindTransactionEntry/emailScreenAsync?toAddresses=x@evil.example&screenRenderMode=csv`.
What happens: The transition is `read-only`, so it takes its parameters from the URL and a `GET` is never token-checked; the session cookie is `SameSite=Lax`, which a cross-site top-level navigation carries. The service renders the including screen with `pageNoLimit=true` as the victim and mails it to `toAddresses`. `emailTemplateId`, `ccAddresses` and `bccAddresses` also come from the request.
Evidence: `webroot/template/screen/BasicTransitions.xml:20` `<transition name="emailScreenAsync" read-only="true">` and `:22` `in-map="Object.assign({}, context, {screenLocation: ..., bodyParameters: ec.web.requestParameters})"`
Evidence: `crates/moqui-core/src/screen/render.rs:2668` (only `post|put|patch|delete` are token-checked)
Evidence: `runtime/components/base/framework/service/org/moqui/mail/EmailServices.xml:248` `<parameter name="toAddresses" required="true">` and `:252` `<parameter name="emailTemplateId" default-value="SCREEN_RENDER"/>`
Not confirmed: the authorization of `send#ScreenRenderEmail` for a non-admin user (the screen's inheritable grant would have to cover it); a mail-side restriction on recipients was not looked for.
Suggested fix: Make both transitions `method="post"` and not `read-only`, and take `emailTemplateId` from the transition, not the request.

### C5. `/resources` runs elFinder write commands on a `GET`  severity: Medium  confidence: confirmed in code
Where: `runtime/components/base/webroot/screen/webroot.xml:257`; `crates/moqui-dav/src/elfinder.rs:760`
Reached by: a signed-in `ADMIN` who follows a crafted link (`/resources?resourceRoot=...&cmd=put&target=...&content=...`, or `cmd=rm`, `rename`, `mkdir`, `mkfile`).
What happens: The transition is `read-only` with no `method`, so a `GET` with URL parameters runs any command and no session token is asked. The root comes from the request (`component://`, `file:` and others). In production writes go only to `dbresource://`, `content://` and `git://` roots; on any other instance purpose they go to every root, a component's scripts and screens included.
Evidence: `webroot/screen/webroot.xml:257` `<transition name="resources" read-only="true">` and `:261` `const root = resourceRoot || ec.user.getPreference('mantle.content.root') || 'dbresource://mantle/content'`
Evidence: `crates/moqui-dav/src/elfinder.rs:760` `"put" => 'put: { if write_refused(&mut response) { break 'put; } ... self.put_bytes(&entry, other_text("content").as_bytes())?;`
Evidence: `crates/moqui-dav/src/elfinder.rs:781` `production && !(resource_root.starts_with("dbresource://") || resource_root.starts_with("content://") || resource_root.starts_with("git://"))`
Evidence: `grep -n 'method' crates/moqui-dav/src/elfinder.rs` finds no check of the request method.
Not confirmed: `run_command` lines 600-755 were skimmed, not read line by line.
Suggested fix: Refuse every command but `open`, `tree`, `parents`, `ls`, `file` and `get` unless the request is a `POST` with the session token (split the transition in two).

### C6. Entity REST dependents read entities the restricted rule refuses  severity: Medium  confidence: likely
Where: `crates/moqui-entity/src/entity/query_rest.rs:208`, `:962` (`related_rows`)
Reached by: a user with `AT_ENTITY` view on `UserAccount` and the related entities (in practice `ADMIN`, or a stolen admin key), `GET /rest/e1/moqui.security.UserAccount/<userId>?dependents=true`.
What happens: The rule that keeps `UserLoginKey`, `UserAuthcFactor`, `UserPasswordHistory`, `UserGroupMember` and the others out of generic REST, an administrator included, is applied to the entity the path names. The dependents and master expansions read every related entity with a plain find. `UserAccount` has automatic reverse relationships to those entities, so the answer nests their rows; only the five `UserAccount` password field names are stripped, so `loginKey`, `factorOption` (decrypted) and `UserPasswordHistory.password` stay.
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:208` `if sensitive::is_restricted_entity_or_view(facade, &full_name) {` (target only)
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:970` `let mut find = facade.find(&target.full_name)?;` (no restricted check in `related_rows`, `push_related` or `render`)
Evidence: `runtime/components/base/framework/entity/SecurityEntities.xml` `UserLoginKey`: `<relationship type="one" related="moqui.security.UserAccount" short-alias="user"/>`; `UserAuthcFactor`: `<field name="factorOption" type="text-medium" encrypt="true">`
Evidence: `crates/moqui-db/src/model/mod.rs:1226` `is_auto_reverse: true,` (a reverse relationship is added on the target of every relationship)
Not confirmed: not run; that `ADMIN` holds `AT_ENTITY` view on each related entity; that an encrypted field is returned decrypted by this path.
Suggested fix: Skip a related entity that `is_restricted_entity_or_view` in `push_related`, and apply `secret_fields` to each nested entity.

### C7. A multipart body is spooled to disk before any check  severity: Medium  confidence: confirmed in code
Where: `crates/moqui-host/src/http.rs:1109`-`1124`, `:1203`
Reached by: anonymous, a `multipart/form-data` `POST` to any path.
What happens: The host reads and spools up to `webapp_max_upload` (2 GiB by default) under the runtime directory before the request is queued, signed in or matched to a screen. Several such requests at once fill the runtime disk and hold its I/O; only the 60 s idle timeout and the body limit bound each one.
Evidence: `crates/moqui-host/src/http.rs:1121` `match read_multipart(&state, body, limit, &content_type).await {` and `:1217` `let spool = Spool::under(state.factory.runtime_dir());`
Evidence: `runtime/components/base/framework/conf/MoquiDefaultConf.xml:79` `<default-property name="webapp_max_upload" value="2147483648"/>`
Not confirmed: what the edge guard and per-client web protection limit here when they are on (the map says the rules are on when `trusted-proxies` is set or `enabled="true"`); whether spooled files of a refused request are removed at once (`ReleaseAtEnd` in `screen/mod.rs:213` covers a request that reached `serve_at_to`).
Suggested fix: Hold an anonymous multipart body to `webapp_max_body` unless the path is one that takes uploads without a user, and cap the spool directory's total size.

### C8. State changes on `GET` with no token  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/render.rs:2667` (`csrf_rejected`), `:2070` (`insecure_transition`)
Reached by: a signed-in user who follows a cross-site link (the `SameSite=Lax` cookie goes with a top-level `GET`).
What happens: A `GET` is never token-checked. A `read-only` transition takes URL parameters, and a transition that is not `read-only` still runs on a `GET` with no query, its `path-parameter` values included. So these change state from a link: `/apps/setPrefGoLast?preferenceKey=..&preferenceValue=..` (any user preference; `mantle.content.root` is the default root of `/resources`), `/Login/logout`, `/rest/logout`, `/sso/logout`, `/Login/removePreAuth`, and any application transition without `method="post"` that takes only path parameters.
Evidence: `webroot/screen/webroot/apps.xml:48` `<transition name="setPrefGoLast" read-only="true">` ... `ec.user.setPreference(preferenceKey, preferenceValue)`
Evidence: `webroot/screen/webroot/Login.xml:77` `<transition name="logout">` (no `method`); `webroot/screen/webroot/sso.xml:40` `<transition name="logout" read-only="true" require-session-token="false">`
Evidence: `crates/moqui-core/src/screen/render.rs:2069` `/// ... A \`path-parameter\` extra path is not one of those.`
Not confirmed: a list of application transitions that fit was not made (other slices).
Suggested fix: Refuse a `GET` for a transition that is not `read-only` and has actions; make `setPrefGoLast` and the logouts `POST`.

### C9. `lastStandalone` takes the parents out of the user check  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/url.rs:373`; `crates/moqui-core/src/screen/render.rs:1513`
Reached by: anonymous, any path whose last screen does not require authentication, with `?lastStandalone=1` (allowed on the query of a write transition too).
What happens: A screen marked `require-authentication="false"` or `anonymous-*` under a parent that requires a user is reachable with no user, and so are its transitions, which then need no authorization record. The always-actions of every parent still run. In the base and dev components the only such screen is `ScreenTreeNested`, whose actions fail without `ScreenTree`'s; an application screen written on the assumption that its parent protects it has no such luck.
Evidence: `crates/moqui-core/src/screen/render.rs:1518` `for def in info.render_defs() {`; `:2088` `!matches!(name.as_str(), "lastStandalone" | "renderMode")`
Evidence: `crates/moqui-core/src/screen/render.rs:1070` `for (index, def) in defs.iter().enumerate() { frames.enter_screen(def, index == last)?; ... if let Some(actions) = &def.always_actions { actions.run()?; }`
Not confirmed: mr-pass has 171 screens that do not require authentication; whether any sits under a required parent was not checked.
Suggested fix: Check authentication against every screen of the path (`path_defs`), as the transition path already pushes them all, and keep `render_defs` for what is drawn.

### C10. `/health` and `/metrics` trust the TCP peer  severity: Low  confidence: to check
Where: `crates/moqui-host/src/http.rs:957`, `:977`, `:1679`
Reached by: anyone, through a reverse proxy that runs on the same host and forwards every path.
What happens: Both routes allow any loopback peer and do not use the client address a trusted proxy names. The map says the server is meant to run behind a proxy; with the proxy on the same host every request has a loopback peer, so `/metrics` (pool, guard, telemetry counters, Prometheus text) and `/health` answer the internet unless the proxy blocks the two paths. `/status` uses the proxy-named client and does not have this.
Evidence: `crates/moqui-host/src/http.rs:958` `if !status_allowed(&state.factory.webapp_setting("webroot", "status-ips"), &peer.ip().to_canonical().to_string()) {`
Evidence: `crates/moqui-host/src/http.rs:1682` `.is_ok_and(|address| address.to_canonical().is_loopback())`
Not confirmed: whether a PROXY-protocol listener replaces `ConnectInfo` (`proxy_header.rs` was not read); whether deployment docs tell operators to block the paths.
Suggested fix: When `trusted-proxies` names the peer, decide by the resolved client address, as `/status` does; say so in the map row either way.

### C11. A restricted host still serves some framework paths  severity: Low  confidence: likely
Where: `crates/moqui-core/src/screen/public_site.rs:96`-`102`; `crates/moqui-core/src/web/reserved.rs:114`
Reached by: anyone, on a `public-site` host whose `host-check-service` answers `restricted`.
What happens: The refusal is by the reserved first-segment list. The token routes `i` (staff invitation) and `call` are not in it and are dispatched before the site's own routing, so they run on the restricted host. Where the site has no mount at `/`, the root transitions (`/menuData`, `/shellData`, `/resources`, `/find/rank`, `/email/..`) and a `//name` search path (`//tools` is `/apps/tools`) also reach the framework there; a request with a key or Basic header is signed in for them. The map says nobody reaches the apps or the token routes on such a host.
Evidence: `crates/moqui-core/src/screen/public_site.rs:97` `if !servlet_route && !framework_route(&request.path) { return false; }`
Evidence: `crates/moqui-core/src/web/reserved.rs:114` `screen("s"), screen("u"), screen("cal"), screen("r"),`; `runtime/components/addon/mr-boss/MoquiConf.xml:26` `<token-route name="i"`
Evidence: `crates/moqui-core/src/screen/url.rs:553` (the `//` search) and `crates/moqui-core/src/web/reserved.rs` `is_reserved_path` (`path.trim_start_matches('/')` then the first segment: `tools` is not reserved)
Not confirmed: mr-pass's `get#PreviewHost` and its real mounts (the example conf mounts sites at `/`, which claims the non-reserved paths); not run.
Suggested fix: On a restricted host refuse every path the site's own mounts do not take (and every token route), instead of refusing a list.

### C12. Anonymous reads through `/listViewColumns` and `/statusBar`  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/webroot/screen/webroot.xml:83`, `:104`; `runtime/components/base/framework/service/org/moqui/ui/StatusServices.xml:62`, `:171`
Reached by: anonymous, `GET /listViewColumns?values=<ids>` and `GET /statusBar?statusId=..&stages=<ids>`.
What happens: With no user and no authorization the caller reads any `StatusItem` and `Enumeration` description by id (500 ids a request for `values`; `stages` is not capped), every status of a type, and the flow transitions. Enumerations include what applications and customers define. Each id is a cached find, so unknown ids also add finds and cache entries.
Evidence: `webroot/screen/webroot.xml:88` `...name('org.moqui.ui.StatusServices.get#ListViewColumns').parameters({values: values.slice(0, 500), ...}).disableAuthz().call()`
Evidence: `StatusServices.xml` `const enumeration = find('moqui.basic.Enumeration', 'enumId', value)` with `find = (entity, field, value) => ec.entity.find(entity).condition(field, value).useCache(true).disableAuthz().one()`
Not confirmed: whether a miss is cached.
Suggested fix: Answer 401 without a user, as the neighbouring transitions do; a public page that needs a board can name its values server-side.

### C13. Answers that tell an anonymous caller what exists  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/url.rs:499`; `crates/moqui-core/src/service/rest.rs:480`; `crates/moqui-core/src/service/system_sync/message.rs:231`, `:248`, `:252`, `:290`
Reached by: anonymous.
What happens: A missing screen path is 404 with the component location of the last screen found, while an existing protected one is a redirect or 401, so the screen tree under `/apps` can be mapped. `/rest/s1/<root>/<bad>` lists the resource names at that level before any user check. `/rest/sm/<type>/<remote>` says whether a message type and a remote exist, names the remote's HMAC header, and on a failure returns the error text (`Error receiving message: {err}`) whatever the instance purpose.
Evidence: `crates/moqui-core/src/screen/url.rs:502` `format!("screen path not found: {name} under {}", under.location),`
Evidence: `crates/moqui-core/src/service/rest.rs:484` `"...; resources available are {names}"`
Evidence: `crates/moqui-core/src/service/system_sync/message.rs:248` `web::send_json_error(400, &format!("Message type {type_id} not valid"));` and `:231` `web::send_json_error(500, &format!("Error receiving message: {err}"));`
Not confirmed: nothing.
Suggested fix: Answer an anonymous caller a plain 404 (no location, no names), one 403 text for every `/rest/sm` refusal, and an error id for its 500.

### C14. Service REST entity lists have no upper bound  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/service/rest.rs:731`
Reached by: a user authorized for a REST path with an `<entity operation="list">` (`ADMIN` for `/rest/s1/moqui/...`; application REST files have 159 entity operations).
What happens: `pageNoLimit=true` removes the 100-row default and `rest-max-page-size` is not applied here, so one request reads a whole table into memory and one response. Generic entity REST removes the parameter for this reason.
Evidence: `crates/moqui-core/src/service/rest.rs:734` `let find = if find.limit_value().is_none() && !no_limit { find.limit(100) } else { find };`
Evidence: `crates/moqui-entity/src/entity/query_rest.rs:225` `parameters.remove("pageNoLimit");` (the generic path)
Not confirmed: nothing.
Suggested fix: Apply the same removal and `rest-max-page-size` cap in `find_entity`.

### C15. `getPreferences` builds a JavaScript regular expression from the request  severity: Low  confidence: to check
Where: `crates/moqui-core/src/script/host/user.rs:120`; `runtime/components/base/webroot/screen/webroot/apps.xml:58`
Reached by: any signed-in user, `GET /apps/getPreferences?keyRegexp=<pattern>`.
What happens: The pattern is compiled by the script engine and tested against each of the user's preference keys, which the same user sets. A backtracking pattern against a long key of their own holds a request worker.
Evidence: `crates/moqui-core/src/script/host/user.rs:120` `const pattern = new RegExp("^(?:" + keyRegexp + ")$");`
Not confirmed: whether the script engine's regular expressions backtrack without a step limit, and what deadline ends the script.
Suggested fix: Match with a prefix or a fixed set of keys, or cap the pattern's length and the script's time.

### C16. A refused token-route token is not counted  severity: Low  confidence: to check
Where: `crates/moqui-core/src/screen/token_route.rs:300`-`365`
Reached by: anonymous, repeated `GET /<route>/<guess>`.
What happens: The dispatch answers 404 and does not call `web::note_auth_failure`, which is what per-client web protection counts for sign-ins, device codes, git and CI tokens. Guess limits are then whatever each token service does itself.
Evidence: `grep -rn note_auth_failure crates/*/src` lists `user/login.rs`, `user/factor.rs`, `user/device.rs`, `moqui-git`, `moqui-devkit`; not `screen/token_route.rs`.
Not confirmed: whether the six token services note the failure or limit guesses themselves, and each token's length (other slices).
Suggested fix: Call `note_auth_failure` in `dispatch` when `check_token` refuses a well-formed token.

### C17. The Login page verifies a password on every render and offers a one-click admin sign-in  severity: Low  confidence: confirmed in code
Where: `runtime/components/base/webroot/screen/webroot/Login.xml:191`-`193`, `:249`-`256`
Reached by: anonymous, `GET /Login`.
What happens: When `EX_JOHN_DOE` exists the page runs a password verification for each anonymous render (the stored hash is rehashed at login, so it may be the configured slow hash), and when the password is still `moqui` it shows a form that signs in as that `ADMIN` user. Nothing ties this to the instance purpose; it depends only on whether demo data was loaded.
Evidence: `webroot/screen/webroot/Login.xml:192` `<set field="hasTestLogin" from="testUserAccount != null &amp;&amp; ec.user.passwordsMatch('moqui', ...`
Evidence: `webroot/screen/webroot/Login.xml:248` `<!-- TODO: very convenient for dev/testing and generally safe but adds some overhead in production, consider removing for large instances -->`
Not confirmed: whether a production start refuses or warns about demo data (another slice).
Suggested fix: Run the section only when `instance_purpose` is `dev` or `test`.

### C18. `/PublicShell` takes `tokenRoute` from a JSON body  severity: Info  confidence: to check
Where: `runtime/components/base/webroot/screen/webroot/PublicShell.xml:24`
Reached by: a caller who can send `application/json` to `/PublicShell` (same origin, or an origin in `webapp_allow_origins`; the dev conf sets `*`).
What happens: The map says no request parameter sets the token route's context. For a request to `/PublicShell` itself the screen reads `tokenRoute` from the context, where a JSON object parameter of that name lands, and builds the page's config (base path, title, context, the session token) from it. The page then loads `<basePath>.qvt` as a template with the compiler build of Vue.
Evidence: `webroot/screen/webroot/PublicShell.xml:24` `if (typeof tokenRoute === 'undefined' || !tokenRoute || !tokenRoute.basePath) { sri.sendRedirectAndStopRender('/'); return }` and `:55` `route: { name: tokenRoute.name, basePath: tokenRoute.basePath, ...`
Evidence: `crates/moqui-core/src/web/mod.rs:1973` (a JSON object's fields become parameters)
Not confirmed: `WebrootPublic.qvt.js` and `PublicShell.html.fancy` were not read, so what a forged `basePath` loads is not known; a cross-site sender needs an allowed origin.
Suggested fix: Have the token-route dispatch put `tokenRoute` in a request attribute the screen reads, and ignore a parameter of that name.

## D. Not settled

- `core/screen/frame.rs` was not read. The "Parent frames" paragraph (old line 31) is unchecked, including whether
  `X-Moqui-Page-Path` can make a level answer more than its placeholders.
- Whether `ADMIN` (or any group) holds an `AT_ENTITY` grant that makes C6 reachable, and which groups can read
  `UserAccount` through `/rest/e1`. I stopped at `sensitive.rs`; the seed grants for entities were not listed.
- The services behind `/rest/s1/moqui` were not read: `create#UserAccount`, `update#Password`, `reset#Password`
  (reachable to `ADMIN` by path grant), `put#EntitySyncData` and `get#EntitySyncData`, `send#Email`,
  `print#ResourceDocument`, `deploy#AttestedComponent` (no login), `get#HostingOffer` (no login).
- `/rest/sm`: whether `receive#IncomingSystemMessage` ties a message type to the remote it came through. The route
  checks only that both exist (`message.rs:247`-`254`), so a remote with `SmatNone` or a leaked secret may be usable
  with any type. I stopped at the service call.
- `authUsername` and `authPassword` are read from the merged parameters, so they work in a URL query
  (`core/screen/mod.rs:1159`). Whether the request log and the Visit record keep the query, and whether such a login
  leaves a session cookie a browser would keep (a login by link), was not traced.
- `webroot/screen/includes/QvtConfig.js` was not read, so the `qapps` statements of old line 424 (Assist flag,
  `terminalUrl`) are unchecked. They are no longer in `qapps.xml` itself.
- `/apps/qzSign` signs any `message` for any signed-in user (`apps.xml:98`). Whether that is the intended trust of the
  QZ key was not settled; `send_qz_signed_response` was not read.
- `upload#RichTextImage` has an 8 MiB limit per image and no per-user count; whether anything removes unused images
  was not looked for.
- The six token services and the per-route rate limits of mr-boss's conf (old lines 560-562) were not read.
- `ScreenPathAlias` rows rewrite request paths; who may write the entity was not checked.
- `crates/moqui-core/src/web/servlet.rs` was not read: how a servlet pattern is matched against a path with `..` or
  `//` (the public-site check uses the same `match_servlet`).

## E. For other slices

- Authentication: `authUsername`/`authPassword` in the query sign a request in (`core/screen/mod.rs:1159`); a header-authenticated request skips the session token check (`render.rs:1702`), and `/search/*` answers `WWW-Authenticate: Basic`, so a browser may cache Basic credentials for that path.
- Authentication: `/Login/resetPassword` and `/Login/changePassword` take `username` from the request with no user; the session token is not asked of a request with no session cookie (`render.rs:1702`).
- Authentication: `SecondFactor.xml` is `anonymous-all`; `sendOtp` passes a request `factorId` to `send#ExternalAuthcCode`.
- Mail: `send#ScreenRenderEmail` takes `emailTemplateId` and all recipients from the caller (`EmailServices.xml:242`); see C4.
- Mail: the sender's handling of a message whose status left `ES_READY` outside the mail client (C1).
- Files/DAV: `/resources` passes any `resourceRoot`, `file:` included, to `ElFinderServices.run#Command` for `ADMIN`; `cmd=file` is sent with authorization disabled (`webroot.xml:269`).
- Entities/Data: `EntityAuditLog` `authorize-skip="create"` (C3); the dependents expansion of `query_rest.rs` (C6); `sensitive.rs` is a deny-list of 24 entity names.
- PASS apps: 171 mr-pass screens do not require authentication; with `lastStandalone` a parent's requirement does not protect a child (C9), and `<screen>/actions` answers the whole context of any of them (C2).
- Marble apps: five report screens include `emailScreenAsync` (C4); every screen's `actions` transition (C2).
- BOSS apps: the token routes `i` and `call` are not in `web::reserved::RESERVED` (C11, B5).
- Admin: the many `*ServicesALL` grants of services to `ALL_USERS` in `AdminConfigurationData.xml`, `SecurityTypeData.xml`, `AdminAuditData.xml` rely on each service's own check.
- PDF: `/fop/<path>` hands the screen's `html-print` output to `PdfRenderer::render` (`core/screen/mod.rs:815`); what the engine fetches from that html was not looked at.
- Host: `crates/moqui-host/src/load_runner/service_call.rs:23` has a stale comment that treats `allow-remote` as a control.
- System messages: `/rest/sm` existence oracle and raw error text (C13); type and remote are not tied at the route (D).
- Web protection: whether per-client limits cover `/email/*`, token-route 404s and anonymous multipart posts (C1, C16, C7).
