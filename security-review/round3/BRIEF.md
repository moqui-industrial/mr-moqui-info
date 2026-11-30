# Reviewer brief, security review round 3

You are one reviewer in the third round of a security review of mr-moqui (the Moqui framework in Rust, with its
application components under `runtime/components/addon/`). The repository root is
`<mr-moqui>`. Commits read: mr-moqui `40c0b234e` (the merge of 2026-11-18) or later, mr-boss `4c8d1e6d`, mr-mantle `5f5cd403`, mr-pass `91d26ae`, mr-marble `4078fdc`; name in your report's Read section the commit you read (`git rev-parse --short HEAD`). Settings are conf attributes now, named by selector (`ssh-server@port`); `plans/archive/Conf-Paths.md` section 6 maps the old property names, which older register entries still use.

The first two rounds left code unread. Your unit is a part of that code. Your job is to read it and report what
looks wrong with it, what the attack surface map lacks or has stale, and what holds.

## Documents

- `plans/Security-Review.md`: the findings register. Its "Findings by area" has one table for each area.
  `plans/Security-Review-Medium.md` and `plans/Security-Review-Low.md` hold the Medium, Low and Info entries in
  full, each with a **Fix** line if it was fixed.
- `docs/security/Attack-Surface.md` and its area files: the map of what can be reached. Each area file ends with
  "Open questions".
- `docs/dev/JS-*.md`: the JavaScript host API (`ec.*`), for looking a member up. `docs/README.md` indexes the rest.

## Steps

1. Read the map file or files named for your unit, whole. Read your area's table in the register and its entries
   in the Medium and Low files, so you know what is already found and how it was fixed.
2. Read the code of your unit. Read a file whole where the unit is under about 20,000 lines. Where it is larger,
   start from what untrusted input reaches (routes, transitions, REST resources, services, listeners, parsers,
   token routes) and read inward. Follow a call out of your unit as far as you need to settle a question.
3. Answer the open questions named for your unit, from the code.
4. Write your report.

## Rules

- Read only. Do not build, run, test, start a server, or make a network request. Do not edit any file except your
  report file. `grep`, `rg`, `wc`, `git log` and `git show` are fine.
- Every statement about the code has `path:line` and the line quoted. If you did not read it, say so.
- Before you report a weakness, try to refute it: look for the guard in the caller, the service definition
  (`authenticate`, `require-all-roles`), the screen (`require-authentication`, the authorization of its parents),
  the permission checks in the body, the entity's own filters, and the limits of the listener in front.
  Report it only if it still stands, and say what you looked for.
- Do not report again what the register already has. If a recorded fix does not hold in the code you read, that is
  a finding: say which id.
- `allow-remote` on a service is read by nothing. A service is reached from outside only through a screen
  transition, a REST resource, a web script, a token route, the PASS authority's route table or an agent tool
  exposure. Say which one reaches the service you report.
- A designed administration tool is privileged on purpose. A holder of its permission doing what the tool is for
  is not a finding; that holder reaching past it (the host, another tenant, a sealed permission, secrets) is.
- Give your own severity and confidence, plainly. Do not raise a severity to make a finding count.

Severity: **Critical**, an unauthenticated caller gets code execution, another user's session, or bulk data.
**High**, an anonymous write or read of private data, or a low-privilege user reaching another organization's data
or a privileged action. **Medium**, needs a signed-in victim's click, an administrator's mistake, or leaks limited
data. **Low**, hardening. **Info**, worth writing down.

Confidence: **confirmed in code** (you read every line of the path), **likely** (one step not traced), **to check**
(a lead).

## Report

Write it to `security-review/round3/<unit>.md` (your prompt gives the file name). Plain Markdown,
these sections in this order:

1. `## Read`: what you read whole, what you sampled, what you did not reach. Paths with line counts.
2. `## Map lacks`: what is reachable and not in the map. Each item: what, `path:line`, who reaches it.
3. `## Map stale`: sentences of the map that the code contradicts. Quote the map line with its file and line number.
4. `## Suspected weaknesses`: one `###` heading for each, titled as a plain statement of what happens. Under it:
   - **Severity** and **Confidence**
   - **Where:** `path:lines`
   - **Reached by:** who (anonymous, any signed-in user, a holder of X, a network peer) and how (the route, the
     transition, the service through which path)
   - **What happens:** the path through the code, in a few sentences
   - **Evidence:** the lines quoted, each with `path:line`
   - **Looked for:** the guards you looked for and did not find
   - **Not confirmed:** what you did not trace
   - **Suggested fix:**
5. `## Found sound`: controls you checked and found to hold, one line each with `path:line`.
6. `## Open questions answered`: each question of your unit, with the answer and its lines.
7. `## Not settled`: what is still open after your reading.

## What you send back

Your final message to the lead is short: the report path; one line for each suspected weakness (severity,
confidence, title, `path:line`); and counts of the other sections. Do not paste the report.
