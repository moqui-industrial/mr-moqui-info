# P4 Limits (scripted part, plan item 11): readers with no visible bound, and what load shedding exempts

Unreleased security review material. These are leads with a judgment note, not verdicts: "likely" and "looks" mean the
code was read for a few lines around the hit, not proved.

## How this was made

- `python3 -I <work>/scripts/p4/bounds.py <work>/src <work>/out/p4/p4-limits.csv`
  (the bounds table, 4012 rows; see "The bounds table" at the end).
- `python3 -I <work>/scripts/p4/leads.py <work>/src <work>/out/p4/p4-unbounded-leads-raw.tsv`
  (683 raw grep hits with the enclosing fn, a "limit word within ±6 lines" flag, a reach guess and the demo note; the
  file is the full list behind this summary).
- Then `rg`, `sed -n` and `git log`/`git diff` by hand over the hits that a remote caller might reach.
- Test files (`tests/`, `*_tests.rs`, `tests.rs`, inline `#[cfg(test)] mod`) and the vendored `patches/` trees were
  skipped. mr-gpl-helper was scanned; the other repositories have no Rust.

What the scan found overall: the HTTP side is hardened throughout. Every router in
`crates/moqui-host/src/http.rs:335-420` takes the raw `Request` and reads its body with its own limit; there is no
axum `Bytes`/`String`/`Json` extractor handler (all 281 extractor-pattern hits are ordinary fn parameters, false
positives), no `DefaultBodyLimit`/`RequestBodyLimitLayer` because none is needed, and the decoders (images, gzip,
zip, tar, the XML reader at depth 256, the hand-written regex engine at group depth 256, serde_json at its default
recursion limit 128) carry caps. So most leads below end as "likely bounded elsewhere". The ranked list is what is
left after that.

## demo.moqui.org applicability (for every lead and for the section on shedding)

- The demo image is built by `runtime/conf/demo-server/build.sh` from the published release archive (v0.1.0-rc2);
  `--overlay` takes only paths under `runtime/` (build.sh:34-35). So the demo's Rust is the rc2 binary. Only two `.rs`
  files changed between v0.1.0-rc2 and 4db19b6d2, both test files (`crates/moqui-host/tests/it/mantle_search.rs`,
  `crates/moqui-llm/src/local/tests.rs`).
- Of the files cited below, only `crates/moqui-git/src/ci/runner/mod.rs` changed after 4db19b6d2 (84d9310f5..d21b12cd8,
  commit d21b12cd8, in `kill()` at line ~465, not at the cited `read_until`). Every other cited file is at rc2 and
  unchanged since, so "likely applies" unless the row says why not.
- Demo conf: `runtime/conf/demo-server/MoquiDemoServerConf.xml:17-22` sets `client-ip-header="CF-Connecting-IP"` and
  `trusted-proxies` to Cloudflare's ranges, so web protection's per-client parts are ON there (enabled="" follows
  trusted-proxies, `guard_conf.rs:435-438`). It sets no `web-protection` element, so every limit is the default of
  `MoquiDefaultConf.xml:907-944`: load shedding `mode="off"`, rate limits all 50/s burst 500, login 10/60s, git-anonymous
  120/60s, connections max 4096 / 64 per client, max-body 10 MiB, max-upload 2 GiB with anonymous uploads under `/s/`,
  request-timeout 300 s. The demo component (`runtime/components/dev/demo/MoquiConf.xml:46-58`) turns off the LLM
  gateway, MCP, A2A, SSH, DAV and telemetry (so the OTLP receiver), and sets `email-client allowed-hosts="localhost,127.0.0.1"`.
- On the demo every visitor signs in as John Doe with a published password, so "signed-in only" there means "any
  anonymous visitor, with John Doe's permissions".

## 1. Ranked leads (unbounded-looking on a remote or user-reachable path first)

| # | file:line | code | reach (quick look) | outer bound? | judgment | demo.moqui.org |
|---|---|---|---|---|---|---|
| 1 | mr-moqui/crates/moqui-mail/src/inbound.rs:1334 (`read_line_bytes`), used by `pop_read_dot` :988 and the POP3 greeting :916 | `reader.read_until(b'\n', &mut line)` on the POP3 connection; `pop_read_dot` appends every line of a RETR to `raw` until `.` | signed-in user whose mail account points at a POP3 server they run (an outbound connection to a hostile server) | only the session deadline (`set_deadline(settings.session_deadline)`, :914, :925), and `session_deadline` is `None` on some callers (:117, :315, :331, :721), where only whatever per-read timeout `connect_net` sets applies (not checked); no byte cap on a line or a message, unlike the IMAP raw path (`sync.rs:459` 16 KiB a line, `MAX_RAW_ANSWER` 64 KiB at :489) | looks unbounded (memory grows for as long as the deadline allows), signed-in only | does not apply in practice: `email-client allowed-hosts="localhost,127.0.0.1"` in the demo component; code likely applies |
| 2 | mr-moqui/crates/moqui-host/src/termws.rs:158 | `ws.on_upgrade(...)` with no `max_message_size`/`max_frame_size` (notws.rs:387, agentws.rs:227, xmpp/ws.rs:91 and notws/rtc.rs:1149 all set one) | signed-in (session cookie or device login key checked before the upgrade, termws.rs:110-152) | axum/tungstenite defaults only (64 MiB a message, 16 MiB a frame); connections max and max-per-client bound the count | likely bounded by the library default, but 64 MiB per message per socket is far above the other sockets' caps; worth a reviewer look at what a message does | likely applies, and any visitor is signed in (John Doe), so reachable by anyone |
| 3 | mr-moqui/crates/moqui-host/src/guard.rs:1199-1203 | `path.starts_with("/cluster/")` exempts every public-listener path under `/cluster/` from the edge shedder | anonymous HTTP | the public router does not serve `/cluster/` (the cluster topics are on the cluster listener, `listeners/cluster.rs:93`, `cluster_edge/mod.rs:285`); such a request goes to the screens' fallback and still meets the rate limits | not a reader, but an exemption wider than the paths it is for: a flood of `POST /cluster/anything` is never shed | not applicable: shedding is off on the demo |
| 4 | mr-moqui/crates/moqui-core/src/script/oxide/convert.rs:431 | `Vec::with_capacity(length as usize)` with `length` a JS array's `length` (up to 2^32-1) | whoever runs a script (script authors; a caller's condition or snippet per `script/untrusted.rs`) | none on the length; `enter()` (:488) bounds only nesting; the allocation is outside the JS heap's limits | looks unbounded: `a.length = 4294967295` handed to a host call asks Rust for ~4G elements and an allocation failure aborts the process; author/admin only as far as seen | likely applies; whether a demo visitor can run a script was not checked |
| 5 | mr-moqui/crates/moqui-host/src/ssh/cluster.rs:549 and :474 | `stream.read_line(&mut line)` with no `.take()`, after the peer proved the cluster key (the proof line itself is capped, :133 `MAX_PROOF_LINE`) | cluster member holding the cluster key (internal) | frame body checked against `MAX_FRAME` (:557); the length line itself is unbounded; :474 has a `TIMEOUT` | internal only; a member that holds the key is trusted anyway | not applicable (SSH off, single node) |
| 6 | mr-moqui/crates/moqui-git/src/ci/runner/mod.rs:630 | `reader.read_until(b'\n', &mut line)` on a CI step's stdout/stderr, into an unbounded `mpsc::channel::<String>()` (:617) | a repository pusher whose pipeline step prints a line with no newline (runs on the runner host) | none seen in the reader; a job timeout may end it | looks unbounded on the runner, signed-in (push rights) only | file changed after 4db19b6d2 (d21b12cd8, not at this line); a CI runner on the demo is unlikely |
| 7 | mr-moqui/crates/moqui-host/src/chromium/cdp.rs:141 | `input.read_until(0, &mut message)` on the Chromium DevTools pipe | local child process (Chromium rendering user content for PDF/browser worker) | none on a message's size | local only; a page cannot write to the pipe, but a huge CDP answer (a screenshot or DOM of a hostile page) is read whole | likely applies (PDF on the demo uses Chromium) |
| 8 | mr-moqui/crates/moqui-host/src/sip/mod.rs:959, :991 | `unbounded_channel()` for UA events and engine commands | SIP peers reach the producer side (events per SIP message) | rate of SIP traffic; the SIP crate has its own message caps (see CSV rows for moqui-sip) | likely bounded by the consumer keeping up; a reviewer should check the event loop never blocks | likely applies only if SIP is on (default not checked) |
| 9 | mr-moqui/crates/moqui-channels/src/jmp_client.rs:510, :606 | `mpsc::unbounded_channel()` for the JMP client's outbox/requests | outbound client to the JMP service | the service's pace | likely bounded elsewhere (outbound, few messages) | likely applies only if a JMP channel is set up |
| 10 | mr-moqui/crates/moqui-core/src/native.rs:169; mr-moqui/crates/moqui-entity/src/entity/dbresource.rs:329; mr-moqui/crates/moqui-git/src/lib.rs:1913 | default `write_from` reads the input whole (`read_to_end`) when the size is unknown or below the blob threshold (64 KiB) | signed-in uploads into a resource location | the HTTP upload is spooled first and its size passed (`max-upload` 2 GiB, `max-spool` 4 GiB); dbresource and git stream to a blob when the size is known | likely bounded elsewhere; only a caller passing `size: None` with a large reader reads it into memory | likely applies |

Next tier, read and judged likely bounded or local (all "likely applies" on the demo unless said):

- mr-moqui/crates/moqui-host/src/in_process.rs:258 `axum::body::to_bytes(self.body, usize::MAX)`: the Desktop app's
  in-process client reading its own server's response; local only.
- mr-moqui/crates/moqui-mail/src/import.rs:123 `read_to_end` of an imported single message (mbox goes through
  mail_parser's iterator): signed-in import of an uploaded file, bounded by max-upload; mbox messages are not capped
  one by one.
- mr-moqui/crates/moqui-git/src/store.rs:207-213 `inflate`: `Vec::with_capacity(expected)` from a declared object size,
  then `.take(size+1)`; the pushed objects were already read and indexed (`server/pack_in.rs:558-600`, `self.kinds`), and
  `max-push-size` bounds the pack. Likely bounded; a reviewer could confirm that a pack entry's declared size is checked
  before this capacity is taken. Signed-in (push).
- mr-moqui/crates/moqui-git/src/server/mod.rs:878 gzip request body: wrapped in `limited::Capped` at the request limit.
  Bounded.
- mr-moqui/crates/moqui-host/src/monitor/receiver.rs:485 OTLP gunzip: `.take(limit+1)` then 413. Bounded. (Off on the
  demo.)
- mr-moqui/crates/moqui-report/src/browser.rs:541 replay gunzip with no cap: the server gzips the chunks itself at ingest
  (:411) after the body limit (`DEFAULT_REPLAY_BODY_LIMIT` 1 MiB); bounded at ingest.
- mr-moqui/crates/moqui-core/src/script/host/files.rs:649 sticker decode, mr-moqui/crates/moqui-core/src/service/images.rs:270,
  mr-moqui/crates/moqui-host/src/media/cards.rs:228: header dimensions checked, then `image::Limits` (max side,
  `max_alloc`). Bounded. `service/model_image.rs:80 size_of` reads the header only.
- Zip/tar: `core/script/host/archive.rs:231-235` (`Limited` wrapper), `core/service/spreadsheet_guard.rs:296` and
  `spreadsheet.rs:603` (expanded-size check), `entity/load_feed/zip.rs:47,96`, `lib/geo/overlay/shapefile.rs:385`,
  `lib/geo/text.rs:129`, `git/ci/runner/archive.rs:234` (`unpack_within`): all carry caps. `drivers/embedded.rs:1056,1132`
  and `host/embedded_programs.rs:147` unpack archives built into the binary (trusted).
- Regex from input: Rust `regex` crate patterns (`calc/profile.rs:73`, `report/frame.rs:520`, `report/recovery/mod.rs:122`,
  `core/script/host/globals.rs:1198`, `user.rs:635`, `host/term/drive.rs:344`, `telemetry/operation.rs:105`) are linear
  time with the crate's default size limit; `lib/regex_match.rs` (the Java-compatible engine behind `CompiledRegex`)
  caps group depth at 256 and program size at `MAX_PROGRAM`. Most patterns come from conf or a signed-in author.
- Recursion over parsed trees (60 hits after filtering): the trees come from the XML reader (depth 256,
  `lib/node/parse.rs:253`), serde_json (default recursion limit 128; `arbitrary_precision` does not lift it; no
  `unbounded_depth` anywhere) or the JS convert path (`MAX_NESTING`). `dav/src/dav/xml.rs:76 resolve` recurses over a
  1 MiB request body parsed by that reader, so depth 256. Likely bounded; no deep read of each.
- `std::sync::mpsc::channel()` (54 hits) and `Vec::with_capacity(count)` (54): mostly internal plumbing; the
  input-sized ones (`maps/parquet/decode.rs:401`, `wkb.rs:166` capped with `.min()`, `audio/webm.rs:170`) are local
  imports or checked nearby.
- POP3/IMAP/SMTP fakes (`moqui-mail/src/fake_servers.rs`), `moqui-lib/src/docker/fake.rs`, `moqui-mesh/src/fake/` and
  `moqui-rtc/src/sfu/testnet.rs`: test doubles in non-test files; not reachable in a server.
- CLI prompts (`operator/terminal.rs`, `vault_cmd`, `import_snapshot/options.rs`, `detach.rs`): local stdin.

Not done systematically (say so to the reader): `Vec::push` in loops driven by parsed input (only with_capacity/vec!
forms were grepped), PDF parsing (no PDF parser crate hit), and media decoding in the helper processes
(moqui-media, moqui-ml, moqui-audio), which were classed local.

### By crate (counts of raw hits in p4-unbounded-leads-raw.tsv, after the false positives above)

moqui-host, moqui-core, moqui-git, moqui-mail, moqui-lib, moqui-llm, moqui-channels, moqui-entity, moqui-report,
moqui-maps, moqui-tools, moqui-sip/moqui-rtc/moqui-xmpp, moqui-vault, and the local crates (client, tui, desktop,
mobile, devkit, release, ml*). The raw TSV has one row per hit with columns crate, file, line, pattern, code, fn,
limit_near, source_kind, reach_guess, demo; sort it by crate to read a crate's leads together.

## 2. What load shedding exempts

The shedder itself (`mr-moqui/crates/moqui-host/src/shed.rs`) exempts nothing by path or client: it keys actors by
`IpAddr` (edge) or ingest key (OTLP receiver) and refuses only actors in its shed set (`check`, shed.rs:305-348).
Its built-in exemptions are:

- `mode="off"` (the default, `ShedConfig::edge_default` shed.rs:111-123, `MoquiDefaultConf.xml:917`): every request
  is allowed and nothing is counted (shed.rs:307-309).
- Fail open past `max_tracked` (100 000 at the edge, 4 096 at the receiver): an actor first seen while the table is
  full is never tracked, so never selected (shed.rs:314-323, doc at :105).
- Off Linux there is no CPU reading, only the secondary signal (queue wait) trips it (shed.rs:611-644).

The exemptions are at the caller, `Guard::check_load` (`mr-moqui/crates/moqui-host/src/guard.rs:650-683`), called from
`http/serve.rs:722-733` after `Guard::check`:

- Paths, matched on the raw path exactly, any method (`is_shed_exempt_path`, guard.rs:1199-1203): `/health`, `/metrics`,
  `/v1/traces`, `/v1/logs`, `/v1/metrics`, `/v1/annotations`, `/v1/recovery` (the OTLP routes shed by ingest key in
  `monitor/receiver.rs:260-283` instead), and every path starting `/cluster/` (lead 3 above).
- Clients: any client a `client-rule action="exempt"` matches for that host (guard.rs:659 via `exempt`, :429). The
  default conf has one: `client-rule name="loopback" action="exempt" cidr="127.0.0.0/8,::1"`
  (`MoquiDefaultConf.xml:940`). So loopback clients are never shed.
- Not exempted: `check_load` does not look at `conf().enabled`, so with shedding on and web protection's per-client
  parts off it still sheds, by socket peer; `log_start` warns that behind a proxy all clients then share one address
  (guard.rs:1166-1172).
- It never feeds the ban rules (doc at guard.rs:648-649), and a shed 503 carries `Retry-After` and
  `X-Moqui-Overload: load-shed` (guard.rs:1207-1214).
- CI tokens are not shed-exempt (only rate-limit exempt, see below).

### Per-client exemptions elsewhere (checked and cited)

- Web protection's per-client parts are off unless trusted proxies are configured or `enabled="true"`:
  `guard_conf.rs:435-442` (`"" => addressing.has_trusted()`); default `enabled=""` (`MoquiDefaultConf.xml:907`). Off,
  `Guard::admit` (guard.rs:459), `check` (:591), `check_reached` (:718) and the ban/record paths (:808, :842) return
  early: only the global limits apply. The startup report says "global limits only; per client needs trusted-proxies
  or enabled=true" (guard.rs:1186-1192).
- Loopback is exempt from all per-client rules (connections per client, rate limits, path/agent rules, bans) through the
  same default `loopback` client-rule (guard.rs:459, :591, :718, :808, :842, :902). With no client addressing and a
  reverse proxy on the same host, every client would be loopback, but then the per-client parts are off anyway; with
  `enabled="true"` and no `trusted-proxies` and a local proxy, everyone is exempt.
- A trusted proxy's own address is not counted for connections (guard.rs:459) nor for SSH (guard.rs:494), and with
  `client-ip-header` set and no `trusted-proxies` the header is believed from any peer (`moqui-core/src/web/address.rs:195-197`,
  first hop :240-241), so a client can name 127.0.0.1 and take the loopback exemption; `log_start` warns of this
  (guard.rs:1158-1165). With `trusted-proxies` set the rightmost untrusted hop is used (address.rs:243-253).
- CI tokens found good are exempt from the per-address rate limits for `CI_TOKEN_TTL` (guard.rs:233-264, :636); at most
  `MAX_CI_TOKENS` held.
- Uploads: `per_client_key` (`http/upload.rs:237-250`) counts no per-client upload limit for an upload with a user, and,
  with no client addressing configured, for a peer on loopback or a private network; only the totals (`max-uploads`,
  `max-spool`, the anonymous share) apply then.
- SSH: own per-source limits; the web rules apply unless `enabled="false"`, never to a trusted proxy or an exempt client
  (guard.rs:488-495).
- Request deadline (`request-timeout`) exemptions, `http/serve.rs:586-596`: `/xmpp-upload/`, `/git/`, `/ci/runner/`, `/dav/`,
  `/llm/v1`, streaming requests (WebSockets `/notws`, `/termws`, `/agentws`, multipart uploads) and requests an edge node
  forwarded.

### HTTP-level global bounds the host applies (with web protection on or off)

All in `ListenLimits::from_node` (`mr-moqui/crates/moqui-host/src/http.rs:88-170`), from
`webapp[webroot]/web-protection` (defaults at `MoquiDefaultConf.xml:908-916`):

| bound | default | at the bound | where |
|---|---|---|---|
| connections max (HTTP, HTTPS, gRPC together, upgraded sockets included) | 4096 | listeners stop accepting until one closes | http.rs:113-115, :160 |
| connections max-per-client (per-client parts only) | 64 | connection closed before TLS | guard.rs:456-484, guard_conf.rs:26 |
| header-timeout | 30 s | connection closed | http.rs:90-92, :151 |
| write-timeout (also TCP_USER_TIMEOUT) | 60 s | connection closed | http.rs:128-129, :166 |
| http2-max-streams | 100 | stream refused | http.rs:125, :165 |
| max-uri-length | 8192 | 414 | http.rs:119, :162; serve.rs:704 |
| max-header-bytes (min 8 KiB) | 64 KiB | 431 | http.rs:121, :163 |
| max-headers | 100 | 431 | http.rs:123, :164 |
| max-body (non-multipart; a servlet may raise it, an anonymous body never past it) | 10 MiB | 413 | core/web/mod.rs:92-93, :2302-2350; host http.rs:1399-1410, :1577 |
| max-upload (multipart; a servlet may lower it) | 2 GiB | 413 | core/web/mod.rs:2307-2313 |
| anonymous-upload-paths (anonymous multipart past max-body only here) | `/s/` | 413 elsewhere | core/web/mod.rs:2324-2345 |
| max-spool (all spooled uploads together) | 4 GiB | 503 | http.rs:1554; core/web/multipart.rs:376-395 |
| max-uploads / max-uploads-per-client (anonymous share of the total) | 1024 / 16 | 503 | http.rs:102-108, http/upload.rs:159-220 |
| body-timeout | 60 s | 408 | http.rs:93-95, :152 |
| upload-idle-timeout / upload-min-rate | 60 s / 1024 B/s | 408 | http.rs:96-101, http/upload.rs:276-290 |
| request-timeout (head to response head; exemptions above) | 300 s | 504 | http.rs:110-112, :159; serve.rs:586 |
| overload queue-timeout / retry-after (request pool) | 10 s / 5 s | 503 + Retry-After | guard_conf.rs:458-469; http/admission.rs:23, :72 |
| web-protection max-tracked-clients | 100 000 | evict idle, else refuse the new client | guard.rs:345-380 |
| rate-limit `all` / `login` / `git-anonymous` (per-client parts only) | 50/s burst 500; 10/60 s; 120/60 s burst 240 | 429 | MoquiDefaultConf.xml:921-931 |
| bans `auth-failure` / `ci-token-failure` / `abuse` | 20/600 s; 100/600 s; 300/60 s | 403 / close for the ban's duration | MoquiDefaultConf.xml:933-937 |
| WebSocket message caps | notws `MAX_CLUSTER_BODY`, agentws `MAX_FRAME`, xmpp ws conf limit, rtc guest 128 KiB+; termws none (library default) | close | notws.rs:387, agentws.rs:227, xmpp/ws.rs:91, notws/rtc.rs:1147-1151, termws.rs:158 |

Demo values: none of these are overridden in `MoquiDemoServerConf.xml`; the only differences from the defaults are that
the per-client parts are on (Cloudflare `trusted-proxies`, client address from `CF-Connecting-IP`), the container's own
health check comes from 127.0.0.1 (exempt, and `127.0.0.1:8443` is in `allowed-hosts`), and shedding stays off.

## 3. Proof-test ideas from this pass (notes only, not written)

- A POP3 fake that sends an endless line, and one that sends an endless RETR: the sync should stop at a byte cap, not
  only at the session deadline (lead 1).
- A `/termws` frame of 20 MiB from a signed-in session: expect a close at a cap like the other sockets' (lead 2).
- With shedding in `enforce`, a flood of `POST /cluster/x` on the public listener: expect it to be shed like any other
  unknown path (lead 3).
- A script that sets an array's `length` to 2^32-1 and passes it to a host call: expect an error, not an abort (lead 4).
- A CI step that prints 1 GiB with no newline: expect the runner to cap the line (lead 6).
- Regression tests for the global bounds in the table above, one per row, at the bound and one past it (414, 431, 413,
  408, 503 queue, 504), and for the loopback / trusted-proxy exemptions (a remote client naming 127.0.0.1 in the
  forwarding header with and without `trusted-proxies`).

## The bounds table (p4-limits.csv)

4012 rows: 1756 Rust consts (names with MAX, LIMIT, CAP, TIMEOUT, DEADLINE, DEPTH, BUDGET, QUEUE, CONCURREN, BURST, RATE,
RETRY/RETRIES, SIZE, LEN, BYTES, TTL, IDLE, WINDOW, ... as whole tokens), 683 Rust literals (`timeout(..)`, bounded
channels, `Semaphore::new`, `.take(N)` on readers, `body::to_bytes(.., N)`, depth checks, socket timeouts, HTTP/2 and
gRPC sizes), 1085 conf keys (runtime/conf/**, every component's `MoquiConf.xml`, `MoquiDefaultConf.xml` and the XSD
defaults in `mr-moqui-conf.xsd`), 207 `limit`/`timeout` attributes in service and screen XML, and 281 JS constants
(server-side service scripts marked so, browser JS marked internal). `kind`, `at_bound` and `untrusted` are heuristics
from names, a few lines of context and the crate or element: `at_bound` is filled for 1643 rows and "unknown" for the
rest; `untrusted=yes` (1072 rows) marks network-facing crates and modules and the web-protection, XMPP, SIP, chat and
similar conf elements. Only 19 bound consts appear in test files alone (moqui-llm 6, moqui-core 4, moqui-git 3,
moqui-lib 3, others 1 each); they are not in the CSV.
