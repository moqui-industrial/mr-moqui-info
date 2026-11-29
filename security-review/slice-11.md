# Slice 11: the clients

## Read
Read (about 50 tool calls, no helpers): both `tauri.conf.json` files and both capability files; `moqui-desktop` `bridge.rs`, `lib.rs` (startup, CEF, main window, navigation, tray toggles, `start_node`), `splash.rs` (`restart_node`), `client/windows.rs`, `client/keystore.rs`, parts of `client/mod.rs`, `node/mod.rs` (listen properties, port), `node/in_process.rs`, `node/scheme.rs`, `node/sidecar.rs` (`args`), `os/links.rs`, `os/instance.rs`, `os/mod.rs` (link dispatch, comms root), `updates.rs` (`has_feed`), `backup.rs` (`tool_args`); `moqui-client-tauri` `lib.rs`, `commands.rs`, `outbox.rs`, `sockets.rs`, `scheme.rs`; `moqui-client` `proxy.rs`, `account.rs` (`base_url`), `sso.rs` (outline), `files.rs`, `keys.rs` (head), `store/mod.rs` (open, modes), `store/attach.rs`, `offline.rs` (`classify`), `renewal.rs` (head), `assets.rs` (`SHELL_CSP`); `moqui-mobile` `commands.rs`, `host.rs` (page state, `goes`), `lib.rs` (webview, navigation, `on_event`), `scheme.rs` (`scheme_fetch`), `keystore.rs` (head), the three Android manifests. Browser side, sampled by grep: every `v-html` and `innerHTML` in `webroot/js`, the DOMPurify option sets, `m-html-view`, the two `message` listeners, `sw.js`, the Dialer's `number` parameter, the default response headers in `context/factory.rs` and the CSP override in `screen/render.rs`.
Not reached: `moqui-browser`, `moqui-embedded`, the terminal client, `moqui-client` `login.rs`, `socket.rs`, `http.rs`, `sync/`; `bridge.js`, `download.rs`, `pdf.rs`, `backup.rs`, autostart and `.desktop` entry code; mobile `native.rs`, `calls.rs`, `android.rs` and all Kotlin (KeyVault, FCM, WebView settings); the updater plugin's own checks; the rich text editor, Web Push registration, client routing redirects, third-party scripts; how Tauri and `tauri-runtime-cef` decide the calling origin of an IPC call from a sub-frame. Nothing was run.

## C. Suspected weaknesses
### C1. The sidecar's loopback web listener is open to every local user and has no Host check seen  severity: Medium  confidence: to check
Where: crates/moqui-desktop/src/node/mod.rs:271, crates/moqui-core/src/web/origin.rs:127, runtime/components/base/webroot/screen/webroot/Login.xml:116
Reached by: another local user or process of the machine (any request to `127.0.0.1:<port>`), and possibly a web page in the user's browser through DNS rebinding; sidecar mode, or the node in process with the tray's ports item on
What happens: The node's ordinary web listener is bound on loopback with plain HTTP, so every local account reaches the sign-in and, while no user exists, the anonymous first-administrator form. The server's Origin check counts the request's own `Host` header as its own origin, so a rebinding page's `Origin` matches its `Host` and passes; a new session needs no session token.
Evidence: `("webapp_http_bind", "127.0.0.1".to_string()), ("webapp_http_port", port.to_string())`; `let site = request_site(request.https, believed, request.header("host"), ...); own_origins(factory, site)`; `<transition name="createInitialAdminAccount"><service-call name="org.moqui.impl.UserServices.create#InitialAdminAccount"/>`
Not confirmed: whether a Host allow-list exists elsewhere in the listener; whether a desktop node ever runs with no user account; the rebinding path was not tested. The node in process with ports off has no listener and is not affected.
Suggested fix: Refuse a request on the desktop node's listener whose `Host` is not `127.0.0.1:<port>` or `localhost:<port>`, and have the app create the first administrator (or hold a one-time setup secret) so the form is never open on the port.

### C2. The service worker keeps any same-origin GET that has a `v` parameter, cache first, with no expiry  severity: Low  confidence: to check
Where: runtime/components/base/webroot/screen/webroot/sw.js:28
Reached by: any signed-in user of a browser profile that a second person later uses; the request is any `GET` with `?v=` whose answer is not marked `private` or `no-store`
What happens: `cacheable` takes `/libs/` paths and any URL with a `v` query parameter. An answer that is 200, same-origin and without `private` or `no-store` is put in `moqui-shell-v1` and served from there on every later request, to whoever uses that browser, signed in or not. Screen renders are marked `private, no-store` and are not kept; other signed-in answers (a REST or web script answer, a file download) were not checked.
Evidence: `return url.pathname.startsWith("/libs/") || url.searchParams.has("v")` and `if (response.ok && response.type === "basic" && !/private|no-store/i.test(control)) { cache.put(request, response.clone()) }`
Not confirmed: which signed-in GET answers lack `private` or `no-store`; whether sign-out clears the cache (no such code in sw.js).
Suggested fix: Keep only paths the server marks as static (`/libs/`, and versioned files under known static prefixes) and require `Cache-Control: public`; never keep an answer to a request that carried credentials for a screen, REST or download path.

### C3. The main window's navigation check in node modes passes every scheme but five  severity: Low  confidence: confirmed in code
Where: crates/moqui-desktop/src/lib.rs:234
Reached by: script or a link in a page of the node shown in the desktop app's main window (any signed-in user's content that becomes a link there)
What happens: `is_external` returns true only for foreign `http`/`https` and for `mailto`, `tel`, `sip`; every other scheme (`file:`, `data:`, `blob:`, `chrome:`, the app's own `moqui-shell`/`moqui-app`) is "not external" and `stays_in_app` allows the navigation. The client-mode windows use a stricter rule (`goes` answers `Nowhere`). In the in-process mode the `node-bridge` capability is granted to local pages of window `main`, not to an origin.
Evidence: `match url.scheme() { "http" | "https" => {...} "mailto" | "tel" | "sip" => true, _ => false, }` and `CapabilityBuilder::new("node-bridge").local(true).window("main")`
Not confirmed: what Chromium itself refuses for a page-started navigation to `file:` or `data:`; which of these pages Tauri counts as local.
Suggested fix: Allow only the splash origin, the node's origin and `about:blank`; refuse every other scheme as the client windows do.

### C4. In the apps the server's default CSP is dropped whole, `form-action` and `frame-ancestors` with it  severity: Low  confidence: confirmed in code
Where: crates/moqui-client-tauri/src/scheme.rs:319, crates/moqui-desktop/src/node/scheme.rs:195, crates/moqui-core/src/context/factory.rs:93
Reached by: any page of a server or of the node shown in the desktop or mobile app
What happens: The default screen policy is `frame-ancestors 'none'; form-action 'self';`. It has no script directive, so `has_script_policy` is false and the scheme handlers do not pass the header to the page. In the apps a server page therefore runs with no CSP, where an injected form could post elsewhere. On the web the same default policy names no `script-src`, so it never limits injected script; the sanitizers are the only barrier.
Evidence: `if html && name.eq_ignore_ascii_case("content-security-policy") && !has_script_policy(value) { continue; }` and `("screen-render", "Content-Security-Policy", "frame-ancestors 'none'; form-action 'self';", false)`
Not confirmed: whether a deployment's conf sets a fuller policy; navigation of an app window off its origin is refused by `stays_on`, which limits a posted form's target to the OS browser.
Suggested fix: Pass the server's other directives through and add only the script directive the runtime needs, or give server pages in the apps a fixed policy with `form-action 'self'`; consider a `script-src` for the web shell.

### C5. A node page can set where OS mail and call links open, and it is kept across runs  severity: Low  confidence: confirmed in code
Where: crates/moqui-desktop/src/bridge.rs:288, crates/moqui-desktop/src/os/mod.rs:214
Reached by: script in any page on the node's origin in the desktop app's main window (the `node-bridge` capability), for example through an HTML injection in a node page
What happens: `set_comms_root` accepts any `/qapps/<letters, digits, _, -, />` path and writes it to the file `comms-root`. From then on, and on later runs, every `mailto:`, `tel:` and `sip:` link the OS hands the app opens `<that root>/Inbox/Compose` or `/Calls/Dialer` with the link's parameters, on a screen path the script chose.
Evidence: `if !comms_root_valid(&root) { return Err(...) } crate::os::comms_root_reported(&app, &root);` and `std::fs::write(&path, root)`
Not confirmed: whether any `/qapps/.../Inbox/Compose` path other than a comms app does harm with `to`, `subject`, `body` parameters; a GET with a query string runs no transition actions.
Suggested fix: Take the comms root from the node's configuration through the host (the in-process node has it; the sidecar can answer it on an authenticated route), not from a page.

### C6. On mobile `scheme_fetch` trusts the webview's URL and the caller's own headers  severity: Info  confidence: confirmed in code
Where: crates/moqui-mobile/src/scheme.rs:173
Reached by: script of a server's page in the mobile app's one webview
What happens: The shell's commands need the load nonce, but `scheme_fetch` decides shell or app origin from `webview.url()` at call time and takes `Origin`, `Sec-Fetch-Site` and `Sec-Fetch-Dest` from the caller's `headers` map. A server page still running while the host navigates to the shell (`client_show_shell` is callable by any page) can have its request answered as the shell's, which includes the offline answer of the chat store passphrase. The proxy's cross-site refusal reads headers the page wrote.
Evidence: `let page = webview.url()...; let origin = page.origin().ascii_serialization();` and `for (name, value) in headers { request = request.header(name.as_str(), value.as_str()); }`
Not confirmed: whether the old document can still call IPC once `webview.url()` reports the shell; the passphrase is one the account's server itself issued, so the gain seen is small.
Suggested fix: Require the shell nonce for a `scheme_fetch` answered as the shell's origin, and have the host set `Origin` and `Sec-Fetch-*` itself.

### C7. The shell's commands in the desktop client are not bound to an account  severity: Info  confidence: confirmed in code
Where: crates/moqui-client-tauri/src/lib.rs:96, crates/moqui-desktop/src/client/windows.rs:95
Reached by: script running on `http://moqui-shell.localhost` in the main window
What happens: The desktop's `is_shell_page` is the default `true`; the capability `client-shell` on window `main` is the only gate. The shell shows data of the current account's server (chat, mail) and holds `client_switch_account`, `client_remove_account`, `client_sign_in` and forwarded requests with each account's key, so script injected through one server's data would reach the user's accounts on other servers. The shell's CSP (`script-src` of its own paths, no inline script, no `eval`) is the barrier.
Evidence: `fn is_shell_page(&self, webview: &Webview, nonce: Option<&str>) -> bool { let _ = (webview, nonce); true }`
Not confirmed: no injection path into the shell was found; the bundled comms screens' own `v-html` uses were not read.
Suggested fix: Keep the CSP as is and add the mobile app's load nonce to the desktop shell commands, so a second line holds if a `data:` or `blob:` page is ever shown in the main window.

### C8. A personal account's mail and chat stay on disk in plain SQLite after sign-out  severity: Info  confidence: confirmed in code
Where: crates/moqui-client/src/store/mod.rs:21, crates/moqui-client-tauri/src/commands.rs:575
Reached by: anyone who can read the user's files (another OS account with access, a backup, a stolen unencrypted disk)
What happens: The offline store keeps mail threads and messages, chat events, drafts and outbox files in `data/<account>.db` and `data/<account>.files`, mode `0600` under a `0700` directory, not encrypted by the app. `signed_out` deletes the store only for a shared-mode account; a personal account keeps everything until "remove account". A development run keeps device keys in a `0600` file instead of the OS key store.
Evidence: `if modes::forgets_on_sign_out(mode, state.core.conf().device_mode) { ... remove_account(&state, id) }`; module comment "The data is not encrypted here; the OS's disk encryption covers it"
Not confirmed: whether the shell tells the user at sign-out that data stays (the `outbox_unsent` confirm is for shared devices).
Suggested fix: Say so at sign-out and offer "sign out and delete"; consider sealing the store with a key from the OS key store.

### C9. The single-instance socket is restricted only after it is bound  severity: Info  confidence: confirmed in code
Where: crates/moqui-desktop/src/os/instance.rs:137
Reached by: a local user, in the moment between `bind` and `set_permissions`, when the user's umask leaves the socket group or world writable
What happens: `UnixListener::bind(path)` makes the socket with the umask's mode, and the next line sets `0600`, ignoring an error. The directory is made with `create_dir_all` and the default mode. A process that connects can only send the four link schemes the OS can send anyway.
Evidence: `Ok(listener) => { let _ = std::fs::set_permissions(path, std::fs::Permissions::from_mode(0o600));`
Not confirmed: nothing beyond the links can be sent (read `decode` and `from_args`).
Suggested fix: Create the directory `0700` before binding (the client crate's `create_private_dir` does this).

## E. For other slices
- Web: `request_own_origins` (`crates/moqui-core/src/web/origin.rs:127`) counts the request's `Host` as its own origin; check for a Host allow-list on any listener (DNS rebinding against loopback and LAN nodes).
- Web: the default screen CSP (`context/factory.rs:93`) has no `script-src`; the map should say the policy does not limit script.
- Web/Routes: `/sw.js` cache rule (C2); list which authenticated GET answers lack `Cache-Control: private` or `no-store`.
- Routes: `/sso/appLogin` and `/sso/appToken` accept redirects `org.moqui.desktop:/sso` and `org.moqui.mobile:/sso`; any installed app can claim a custom scheme, so the code must be useless without the PKCE verifier (client side sends S256; confirm the server requires it).
- Web: header sign-in (`login_key`) skips the session token, so for the apps the only cross-site check is `moqui_client::proxy::cross_site`; on mobile its inputs come from the page (C6).
- Comms: `chat.purifyConfig` (`WebrootChat.js:664`) allows `img`; the allowed attributes and whether a remote image in an encrypted message loads (read receipt, IP leak) were not read. The plain room path relies on the server's `allow-html="safe"`.
- Mail: `m-html-view` frame is `sandbox="allow-same-origin allow-popups allow-popups-to-escape-sandbox"`; the srcdoc's own CSP text was not read.
- AI: `WebrootAssistCanvas.js:1172` posts the port to the sandbox frame with target `*` and a nonce.
- Dev: the desktop tray's "Developer tools" item starts the node with `instance_purpose=dev` with one click and a restart.
