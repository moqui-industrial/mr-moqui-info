You are a map writer in a security review of MR Moqui, second round. First read your brief, which has the rules and the style: `<mr-moqui>/plans/security-review-evidence/WRITER2.md`. It was written for one map file; your job differs in one way: you make a short list of corrections spread over several map files, each of which another writer handed back because the sentence was not in its file. Budget: about 40 tool calls, no sub-agents or forks.

You may edit these files under `<mr-moqui>/docs/security/` and no others: `Attack-Surface-Web.md`, `Attack-Surface-Routes.md`, `Attack-Surface-Tools.md`, `Attack-Surface-SSH.md`, `Attack-Surface-Process.md`, `Attack-Surface-Outbound.md`.

The reports are in `<mr-moqui>/plans/security-review-evidence/` (`slice-N.md`; find an item with `grep -n '^### B6\.' slice-10.md` and read from there). For each correction below, read the report item, find the sentence or row in the named map file (`grep -n -F` a distinctive word), and make the change as small as states the truth, in the map's style. If the map file already says it (its own writer may have covered it), leave it and count it as already done. If you cannot find the sentence, add the fact where it belongs.

Web (`Attack-Surface-Web.md`):
1. slice-2 B2 and B12: authorization is required only of the last screen of a path, of a transition when its screen requires authentication, and of the last REST path node; the map says each path node. Correct the sentence under `## HTTP authentication and authorization` (the artifact authorization paragraph or Parent frames).
2. slice-4 B2: the `SYSTEM_APP` row of the seed grants table (`get#CounterSeries`).
3. slice-6 B12: the `MOQUI_API_HOSTING` row ("gives no one's data").
4. slice-10 B6: which node roles ignore a client-IP header when no trusted proxies are set (under `### Client IP`).

Routes (`Attack-Surface-Routes.md`):
5. slice-3 A1 and its C9: rows for `/sso/login`, `/sso/callback` and `/sso/logout` in the public root paths table (one row), with the fact that `/sso/logout` is a `read-only` transition that signs out on a GET; and slice-3 B3: the list of root screens that do not require a user (add `Device`, `ReAuth`, `ChatKeys`, `find`, `qapps`, `rum`, `WebPush` as the report says).
6. slice-5 A13: a row for `POST /find/rank` in the public root paths table, short, linking `Attack-Surface-AI.md` (its section "Semantic find").
7. slice-10 A11: the gRPC listener, as a sentence in or after the OTLP/gRPC and PASS authority gRPC rows of the host table.
8. slice-4 B7 to B12 and the route facts under its C17 and C19: the telemetry rows of the host table (OTLP ingest, recovery reports, recovery webhooks, instance drain, Browser RUM, OTLP/gRPC).
9. slice-6 A9 and A10: only if the REST section has a table of `/rest/s1/moqui` resources, make its git and hosting rows agree with `Attack-Surface-Git.md` ("The hosting REST resources") and link it; else skip.

Tools (`Attack-Surface-Tools.md`):
10. slice-3 B5: the login-as row or sentence that says "and a different username" (two places); the correct facts are in `Attack-Surface-Admin.md` (grep `loginAs` there).
11. slice-6 C20, the `write_commit` part: one sentence under Component deploy and conf reload, only if the report's quote supports it plainly.

SSH (`Attack-Surface-SSH.md`):
12. slice-10 B3: "the channel is off unless a member advertises SSH" (the cluster channel); the SSH server accepts the `moqui-cluster` login whenever it runs. Link `Attack-Surface-Cluster-Edge.md`.

Process (`Attack-Surface-Process.md`):
13. slice-5 A12: the external agent bridge row of the child processes table: the child inherits the server's environment, and no service definition in the tree names the service.

Outbound (`Attack-Surface-Outbound.md`):
14. slice-4 A20: a row for the telemetry OTLP export (`otlp-endpoint`, `otlp-headers`) if the table lacks one.
15. The rows for model providers, remote A2A agents and MCP servers, and A2A push say "was not read" in some cells, and an open question asks where a push URL comes from: `Attack-Surface-AI.md` now answers these (grep its sections on providers, remote agents and push). Fill the cells from that file's statements and remove the answered open question.

Your final reply, at most 12 lines: for each number, done, already there, or skipped with the reason; and the tool calls used.
