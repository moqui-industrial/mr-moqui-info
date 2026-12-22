# C. Request corpus (plan item 10)

Script `../scripts/corpus.py` (raw request lines with `http.client`, no client normalization). 222 requests per run:
for a screen that needs a sign-in (`/apps/system/Security/UserAccount`), a REST GET that needs one
(`/rest/s1/mantle/my/tasks`) and a static file (`/js/MoquiLib.js`): 24 path variants (trailing slash, `//`, `/./`,
`/x/../`, `%2e`, `%2e%2e`, `%2f`, `%2F`, `;x=1`, `;.css`, `.css`, `.js`, upper and mixed case, `%00`, `%09`, an encoded
first letter, backslashes, overlong `%c0%ae`, `?/../..`, `#`, an absolute URI), 8 methods, method override header and
parameter, 11 forwarding and auth headers, 10 render-mode and paging parameters; then 52 file and route probes and 7
Host headers.

## Runs

| File | Server conf | Client |
| --- | --- | --- |
| `p2-democonf-loopback.jsonl` | `conf/MoquiDemoConf.xml` | 127.0.0.1 |
| `p2-democonf-remote.jsonl` | the same | 10.200.0.2, a network namespace (not loopback, not a trusted proxy) |
| `p2-demo-server-hosts.txt` | `conf/demo-server/MoquiDemoServerConf.xml` | 10.200.0.2, 16 paths on 7 Host names |

## Results

- **No bypass.** Every path variant of the signed-in screen and REST path answered 404, 400, 405 or the same redirect or
  401 as the plain path. The static file was served only by its exact path. No traversal reached a file outside the
  webroot (`/etc/passwd`, `conf/`, `.git/config`, `runtime/.env` all 404).
- **The only differences between loopback and the other address:** `/health` and `/metrics` (200 on loopback, 404
  elsewhere, also with `X-Forwarded-For`, `CF-Connecting-IP`, `X-Real-IP`, `Forwarded` or `True-Client-IP: 127.0.0.1`).
- **Basic auth works on screens and REST** (`Authorization: Basic` with john.doe's password gave 200). Expected; noted
  for the demo because it is a way to sign in that the Login page's Test Login does not show. Whether it counts toward
  the per-client sign-in limit was not checked.
- **`conf/MoquiDemoConf.xml` takes any Host** (`evil.example`, `localhost`, an empty one): it sets no `allowed-hosts`.
  The project's demo-server conf does (below). For a deployer who starts from `MoquiDemoConf.xml` as Run-Deploy says,
  whether a password-reset or invitation mail builds its link from the request's Host was not checked: a lead.
- **The demo-server conf's hosts behave as its README says:** `demo.moqui.org` serves the apps and the sign-in;
  `demo-shop.moqui.org` serves the Shop and `/account`, and 404 for `/Login`, `/apps`, REST, `/termws`, `/notws`,
  `/assist`, `/sso`; `demo-community.moqui.org` serves `/`, `/forum`, `/members`, and 404 for `/account` and `/Login`;
  `evil.example`, `demo.moqui.org.evil.example` and the bare address answer 421. Host names are matched without case.
- **Render mode by extension** (`/apps.xml` and the like) renders anonymous screens as XML: see A, odd one 1.

## Not done

- DAV and git HTTP (both off or 404 on this profile).
- The variants against the transitions and the public-site Shop paths (left for the full P2 reading).
