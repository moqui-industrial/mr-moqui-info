# A. Entry points (plan item 9, scripted part)

Master `5c22ecc4a` with the five add-ons at their master heads (2026-12-20). Scripts: `../scripts/screens.py` (the screen
tree from `webroot.xml` through the confs' `<subscreens-item>` mounts, each screen's own `<subscreens>` and the
directory convention, plus mr-pass's `Pass.xml` as the public-site root) and `../scripts/other_entries.py` (token
routes, public-site mounts, root-screen hosts, `*.rest.xml`, services with `allow-remote` or anonymous `authenticate`,
the `.route(` / `.nest(` calls of moqui-host). Test and template files left out.

## Files

| File | Rows | What |
| --- | ---: | --- |
| `p1-screens.csv` | 3,734 | URL, file, its own `require-authentication`, the effective one (any screen on the path that needs a sign-in makes the whole path need it), `authz-action`, transition counts, how it was mounted |
| `p1-transitions.csv` | 13,231 | URL, method, `read-only`, `require-session-token`, `begin-transaction`, the service called, the screen's effective auth |
| `p1-other-entries.csv` | 1,792 | 8 token routes, 24 public-site mounts, 6 root-screen hosts, 647 REST methods, 1,067 remote or anonymous services, 40 Rust routes |
| `p1-screens-unreached-anonymous.txt` | 8 | anonymous screens the walk did not reach; all 8 are token-route screens (`/s/`, `/i/`, `/call/`, `/join/` ...), listed in `p1-other-entries.csv` |

The effective-auth column is computed from the XML, not from the server; B checked it live for the webroot tree (no
screen marked as needing a sign-in opened without one).

## Counts

- Screens: 3,461 need a sign-in, 269 do not (244 of them in mr-pass's public sites), 3 `anonymous-view` (static
  `/assets`, `/ssstatic`, `/devstatic`), 1 `anonymous-all` (`/SecondFactor`).
- Transitions: 1,273 `read-only`; 20 with `require-session-token="false"`, 18 of them on anonymous screens. Two on
  screens that need a sign-in: `/apps/dev/Settings/serverSignedIn` (Dev AIDE, not on production) and
  `/apps/maps/SharedLocation/read` (POST, no service named; needs a look for CSRF).
- 116 non-read-only transitions on anonymous webroot screens (`/status`, `/chatAssistCard`, `/richTextImage`, the
  ChatKeys set, `/assist/*`, `/apps/setPreference` and others). Sampled 15 from a non-loopback client with a fresh
  anonymous session and its token: each answered 401 "Authentication required", 302, a parameter error before its
  own sign-in check (`/chatAssistCard`: the script then checks `ec.user.userId`), or harmless content (`/status`, `/email`
  a 1-pixel image). Script `../scripts/anon_tr.sh`.
- REST: 639 methods need a sign-in, 8 do not: `/rest/s1/moqui/terminal` and its five session paths (the services check
  the terminal token, "from this machine only", or the user: anonymous POST to `.../run` answers "Sign in to use the
  terminal"), `/rest/s1/moqui/components/deploy` (the attestation is checked by the service: anonymous POST answers a
  missing-attestation error), and `/rest/s1/moqui/hosting/offer` (`anonymous-view`).

## Odd ones out, for reading

1. **Rendering any anonymous screen in another render mode by file extension.** `/apps.xml`, `/Login.xml`,
   `/error.xml` render the screen as XML to a stranger (C); the error text names the screen's `component://` location.
   Low: only anonymous screens, and the location is the public source tree's.
2. **`/README.md` of the webroot screen directory is served as a static file** (13 KB), like the other files beside the
   screens. Low (it is in the public repository), but it shows that any non-screen file put in a screen directory is
   public; a check of what each screen directory holds would settle it.
3. **`/apps/maps/SharedLocation/read`**: a POST without the session token on a signed-in screen.
4. **The 8 anonymous REST methods**: by design and refused in the samples; their services' own checks are the control,
   so they are the first reading for P1.
5. **The Rust routes** (`/health`, `/metrics`, `/dav`, `/notws`, `/termws`, `/git` and the servlets): `/health` and
   `/metrics` answer only loopback (404 from another address, also with spoofed forwarding headers, C and D).

## Not done

- Per-route Rust handler controls (the plan's "large" reading).
- A committed copy and a test that fails on a new anonymous route (proof extension 3): the CSV is the starting point.
