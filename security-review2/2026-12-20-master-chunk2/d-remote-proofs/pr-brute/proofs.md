# Security proofs

A run of `moqui test-client --proofs` (moqui test-client 0.1.0) finished 2026-12-21T01:11:53Z, profile deployment, against https://10.200.0.1:8443. Each proof is filed under one requirement of the OWASP Application Security Verification Standard, cited by its id; the requirements' own text is the standard's ([OWASP ASVS](https://github.com/OWASP/ASVS), CC BY-SA 4.0). The statuses are explained in [mr-moqui's security proofs](https://github.com/moqui/mr-moqui/blob/master/docs/security/proofs/README.md).

A result is **passed** when every proof of the requirement passed, **partial** when some passed and the rest were skipped, **failed** when one failed, **skipped** when none could run here (each says what it needs), and **none** when the run has no proof of it.

## framework

Matrix: `docs/security/proofs` (253 requirements). 12 requirements with proofs: 2 passed, 0 partial, 4 failed, 6 skipped.

| Requirement | L | Topic | Status | Result | Proofs |
| --- | --- | --- | --- | --- | --- |
| v5.0.0-1.1.1 | 2 | Decode input once, before any check | Framework | none | - |
| v5.0.0-1.1.2 | 2 | Escape output last, at its consumer | Gap | none | - |
| v5.0.0-1.2.1 | 1 | Encoding fit to HTML, attribute and header contexts | Application | none | - |
| v5.0.0-1.2.2 | 1 | Encoded values and safe schemes in built URLs | Gap | none | - |
| v5.0.0-1.2.3 | 1 | Encoding for data put into script or JSON | Gap | none | - |
| v5.0.0-1.2.4 | 1 | Bound parameters against SQL and query injection | Framework | none | - |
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
| v5.0.0-2.2.2 | 1 | Validation enforced on the server, not client | Framework | none | - |
| v5.0.0-2.2.3 | 2 | Related fields checked to fit together | Application | none | - |
| v5.0.0-2.3.1 | 1 | Multi-step flows run in order, no skips | Application | none | - |
| v5.0.0-2.3.2 | 2 | Business limits enforced as documented | Application | none | - |
| v5.0.0-2.3.3 | 2 | Business operations commit whole or roll back | Framework | none | - |
| v5.0.0-2.3.4 | 2 | Locks keep scarce things from being sold twice | Application | none | - |
| v5.0.0-2.4.1 | 2 | Rate limits against automated excessive calls | Configuration | none | - |
| v5.0.0-3.2.1 | 1 | API answers and user files never shown in a page context | Framework | none | - |
| v5.0.0-3.2.2 | 1 | Text put in the page as text, never as markup | Application | none | - |
| v5.0.0-3.3.1 | 1 | Cookies are Secure and named `__Host-` or `__Secure-` | Gap | none | - |
| v5.0.0-3.3.2 | 2 | SameSite chosen for each cookie's purpose | Framework | none | - |
| v5.0.0-3.3.3 | 2 | Cookies named `__Host-` unless meant for other hosts | Gap | none | - |
| v5.0.0-3.3.4 | 2 | Session cookie HttpOnly, its value sent only by Set-Cookie | Framework | none | - |
| v5.0.0-3.4.1 | 1 | HSTS on every answer, a year, subdomains | Gap | none | - |
| v5.0.0-3.4.2 | 1 | CORS answers only listed origins; wildcard never credentialed | Framework | none | - |
| v5.0.0-3.4.3 | 2 | Global CSP: object-src and base-uri none, source allowlist | Gap | none | - |
| v5.0.0-3.4.4 | 2 | nosniff on every answer | Gap | none | - |
| v5.0.0-3.4.5 | 2 | A referrer policy keeps URLs from other sites | Configuration | none | - |
| v5.0.0-3.4.6 | 2 | CSP frame-ancestors on every answer | Gap | none | - |
| v5.0.0-3.5.1 | 1 | Cross-origin calls to sensitive functions need forgery proof | Framework | none | - |
| v5.0.0-3.5.2 | 1 | Preflight-based defence not passed by simple requests | Framework | none | - |
| v5.0.0-3.5.3 | 1 | No sensitive actions on GET, HEAD or OPTIONS | Gap | none | - |
| v5.0.0-3.5.4 | 2 | Separate applications on separate host names | Configuration | none | - |
| v5.0.0-3.5.5 | 2 | postMessage from untrusted origins or malformed dropped | Framework | none | - |
| v5.0.0-3.7.1 | 2 | Only supported, current client-side technologies | Framework | none | - |
| v5.0.0-3.7.2 | 2 | Off-site automatic redirects only to allowlisted hosts | Framework | none | - |
| v5.0.0-4.1.1 | 1 | Content-Type matches the body and names a charset | Gap | none | - |
| v5.0.0-4.1.2 | 2 | Only browser pages redirect HTTP to HTTPS | Gap | none | - |
| v5.0.0-4.1.3 | 2 | Clients cannot override headers a proxy sets | Configuration | none | - |
| v5.0.0-4.2.1 | 2 | HTTP message boundaries resist request smuggling | Framework | none | - |
| v5.0.0-4.3.1 | 2 | GraphQL queries limited by depth, amount or cost | N/A | none | - |
| v5.0.0-4.3.2 | 2 | GraphQL introspection off in production | N/A | none | - |
| v5.0.0-4.4.1 | 1 | WebSockets only over TLS | Configuration | none | - |
| v5.0.0-4.4.2 | 2 | WebSocket handshake Origin checked against an allowlist | Framework | none | - |
| v5.0.0-4.4.3 | 2 | Dedicated WebSocket tokens follow session rules | Framework | none | - |
| v5.0.0-4.4.4 | 2 | WebSocket tokens come from the authenticated HTTPS session | Framework | none | - |
| v5.0.0-5.1.1 | 2 | Documented upload types, sizes and safe serving | Application | none | - |
| v5.0.0-5.2.1 | 1 | Upload size bounded to what server handles | Gap | none | - |
| v5.0.0-5.2.2 | 1 | Upload extension and content match expected type | Application | none | - |
| v5.0.0-5.2.3 | 2 | Archive size and entry limits before expanding | Gap | none | - |
| v5.0.0-5.3.1 | 1 | Stored uploads never run as server code | Framework | none | - |
| v5.0.0-5.3.2 | 1 | File paths built from trusted data, not names | Gap | none | - |
| v5.0.0-5.4.1 | 2 | Download name set by server in Content-Disposition | Framework | none | - |
| v5.0.0-5.4.2 | 2 | Served file names encoded against header injection | Framework | none | - |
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
| v5.0.0-6.3.1 | 1 | Anti brute-force and stuffing controls | Configuration | failed | V6Authentication › one client's sign-ins are limited after ten tries a minute: failed (Condition not satisfied:) |
| v5.0.0-6.3.2 | 1 | No default or well-known accounts usable | Framework | failed | V6Authentication › the demo data's well-known account does not sign in: failed (Condition not satisfied:)<br>V6Authentication › no initial administrator can be created over HTTP once accounts exist: passed |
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
| v5.0.0-7.2.1 | 1 | Server checks every session token | Framework | none | - |
| v5.0.0-7.2.2 | 1 | Sessions use generated tokens, not fixed keys | Framework | none | - |
| v5.0.0-7.2.3 | 1 | Session reference tokens random, unique, 128 bits or more | Framework | none | - |
| v5.0.0-7.2.4 | 1 | New session token at sign-in and re-authentication | Gap | none | - |
| v5.0.0-7.3.1 | 2 | Idle timeout ends the signed-in session | Framework | none | - |
| v5.0.0-7.3.2 | 2 | Absolute lifetime ends the signed-in session | Gap | none | - |
| v5.0.0-7.4.1 | 1 | Ended session cannot be used again | Framework | none | - |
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
| v5.0.0-8.3.1 | 1 | Authorization decided on the server, not the client | Framework | none | - |
| v5.0.0-8.4.1 | 2 | One tenant cannot act on another tenant | Application | none | - |
| v5.0.0-9.1.1 | 1 | Signature or MAC checked before token contents used | Framework | none | - |
| v5.0.0-9.1.2 | 1 | Signing algorithms from an allowlist, never none | Framework | none | - |
| v5.0.0-9.1.3 | 1 | Verification keys only from configured trusted sources | Framework | none | - |
| v5.0.0-9.2.1 | 1 | Token used only inside its validity window | Framework | none | - |
| v5.0.0-9.2.2 | 2 | Token kind and purpose checked | Gap | none | - |
| v5.0.0-9.2.3 | 2 | Token accepted only when meant for this service | Framework | none | - |
| v5.0.0-9.2.4 | 2 | Issued tokens name their audience | Framework | none | - |
| v5.0.0-10.1.1 | 2 | Tokens held only where they are used | Gap | none | - |
| v5.0.0-10.1.2 | 2 | Callback values tied to the starting browser session | Framework | none | - |
| v5.0.0-10.2.1 | 2 | Code flow protected from forged token requests | Framework | none | - |
| v5.0.0-10.2.2 | 2 | Defense when several authorization servers are used | Gap | none | - |
| v5.0.0-10.3.1 | 2 | Resource server checks a token's audience | Framework | none | - |
| v5.0.0-10.3.2 | 2 | Access decided by the token's delegation claims | Framework | none | - |
| v5.0.0-10.3.3 | 2 | User taken from claims that never move | Framework | none | - |
| v5.0.0-10.3.4 | 2 | Token's sign-in strength or age checked | Framework | none | - |
| v5.0.0-10.4.1 | 1 | Redirect URIs matched exactly to registered ones | Framework | none | - |
| v5.0.0-10.4.2 | 1 | Code used once; reuse revokes its tokens | Framework | none | - |
| v5.0.0-10.4.3 | 1 | Authorization code lives at most ten minutes | Framework | none | - |
| v5.0.0-10.4.4 | 1 | Each client limited to its needed grants | Framework | none | - |
| v5.0.0-10.4.5 | 1 | Refresh token replay prevented for public clients | Framework | none | - |
| v5.0.0-10.4.6 | 2 | PKCE required, S256 only, verifier checked | Framework | none | - |
| v5.0.0-10.4.7 | 2 | Open client registration vetted and consented | Framework | none | - |
| v5.0.0-10.4.8 | 2 | Refresh tokens have a hard expiry | Framework | none | - |
| v5.0.0-10.4.9 | 2 | Users can revoke refresh and reference tokens | Framework | none | - |
| v5.0.0-10.4.10 | 2 | Confidential clients authenticate on back-channel calls | N/A | none | - |
| v5.0.0-10.4.11 | 2 | Clients given only the scopes they need | Framework | none | - |
| v5.0.0-10.5.1 | 2 | ID token nonce matched to the request | Framework | none | - |
| v5.0.0-10.5.2 | 2 | User identified by a stable provider subject | Gap | none | - |
| v5.0.0-10.5.3 | 2 | Provider metadata issuer must match the expected one | Gap | none | - |
| v5.0.0-10.5.4 | 2 | ID token audience is this client | Framework | none | - |
| v5.0.0-10.5.5 | 2 | Back-channel logout tokens checked | N/A | none | - |
| v5.0.0-10.6.1 | 2 | Provider allows only safe response types | N/A | none | - |
| v5.0.0-10.6.2 | 2 | Provider resists forced logout | N/A | none | - |
| v5.0.0-10.7.1 | 2 | User consents to each authorization | Framework | none | - |
| v5.0.0-10.7.2 | 2 | Consent prompt explains access, client and lifetime | Framework | none | - |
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
| v5.0.0-12.2.1 | 1 | TLS for all external HTTP, no clear-text fallback | Configuration | none | - |
| v5.0.0-12.2.2 | 1 | Publicly trusted certificates on public services | Configuration | none | - |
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
| v5.0.0-13.4.1 | 1 | No source-control metadata reachable | Configuration | none | - |
| v5.0.0-13.4.2 | 2 | Debug features off in production | Framework | none | - |
| v5.0.0-13.4.3 | 2 | No directory listings served | Framework | none | - |
| v5.0.0-13.4.4 | 2 | HTTP TRACE refused in production | Configuration | none | - |
| v5.0.0-13.4.5 | 2 | Internal API docs and monitoring not exposed | Framework | none | - |
| v5.0.0-14.1.1 | 2 | Sensitive data inventoried and given protection levels | Application | none | - |
| v5.0.0-14.1.2 | 2 | Each protection level has written handling rules | Application | none | - |
| v5.0.0-14.2.1 | 1 | Secrets never in URLs or query strings | Gap | none | - |
| v5.0.0-14.2.2 | 2 | Server-side caches keep no sensitive data | Gap | none | - |
| v5.0.0-14.2.3 | 2 | No sensitive data to third-party trackers | Framework | none | - |
| v5.0.0-14.2.4 | 2 | Data protection controls implemented as documented | Gap | none | - |
| v5.0.0-14.3.1 | 1 | Client storage wiped when session ends | Gap | none | - |
| v5.0.0-14.3.2 | 2 | No-store headers on sensitive responses | Framework | none | - |
| v5.0.0-14.3.3 | 2 | Browser storage holds no sensitive data | Gap | none | - |
| v5.0.0-15.1.1 | 1 | Documented deadlines for patching vulnerable dependencies | Gap | none | - |
| v5.0.0-15.1.2 | 2 | Inventory of third-party components from trusted sources | Gap | none | - |
| v5.0.0-15.1.3 | 2 | Resource-heavy features documented with availability defenses | Framework | none | - |
| v5.0.0-15.2.1 | 1 | Dependencies kept within the patching deadlines | Gap | none | - |
| v5.0.0-15.2.2 | 2 | Defenses against resource exhaustion by heavy features | Gap | none | - |
| v5.0.0-15.2.3 | 2 | No test or development code exposed in production | Configuration | none | - |
| v5.0.0-15.3.1 | 1 | Answers carry only the fields the caller needs | Application | none | - |
| v5.0.0-15.3.2 | 2 | Outbound calls do not follow redirects unless intended | Framework | none | - |
| v5.0.0-15.3.3 | 2 | Writes accept only the fields each action intends | Framework | none | - |
| v5.0.0-15.3.4 | 2 | Client address taken only from trusted proxy headers | Configuration | none | - |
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
| v5.0.0-16.5.1 | 2 | Generic error answers without internals | Framework | none | - |
| v5.0.0-16.5.2 | 2 | Safe behavior when external resources fail | Framework | none | - |
| v5.0.0-16.5.3 | 2 | Failures fail closed, never open | Framework | none | - |
| v5.0.0-17.1.1 | 2 | TURN relays only to non-reserved addresses | Framework | none | - |
| v5.0.0-17.2.1 | 2 | DTLS certificate key handled under a key policy | Gap | none | - |
| v5.0.0-17.2.2 | 2 | Approved DTLS cipher suites and SRTP profiles | Framework | none | - |
| v5.0.0-17.2.3 | 2 | SRTP authentication checked against RTP injection | Framework | none | - |
| v5.0.0-17.2.4 | 2 | Media server survives malformed SRTP packets | Gap | none | - |
| v5.0.0-17.3.1 | 2 | Signaling rate-limited to survive floods | Gap | none | - |
| v5.0.0-17.3.2 | 2 | Signaling survives malformed messages | Gap | none | - |
