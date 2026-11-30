# P3 map: the regression security specs against ASVS 5.0.0

Phase P3 of [Proofs-Initial](https://github.com/moqui/mr-moqui/blob/master/plans/Proofs-Initial.md): each feature of the seven regression client specs in
`runtime/components/base/framework/test/client/` (`SecurityAccess`, `SecurityAuthn`, `SecurityCors`, `SecurityHeaders`,
`SecurityRest`, `SecurityScreens`, `SecurityDevice`), with a decision: **move** into `test/proofs/`, filed under one ASVS
5.0.0 level 1 or 2 requirement whose framework status in the [matrix](https://github.com/moqui/mr-moqui/blob/master/docs/security/proofs/README.md) is
Framework, or **stay** in `test/client/` as a regression test. Read at mr-moqui `b207b2d69`; nothing was run. Ids and
levels only; the claims are in our words.

Needs: `none` runs anonymous in any profile; `account` is any signed-in low-privilege user (the certifier's
`--param user` in the deployment profile); `fixture ...` calls `needsFixtures` in the deployment profile. A row whose
Reason says "control" is the positive control of the proof named in its Proof name column: it moves into that proof's
feature, not as a proof of its own.

## MAP

| Spec | Feature | Decision | Requirement | Matrix status | Proof name | Needs | Does not prove | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SecurityAccess | A01 Tools without a session redirects to the login, not the tool | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; an anonymous refusal is deny by default |
| SecurityAccess | A01 #path without credentials is 401 | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous REST refused |
| SecurityAccess | A01 the removed endpoint #method #path is 404, not merely unauthenticated | stay | - | - | | | | Java-port detail: endpoints Moqui Java removed |
| SecurityAccess | A01 getPreferences without a login is 401 with no preferences | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous refusal |
| SecurityAccess | A01 a static path with .. does not serve screen XML | stay | v5.0.0-5.3.2 | Gap | | | | stay: requirement is Gap (path traversal) |
| SecurityAccess | A01 a user with no authorization cannot open Tools | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; a user with no grant is deny by default |
| SecurityAccess | A01 a VIEW-only user cannot open the SQL Runner | move | v5.0.0-8.3.1 | Framework | v5.0.0-8.3.1: a user who may view Tools is refused the SQL Runner on direct request | fixture sec.view.only | That every service checks its own permission inside (8.2.1, Gap); only the Tools SQL Runner under a VIEW grant. | a partial grant held on the server, with its control (Tools opens) |
| SecurityAccess | A01 the login does not follow a returnTo off the site | move | v5.0.0-3.7.2 | Framework | v5.0.0-3.7.2: the sign-in does not redirect to an off-site returnTo | account | Redirects an application builds itself, which go as written once @http-host is set, nor SSO return targets. | open redirect after sign-in |
| SecurityAccess | A01 the login follows a returnTo on the site | move | v5.0.0-3.7.2 | Framework | v5.0.0-3.7.2: the sign-in does not redirect to an off-site returnTo | account | | control: merge into the off-site returnTo proof; alone it proves nothing |
| SecurityAccess | A01 a /rest/sm HMAC post with no signature header is 403 | move | v5.0.0-9.1.1 | Framework | v5.0.0-9.1.1: a system message with no HMAC signature header is refused | fixture SEC_SMR_HMAC remote and its secret | Only the system-message endpoint; the session cookie, LFS and MCP state MACs are proved in-process. | MAC checked before content; must call needsFixtures: without the remote every post gets the same 403 |
| SecurityAccess | A01 a /rest/sm HMAC post with a bad signature is 403 | move | v5.0.0-9.1.1 | Framework | v5.0.0-9.1.1: a system message with a bad HMAC is refused, a good one accepted | fixture SEC_SMR_HMAC remote and its secret | Only the system-message endpoint; the session cookie, LFS and MCP state MACs are proved in-process. | the matrix's 9.1.1 citation |
| SecurityAccess | A01 a valid /rest/sm HMAC signature needs no login | move | v5.0.0-9.1.1 | Framework | v5.0.0-9.1.1: a system message with a bad HMAC is refused, a good one accepted | fixture SEC_SMR_HMAC remote and its secret | | control: merge into the bad-signature proof |
| SecurityAccess | A01 a /rest/sm timestamp HMAC outside the window is 403 | move | v5.0.0-9.2.1 | Framework | v5.0.0-9.2.1: a system message timestamped outside its window is refused, one inside accepted | fixture SEC_SMR_HMAC_TS remote and its secret | Only the system-message timestamp; the LFS, MCP and SSO token windows are proved in-process. | the matrix's 9.2.1 citation |
| SecurityAccess | A01 a /rest/sm timestamp HMAC inside the window is accepted | move | v5.0.0-9.2.1 | Framework | v5.0.0-9.2.1: a system message timestamped outside its window is refused, one inside accepted | fixture SEC_SMR_HMAC_TS remote and its secret | | control: merge into the outside-window proof |
| SecurityAccess | A01 a /rest/sm SmatNone remote accepts an anonymous post | stay | - | - | | | | a remote set to no authentication accepts; no security claim |
| SecurityAccess | A01 a replayed /rest/sm timestamp HMAC is rejected | stay | - | - | | | | replay of a signed message: no L1/L2 requirement (9.2.1 is the window only) |
| SecurityAccess | A01 an unknown /rest/sm remote is rejected | stay | - | - | | | | internal finding SEC-RTE-13 (one refusal text) |
| SecurityAccess | A01 /search without a login is 401 | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; Java-port proxy detail |
| SecurityAccess | A01 a logged-in user without SearchRemote is denied /search | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; sec.none.only has no grant |
| SecurityAccess | A01 /dashboard without a login is 401 | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; Java-port proxy detail |
| SecurityAccess | A01 Basic auth without SearchRemote is 403 on /search | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; sec.none.only has no grant |
| SecurityAccess | A01 bad Basic auth on /search is 401 | stay | - | - | | | | a wrong password refused is no L1/L2 requirement of its own; Java-port proxy detail |
| SecurityAccess | A01 a garbage api_key on /search does not authenticate | stay | - | - | | | | Java-port proxy detail |
| SecurityAccess | A01 Basic auth with SearchRemote gets past authorization on /search | stay | - | - | | | | positive control of the proxy features; Java-port |
| SecurityAccess | A01 /status from loopback is JSON | stay | v5.0.0-13.4.5 | Framework | | | | asserts that loopback may read /status: from a certifier's host it fails, and it never shows the refusal off the list |
| SecurityAccess | A01 X-Forwarded-For does not grant a spoofed loopback on /status | stay | v5.0.0-4.1.3 | Configuration | | | | needs a loopback client; Configuration row the load test conf does not set; Java-port |
| SecurityAccess | A01 Forwarded does not hide /status from loopback | stay | v5.0.0-4.1.3 | Configuration | | | | needs a loopback client; Configuration row the load test conf does not set; Java-port |
| SecurityAccess | A01 a /notws upgrade from a foreign Origin is refused, with a logged-in session | move | v5.0.0-4.4.2 | Framework | v5.0.0-4.4.2: a /notws upgrade from a foreign Origin is refused, the own origin opens | account | /xmpp-websocket (off by default, checks no Origin), nor a deployment's own list of allowed origins. | handshake Origin checked, with its control |
| SecurityAccess | A01 a /notws upgrade from the server's host on #which is refused, with a logged-in session | move | v5.0.0-4.4.2 | Framework | v5.0.0-4.4.2: a /notws upgrade from the server's host on #which is refused | account | /xmpp-websocket, nor /termws and /callws, which share the check in code. | the origin is compared whole; its control is the own-origin open above (or merge as rows) |
| SecurityAccess | A01 an anonymous /notws upgrade is 401 | move | v5.0.0-4.4.4 | Framework | v5.0.0-4.4.4: a /notws upgrade without a signed-in session is refused | none (account for the control) | /callws, whose guest credential is checked in-process, nor the 60-second recheck of a socket. | the socket rides the authenticated HTTP session; add the own-origin open as its control |
| SecurityAuthn | A07 the REST login needs no session token | stay | - | - | | | | a design detail of the API login; no security claim |
| SecurityAuthn | A07 a REST login of an unknown user is 401 with the shared text | stay | - | - | | | | one refusal text: the user-enumeration requirement is level 3 |
| SecurityAuthn | A07 a POST runs with the session token and stores nothing without it (csrf: #csrf) | move | v5.0.0-3.5.1 | Framework | v5.0.0-3.5.1: a POST changes data only with the session's anti-forgery token (csrf: #csrf) | account | The foreign-Origin refusal of a browser request, nor header-authenticated calls, which skip the token by design. | the matrix's 3.5.1 citation; positive and negative rows |
| SecurityAuthn | A07 the login form issues a new session id | stay | v5.0.0-7.2.4 | Gap | | | | stay: requirement is Gap (a re-authentication keeps the id); see NOTES on 7.2.2 |
| SecurityAuthn | A07 an api_key #where does not log in | stay | v5.0.0-14.2.1 | Gap | | | | stay: requirement is Gap; the query row is the part of 14.2.1 that holds |
| SecurityAuthn | A07 Basic on /rest/e1: #who | stay | - | - | | | | Java-port detail: Basic works, a wrong user is refused |
| SecurityAuthn | A07 a Service Run POST without the session token is rejected | stay | v5.0.0-3.5.1 | Framework | | | | duplicate of the 3.5.1 proof on another transition; regression |
| SecurityAuthn | A07 a Service Run POST with the session token is not a session-token error | stay | v5.0.0-3.5.1 | Framework | | | | control of the row above, which stays |
| SecurityAuthn | A07 an api_key header of the fixture login key authenticates | stay | - | - | | | | positive: a login key works; no security claim |
| SecurityAuthn | A07 a login_key header of the fixture login key authenticates | stay | - | - | | | | positive: a login key works; no security claim |
| SecurityAuthn | A07 Basic auth on a screen is not unauthenticated | stay | - | - | | | | positive; Java-port detail |
| SecurityAuthn | A07 a REST login with the wrong password is 401 with the shared text | stay | - | - | | | | one refusal text: the user-enumeration requirement is level 3 |
| SecurityAuthn | A07 sendOtp without a pre-authenticated user is rejected | stay | v5.0.0-2.3.1 | Application | | | | second-factor step order is Application (6.6.2 is Gap) |
| SecurityAuthn | A07 verifyOtp without a pre-authenticated user does not log in | stay | v5.0.0-2.3.1 | Application | | | | second-factor step order is Application (6.6.2 is Gap) |
| SecurityAuthn | A07 an MFA password alone does not fully log in | stay | v5.0.0-6.3.3 | Configuration | | | | the factor is fixture data, a step the load test conf does not set |
| SecurityAuthn | A07 an MFA login with the wrong code does not log in | stay | v5.0.0-6.3.3 | Configuration | | | | the factor is fixture data, a step the load test conf does not set |
| SecurityAuthn | A07 an MFA login with the single-use code succeeds | stay | v5.0.0-6.5.1 | Framework | | | | positive only; 6.5.1 needs a reuse check it does not make (NOTES) |
| SecurityAuthn | A07 create initial admin over HTTP fails when users exist | move | v5.0.0-6.3.2 | Framework | v5.0.0-6.3.2: no initial administrator can be created over HTTP once accounts exist | none | The first start on an empty database (loopback or the setup secret), nor any other account's password. | the matrix's 6.3.2 citation; a setup path left open is a default-account hole |
| SecurityAuthn | A07 a short password is rejected over HTTP | move | v5.0.0-6.2.1 | Framework | v5.0.0-6.2.1: a new password shorter than the minimum length is refused | fixture sec.all.only | The deployment's own @min-length beyond one five-character try, nor the admin and REST password paths. | the matrix's 6.2.1 citation (also cited under 2.2.2) |
| SecurityAuthn | A07 a login JSON response omits password parameters | stay | v5.0.0-15.3.1 | Application | | | | not echoing posted secrets; nearest is 15.3.1, Application |
| SecurityAuthn | A07 a failed login JSON response omits password parameters | stay | v5.0.0-15.3.1 | Application | | | | not echoing posted secrets; nearest is 15.3.1, Application |
| SecurityAuthn | A07 an unknown user and a wrong password share the public text | stay | - | - | | | | user enumeration: the requirement is level 3 |
| SecurityAuthn | A07 a password reset for an unknown user shows the shared message | stay | - | - | | | | user enumeration: the requirement is level 3 |
| SecurityAuthn | A07 a password reset for an unknown and an existing user share the public text | stay | - | - | | | | user enumeration: the requirement is level 3; it also sends john.doe a reset |
| SecurityAuthn | A07 a user restricted to another address cannot log in from here | stay | v5.0.0-4.1.3 | Configuration | | | | the ipAllowed rule is framework-specific; its forwarded-header part is a Configuration row |
| SecurityAuthn | A07 a user allowed from loopback can log in | stay | - | - | | | | control of the row above |
| SecurityAuthn | A07 failed logins lock the dedicated user | stay | v5.0.0-6.3.1 | Configuration | | | | the lock is a default, but 6.3.1's per-client limit needs web-protection, which the load test conf does not set |
| SecurityCors | A02 an unknown origin is 401 with no Access-Control-Allow-Origin (#method) | move | v5.0.0-3.4.2 | Framework | v5.0.0-3.4.2: a foreign origin is 401 with no Access-Control-Allow-Origin (#method) | none | Only /Login on the screen chain; a deployment's listed origins are not exercised. | the matrix's 3.4.2 citation |
| SecurityCors | A02 the server's own origin gets Access-Control-Allow-Origin with credentials | move | v5.0.0-3.4.2 | Framework | v5.0.0-3.4.2: the server's own origin is echoed exactly, with credentials, never a wildcard | none | Origins a deployment adds to @allow-origins, which take the same path. | credentials only with an exact origin; the matrix's 3.4.2 citation |
| SecurityCors | A02 a preflight from the server's own origin is allowed | move | v5.0.0-3.4.2 | Framework | v5.0.0-3.4.2: a foreign origin is 401 with no Access-Control-Allow-Origin (#method) | none | | control: merge into the OPTIONS row of the foreign-origin proof |
| SecurityCors | A02 the server's host on #which is 401 with no Access-Control-Allow-Origin (#method) | move | v5.0.0-3.4.2 | Framework | v5.0.0-3.4.2: the server's host on #which is a foreign origin, refused (#method) | none | Only /Login; a deployment that lists one of these origins on purpose fails it. | the allowlist compares scheme, host and port |
| SecurityHeaders | A02 an HTML page has a CSP with frame-ancestors and form-action, X-Frame-Options and nosniff | stay | v5.0.0-3.4.6 | Gap | | | | stay: requirement is Gap (host routes lack the header); also 3.4.4 and 3.4.3, Gap |
| SecurityHeaders | A02 the session cookie is HttpOnly and SameSite=Lax | move | v5.0.0-3.3.4 | Framework | v5.0.0-3.3.4: the session cookie is HttpOnly, out of reach of page scripts | none | That the session id never appears in a page (sampled in code), nor the visitor and device cookies. | the matrix's 3.3.4 citation; its SameSite check is 3.3.2 (NOTES) |
| SecurityHeaders | A02 the login page is not publicly cacheable | move | v5.0.0-14.3.2 | Framework | v5.0.0-14.3.2: a screen answer carries Cache-Control no-store and is never public | none | Signed-in pages, /dav and host routes; the login page stands for the screen chain's header. | tighten on the move: require no-store, which the server sends (now any of no-store, no-cache, private passes) |
| SecurityHeaders | A02 a request with no Origin gets no Access-Control-Allow-Origin | stay | v5.0.0-3.4.2 | Framework | | | | adds nothing to the 3.4.2 proofs; Java-port detail |
| SecurityHeaders | A02 no H2 console is mounted | stay | - | - | | | | Java-port detail: this server never had an H2 console |
| SecurityHeaders | A10 a REST 401 in JSON has no stack frames | move | v5.0.0-16.5.1 | Framework | v5.0.0-16.5.1: a REST refusal in JSON gives a message, no stack or source location | none | What a real internal failure answers (an error id on production), which cannot be caused from outside. | the matrix's 16.5.1 citation |
| SecurityHeaders | A01 the login does not follow a Referer off the site | move | v5.0.0-3.7.2 | Framework | v5.0.0-3.7.2: the sign-in does not redirect to an off-site Referer | account | Redirects an application builds itself. | another input to the same redirect; no control (the on-site returnTo control serves) |
| SecurityHeaders | A01 the login does not follow a returnTo from a spoofed Host | move | v5.0.0-3.7.2 | Framework | v5.0.0-3.7.2: the sign-in does not redirect off the site under a forged Host | account | A proxy in front that rewrites or refuses the Host; its request-line CR/LF row is header injection, not 3.7.2. | the matrix's 3.7.2 citation; mixes a header-injection row (NOTES) |
| SecurityHeaders | A05 a SQL-looking preference is stored as data | move | v5.0.0-1.2.4 | Framework | v5.0.0-1.2.4: a SQL-looking value is stored and read back as data | account | One parameter of one service; the raw-SQL paths and other queries are proved in-process. | the matrix's 1.2.4 citation |
| SecurityHeaders | A10 the unauthorized page escapes a message and has no script tag | stay | v5.0.0-1.2.1 | Application | | | | escaping a reflected value is 1.2.1, Application |
| SecurityHeaders | A10 a REST 401 asked for as HTML has no script tag or stack frame | move | v5.0.0-16.5.1 | Framework | v5.0.0-16.5.1: a REST refusal asked for as HTML has no stack frame or script | none | What a real internal failure answers, which cannot be caused from outside. | could be a `where` row of the JSON proof (#format) |
| SecurityHeaders | A10 the internal error page hit directly has no stack trace | move | v5.0.0-16.5.1 | Framework | v5.0.0-16.5.1: the internal error page shows no stack trace and escapes its message | none | The page is rendered with a given message, not after a real failure; a real 500's answer is in-process. | the matrix's 16.5.1 citation (also cited under 13.4.2) |
| SecurityHeaders | A01 an uploaded #kind is #verdict | stay | v5.0.0-5.2.2 | Application | | | | the executable refusal is a framework default, but 5.2.2 is Application; needs an admin |
| SecurityRest | A01 john.doe reading entity REST UserAccount is not a password dump | stay | v5.0.0-8.2.3 | Gap | | | | stay: requirement is Gap (field-level access) |
| SecurityRest | A01 a method override on entity REST #case | stay | v5.0.0-3.5.1 | Framework | | | | Java-port detail of the method override; 3.5.1 has its proofs |
| SecurityRest | A01 an entity REST POST without the session token does not create | move | v5.0.0-3.5.1 | Framework | v5.0.0-3.5.1: an entity REST POST without the session token creates nothing | account | Header-authenticated REST calls (Basic, api_key), which skip the token by design. | the matrix's 3.5.1 citation; tighten: require the 401 token refusal, so an authorization 403 does not pass |
| SecurityRest | A01 a narrow entity VIEW reads only its entity and cannot create | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; the scope of an explicit grant |
| SecurityRest | A01 a catch-all entity ALL reads another entity and can create | stay | - | - | | | | positive control of the entity grants; its password-field part is 8.2.3, Gap |
| SecurityRest | A01 MOQUI_API #who can list users and the JSON omits password fields | stay | v5.0.0-8.2.3 | Gap | | | | stay: requirement is Gap |
| SecurityRest | A01 #which omits UserAccount password fields | stay | v5.0.0-8.2.3 | Gap | | | | stay: requirement is Gap |
| SecurityRest | A01 #who is 403 | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; one row is a user with no grant |
| SecurityRest | A01 a method override is authorized as #action | move | v5.0.0-8.3.1 | Framework | v5.0.0-8.3.1: a method-override header is authorized as the action it names (#action) | fixture sec.api.view | Other services' own permission checks; only the users update under a MOQUI_API VIEW grant. | a client-set header cannot lift a write past a VIEW grant; the GET row is its control |
| SecurityRest | A01 a user PATCH does not store currentPassword | stay | v5.0.0-15.3.3 | Gap | | | | stay: requirement is Gap (mass assignment) |
| SecurityRest | A01 a user PATCH does not store disabled | stay | v5.0.0-15.3.3 | Gap | | | | stay: requirement is Gap (mass assignment; SEC-ADM-81 open) |
| SecurityRest | A01 a user PATCH stores userFullName | stay | v5.0.0-15.3.3 | Gap | | | | control of the PATCH rows, which stay |
| SecurityRest | A01 entity REST does not create or read UserLoginKey | stay | v5.0.0-8.2.1 | Gap | | | | framework rule for sealed entities; requirement is Gap |
| SecurityRest | A01 an email server host is not writable without ADMIN | stay | v5.0.0-8.2.1 | Gap | | | | regression of a Java finding; requirement is Gap |
| SecurityRest | A01 /rest/entity.json #who | move | v5.0.0-13.4.5 | Framework | v5.0.0-13.4.5: the entity REST schema is served only with REST_SCHEMA: #who | none (anonymous row); account (403 row); fixture an ADMIN, demo john.doe (200 row) | /status, /health and /metrics off the status list, which need a client not on loopback. | the matrix's 13.4.5 citation; internal API documentation gated |
| SecurityScreens | A01 an extra path on echopath is HTML-escaped | stay | v5.0.0-1.2.1 | Application | | | | escaping is 1.2.1, Application; echopath is a framework route |
| SecurityScreens | A01 FOP of a screen without a login is not a PDF | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous refusal |
| SecurityScreens | A01 an unknown email tracking id returns the 1x1 PNG | stay | - | - | | | | Java-port detail of the tracking pixel |
| SecurityScreens | Tools Data Export does not run on a GET with URL parameters | stay | v5.0.0-3.5.3 | Gap | | | | internal finding SEC-TLS-01; requirement is Gap |
| SecurityScreens | a GET of a writing transition that another site started is refused; the app's own runs | stay | v5.0.0-3.5.3 | Gap | | | | internal finding SEC-WEB-04; requirement is Gap |
| SecurityScreens | a GET of sso/logout, setPrefGoLast or createFieldDynamic changes nothing | stay | v5.0.0-3.5.3 | Gap | | | | internal findings SEC-RTE-08, SEC-ADM-09; requirement is Gap |
| SecurityScreens | a /resources file change another site started is refused | stay | v5.0.0-3.5.3 | Gap | | | | internal findings SEC-RTE-05, SEC-FIL-01; requirement is Gap |
| SecurityScreens | A01 the login form posts to the login path | stay | - | - | | | | Java-port detail |
| SecurityScreens | A01 a VIEW-only user cannot run a service over HTTP | move | v5.0.0-8.3.1 | Framework | v5.0.0-8.3.1: a VIEW-only user is refused a service run posted directly | fixture sec.view.only | That every service checks its permission inside (8.2.1, Gap); only Service Run under a VIEW grant. | the matrix's 8.3.1 citation; add its control (the Service Run screen opens for the user) |
| SecurityScreens | A01 an anonymous data import does not fetch a location | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; also 1.3.6, Gap |
| SecurityScreens | A01 qzSign without a login is 401 and not a signature | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous refusal |
| SecurityScreens | A01 no HTML renderer is mounted at #path | stay | - | - | | | | Java-port detail: there is no /htmlr here |
| SecurityScreens | A01 a GET of the login with a password does not log in | stay | v5.0.0-14.2.1 | Gap | | | | stay: requirement is Gap (authUsername and authPassword in a query still sign in) |
| SecurityScreens | A01 WEB-INF is not served | stay | - | - | | | | Java-port detail: there is no WEB-INF here |
| SecurityScreens | A01 a GET of /notws is not a WebSocket handshake | stay | - | - | | | | Java-port detail |
| SecurityScreens | A01 the SQL Runner does not run a statement from the query string | stay | v5.0.0-3.5.3 | Gap | | | | stay: requirement is Gap; needs an admin |
| SecurityScreens | A01 the data grid does not run a SQL source from the query string | stay | v5.0.0-3.5.3 | Gap | | | | stay: requirement is Gap; framework-specific tool |
| SecurityScreens | A01 menu data for Tools without a login is not the menu | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous refusal |
| SecurityScreens | A01 a FOP filename quote stays in one Content-Disposition | move | v5.0.0-5.4.2 | Framework | v5.0.0-5.4.2: a quote in a requested file name stays inside one Content-Disposition | fixture a user who may view Tools (sec.view.only) | Mail attachment names, nor download paths other than the FOP render. | the matrix's 5.4.2 citation; tighten: require a Content-Disposition, since none at all passes now |
| SecurityScreens | A01 a VIEW-only user cannot download a data snapshot | move | v5.0.0-8.3.1 | Framework | v5.0.0-8.3.1: a VIEW-only user is refused a data snapshot download | fixture sec.view.only | Other download transitions; only the snapshot download under a VIEW grant. | a partial grant held on the server; add its control (the Snapshots screen opens) |
| SecurityScreens | A01 a DataSnapshot download of a parent segment is not found | stay | v5.0.0-5.3.2 | Gap | | | | stay: requirement is Gap (path traversal) |
| SecurityScreens | A01 a DataSnapshot #name of a parent segment is rejected | stay | v5.0.0-5.3.2 | Gap | | | | stay: requirement is Gap (path traversal) |
| SecurityScreens | A01 a /resources put does not write a screen under component://webroot | stay | v5.0.0-5.3.1 | Gap | | | | stay: requirement is Gap (SEC-SCR-81 open) |
| SecurityScreens | A01 an anonymous Tools CSV is not a data dump | stay | v5.0.0-8.2.1 | Gap | | | | stay: requirement is Gap; anonymous refusal |
| SecurityScreens | A01 a VIEW-only Tools CSV is not a privilege escalation | stay | - | - | | | | Java-port detail; asserts no 500 |
| SecurityScreens | A01 a Tools CSV for a user who may open Tools is CSV | stay | - | - | | | | positive control of the CSV features |
| SecurityScreens | A01 a data import rejects a remote location | stay | v5.0.0-1.3.6 | Gap | | | | stay: requirement is Gap (outbound request forgery) |
| SecurityDevice | a registration code makes one browser the device, once, with an HttpOnly SameSite=Strict cookie | stay | v5.0.0-3.3.2 | Framework | | | | framework-specific route (/Device); its subject is the one-time registration; features 2 and 5 reuse the device session it makes (NOTES) |
| SecurityDevice | the device opens only its route group, signs in as no one, and its session holds no user | stay | - | - | | | | framework-specific route group rule |
| SecurityDevice | a forged or revoked device cookie is refused and removed (#name) | stay | - | - | | | | framework-specific device credential |
| SecurityDevice | a device's daily new secret reaches its browser on any answer it may keep, a refusal too | stay | - | - | | | | framework-specific device credential |
| SecurityDevice | a refused display's page and a page outside its route group are a plain page with nothing of the instance | stay | - | - | | | | framework-specific display page rule (Insights P11) |

Totals: 121 features (not 123: see NOTES), 32 move (4 of them controls merged into another proof), 89 stay.

## BY REQUIREMENT

| Requirement | Chapter file | Current Proof cell | Features moving under it |
| --- | --- | --- | --- |
| v5.0.0-1.2.4 | V1-Encoding-and-Sanitization.md | SecurityHeaders "A05 a SQL-looking preference is stored as data"; `postgres_enumeration_insert_select_and_count` | SecurityHeaders "A05 a SQL-looking preference is stored as data" |
| v5.0.0-3.3.4 | V3-Web-Frontend-Security.md | SecurityHeaders "A02 the session cookie is HttpOnly and SameSite=Lax" | SecurityHeaders "A02 the session cookie is HttpOnly and SameSite=Lax" |
| v5.0.0-3.4.2 | V3-Web-Frontend-Security.md | SecurityCors "A02 an unknown origin is 401 with no Access-Control-Allow-Origin ...", "A02 the server's own origin gets Access-Control-Allow-Origin with credentials" | SecurityCors "A02 an unknown origin is 401 ... (#method)", "A02 the server's own origin gets ...", "A02 a preflight from the server's own origin is allowed" (control), "A02 the server's host on #which is 401 ... (#method)" |
| v5.0.0-3.5.1 | V3-Web-Frontend-Security.md | SecurityAuthn "A07 a POST runs with the session token and stores nothing without it ..."; SecurityRest "A01 an entity REST POST without the session token does not create"; PASS: to write: black-box | SecurityAuthn "A07 a POST runs with the session token and stores nothing without it (csrf: #csrf)"; SecurityRest "A01 an entity REST POST without the session token does not create" |
| v5.0.0-3.7.2 | V3-Web-Frontend-Security.md | SecurityAccess "A01 the login does not follow a returnTo off the site"; SecurityHeaders "A01 the login does not follow a returnTo from a spoofed Host"; PASS: to write: black-box | SecurityAccess "A01 the login does not follow a returnTo off the site", "A01 the login follows a returnTo on the site" (control); SecurityHeaders "A01 the login does not follow a Referer off the site", "A01 the login does not follow a returnTo from a spoofed Host" |
| v5.0.0-4.4.2 | V4-API-and-Web-Service.md | SecurityAccess "A01 a /notws upgrade from a foreign Origin is refused, with a logged-in session" | SecurityAccess "A01 a /notws upgrade from a foreign Origin is refused, ...", "A01 a /notws upgrade from the server's host on #which is refused, ..." |
| v5.0.0-4.4.4 | V4-API-and-Web-Service.md | to write: black-box | SecurityAccess "A01 an anonymous /notws upgrade is 401" |
| v5.0.0-5.4.2 | V5-File-Handling.md | SecurityScreens "A01 a FOP filename quote stays in one Content-Disposition"; PASS: to write: black-box | SecurityScreens "A01 a FOP filename quote stays in one Content-Disposition" |
| v5.0.0-6.2.1 | V6-Authentication.md | SecurityAuthn "A07 a short password is rejected over HTTP"; `policy.rs` `password_acceptable_rejects_secret_and_accepts_a_mixed_password` | SecurityAuthn "A07 a short password is rejected over HTTP" |
| v5.0.0-6.3.2 | V6-Authentication.md | V6Authentication "v5.0.0-6.3.2: the demo data's well-known account does not sign in"; SecurityAuthn "A07 create initial admin over HTTP fails when users exist"; `setup_tests.rs` `only_a_loopback_peer_with_no_proxy_header_is_local` | SecurityAuthn "A07 create initial admin over HTTP fails when users exist" |
| v5.0.0-8.3.1 | V8-Authorization.md | FW: SecurityScreens "A01 a VIEW-only user cannot run a service over HTTP"; PASS: PassAuthority (mr-mantle) "..." | SecurityAccess "A01 a VIEW-only user cannot open the SQL Runner"; SecurityScreens "A01 a VIEW-only user cannot run a service over HTTP", "A01 a VIEW-only user cannot download a data snapshot"; SecurityRest "A01 a method override is authorized as #action" |
| v5.0.0-9.1.1 | V9-Self-contained-Tokens.md | `tokens_are_signed_and_expire`; `a_request_state_is_refused_on_tamper_expiry_another_principal_or_another_request`; SecurityAccess "A01 a /rest/sm HMAC post with a bad signature is 403" | SecurityAccess "A01 a /rest/sm HMAC post with no signature header is 403", "A01 a /rest/sm HMAC post with a bad signature is 403", "A01 a valid /rest/sm HMAC signature needs no login" (control) |
| v5.0.0-9.2.1 | V9-Self-contained-Tokens.md | `tokens_are_signed_and_expire`; SecurityAccess "A01 a /rest/sm timestamp HMAC outside the window is 403" | SecurityAccess "A01 a /rest/sm timestamp HMAC outside the window is 403", "A01 a /rest/sm timestamp HMAC inside the window is accepted" (control) |
| v5.0.0-13.4.5 | V13-Configuration.md | SecurityAccess "A01 /status from loopback is JSON ..."; SecurityRest "A01 /rest/entity.json #who ..." | SecurityRest "A01 /rest/entity.json #who" |
| v5.0.0-14.3.2 | V14-Data-Protection.md | SecurityHeaders "A02 the login page is not publicly cacheable" (does not require no-store); PASS: mr-pass `Shop/ShopCatalog` "..." | SecurityHeaders "A02 the login page is not publicly cacheable" (tightened to require no-store) |
| v5.0.0-16.5.1 | V16-Security-Logging-and-Error-Handling.md | SecurityHeaders "A10 a REST 401 in JSON has no stack frames", "A10 the internal error page hit directly ..." | SecurityHeaders "A10 a REST 401 in JSON has no stack frames", "A10 a REST 401 asked for as HTML has no script tag or stack frame", "A10 the internal error page hit directly has no stack trace" |

Moves by chapter: V1 1, V3 11, V4 3, V5 1, V6 2, V8 4, V9 5, V13 1, V14 1, V16 3. New proof files: `V1EncodingSanitization`,
`V3WebFrontend`, `V4ApiWebService`, `V5FileHandling`, `V8Authorization`, `V9SelfContainedTokens`, `V13Configuration`,
`V14DataProtection`, `V16LoggingErrors` (names to settle), and two more features in the existing `V6Authentication`.

## MATRIX CHANGES

No Status changes. Proof cells:

| Row | File | Change |
| --- | --- | --- |
| v5.0.0-1.2.4 | V1 | name the V1 proof in place of the SecurityHeaders feature; keep the Rust test |
| v5.0.0-2.2.2 | V2 | it cites SecurityAuthn "A07 a short password is rejected over HTTP", which is filed under 6.2.1, so the run's summary shows no proof for 2.2.2: `to write: black-box` (keep the PASS citation) |
| v5.0.0-3.3.2 | V3 | it cites the session cookie feature (filed under 3.3.4) and SecurityDevice (stays): `to write: black-box` (the SameSite of the session and visitor cookies), or split the session cookie proof (NOTES) |
| v5.0.0-3.3.4 | V3 | name the V3 proof |
| v5.0.0-3.4.2 | V3 | name the three V3 proofs |
| v5.0.0-3.5.1 | V3 | name the two V3 proofs; PASS part unchanged |
| v5.0.0-3.5.2 | V3 | it cites SecurityCors "(#method)" (GET, OPTIONS), filed under 3.4.2: keep only `to write: black-box` (a foreign-Origin simple POST is refused) |
| v5.0.0-3.7.2 | V3 | name the three V3 proofs (returnTo, Referer, forged Host); PASS part unchanged |
| v5.0.0-4.4.2 | V4 | name the two V4 proofs |
| v5.0.0-4.4.4 | V4 | `to write: black-box` becomes the V4 proof |
| v5.0.0-5.4.1 | V5 | it cites the FOP feature, filed under 5.4.2: `to write: black-box` (a download names its file whatever name was asked) |
| v5.0.0-5.4.2 | V5 | name the V5 proof; PASS part unchanged |
| v5.0.0-6.2.1 | V6 | name the V6 proof; keep the Rust test |
| v5.0.0-6.3.2 | V6 | replace the SecurityAuthn citation with the new V6 proof, beside the seed proof and the Rust test |
| v5.0.0-7.2.2 | V7 | it cites SecurityAuthn "A07 the login form issues a new session id", which stays (7.2.4, Gap): `to write: black-box`, unless the owner files that feature here (NOTES) |
| v5.0.0-8.3.1 | V8 | name the four V8 proofs; PASS part unchanged |
| v5.0.0-9.1.1 | V9 | name the two V9 proofs in place of the SecurityAccess feature; keep the Rust tests |
| v5.0.0-9.2.1 | V9 | name the V9 proof in place of the SecurityAccess feature; keep the Rust test |
| v5.0.0-13.4.2 | V13 | it cites the internal error page feature, filed under 16.5.1: keep `to write: black-box` only |
| v5.0.0-13.4.5 | V13 | drop "A01 /status from loopback is JSON" (stays: it asserts loopback access); name the V13 proof; add `to write: black-box` (from an address off `@status-ips`, `/status`, `/health` and `/metrics` are refused) |
| v5.0.0-14.3.2 | V14 | name the V14 proof and drop "(does not require no-store)" once it is tightened; PASS part unchanged |
| v5.0.0-16.5.1 | V16 | name the three V16 proofs |

## NOTES

- **Count.** The seven specs hold 121 features with each `where` feature counted once (Access 30, Authn 27, Cors 4,
  Headers 13, Rest 15, Screens 27, Device 5), not 123.
- **8.2.1 against 8.3.1.** 8.2.1 (only callers with an explicit grant reach a function) is Gap, 8.3.1 (the server, not
  the client, enforces the rules) is Framework, and a black-box refusal looks like either. The line drawn: an anonymous
  caller or a user with no grant refused is deny by default, so 8.2.1 and stays; a user with a partial grant (VIEW on
  Tools, MOQUI_API VIEW) refused an action the page or a client-set header would reach is 8.3.1 and moves. Four features
  move under 8.3.1 by this line; about fifteen stay under 8.2.1 and can move when it closes (SEC-TLS-85, SEC-AI-95).
- **7.2.4 against 7.2.2.** "A07 the login form issues a new session id" is the plan's own example of a 7.2.4 claim
  and shows its password half; 7.2.4 is Gap (a re-authentication and a same-user login keep the id), so it stays. The
  matrix cites it under 7.2.2 (generated tokens, not fixed keys); if the owner reads it that way it can move there.
- **The session cookie feature mixes 3.3.4 and 3.3.2.** Filed under 3.3.4 (HttpOnly). The move can split it into two
  proofs from one GET, the SameSite=Lax half under 3.3.2, which would then have a proof without SecurityDevice.
- **SecurityDevice stays whole.** Its subject is the framework's shared-device credential, with no Java or standard
  counterpart, and features 2 and 5 use the `device` session that feature 1 registers, so moving feature 1 alone would
  break them (the proofs share no pool with `test/client`).
- **Merged controls.** Four rows (Access "the login follows a returnTo on the site", "a valid /rest/sm HMAC signature
  needs no login", "a /rest/sm timestamp HMAC inside the window is accepted"; Cors "a preflight from the server's own
  origin is allowed") are counted as moves but go into another proof's feature as its control; alone they would pass
  on a server that fails the claim.
- **Tightening on the move (no new test code, stricter checks).** SecurityHeaders "the login page is not publicly
  cacheable" must require `no-store`; SecurityRest "an entity REST POST without the session token does not create"
  must require the 401 token refusal (a low-privilege account could otherwise pass on an authorization 403); SecurityScreens
  "a FOP filename quote ..." must require a Content-Disposition; the two `/rest/sm` refusals must call `needsFixtures`,
  since a deployment without the remote answers every post with the same 403. Access "a /notws upgrade from the server's
  host ..." and "an anonymous /notws upgrade is 401", and Screens "VIEW-only ... service" and "... data snapshot", have no
  control in their feature; take one from the row named in their Reason.
- **Accounts.** The moving features that sign in use `params.user ?? "john.doe"`; john.doe is demo data, so on the move
  they take the V7 seed's `account()` helper (the `--param user` account, else `needsFixtures`). The 13.4.5 proof's
  200 row needs an ADMIN (REST_SCHEMA): a fixture.
- **Mixed features.** SecurityHeaders "a returnTo from a spoofed Host" also sends a request line with CR/LF (answered
  400), a header-injection check; it can stay inside or become a row of its own later. SecurityHeaders "the internal
  error page hit directly" also checks escaping (1.2.1, Application).
- **Defaults, not Configuration.** No feature moves under a Configuration row. The proofs under 3.4.2, 4.4.2 and
  16.5.1 rest on defaults the load test conf leaves alone (an empty `webapp-list/webapp[webroot]@allow-origins`,
  `instance@purpose` production). "A07 failed logins lock the dedicated user" stays though the account lock is a
  default: 6.3.1 is Configuration for the per-client limit, which needs `web-protection`.
- **Loopback.** The three `/status` features and the forwarded-header rows assume the client is on loopback, as the
  `--serve` run is; from a certifier's host they fail. 13.4.5 needs a proof written for a client off the status list.
- **Possible follow-ups (not P3).** 6.5.1's reuse check: a second sign-in with the same single-use code (extending
  "an MFA login with the single-use code succeeds", fixture). 3.5.2: a foreign-Origin form POST.
- Everything named was read; nothing was built or run.
