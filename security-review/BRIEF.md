# Brief for a security review slice (read this first)

Repository: `<mr-moqui>` (MR Moqui, a Rust rebuild of the Moqui framework; crates in
`crates/`, components in `runtime/components/{base,addon,dev}`; mr-boss, mr-pass, mr-mantle under `addon/` are separate
git repositories). The project is pre-release. This is step 1 of a security review: bring the attack surface map up to
date and list suspected weaknesses. You own one slice. You are one of about 22 reviewers; stay inside your slice and
note, in one line, anything you see that belongs to another.

## Hard rules

- Read only. Do not edit, create or delete anything in the repository. Do not run `cargo`, `./moq`, tests, servers or
  anything that builds or writes under the repository. Reading with `cat`, `sed -n`, `grep`, `awk`, `find`, `wc`,
  `git log`/`git show` is fine.
- Your only output file is your report (path below). Write it with the Write tool.
- `grep` here is ugrep. Patterns such as `.\{0,120\}` on files with very long lines fail with "exceeds complexity
  limits". Use `grep -n -F 'literal'`, `grep -c`, or `awk 'index($0,"text"){print NR": "substr($0,index($0,"text")-80,300)}'`.
- Evidence or it did not happen. Every item cites `path:line` and quotes the line or lines that prove it (trimmed). If
  you did not read the code that decides something, say "not read" or "not traced"; never guess. A claim copied from a
  comment, a plan or a doc is marked as such (comments go stale).
- Do not test anything against a running server and do not write exploit code. Describe how a thing is reached
  (who, which request, which parameter) in a sentence or two.

## The map and its reference copy

The map is being split into several files while you work, so read it from this frozen copy, by line range (lines are
very long; use the Read tool with `offset` and `limit`, a few dozen lines at a time):

`<scratchpad>/review/Attack-Surface-old.md`

Your prompt gives the line ranges that cover your slice. Read all of them before you read code, so you know what is
already said. To test whether something is mentioned anywhere, `grep -c -F 'name'` on that file.

## The map's style (your draft text must match it)

- It records what can be reached: for each surface the path or port, whether it is on by default and the conf property
  or cargo feature that turns it on, how a caller is authenticated, what authorizes them, what untrusted input it
  takes, and the limits (sizes, rates, timeouts).
- One checked fact per sentence. Short plain sentences, present tense. No adjectives of praise, no "should", no
  speculation, no dates, no status ("recently added").
- Names are exact and in backticks: paths, properties, services (`org.moqui.x.YServices.verb#Noun`), permissions,
  files (`crates/moqui-host/src/http.rs`), with a line number only where it helps a reviewer.
- A table row for a route or listener (`Surface | Path | Default | Authn | Authz | Considerations`), a paragraph for
  a service family. What was not read goes to Open questions as "was not read" or "was not traced".
- It is a map, not a vulnerability report: a weakness goes in your list C, not in draft map text.

## What to return: a report file with four lists

Write `<scratchpad>/review/slice-<N>.md`
(N is your slice number) in this shape:

```
# Slice <N>: <name>

## Read
What you read whole, what you sampled, what you did not reach. Be honest: the next pass starts from this.

## A. Missing from the map
### A1. <short title>  [ANON | USER | ADMIN | PEER | LOCAL]
Draft: <the row or paragraph to add, in the map's style>
Evidence: <path:line> `<quoted code>` (one line per fact the draft states)
Goes in: <which map section>

## B. Stale or wrong in the map
### B1. <short title>
Map says (old line <n>): "<the phrase>"
Code says: <path:line> `<quoted code>`
Corrected text: <replacement sentence>

## C. Suspected weaknesses
### C1. <short title>  severity: <Critical | High | Medium | Low | Info>  confidence: <confirmed in code | likely | to check>
Where: <path:line>
Reached by: <who (anonymous, any signed-in user, a group, an admin, a peer node, a local user), which request>
What happens: <two or three sentences>
Evidence: <quoted lines>
Not confirmed: <what you did not trace: a guard elsewhere, a caller you did not find>
Suggested fix: <one or two sentences>

## D. Not settled
Questions you could not answer, each with where you stopped.

## E. For other slices
One line each.
```

The tag on an A item says who can reach the surface: ANON (no sign-in, or only a bearer token or link), USER (any
signed-in user), ADMIN (a privileged group or permission), PEER (another node, a runner, a registered client), LOCAL
(a local process or user on the host).

Severity guide: Critical, an unauthenticated caller gets code execution, another user's session, or bulk data. High,
an anonymous write or read of private data, or a low-privilege user reaching another tenant's or organization's data
or a privileged action. Medium, needs a signed-in victim's click, an admin's mistake, or leaks limited data. Low,
hardening. Info, worth writing down.

Look especially for: a check done in a screen or script but not in the service behind it (and another way to that
service); authorization turned off (`disableAuthz`, `authorization disabled`, `runAsSystem`) around a call that takes
caller input; an id taken from the request and used without checking it is the caller's; a token compared without a
hash or constant time, logged, or put in a URL that is logged; a state change reachable by GET; a file path, URL,
SQL fragment, expression or template that comes from the request; missing size, rate or time limits on anonymous
input; secrets returned in an answer, a log, an error or an audit row; a default that is open where the map says
closed.

Quality over count. Ten checked items are worth more than fifty guesses. Before you write a C item, look for the guard
that would make it a non-issue (a caller's check, a framework rule) and say what you found.

## Your final reply

After the report is written, reply in at most 25 lines: the report path, the counts of A, B, C and D items, and your
five most important items in one line each (C items first). Do not paste the report.
