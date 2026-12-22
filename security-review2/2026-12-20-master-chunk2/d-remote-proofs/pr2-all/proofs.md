# Security proofs

A run of `moqui test-client --proofs` (moqui test-client 0.1.0) finished 2026-12-21T01:27:20Z, profile deployment, against https://demo.moqui.org. Each proof is filed under one requirement of the OWASP Application Security Verification Standard, cited by its id; the requirements' own text is the standard's ([OWASP ASVS](https://github.com/OWASP/ASVS), CC BY-SA 4.0). The statuses are explained in [mr-moqui's security proofs](https://github.com/moqui/mr-moqui/blob/master/docs/security/proofs/README.md).

A result is **passed** when every proof of the requirement passed, **partial** when some passed and the rest were skipped, **failed** when one failed, **skipped** when none could run here (each says what it needs), and **none** when the run has no proof of it.

## framework

Matrix: `docs/security/proofs` (253 requirements). 59 requirements with proofs: 22 passed, 2 partial, 11 failed, 24 skipped.

| Requirement | L | Topic | Status | Result | Proofs |
| --- | --- | --- | --- | --- | --- |
| v5.0.0-1.1.1 | 2 | Decode input once, before any check | Framework | none | - |
| v5.0.0-1.1.2 | 2 | Escape output last, at its consumer | Gap | none | - |
| v5.0.0-1.2.1 | 1 | Encoding fit to HTML, attribute and header contexts | Application | none | - |
| v5.0.0-1.2.2 | 1 | Encoded values and safe schemes in built URLs | Gap | none | - |
| v5.0.0-1.2.3 | 1 | Encoding for data put into script or JSON | Gap | none | - |
| v5.0.0-1.2.4 | 1 | Bound parameters against SQL and query injection | Framework | passed | V1Encoding › a SQL-looking value is stored and read back as data: passed |
| v5.0.0-1.2.5 | 1 | No shell command injection | Framework | none | - |
| v5.0.0-1.2.6 | 2 | Directory (LDAP) query injection | N/A | none | - |
| v5.0.0-1.2.7 | 2 | XML path query injection | N/A | none | - |
| v5.0.0-1.2.8 | 2 | TeX processor hardening | N/A | none | - |
| v5.0.0-1.2.9 | 2 | Regex metacharacters escaped when patterns use data | Application | none | - |
| v5.0.0-1.3.1 | 1 | Rich-text HTML cleaned by a vetted sanitizer | Framework | none | - |
| v5.0.0-1.3.2 | 1 | No eval or dynamic code over user input | Framework | none | - |
| v5.0.0-1.3.3 | 2 | Character and length limits before risky sinks | Application | none | - |
| v5.0.0-1.3.4 | 2 | Scriptable SVG from users cleaned | Framework | none | - |
| v5.0.0-1.3.5 | 2 | User Markdown, CSS and similar markup made safe | Gap | none | - |
| v5.0.0-1.3.6 | 2 | Outbound request forgery: destinations held to a list | Gap | none | - |
| v5.0.0-1.3.7 | 2 | Templates never assembled from untrusted text | Gap | none | - |
| v5.0.0-1.3.8 | 2 | Java naming lookup injection | N/A | none | - |
| v5.0.0-1.3.9 | 2 | Cache server (memcache) injection | N/A | none | - |
| v5.0.0-1.3.10 | 2 | Format strings from untrusted text | Framework | none | - |
| v5.0.0-1.3.11 | 2 | Mail header and mailbox command injection | Framework | none | - |
| v5.0.0-1.4.1 | 2 | Memory-safe string and buffer handling | Framework | none | - |
| v5.0.0-1.4.2 | 2 | Integer overflow avoided | Framework | none | - |
| v5.0.0-1.4.3 | 2 | No use after free or dangling pointers | Framework | none | - |
| v5.0.0-1.5.1 | 1 | XML parsers refuse external entities | Framework | none | - |
| v5.0.0-1.5.2 | 2 | Untrusted data deserialized safely | Framework | none | - |
| v5.0.0-2.1.1 | 1 | Documented format rules for each input item | Application | none | - |
| v5.0.0-2.1.2 | 2 | Documented rules for consistency across related fields | Application | none | - |
| v5.0.0-2.1.3 | 2 | Documented business limits, per user and overall | Application | none | - |
| v5.0.0-2.2.1 | 1 | Input checked against declared allowed forms | Application | none | - |
| v5.0.0-2.2.2 | 1 | Validation enforced on the server, not client | Framework | skipped | V2Validation › the server refuses a password change the form would not send: skipped (needs the user sec.pw.proof, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-2.2.3 | 2 | Related fields checked to fit together | Application | none | - |
| v5.0.0-2.3.1 | 1 | Multi-step flows run in order, no skips | Application | none | - |
| v5.0.0-2.3.2 | 2 | Business limits enforced as documented | Application | none | - |
| v5.0.0-2.3.3 | 2 | Business operations commit whole or roll back | Framework | none | - |
| v5.0.0-2.3.4 | 2 | Locks keep scarce things from being sold twice | Application | none | - |
| v5.0.0-2.4.1 | 2 | Rate limits against automated excessive calls | Configuration | skipped | V2Validation › a burst of requests from one client is answered 429 past its limit: skipped (opt-in, as it gets this client's requests refused for a few seconds: --param flood=yes) |
| v5.0.0-3.2.1 | 1 | API answers and user files never shown in a page context | Framework | none | - |
| v5.0.0-3.2.2 | 1 | Text put in the page as text, never as markup | Application | none | - |
| v5.0.0-3.3.1 | 1 | Cookies are Secure and named `__Host-` or `__Secure-` | Gap | none | - |
| v5.0.0-3.3.2 | 2 | SameSite chosen for each cookie's purpose | Framework | passed | V3WebFrontend › the session cookie is SameSite=Lax: passed |
| v5.0.0-3.3.3 | 2 | Cookies named `__Host-` unless meant for other hosts | Gap | none | - |
| v5.0.0-3.3.4 | 2 | Session cookie HttpOnly, its value sent only by Set-Cookie | Framework | passed | V3WebFrontend › the session cookie is HttpOnly, out of reach of page scripts: passed |
| v5.0.0-3.4.1 | 1 | HSTS on every answer, a year, subdomains | Gap | none | - |
| v5.0.0-3.4.2 | 1 | CORS answers only listed origins; wildcard never credentialed | Framework | passed | V3WebFrontend › a foreign origin is 401 with no Access-Control-Allow-Origin ("GET"): passed<br>V3WebFrontend › a foreign origin is 401 with no Access-Control-Allow-Origin ("OPTIONS"): passed<br>V3WebFrontend › the server's own origin is echoed exactly with credentials, its preflight allowed: passed<br>V3WebFrontend › the server's host on "another port" is a foreign origin, refused ("GET"): passed<br>V3WebFrontend › the server's host on "another scheme" is a foreign origin, refused ("GET"): passed<br>V3WebFrontend › the server's host on "another port" is a foreign origin, refused ("OPTIONS"): passed<br>V3WebFrontend › the server's host on "another scheme" is a foreign origin, refused ("OPTIONS"): passed |
| v5.0.0-3.4.3 | 2 | Global CSP: object-src and base-uri none, source allowlist | Gap | none | - |
| v5.0.0-3.4.4 | 2 | nosniff on every answer | Gap | none | - |
| v5.0.0-3.4.5 | 2 | A referrer policy keeps URLs from other sites | Configuration | failed | V3WebFrontend › the pages' referrer policy sends no path or query to other sites: failed (Condition not satisfied:) |
| v5.0.0-3.4.6 | 2 | CSP frame-ancestors on every answer | Gap | none | - |
| v5.0.0-3.5.1 | 1 | Cross-origin calls to sensitive functions need forgery proof | Framework | passed | V3WebFrontend › a POST changes data only with the session's anti-forgery token (csrf: true): passed<br>V3WebFrontend › a POST changes data only with the session's anti-forgery token (csrf: false): passed<br>V3WebFrontend › an entity REST POST without the session token is refused and creates nothing: passed |
| v5.0.0-3.5.2 | 1 | Preflight-based defence not passed by simple requests | Framework | passed | V3WebFrontend › a form POST from a foreign origin is refused before it is read, the own origin's is not: passed |
| v5.0.0-3.5.3 | 1 | No sensitive actions on GET, HEAD or OPTIONS | Gap | none | - |
| v5.0.0-3.5.4 | 2 | Separate applications on separate host names | Configuration | passed | V3WebFrontend › another application's host serves none of the framework's apps; cookies stay per host: passed |
| v5.0.0-3.5.5 | 2 | postMessage from untrusted origins or malformed dropped | Framework | passed | V3WebFrontend › postMessage from another origin or window, or malformed, is dropped: passed |
| v5.0.0-3.7.1 | 2 | Only supported, current client-side technologies | Framework | passed | V3WebFrontend › pages embed no plugin; the shell runs on supported Vue 3 and Quasar 2: passed |
| v5.0.0-3.7.2 | 2 | Off-site automatic redirects only to allowlisted hosts | Framework | partial | V3WebFrontend › the sign-in follows a returnTo on the site and never one off it: passed<br>V3WebFrontend › the sign-in does not redirect to an off-site Referer: passed<br>V3WebFrontend › the sign-in does not redirect off the site under a forged Host: skipped (a forged Host is refused before the sign-in page (HTTP 421)) |
| v5.0.0-4.1.1 | 1 | Content-Type matches the body and names a charset | Gap | none | - |
| v5.0.0-4.1.2 | 2 | Only browser pages redirect HTTP to HTTPS | Gap | none | - |
| v5.0.0-4.1.3 | 2 | Clients cannot override headers a proxy sets | Configuration | failed | V4ApiWebService › a client's own forwarding headers change neither its scheme nor its host: passed<br>V4ApiWebService › a header naming a user signs nobody in; the user's own session does: failed (Error: login of john.doe failed: HTTP 429) |
| v5.0.0-4.2.1 | 2 | HTTP message boundaries resist request smuggling | Framework | passed | V4ApiWebService › a body is framed by its chunks when lengths disagree; malformed framing is refused: passed |
| v5.0.0-4.3.1 | 2 | GraphQL queries limited by depth, amount or cost | N/A | none | - |
| v5.0.0-4.3.2 | 2 | GraphQL introspection off in production | N/A | none | - |
| v5.0.0-4.4.1 | 1 | WebSockets only over TLS | Configuration | failed | V4ApiWebService › the plain-http address takes no WebSocket upgrade: failed (Condition not satisfied:) |
| v5.0.0-4.4.2 | 2 | WebSocket handshake Origin checked against an allowlist | Framework | failed | V4ApiWebService › a /notws upgrade from a foreign Origin is refused, the own origin opens: failed (Error: login of john.doe failed: HTTP 429)<br>V4ApiWebService › a /notws upgrade from the server's host on "another port" is refused: failed (Error: login of john.doe failed: HTTP 429)<br>V4ApiWebService › a /notws upgrade from the server's host on "another scheme" is refused: failed (Error: login of john.doe failed: HTTP 429) |
| v5.0.0-4.4.3 | 2 | Dedicated WebSocket tokens follow session rules | Framework | none | - |
| v5.0.0-4.4.4 | 2 | WebSocket tokens come from the authenticated HTTPS session | Framework | passed | V4ApiWebService › a /notws upgrade without a signed-in session is refused: passed |
| v5.0.0-5.1.1 | 2 | Documented upload types, sizes and safe serving | Application | none | - |
| v5.0.0-5.2.1 | 1 | Upload size bounded to what server handles | Gap | none | - |
| v5.0.0-5.2.2 | 1 | Upload extension and content match expected type | Application | none | - |
| v5.0.0-5.2.3 | 2 | Archive size and entry limits before expanding | Gap | none | - |
| v5.0.0-5.3.1 | 1 | Stored uploads never run as server code | Framework | none | - |
| v5.0.0-5.3.2 | 1 | File paths built from trusted data, not names | Gap | none | - |
| v5.0.0-5.4.1 | 2 | Download name set by server in Content-Disposition | Framework | none | - |
| v5.0.0-5.4.2 | 2 | Served file names encoded against header injection | Framework | failed | V5FileHandling › a quote in a requested file name stays inside one Content-Disposition: failed (Assertion failed: the login form did not sign john.doe in: HTTP 429) |
| v5.0.0-5.4.3 | 2 | Untrusted files scanned for malware | Gap | none | - |
| v5.0.0-6.1.1 | 1 | Brute-force defenses and lockout abuse documented | Framework | none | - |
| v5.0.0-6.1.2 | 2 | Documented list of banned context words | Application | none | - |
| v5.0.0-6.1.3 | 2 | All sign-in pathways documented with their strength | Gap | none | - |
| v5.0.0-6.2.1 | 1 | Minimum password length | Framework | skipped | V6Authentication › a new password shorter than the minimum length is refused: skipped (needs the user sec.all.only, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-6.2.2 | 1 | Users can change their password | Framework | skipped | V6Authentication › a user changes their password, and only the new one signs in after: skipped (needs the user sec.pw.proof, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-6.2.3 | 1 | Change asks current and new password | Framework | skipped | V6Authentication › a password change needs the current password, and a wrong one is refused: skipped (needs the user sec.pw.proof, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-6.2.4 | 1 | New passwords screened against common passwords | Gap | none | - |
| v5.0.0-6.2.5 | 1 | No character-class composition rules | Gap | none | - |
| v5.0.0-6.2.6 | 1 | Password fields masked | Framework | failed | V6Authentication › the sign-in and password-change forms mask every password field: failed (Condition not satisfied:) |
| v5.0.0-6.2.7 | 1 | Paste and password managers allowed | Framework | passed | V6Authentication › the password fields let a password manager fill them and do not block paste: passed |
| v5.0.0-6.2.8 | 1 | Password checked exactly as entered | Framework | skipped | V6Authentication › a password is taken only exactly as it was set: skipped (needs the user sec.pw.proof, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-6.2.9 | 2 | Passwords of 64+ characters accepted | Framework | skipped | V6Authentication › a 128-character password is set and signs in whole, never cut short: skipped (needs the user sec.pw.long, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, ru) |
| v5.0.0-6.2.10 | 2 | No forced periodic password rotation | Configuration | none | - |
| v5.0.0-6.2.11 | 2 | Context word list enforced on new passwords | Gap | none | - |
| v5.0.0-6.2.12 | 2 | New passwords screened against breached passwords | Gap | none | - |
| v5.0.0-6.3.1 | 1 | Anti brute-force and stuffing controls | Configuration | skipped | V6Authentication › one client's sign-ins are limited after ten tries a minute: skipped (opt-in, as it limits this client's sign-ins: --param bruteForce=yes, alone (--spec V6Authentication --feature v5.0.0-6.3.1)) |
| v5.0.0-6.3.2 | 1 | No default or well-known accounts usable | Framework | failed | V6Authentication › the demo data's well-known account does not sign in: failed (Condition not satisfied:)<br>V6Authentication › no initial administrator can be created over HTTP once accounts exist: failed (Condition not satisfied:) |
| v5.0.0-6.3.3 | 2 | Multi-factor sign-in required | Configuration | failed | V6Authentication › the deployment's account is not signed in by its password alone: failed (Condition not satisfied:) |
| v5.0.0-6.3.4 | 2 | Every pathway documented, strength consistent | Gap | none | - |
| v5.0.0-6.4.1 | 1 | System-made initial secrets random, brief, one-time | Framework | none | - |
| v5.0.0-6.4.2 | 1 | No password hints or secret questions | Framework | passed | V6Authentication › no form of the sign-in page asks for a password hint or a secret question: passed |
| v5.0.0-6.4.3 | 2 | Password reset keeps the second factor | Gap | none | - |
| v5.0.0-6.4.4 | 2 | Lost-factor recovery with identity proofing | Application | none | - |
| v5.0.0-6.5.1 | 2 | One-time codes usable once | Framework | none | - |
| v5.0.0-6.5.2 | 2 | Low-entropy lookup secrets stored slow-hashed, salted | Gap | none | - |
| v5.0.0-6.5.3 | 2 | Codes and TOTP seeds from a CSPRNG | Framework | none | - |
| v5.0.0-6.5.4 | 2 | Codes carry at least 20 bits | Framework | none | - |
| v5.0.0-6.5.5 | 2 | Code lifetimes bounded | Gap | none | - |
| v5.0.0-6.6.1 | 2 | SMS codes: verified numbers, alternatives, risk notice | Gap | none | - |
| v5.0.0-6.6.2 | 2 | Sent codes bound to their sign-in attempt | Gap | none | - |
| v5.0.0-6.6.3 | 2 | Sent-code guessing rate limited | Framework | skipped | V6Authentication › wrong codes sent at once are each counted, and the account locks: skipped (needs the user sec.mfa.burst, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, ) |
| v5.0.0-6.8.1 | 2 | No identity spoofing across identity providers | Framework | none | - |
| v5.0.0-6.8.2 | 2 | Assertion signatures always verified | Gap | none | - |
| v5.0.0-6.8.3 | 2 | SAML assertions single use | N/A | none | - |
| v5.0.0-6.8.4 | 2 | IdP-reported strength and recency checked | Gap | none | - |
| v5.0.0-7.1.1 | 2 | Idle and absolute session limits documented with rationale | Gap | none | - |
| v5.0.0-7.1.2 | 2 | Concurrent sessions per account: limit and behavior documented | Gap | none | - |
| v5.0.0-7.1.3 | 2 | Federated sign-in systems and session coordination documented | Application | none | - |
| v5.0.0-7.2.1 | 1 | Server checks every session token | Framework | failed | V7SessionManagement › a session cookie changed by the client signs nobody in: failed (Assertion failed: the sign-in of john.doe did not succeed: HTTP 429) |
| v5.0.0-7.2.2 | 1 | Sessions use generated tokens, not fixed keys | Framework | passed | V7SessionManagement › a session cookie the client makes up is not taken; the server issues its own: passed |
| v5.0.0-7.2.3 | 1 | Session reference tokens random, unique, 128 bits or more | Framework | passed | V7SessionManagement › a session id is at least 128 bits, a new one for each session: passed |
| v5.0.0-7.2.4 | 1 | New session token at sign-in and re-authentication | Gap | none | - |
| v5.0.0-7.3.1 | 2 | Idle timeout ends the signed-in session | Framework | none | - |
| v5.0.0-7.3.2 | 2 | Absolute lifetime ends the signed-in session | Gap | none | - |
| v5.0.0-7.4.1 | 1 | Ended session cannot be used again | Framework | failed | V7SessionManagement › a signed-out session's cookies do not sign in again: failed (Assertion failed: the sign-in of john.doe did not succeed: HTTP 429) |
| v5.0.0-7.4.2 | 1 | Disabled or deleted account loses its sessions | Framework | none | - |
| v5.0.0-7.4.3 | 2 | Offer ending other sessions after a factor change | Application | none | - |
| v5.0.0-7.4.4 | 2 | Sign-out visible on every signed-in page | Framework | none | - |
| v5.0.0-7.4.5 | 2 | Administrators end one user's or everyone's sessions | Framework | none | - |
| v5.0.0-7.5.1 | 2 | Fresh sign-in before changing recovery or factor data | Gap | none | - |
| v5.0.0-7.5.2 | 2 | Users see and end their sessions after confirming | Application | none | - |
| v5.0.0-7.6.1 | 2 | RP and IdP session lifetimes behave as documented | Gap | none | - |
| v5.0.0-7.6.2 | 2 | No session made without the user's action | Gap | none | - |
| v5.0.0-8.1.1 | 1 | Documented rules for function and data access | Application | none | - |
| v5.0.0-8.1.2 | 2 | Documented rules for field read and write | Application | none | - |
| v5.0.0-8.2.1 | 1 | Functions only for explicitly permitted callers | Gap | none | - |
| v5.0.0-8.2.2 | 1 | Records only for callers permitted that record | Gap | none | - |
| v5.0.0-8.2.3 | 2 | Fields only for callers permitted that field | Gap | none | - |
| v5.0.0-8.3.1 | 1 | Authorization decided on the server, not the client | Framework | skipped | V8Authorization › a user who may view Tools is refused the SQL Runner on direct request: skipped (needs the user sec.view.only, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, )<br>V8Authorization › a user who may view Tools is refused a service run posted directly: skipped (needs the user sec.view.only, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, )<br>V8Authorization › a user who may view Tools is refused a data snapshot download: skipped (needs the user sec.view.only, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, )<br>V8Authorization › a method-override header is authorized as the action it names ("view"): skipped (needs the user sec.api.view, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r)<br>V8Authorization › a method-override header is authorized as the action it names ("update"): skipped (needs the user sec.api.view, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r) |
| v5.0.0-8.4.1 | 2 | One tenant cannot act on another tenant | Application | none | - |
| v5.0.0-9.1.1 | 1 | Signature or MAC checked before token contents used | Framework | skipped | V9SelfContainedTokens › a system message with no HMAC signature header is refused: skipped (needs the system message remotes SEC_SMR_HMAC and SEC_SMR_HMAC_TS and their secret, a fixture of the project's run, and the profile is deployment: --serve, or -)<br>V9SelfContainedTokens › a system message with a bad HMAC is refused, one with a good HMAC accepted: skipped (needs the system message remotes SEC_SMR_HMAC and SEC_SMR_HMAC_TS and their secret, a fixture of the project's run, and the profile is deployment: --serve, or -) |
| v5.0.0-9.1.2 | 1 | Signing algorithms from an allowlist, never none | Framework | none | - |
| v5.0.0-9.1.3 | 1 | Verification keys only from configured trusted sources | Framework | none | - |
| v5.0.0-9.2.1 | 1 | Token used only inside its validity window | Framework | skipped | V9SelfContainedTokens › a system message timestamped outside its window is refused, one inside accepted: skipped (needs the system message remotes SEC_SMR_HMAC and SEC_SMR_HMAC_TS and their secret, a fixture of the project's run, and the profile is deployment: --serve, or -) |
| v5.0.0-9.2.2 | 2 | Token kind and purpose checked | Gap | none | - |
| v5.0.0-9.2.3 | 2 | Token accepted only when meant for this service | Framework | none | - |
| v5.0.0-9.2.4 | 2 | Issued tokens name their audience | Framework | none | - |
| v5.0.0-10.1.1 | 2 | Tokens held only where they are used | Gap | none | - |
| v5.0.0-10.1.2 | 2 | Callback values tied to the starting browser session | Framework | none | - |
| v5.0.0-10.2.1 | 2 | Code flow protected from forged token requests | Framework | none | - |
| v5.0.0-10.2.2 | 2 | Defense when several authorization servers are used | Gap | none | - |
| v5.0.0-10.3.1 | 2 | Resource server checks a token's audience | Framework | skipped | V10OAuth › an access token is taken at /mcp alone, and a 401 there names its resource metadata: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.3.2 | 2 | Access decided by the token's delegation claims | Framework | none | - |
| v5.0.0-10.3.3 | 2 | User taken from claims that never move | Framework | none | - |
| v5.0.0-10.3.4 | 2 | Token's sign-in strength or age checked | Framework | none | - |
| v5.0.0-10.4.1 | 1 | Redirect URIs matched exactly to registered ones | Framework | skipped | V10OAuth › an authorization request whose redirect URI is not exactly the client's is shown, never redirected: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.2 | 1 | Code used once; reuse revokes its tokens | Framework | skipped | V10OAuth › a code is used once, and its second use revokes the tokens it gave: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.3 | 1 | Authorization code lives at most ten minutes | Framework | none | - |
| v5.0.0-10.4.4 | 1 | Each client limited to its needed grants | Framework | skipped | V10OAuth › the authorization server takes only the code flow with PKCE and the refresh grant: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.5 | 1 | Refresh token replay prevented for public clients | Framework | skipped | V10OAuth › a refresh token rotates, and a replayed one revokes the grant: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.6 | 2 | PKCE required, S256 only, verifier checked | Framework | skipped | V10OAuth › PKCE with S256 is required, and the code needs its verifier: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.7 | 2 | Open client registration vetted and consented | Framework | skipped | V10OAuth › an open registration takes only public clients with safe redirect URIs, named as unverified: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.8 | 2 | Refresh tokens have a hard expiry | Framework | none | - |
| v5.0.0-10.4.9 | 2 | Users can revoke refresh and reference tokens | Framework | skipped | V10OAuth › the user ends a client's connection from their devices, and its refresh stops: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.4.10 | 2 | Confidential clients authenticate on back-channel calls | N/A | none | - |
| v5.0.0-10.4.11 | 2 | Clients given only the scopes they need | Framework | none | - |
| v5.0.0-10.5.1 | 2 | ID token nonce matched to the request | Framework | none | - |
| v5.0.0-10.5.2 | 2 | User identified by a stable provider subject | Gap | none | - |
| v5.0.0-10.5.3 | 2 | Provider metadata issuer must match the expected one | Gap | none | - |
| v5.0.0-10.5.4 | 2 | ID token audience is this client | Framework | none | - |
| v5.0.0-10.5.5 | 2 | Back-channel logout tokens checked | N/A | none | - |
| v5.0.0-10.6.1 | 2 | Provider allows only safe response types | N/A | none | - |
| v5.0.0-10.6.2 | 2 | Provider resists forced logout | N/A | none | - |
| v5.0.0-10.7.1 | 2 | User consents to each authorization | Framework | skipped | V10OAuth › a code is given only on the user's own POST, with the session token; Deny sends access_denied: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.7.2 | 2 | Consent prompt explains access, client and lifetime | Framework | skipped | V10OAuth › the consent page names the client, where it goes back to, the user, the access and its length, and is never framed: skipped (the MCP server's OAuth is off on this server (llm-facade/mcp@oauth-enabled)) |
| v5.0.0-10.7.3 | 2 | User reviews and withdraws granted consents | Framework | none | - |
| v5.0.0-11.1.1 | 2 | Written key management policy and key lifecycle | Gap | none | - |
| v5.0.0-11.1.2 | 2 | Maintained inventory of keys, algorithms and certificates | Gap | none | - |
| v5.0.0-11.2.1 | 2 | Crypto from validated libraries, no home-made primitives | Framework | none | - |
| v5.0.0-11.2.2 | 2 | Algorithms and keys swappable, data re-encryptable | Gap | none | - |
| v5.0.0-11.2.3 | 2 | Every primitive gives at least 128-bit security | Gap | none | - |
| v5.0.0-11.3.1 | 1 | No ECB or weak padding schemes | Gap | none | - |
| v5.0.0-11.3.2 | 1 | Authenticated ciphers and modes for stored data | Gap | none | - |
| v5.0.0-11.3.3 | 2 | Ciphertext tampering detected by AEAD or MAC | Gap | none | - |
| v5.0.0-11.4.1 | 1 | Approved hash functions only, never MD5 | Gap | none | - |
| v5.0.0-11.4.2 | 2 | Passwords stored with a slow password hash | Framework | none | - |
| v5.0.0-11.4.3 | 2 | Signature and integrity hashes collision resistant, long enough | Framework | none | - |
| v5.0.0-11.4.4 | 2 | Keys from passwords use a stretching KDF | Framework | none | - |
| v5.0.0-11.5.1 | 2 | Unguessable values from a CSPRNG, 128 bits or more | Gap | none | - |
| v5.0.0-11.6.1 | 2 | Approved key generation and signature algorithms | Framework | none | - |
| v5.0.0-12.1.1 | 1 | Only TLS 1.2 and 1.3, newest preferred | Framework | none | - |
| v5.0.0-12.1.2 | 2 | Recommended cipher suites, strongest preferred | Framework | none | - |
| v5.0.0-12.1.3 | 2 | mTLS client certificates checked before identity use | Framework | none | - |
| v5.0.0-12.2.1 | 1 | TLS for all external HTTP, no clear-text fallback | Configuration | passed | V12SecureCommunication › the plain-http address serves nothing but a redirect to https: passed |
| v5.0.0-12.2.2 | 1 | Publicly trusted certificates on public services | Configuration | skipped | V12SecureCommunication › the deployment's certificate is one a public root vouches for: skipped (--insecure accepts any certificate: run without it) |
| v5.0.0-12.3.1 | 2 | Encrypted transport on every inbound and outbound link | Configuration | none | - |
| v5.0.0-12.3.2 | 2 | TLS clients check server certificates | Configuration | none | - |
| v5.0.0-12.3.3 | 2 | TLS between internal HTTP services, no fallback | Configuration | none | - |
| v5.0.0-12.3.4 | 2 | Internal TLS trusts only named CAs or pins | Gap | none | - |
| v5.0.0-13.1.1 | 2 | Every communication need and user-given target documented | Framework | none | - |
| v5.0.0-13.2.1 | 2 | Backend links authenticated without static shared credentials | Gap | none | - |
| v5.0.0-13.2.2 | 2 | Backend accounts hold least privilege | Gap | none | - |
| v5.0.0-13.2.3 | 2 | No default credentials between services | Framework | none | - |
| v5.0.0-13.2.4 | 2 | Allowlist of external systems the app may reach | Configuration | none | - |
| v5.0.0-13.2.5 | 2 | Server allowlist of request and load targets | Configuration | none | - |
| v5.0.0-13.3.1 | 2 | Secrets in a vault, not in source or artifacts | Framework | none | - |
| v5.0.0-13.3.2 | 2 | Least-privilege access to secrets | Gap | none | - |
| v5.0.0-13.4.1 | 1 | No source-control metadata reachable | Configuration | passed | V13Configuration › no source-control metadata is served: /.git and the like are not found: passed |
| v5.0.0-13.4.2 | 2 | Debug features off in production | Framework | none | - |
| v5.0.0-13.4.3 | 2 | No directory listings served | Framework | passed | V13Configuration › a static directory's path lists nothing; its files are served: passed |
| v5.0.0-13.4.4 | 2 | HTTP TRACE refused in production | Configuration | passed | V13Configuration › a TRACE request is refused, not answered with the page or the request: passed |
| v5.0.0-13.4.5 | 2 | Internal API docs and monitoring not exposed | Framework | partial | V13Configuration › the entity REST schema is served only with REST_SCHEMA: "anonymous is 401": passed<br>V13Configuration › the entity REST schema is served only with REST_SCHEMA: "without REST_SCHEMA is 403": skipped (needs the user sec.api.view, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, r)<br>V13Configuration › the entity REST schema is served only with REST_SCHEMA: "ADMIN with REST_SCHEMA is 200": skipped (needs the user john.doe, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with the fixtures, runs ) |
| v5.0.0-14.1.1 | 2 | Sensitive data inventoried and given protection levels | Application | none | - |
| v5.0.0-14.1.2 | 2 | Each protection level has written handling rules | Application | none | - |
| v5.0.0-14.2.1 | 1 | Secrets never in URLs or query strings | Gap | none | - |
| v5.0.0-14.2.2 | 2 | Server-side caches keep no sensitive data | Gap | none | - |
| v5.0.0-14.2.3 | 2 | No sensitive data to third-party trackers | Framework | failed | V14DataProtection › the sign-in page loads nothing from another site: passed<br>V14DataProtection › the signed-in shell and app pages load nothing from another site: failed (Error: login of john.doe failed: HTTP 429) |
| v5.0.0-14.2.4 | 2 | Data protection controls implemented as documented | Gap | none | - |
| v5.0.0-14.3.1 | 1 | Client storage wiped when session ends | Gap | none | - |
| v5.0.0-14.3.2 | 2 | No-store headers on sensitive responses | Framework | passed | V14DataProtection › a screen's answer is Cache-Control no-store and never public: passed |
| v5.0.0-14.3.3 | 2 | Browser storage holds no sensitive data | Gap | none | - |
| v5.0.0-15.1.1 | 1 | Documented deadlines for patching vulnerable dependencies | Gap | none | - |
| v5.0.0-15.1.2 | 2 | Inventory of third-party components from trusted sources | Gap | none | - |
| v5.0.0-15.1.3 | 2 | Resource-heavy features documented with availability defenses | Framework | none | - |
| v5.0.0-15.2.1 | 1 | Dependencies kept within the patching deadlines | Gap | none | - |
| v5.0.0-15.2.2 | 2 | Defenses against resource exhaustion by heavy features | Gap | none | - |
| v5.0.0-15.2.3 | 2 | No test or development code exposed in production | Configuration | passed | V15SecureCoding › no development or example component's pages or files are served: passed |
| v5.0.0-15.3.1 | 1 | Answers carry only the fields the caller needs | Application | none | - |
| v5.0.0-15.3.2 | 2 | Outbound calls do not follow redirects unless intended | Framework | none | - |
| v5.0.0-15.3.3 | 2 | Writes accept only the fields each action intends | Framework | none | - |
| v5.0.0-15.3.4 | 2 | Client address taken only from trusted proxy headers | Configuration | skipped | V15SecureCoding › a client's forwarding headers do not change the address sign-in checks: skipped (needs the users sec.ip.v4 and sec.ip.loop, a fixture of the project's run, and the profile is deployment: --serve, or --profile fixtures against a server with t)<br>V15SecureCoding › a burst giving each request a new address is still limited as one client: skipped (opt-in, as it gets this client's requests refused for a few seconds: --param flood=yes) |
| v5.0.0-15.3.5 | 2 | Strict typing and comparisons, no type juggling | Application | none | - |
| v5.0.0-15.3.6 | 2 | JavaScript guarded against prototype pollution | Application | none | - |
| v5.0.0-15.3.7 | 2 | Defenses against HTTP parameter pollution | Application | none | - |
| v5.0.0-16.1.1 | 2 | Inventory of logs: events, format, storage, access, retention | Gap | none | - |
| v5.0.0-16.2.1 | 2 | Log entries carry when, where, who and what | Gap | none | - |
| v5.0.0-16.2.2 | 2 | Synchronized clocks; timestamps in UTC or with offset | Configuration | none | - |
| v5.0.0-16.2.3 | 2 | Logs go only to documented destinations | Framework | none | - |
| v5.0.0-16.2.4 | 2 | Logs in a common, machine-correlatable format | Framework | none | - |
| v5.0.0-16.2.5 | 2 | Sensitive data kept out of logs or masked | Gap | none | - |
| v5.0.0-16.3.1 | 2 | Every sign-in attempt logged with its method | Gap | none | - |
| v5.0.0-16.3.2 | 2 | Refused authorization attempts logged | Framework | none | - |
| v5.0.0-16.3.3 | 2 | Documented security events and bypass attempts logged | Gap | none | - |
| v5.0.0-16.3.4 | 2 | Unexpected errors and control failures logged | Framework | none | - |
| v5.0.0-16.4.1 | 2 | Log output encoded against log injection | Gap | none | - |
| v5.0.0-16.4.2 | 2 | Logs protected from reading and tampering | Configuration | none | - |
| v5.0.0-16.4.3 | 2 | Logs shipped to a separate system | Configuration | none | - |
| v5.0.0-16.5.1 | 2 | Generic error answers without internals | Framework | passed | V16Logging › a REST refusal in JSON gives a message, no stack or source location: passed<br>V16Logging › a REST refusal asked for as HTML has no stack frame or script: passed<br>V16Logging › the internal error page shows no stack trace and escapes its message: passed |
| v5.0.0-16.5.2 | 2 | Safe behavior when external resources fail | Framework | none | - |
| v5.0.0-16.5.3 | 2 | Failures fail closed, never open | Framework | none | - |
| v5.0.0-17.1.1 | 2 | TURN relays only to non-reserved addresses | Framework | none | - |
| v5.0.0-17.2.1 | 2 | DTLS certificate key handled under a key policy | Gap | none | - |
| v5.0.0-17.2.2 | 2 | Approved DTLS cipher suites and SRTP profiles | Framework | none | - |
| v5.0.0-17.2.3 | 2 | SRTP authentication checked against RTP injection | Framework | none | - |
| v5.0.0-17.2.4 | 2 | Media server survives malformed SRTP packets | Gap | none | - |
| v5.0.0-17.3.1 | 2 | Signaling rate-limited to survive floods | Gap | none | - |
| v5.0.0-17.3.2 | 2 | Signaling survives malformed messages | Gap | none | - |
