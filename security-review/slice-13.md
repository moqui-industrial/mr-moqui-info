# Slice 13: the script engine, templates, and parsers of untrusted input

## Read
About 49 tool calls. Map file written: `docs/security/Attack-Surface-Scripts.md` (new, 26 KB), sections "What a script can reach", "Who can author code that runs", "Rendering and escaping", "Parsers of untrusted input", "Open questions".

Read (by `grep -n` and the lines around): `crates/moqui-entity/src/entity/fence.rs` (the effect enum, the frames, the allowed entities, every `fence::enter*` call site in `crates/`); `crates/moqui-core/src/script/host/tools.rs` (the registered `tools` methods, the `ec.resource`, `ec.service.rest` and `ec.artifactExecution` shims, `run_command_first_line`, `rest_send`, the conf SQL functions); `host/globals.rs` `get_property` and `moqui-lib/src/env.rs` `get_prop_or_env` / `lookup_one`; `oxide/resource.rs` (`expand`, `expression`, `condition`, `script`); `oxide/engine.rs`, `run.rs`, `runtime.rs` (limits, `restrict_host_calls`); `standalone.rs`; the headers of `template.rs` and `theme/mod.rs`; every Rust caller of `eval_value`, `eval_condition`, `eval_map`, `expand` outside `script/` (listed, eight read at the call site); every `ec.resource.expression(` and `ec.resource.condition(` in `runtime/components/base`; `Tools/Data/Export.xml`; `ToolsSecurityData.xml`; `moqui.rest.xml` print resources; `PrintServices.xml`; `service/tools.rs` `print_screen_document`; `notify/message.rs` `expand_template` and the `.title(` callers in base and addon; `service/validate.rs` `clean_html`; `moqui-lib/src/safe_html.rs`; `ScreenHtml.js` escape helper, `encode` handling, `editable`, the HTML view; `moqui-host/src/pdf.rs` and `chromium.rs` launch arguments and request blocking; `node/parse.rs` declaration refusal; `load_feed/zip.rs`; `host/archive.rs` tar extraction; `host/files.rs` thumbnail and preview limits; the parser crate versions in the workspace `Cargo.toml`.

Sampled only: the screen templates (`ScreenQvt.js`, `ScreenTui.js` by grep), `decimal_expr.rs` (header), `etl/transform.rs` and `command/shell.rs` (the evaluation lines), `moqui-llm` `openui.rs` and `vue_sfc.rs` (limits only).

Not reached: `oxide/templates.rs` (what the locked runtime holds), `script_limit_for`, `eval`/`Function` and module loading in the engine, the engine's RegExp, `file:` location limits, `run_as_system`, `restOpen`, who may write each "data is code" record, Tools Service Run and SQL, `moqui-report` expressions, alert rules, dashboards, agent skills and prompts, application rule engines, `moqui-calc` formulas, qvt and tui escaping, CSV/XLSX formula injection, error pages, how HTML reaches the Chromium page and whether `file://` is blocked, the CI runner's tar extraction, EDI, multipart and JSON body limits, CSV, YAML presence, number parsing extremes. All are listed under the map file's Open questions.

## C. Suspected weaknesses
### C1. Data Export `filterMap` runs any server script, on a GET, without the script permission  severity: High  confidence: confirmed in code
Where: runtime/components/base/tools/screen/Tools/Data/Export.xml:18 and :56
Reached by: any user of the Tools app (the `ADMIN` group by default), with `GET .../Tools/Data/Export/EntityExport?entityNames=<a defined entity>&filterMap=<script>`; also a third-party page that makes a signed-in admin's browser follow that link.
What happens: The `filterMap` parameter is evaluated with `ec.resource.expression`, which runs it as a server script with `ec` in scope: `ec.resource.runTokenCommand` (a host process), `System.getProperty` (secrets), `ec.artifactExecution.disableAuthz()`, `ec.service.rest()`. The transition is `read-only="true"` with no `method`, so it runs on a GET with URL parameters and no session token, and the cookie is `SameSite=Lax`. The sealed `GROOVY_SHELL_WEB` permission, which ETL expressions require, is not checked here.
Evidence: `<transition name="EntityExport" begin-transaction="false" read-only="true" authz-action="update">` ... `const filter = ec.resource.expression('(' + filterText + ')', null)`
Not confirmed: Nothing between lines 18 and 56 checks a permission; a parent screen of `Tools/Data` with a stricter check than the `TOOLS_APP` grant was not looked for; the effect fence is not entered for a normal request (enter sites listed in the map).
Suggested fix: Parse `filterMap` as JSON, not as an expression (or require `GROOVY_SHELL_WEB`), and give the transition `method="post"`.

### C2. `print#ScreenDocument` evaluates its `screenParametersStr` parameter as a script  severity: Medium  confidence: confirmed in code
Where: crates/moqui-core/src/service/tools.rs:204-208; runtime/components/base/tools/service/moqui.rest.xml:147-148
Reached by: a user granted the `/moqui` REST path (the `ADMIN` group by default), `POST` to the `moqui` API resource `print/printers/{networkPrinterId}/print/screen`; and any other caller that passes request text to the service.
What happens: The text is evaluated with `eval_map` on the script runtime, so it is a server script with the full host table. An `ADMIN` who does not hold `GROOVY_SHELL_WEB` gets script execution, and so a host process and the secret properties.
Evidence: `let expression = param_text(parameters, "screenParametersStr"); if !expression.is_empty() { let evaluated = crate::script::eval_map(&expression)`
Not confirmed: The callers in mr-mantle (`mantle/facility/Printing.js`, `PrintServices.xml`) were not read; whether a screen transition also passes this parameter from a request was not traced.
Suggested fix: Drop `screenParametersStr` (the `screenParameters` map already carries the values) or parse it as JSON.

### C3. `System.getProperty` returns secret properties and the whole environment to any script  severity: Medium  confidence: confirmed in code
Where: crates/moqui-core/src/script/host/globals.rs:562-565; crates/moqui-lib/src/env.rs:62-80, 281-295
Reached by: any server script, and so any expression of C1, C2 and C5.
What happens: The lookup reads the property map, then the process environment, then `.env`, with no filter. `entity_ds_crypt_pass` (field encryption) and `session_cookie_key` are `default-property` elements marked `is-secret="true"`, and no Rust code outside tests reads that attribute. An expression injection therefore yields the keys that decrypt stored fields and sign sessions.
Evidence: `fn get_property(call: &mut Call<'_>) ... let found = moqui_lib::env::get_prop_or_env(&call.text_or_empty(0));`
Not confirmed: Whether secret default properties are kept out of the property map at load was not read; they can still arrive through the environment, which is read next.
Suggested fix: Refuse names marked `is-secret` (and a deny-list of environment names) in `System.getProperty`; give the few scripts that need a secret a named host function.

### C4. `ec.resource.runTokenCommand` starts a host program from any server script  severity: Medium  confidence: confirmed in code
Where: crates/moqui-core/src/script/host/tools.rs:721 and :2603-2620
Reached by: any server script; with C1, C2 or C5, an admin without the script permission or whoever controls the injected text.
What happens: The function takes any command line, splits it on whitespace and starts it with `std::process::Command`. The only check is the effect fence, which a normal request does not enter. It is meant for one caller (a registry token command of an instance image), yet it is on `ec.resource` for every script.
Evidence: `ec.resource.runTokenCommand = (command) => host.runTokenCommand(String(command));` and `crate::entity::fence::check_effect(crate::entity::fence::Effect::Process, program)?; let mut child = Command::new(program).args(words)`
Not confirmed: Whether the thread's `restrict_host_calls` list or another wrapper limits it for some script classes beyond the load runner.
Suggested fix: Move it off `ec.resource` into the one Rust service that needs it, or take a record id (`InstanceImage`) and read the command from the record under a permission check.

### C5. Notification titles are expanded as script, and three callers build them from record values  severity: High  confidence: likely
Where: crates/moqui-core/src/notify/message.rs:322 and :899-911; runtime/components/addon/mr-mantle/service/mantle/smithy/SmithyPipelines.js:1279; mantle/smithy/SmithyImport.js:2052; mantle/party/PartyServices.xml:1609
Reached by: a user who can set a deployment environment's name, a repository path, a push mirror URL or a data document's title (a repository maintainer or lower), then waits for the notification to be sent.
What happens: The text given to `.title()` is a template: `${...}` in it runs on the script runtime when the message is sent. These callers concatenate record values into it, so a value such as an environment name holding `${...}` runs as a server script in the sending service's context. Other callers (`Voice.js`, `PurchaseApprovals.js`) pass a fixed template and say why in a comment.
Evidence: `.title("The deployment of " + where + " " + text(deployment.commitId).slice(0, 12) + " to " + environmentName + " waits for approval")` and `self.title_text = Some(expand_template(title_template.as_deref().unwrap_or(""), &message)?);`
Not confirmed: Whether the environment name, repository path and mirror URL are validated to a character set without `$` or `{` where they are stored; who may create a `GitCiEnvironment`.
Suggested fix: Pass a fixed template with `${names}` and put the values in the message map in these three callers; consider a separate `titleText()` that is never expanded.

### C6. Records whose text is evaluated as script are writable without the script permission  severity: Medium  confidence: to check
Where: crates/moqui-core/src/script/oxide/resource.rs:227-237 (localized text expanded); crates/moqui-mail/src/implementation.rs:558-562, 1118, 1136; crates/moqui-core/src/service/system_sync/message.rs:104; system_sync/entity_sync.rs:344; service/sso.rs:634; user/authz.rs:626; service/rule_actions.rs:50
Reached by: a user who may write `LocalizedMessage`, `EmailTemplate`, `EmailTemplateAttachment`, a system message remote, an entity sync detail, an identity provider mapping or an authorization filter (administration screens, the entity REST API, a data import).
What happens: Each of these fields is evaluated as an expression or a `${}` template on the script runtime. Writing one is equal to holding `GROOVY_SHELL_WEB`, but the sealed-permission rule guards only the `UserGroupPermission` rows. A translation editor is the weakest case: a `LocalizedMessage` whose text holds `${...}` runs wherever its original is expanded.
Evidence: `let text = if localize { crate::script::runtime::localized(&template)... }` then `run_here(scope, &literal, hash, ...)`
Not confirmed: Who may write each record and whether any write path checks a permission was not traced; a delegated SSO mapping is described in a comment as stored as a plain claim name.
Suggested fix: Do not expand localized text as a template (substitute named values only), and require the script permission to write the expression-bearing fields.

### C7. `ec.service.rest()` reaches internal addresses unless the script opts out  severity: Low  confidence: confirmed in code
Where: crates/moqui-core/src/script/host/tools.rs:2720-2726 and the `RestClient` shim near :903
Reached by: any script that sends a request to a URL taken from a record or a request.
What happens: `deny_internal` is true only when the script sets it, so the default permits loopback, link-local and private addresses. A script author who forgets the flag makes a server-side request forgery path.
Evidence: `deny_internal: matches!(request.get("denyInternal"), Some(Value::Bool(true))),`
Not confirmed: `restOpen` (the `send()` path) was not read; which scripts take a URL from user data was not listed.
Suggested fix: Make refusal of internal addresses the default and let trusted callers opt in to internal ones.

### C8. The `editable` widget writes its text unescaped by default  severity: Low  confidence: to check
Where: runtime/components/base/framework/template/screen/ScreenHtml.js:849
Reached by: a user whose stored text is shown in an `editable` widget to another user.
What happens: The text is written as it is unless the screen sets `encode="true"`, the reverse of the label and display default. Stored markup would run in the viewer's page.
Evidence: `at(n, "encode") === "true" ? e(text).replace(/\n/g, "<br>") : text`
Not confirmed: Which screens use `editable`, and whether the text they show is already cleaned on input by the `<` rule of service parameters.
Suggested fix: Escape unless `encode="false"`, as the other widgets do.

### C9. A thumbnail decodes an image with no limits of its own  severity: Low  confidence: to check
Where: crates/moqui-core/src/script/host/files.rs:455
Reached by: a user who uploads an image that a script then thumbnails.
What happens: `image::load_from_memory` is called directly, where `service/images.rs` builds an `ImageReader` with `Limits` and a 30,000 pixel side cap. A small file that declares a very large image costs the crate's default allocation limit per decode, on a request thread.
Evidence: `let image = ::image::load_from_memory(bytes).ok()?;`
Not confirmed: The image crate's default limits for `load_from_memory` in 0.25, and the upload size limit in front of the callers.
Suggested fix: Decode through the same limited reader as `images.rs`.

### C10. Chromium's DevTools port has no authentication on loopback  severity: Low  confidence: to check
Where: crates/moqui-host/src/chromium.rs:312-327
Reached by: a local user or another process on the server host.
What happens: The browser listens with `--remote-debugging-port=0` on 127.0.0.1. A local process that finds the port can list targets and read or drive the pages being printed, which hold the documents of any user.
Evidence: `"--remote-debugging-address=127.0.0.1", "--remote-debugging-port=0",`
Not confirmed: Whether the profile directory holding `DevToolsActivePort` is readable by other users; `--remote-debugging-pipe` was not looked for.
Suggested fix: Use `--remote-debugging-pipe` so there is no listening socket.

### C11. A screen definition loads from any resource scheme, `http` and `dbresource` included  severity: Info  confidence: to check
Where: crates/moqui-core/src/screen/definition.rs:910; crates/moqui-core/src/context/resource.rs:496-521
Reached by: whoever can write a record that names a screen location, or a `dbresource://` file.
What happens: The screen XML is read through the resource facade, which serves database and remote locations. A screen holds actions, so such a location is code.
Evidence: `let resource = factory.resource().get(location)?;`
Not confirmed: Which records name a screen location and whether their writers are limited; whether a scheme check precedes this call.
Suggested fix: Allow only `component://` (and `dbresource://` behind a setting) for screen locations.

### C12. A subscreen row's menu title is expanded as script, in menus and in the breadcrumb  severity: Low  confidence: confirmed in code
Where: `crates/moqui-core/src/screen/definition.rs:1694`; `crates/moqui-core/src/screen/menu.rs:168`; `crates/moqui-core/src/screen/render.rs` `level_title`
Reached by: a writer of `moqui.screen.SubscreensItem` rows (the Tools entity editors, a data load); the title is then expanded for every user whose menu or page path includes that subscreen.
What happens: A `SubscreensItem` row's `menuTitle` becomes the item's menu title. `menu.rs` localizes and expands it for the menus, and the breadcrumb code added on 2026-11-15 (`level_title`) expands it again for each render whose path includes the screen. A title with `${...}` runs as server script in the viewing user's request. The same row's `subscreenLocation` names the screen file that is mounted.
Evidence: `definition.rs:1694` `let menu_title = text("menuTitle").unwrap_or(target.title);`; `menu.rs:168` `text(&script::expand(&l10n::localize(&item.menu_title)?)?)`; `render.rs` `let title = if localized.contains("${") { script::expand(&localized).ok()? } else { localized };`
Not confirmed: Who besides `ADMIN` may write `moqui.screen.SubscreensItem`; found by the lead while reading the changes pulled after the slice was written.
Suggested fix: Expand a title from screen XML only; treat a title from a database row as plain text.

## E. For other slices
- Tools: `Tools/Data/Export` `EntityExport` is a GET that evaluates a request parameter as script (C1); the Tools file states that ETL expressions need `GROOVY_SHELL_WEB` but this path does not.
- Web/Routes: `moqui` REST `print/printers/{id}/print/screen` evaluates `screenParametersStr` (C2).
- Git and Apps-BOSS (mr-mantle Smithy): notification titles built from repository path, environment name and mirror URL are expanded as script (C5); check the character rules of those fields.
- Admin and Data: who may write `LocalizedMessage`, `EmailTemplate`, identity provider mappings, entity sync details and authorization filters decides who can run script (C6).
- Outbound: `denyInternal` is opt-in for `ec.service.rest()`; `restOpen` was not read (C7).
- Process: `ec.resource.runTokenCommand` is a process start reachable from every server script (C4); Chromium's DevTools socket (C10).
- AI: the effect fence is entered only for agent tools, fenced renders and previews; a tool that hands work to another thread is unfenced by design (async calls are refused for that reason).
- SSH: the admin shell's `js` command is `eval_value` of the typed text; its gate is in the shell's access code, not read here.
