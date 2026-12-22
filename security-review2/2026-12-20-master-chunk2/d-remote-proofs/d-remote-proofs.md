# D. The proofs from a client that is not loopback (the non-loopback profile)

No Docker daemon runs in this container, so the client was a Linux network namespace (`ip netns`, iproute2 installed with
apt; root use approved by David): `moqclient` at 10.200.0.2 and later `moqclient2` at 10.201.0.2, each on a veth pair to
the server's host side. For the project's demo-server conf, which allows only its own host names (and `127.0.0.1:8443`),
a small TCP forwarder in the namespace (`../scripts/fwd.py`) passed port 443 to the server's 8443 untouched, with the
three demo host names pointed at it in the namespace's `/etc/hosts`, so the client used `https://demo.moqui.org/` as a
visitor does behind Cloudflare. Neither address is in the conf's trusted proxies. Proof runs: `moqui test-client
framework --proofs --server <url> --insecure --param user=john.doe --param password=moqui` (deployment profile),
script `../scripts/optin.sh`. Folders here hold each run's `proofs.md`, `proofs.json` and log.

## On `conf/MoquiDemoConf.xml` (the generic public demo of Run-Deploy)

`proofs-remote/`: 84 features, 46 passed, 5 failed, 33 skipped; matrix 28 passed, 1 partial, 5 failed, 25 skipped.

| Failed proof | Why |
| --- | --- |
| 3.4.5 referrer policy | no Referrer-Policy ships (known since 2026-12-16) |
| 4.4.1 the plain-http address takes no WebSocket upgrade | the upgrade got a 401 rather than a refusal or a redirect; the HTTP listener is off on this conf, so this is probably the proof assuming a plain-http address. Needs a look |
| 6.2.6 the forms mask every password field | the proof expects 4 password inputs and found 5 (all masked); the demo's Login page has the Test Login form. A proof assumption, not a leak |
| 6.3.2 the well-known demo account does not sign in | by design on a demo |
| 6.3.3 not signed in by the password alone | by design on a demo (no second factor for John Doe) |

**The opt-in limit proofs, run alone each (`pr-brute/`, `pr-flood/`, `pr-burst/`), all FAILED:**

- 6.3.1 sign-ins limited after ten tries a minute: eleven wrong sign-ins all answered 401, none 429.
- 2.4.1 a burst is answered 429: 100 requests per client, none limited.
- 15.3.4 a burst with a new forwarded address per request is limited: none limited.

So a server started from `conf/MoquiDemoConf.xml` with no proxy in front, as Run-Deploy's "Public demo server" shows,
has no per-client sign-in limit and no request-rate limit; only the account lock (on by default) stands. This confirms
live chunk 1's E4-20 (web protection follows `trusted-proxies`, empty by default). **Medium lead** for the generic demo
and any production server reached directly: password guessing against any account is limited only by that account's lock.

## On `conf/demo-server/MoquiDemoServerConf.xml` (the project's own demo)

Web protection is on ("12 rate limits, 3 bans, 64 connections per client"), because `trusted-proxies` lists
Cloudflare's addresses.

**The opt-in limit proofs (`pr2-brute/`, `pr2-flood/`, `pr2-burst/`) all PASSED** from 10.200.0.2: the eleventh sign-in
is refused 429, a burst is refused 429, and a burst giving each request a new `X-Forwarded-For` or `CF-Connecting-IP`
address is still limited as one client (the header is believed only from Cloudflare's addresses). Also checked by hand:
`/health` and `/metrics` stay 404 to this client with any of five forwarding headers naming 127.0.0.1.

**The full proof suite could not be compared on this conf:** each spec signs in, so the deployment-profile suite
makes more than ten sign-ins a minute and the server's login limit answers 429 from the second spec on (four runs,
from two client addresses, all stopped the same way; a single REST sign-in from the second address succeeded right
after). That is the limit doing its job; the proofs need pacing, or one session reused, to run against a protected
server. A proof extension to suggest (below).

## Suggestions for the proof tests

1. Pace the deployment profile's sign-ins (or reuse one session per user), so the suite runs against a server with
   web protection on, as a real deployment has.
2. 6.2.6: count password inputs per form, so a demo's Test Login form does not fail it.
3. 4.4.1: skip when the server has no plain-http listener.
4. Make the opt-in limit proofs part of the release check of the demo-server conf, run from an address outside
   `trusted-proxies` (the namespace setup here is about 15 lines of shell).
