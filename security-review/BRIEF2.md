# Brief for a review slice, second round (read this first)

Repository: `<mr-moqui>` (MR Moqui, a Rust rebuild of the Moqui framework; crates in
`crates/`, components in `runtime/components/{base,addon,dev}`; mr-boss, mr-pass and mr-mantle under `addon/` are
separate git repositories). A security review is bringing the attack surface map up to date and listing suspected
weaknesses. You own one slice: you read its code, write what is reachable straight into its map file, and list
suspected weaknesses in a report file.

## Budget: this round is small on purpose

- **About 60 tool calls and no more than 70.** Count as you go. At 50, stop reading and write up.
- **No sub-agents, no forks, no helpers of any kind.** You do all of it yourself.
- Read in priority order (your prompt gives it). Sample rather than sweep: for a family of twenty services, read the
  five that matter most. Use `grep -n` to find the lines and read around them instead of reading whole files; never
  read a file over 600 lines whole.
- Say plainly at the end what you did not reach. An honest partial slice is the right result; a complete one over
  budget is not.

## Hard rules

- You edit only the map file or files named in your prompt, under `docs/security/`, and you write one report file
  (path in your prompt). Nothing else in the repository changes. No git command that changes anything, no `cargo`,
  no `./moq`, no tests, no servers. Reading with `sed -n`, `grep`, `awk`, `find`, `wc` is fine.
- `grep` here is ugrep; patterns such as `.\{0,120\}` on files with very long lines fail. Use `grep -n -F` for
  literals, or `awk 'index($0,"text"){print NR": "substr($0,index($0,"text")-80,300)}'`.
- Evidence or it did not happen: a statement goes into the map, or into your report, only after you have read the
  lines that prove it. A comment, a plan or a doc is not proof (comments go stale). What you did not read is "was not
  read".
- Do not test anything against a running server and do not write exploit code.

## Facts this review has already confirmed (use them; do not re-derive)

- The session token is checked only on POST, PUT, PATCH and DELETE to a transition that runs actions. A GET is never
  checked. A transition with actions and no `method` attribute runs on a GET that has no query string and no inline
  parameters (path parameters do not count). A `read-only="true"` transition also takes URL parameters. The session
  cookie is `SameSite=Lax`. This is stated in `Attack-Surface-Web.md#csrf`; link to it, do not restate it.
- Nothing reads a service's `allow-remote` attribute. A service is reached from outside only through a screen
  transition, a REST resource (`*.rest.xml`), a web script, a token route, the PASS authority's route table, or an
  agent tool exposure (`Attack-Surface-Web.md#services-and-allow-remote`). Never write `allow-remote="false"` as a
  control.
- An entity row filter does not apply when its `applyCond` is false, when its set has `allowMissingAlias="Y"`, for a
  find with authorization disabled, for `moqui.*` entities, or for a write by key
  (`Attack-Surface-Data.md#entity-authorization-and-row-filters`).
- An `ALWAYS` grant that is inheritable permits everything called below it before any other record or deny is read.

## Writing into the map

The map records what can be reached. It is not a vulnerability report: a weakness goes into your report, and the
plain fact it rests on (what is reachable, by whom, with what check) goes into the map, stated neutrally.

- For each surface: the path or port, whether it is on by default and the conf property or cargo feature that turns
  it on, how a caller is authenticated, what authorizes them, what untrusted input it takes, and the limits.
- One checked fact per sentence. Short plain sentences, present tense, common words. No praise, no "should", no
  speculation, no dates, no status words ("new", "now", "recently"), no review vocabulary ("finding", "reviewer").
- Exact names in backticks: paths, properties, services (`org.moqui.x.YServices.verb#Noun`), permissions, files
  (`crates/moqui-host/src/http.rs`). Line numbers only where they help find a thing in a long file.
- A table row for a route, a listener, a process or an outbound request; a paragraph or a short bullet list for a
  service family. Long single-line paragraphs and table rows are the files' convention; keep it.
- Text already in the file that is right stays as it is: do not reword, reorder or delete it. Where it is wrong,
  change the sentence, as little as states the truth. Put new sections where they belong, with `##` or `###`
  headings.
- Do not restate what another map file holds; link to it (`[CSRF](Attack-Surface-Web.md#csrf)`). The files are
  `Attack-Surface-<name>.md` for Web, Routes, Admin, Tools, AI, Git, Mail, Files, SSH, Comms, Cluster-Edge, Clients,
  Data, Outbound, Process, Scripts, Dev, Apps-BOSS and Apps-PASS, and the index `Attack-Surface.md`.
- What you did not read or could not settle goes under `## Open questions` at the end of the file (create it with
  the line "These are gaps in this pass. A line that was read is stated above and is not repeated here." if the file
  has none), one bullet each, worded as "was not read" or "was not traced".
- Keep each map file under 100 KB. Write the most exposed surfaces in full (anonymous and internet-facing first, then
  any signed-in user, then privileged) and summarize the rest by family.
- Write the map as you go, a section at a time, so a stop leaves the file correct.

## The report file

Short. Three sections, in this exact shape (a script reads the C list):

```
# Slice <N>: <name>

## Read
What you read, what you sampled, what you did not reach.

## C. Suspected weaknesses
### C<k>. <short title>  severity: <Critical | High | Medium | Low | Info>  confidence: <confirmed in code | likely | to check>
Where: <path:line>
Reached by: <who (anonymous, any signed-in user, a group, an admin, a peer node, a local user), which request>
What happens: <two or three sentences>
Evidence: <quoted lines, trimmed>
Not confirmed: <what you did not trace: a guard elsewhere, a caller you did not find>
Suggested fix: <one or two sentences>

## E. For other slices
One line each.
```

Each field is one line starting with its name and a colon, exactly as above. Your prompt says which number the C
items start at. Severity: Critical, an unauthenticated caller gets code execution, another user's session, or bulk
data. High, an anonymous write or read of private data, or a low-privilege user reaching another organization's data
or a privileged action. Medium, needs a signed-in victim's click, an administrator's mistake, or leaks limited data.
Low, hardening. Info, worth writing down. Before you write a C item, look once for the guard that would make it a
non-issue and say what you found. Ten checked items are worth more than thirty guesses.

Look especially for: a check done in a screen or script but not in the service behind it; authorization turned off
(`disableAuthz`, `runAsSystem`) around a call that takes caller input; an id from the request used without checking
it is the caller's; a token logged or put in a URL; a file path, URL, SQL fragment, expression or template that comes
from a request; missing size or rate limits on anonymous input; secrets returned in an answer, a log or an error; a
default that is open.

## Your final reply

At most 15 lines: the report path, how many tool calls you used, what you wrote into the map (sections, in a few
words), the C count by severity, your three most important items in one line each, and what you did not reach.
