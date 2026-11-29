# Security review

Status 2026-11-15: first pass done, in two rounds. The attack surface map was split by area and every slice of the
code has been read at least in part by a reviewer; the suspected weaknesses are listed here. Most are as their
reviewer reported them and have not been read a second time; the Status column says which. Nothing is fixed. What is
left is under [What is left](#what-is-left).

This is the findings register of the security review that the pre-0.1.0 notice in the [README](../README.md) names:
until 0.1.0, findings are recorded openly in this repository. The map of what can be reached is
[Attack-Surface](../docs/security/Attack-Surface.md) and its area files; this document holds what looks wrong with
it. The two secrets plans, [Sealed-Secrets](Sealed-Secrets.md) and [Vault-Instances](Vault-Instances.md), were
reviewed in the same pass and changed in place.

Sections: [method](#method) · [the findings that matter most](#the-findings-that-matter-most) ·
[coverage](#coverage) · [found sound](#found-sound) · [what is left](#what-is-left) · [counts](#counts) ·
[findings by area](#findings-by-area) · [Critical and High findings](#critical-and-high-findings). The Medium
findings in full are in [Security-Review-Medium](Security-Review-Medium.md), and the Low and Info ones in short form
in [Security-Review-Low](Security-Review-Low.md).

## Method

1. Three inventories (framework listeners, routes, outbound clients and child processes; the base and dev components;
   mr-boss and mr-pass) compared what the code has with what the map said.
2. `docs/security/Attack-Surface.md` was split into an index and one file for each area, text unchanged.
3. Reviewers each read one slice of the code and the map text for it, and wrote a report with four lists: what the
   map lacks, what in it is stale, suspected weaknesses, and what was not settled. No reviewer ran anything: every
   item is from reading code, with the lines quoted.
4. For two map files (Web and Data) a second reader checked the report against the code, wrote what held into the map
   and gave each weakness a verdict. The lead read the code for the findings marked "(lead)".
5. In a second round, on a smaller budget, one reader for each remaining slice read the code and wrote what is
   reachable straight into the slice's map file, with the suspected weaknesses in a short report. Those map files and
   findings have had no second reading.
6. The map files whose first-round reports had not been applied (Routes, Admin, Tools, AI, Git, Comms,
   Cluster-Edge, and the PASS frontend and authority) were then written from those reports by one writer each, who trusted an item whose quoted code was
   specific and read the code only where it was not.

Status values:

- **reported**: as the reviewer wrote it, with the reviewer's own confidence in brackets (confirmed in code, likely,
  to check). Not read a second time. Treat it as a lead to check, not as established.
- **confirmed**, **likely**, **not confirmed (second check)**: a second reader's verdict after trying to refute it.
- **confirmed**, **likely (lead)**: the lead read the lines named in the finding's Re-check.
- **refuted**: read again and found not to hold; listed at the end.

Severity: Critical, an unauthenticated caller gets code execution, another user's session, or bulk data. High, an
anonymous write or read of private data, or a low-privilege user reaching another organization's data or a privileged
action. Medium, needs a signed-in victim's click, an administrator's mistake, or leaks limited data. Low, hardening.
Info, worth writing down. A reviewer's severity is kept unless a second check changed it.

The reports, the briefs the reviewers and writers worked from, the prompts each slice was given, and the script
that builds this document are in `plans/security-review-evidence/`, which is not in the repository's history
(`.gitignore`): a working record on the machine that ran the review.

## The findings that matter most

No finding is rated Critical. These are the ones to look at first; each High one has its section below, each Medium one in
[Security-Review-Medium](Security-Review-Medium.md).

- **A disabled account comes back** (SEC-WEB-01, SEC-ADM-01; High; confirmed by the lead). An account disabled for
  good becomes a five-minute lock after four failed sign-in attempts, and a password change writes `disabled=N`. An
  offboarded user who still knows the password signs in again.
- **A link runs script as a Tools administrator** (SEC-TLS-01, and SEC-SCR-01 from the scripts slice; High; confirmed by the lead). `Tools/Data/Export`'s
  `EntityExport` is a `read-only` transition, so it runs on a GET with URL parameters and no session token, and it
  evaluates its `filterMap` parameter as script with the full `ec`, which can start a process on the host.
- **State changes on GET** (SEC-WEB-04, SEC-TLS-04, SEC-RTE-04, SEC-RTE-05, and the same rule behind several others;
  Medium; the rule confirmed by the lead). The session token is checked on POST, PUT, PATCH and DELETE only. A
  transition with actions and the default method runs on a GET with no query string, and a `read-only` transition
  takes URL parameters, on a `SameSite=Lax` cookie. Reported as reachable this way: clearing caches, reloading the
  conf, logout, mailing a rendered report to a given address, the `/resources` file commands, and 57 PASS transitions.
- **Hosted-instance rows start host processes** (SEC-TLS-02; High; reported). System › Instance, which the map did
  not have, runs a stored command as a host process and expands row values as script.
- **Git import reads another repository or a server directory** (SEC-GIT-01; High; reported), and **a pipeline step
  inherits its runner's token** (SEC-GIT-02; High; reported).
- **`GET /email/<id>` marks any message viewed**, anonymous and by a sequenced id (SEC-RTE-01, High, and SEC-MAIL-03;
  reported): a message waiting in the Outbox then leaves the send queries.
- **Any Comms user can host a mail account at any unclaimed address** and receive its mail once inbound SMTP is on
  (SEC-MAIL-01; High; reported).
- **A request's file name is expanded as script when a screen is mailed** (SEC-MAIL-61; High; reported, not run),
  and **mr-marble's party mail screen returns any stored message's body by its id** as inline HTML (SEC-MAIL-63;
  High; reported).
- **Text from records is expanded as script** in more places than the two above (SEC-SCR-05; High; reported): a
  notification's title is expanded, and Mantle builds some titles from record values. `System.getProperty` gives any
  server script every property, the secret ones included (SEC-SCR-03).
- **Stored credentials are readable** by an administrator through REST and exports, where the map said write-only
  (SEC-DAT-03, confirmed by the lead; SEC-TLS-05), and a find by request parameters takes conditions on password-hash
  and encrypted fields (SEC-DAT-01).
- **PASS sign-in has no rate limit on the authority** (SEC-PSA-01; Medium; reported).
- **`allow-remote` is read by nothing.** The map cited `allow-remote="false"` on about 37 lines as if it kept a
  service unreachable. No Rust code reads the attribute (the service XSD says so). A service is reached from outside
  only through a screen transition, a REST resource, a web script, a token route, the PASS authority's route table or
  an agent tool exposure. The map's Web file says this, and the other files' sentences are corrected or carry a
  note.

## Coverage

| Slice | Code | State | Map file written from it |
| --- | --- | --- | --- |
@COVERAGE@

A reviewer's report says under "Read" what it read whole, what it sampled and what it did not reach. The partial
ones above are partial for the reasons their reports give.

## Found sound

Checked by a reviewer and reported as holding (none read a second time unless a finding's Re-check says so):

- Static files under the root: no path escapes their directories.
- Entity REST find parameters do not reach SQL unescaped; the page size is 100 by default and at most 1000.
- A bad token on a token route is a 404 and nothing of the screen runs. A screen's own `condition` is not used as
  access control.
- `returnTo` on the sign-in and SSO transitions is same-origin checked and is never taken from a provider's callback.
- Secret and token comparisons in the web sign-in code are constant time or hash lookups, with one exception
  (a single-use code compared in script).
- The SSO account link and group sync keep the bounds the map states (`link_allowed`, `sso_may_give`).
- A browser cannot set a header that a member behind an edge node trusts: the edge node strips and overwrites them.
- Edge pairing codes have 60 bits, a default life of 60 minutes and 10 tries per source in 10 minutes. Only a
  trunk's `authJson` is replicated to an edge node as a credential, and the edge node has no write-back path.
- Chat link previews apply the internal-address guard to the URL, to each redirect and to DNS answers.
- Chat, call and recording services check membership or ownership in the service, attachment downloads included.
  Uploaded HTML and SVG are not served inline. A call guest cannot start recording or captions.
- HTML mail never reaches the application's document: the client cleans it and shows it in a sandboxed frame with no
  script and its own CSP, and remote images are fetched by the browser only. The mailbox services that were read
  check the account in the service. The mail OAuth callback's state is single use, bound to the session and user.
- Smithy and the Forum, in what was read: no read of a private repository or a confidential issue without a view
  check; the opt-out and held-mail tokens are hashed and bound; claiming an imported GitHub identity needs GitHub's own
  endpoints and the numeric id, and moves authorship only.
- The Assist services check the user, `AgentUse` and ownership of every id (the map's open question on this is
  closed). `ConstitutionServices`, granted to every user, checks a sealed permission in each write.
- The PASS operation allow-list: the three copies of the bearer-write list are equal; every routed operation is in a
  schema; a login key reaches only the 18 app-key operations; a delegation is looked up by token digest, client and
  site; a download's location comes from the Mantle service's answer, never from the request.
- The five `llm_*_api_key` properties are inside XML comments in the default conf, and
  `component_deploy_attestation_key` is treated as a secret by its name.
- The audit log holds ciphertext of an encrypted field; cluster cache invalidation carries keys only; the Tools grid
  masks encrypted fields.

## What is left

1. **A second check of the reported findings**, High and Medium first: someone reads the cited lines and looks for
   the guard the reviewer may have missed, then a fix or a refutation. Put off by the owner's decision of 2026-11-15
   until it is needed.
2. **What each slice did not reach.** The coverage table names it, each report's "Read" section has the detail, and
   each map file ends with its open questions. The thinnest: the BOSS business apps other than Commerce and order
   approval, parsers of untrusted input, the mobile app's native code, and the helper-read parts of the PASS services.
3. **Fixes.** None was made in this pass.

