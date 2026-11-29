# Brief for a map writer (read this first)

Repository: `<mr-moqui>` (MR Moqui, a Rust rebuild of the Moqui framework; crates in
`crates/`, components in `runtime/components/{base,addon,dev}`). A security review is bringing the attack surface map
up to date. The map is `docs/security/Attack-Surface.md` (the index) and one `docs/security/Attack-Surface-<Area>.md`
file for each area. Reviewers have each written a report on one slice of the code. You take one or more of those
reports and one map file, check the reports against the code, and write what holds into that map file.

You are the second pair of eyes. A reviewer's item is a claim, not a fact, until you have read the lines it cites.
Reviewers were told to quote evidence, but they make mistakes: a line number that moved, a guard elsewhere they did
not see, a comment taken for behaviour, a default read backwards. Your job is to find those.

## Hard rules

- You edit exactly one repository file: the map file named in your prompt. No other file in the repository, no git
  command that changes anything (no add, commit, stash, checkout, reset), no `cargo`, no `./moq`, no tests, no server.
- You write one other file, your findings file, in the scratchpad directory (path in your prompt).
- `grep` here is ugrep; patterns such as `.\{0,120\}` on files with very long lines fail. Use `grep -n -F`, or
  `awk 'index($0,"text"){print NR": "substr($0,index($0,"text")-80,300)}'`.
- Read the map file whole before you change it (it may have very long lines; use Read with offset and limit).

## What to do with each list in a report

**A. Missing from the map.** For each item, read the cited lines yourself.
- Holds: write it into the map file, in the section it belongs to (make a `##` or `###` section when none fits; keep
  related things together; a route goes in a table row where the file has such a table, a service family in a
  paragraph or a short bullet list). Use the reviewer's draft as a start, but the words are yours to fix.
- Partly holds: write the part that holds.
- Does not hold, or you cannot tell: do not write it as fact. Put one line under `## Open questions` saying what was
  not traced, or drop it if it is simply wrong, and list it in your final reply as refuted.

**B. Stale or wrong in the map.** Read the cited code. If the map is wrong, change the sentence, as small a change as
states the truth. If the reviewer is wrong, leave the map alone and say so in your reply.

**C. Suspected weaknesses.** These do not go into the map as weaknesses. Do two things:
1. Try to refute each one: look for the guard that would make it a non-issue (a check in the caller, a framework
   rule, a permission, a default that keeps it off). Then write it to your findings file with your verdict (format
   below), whatever the verdict.
2. If the weakness rests on a plain fact about what is reachable (for example "a `read-only` transition takes URL
   parameters and no session token", "this REST resource returns encrypted fields decrypted", "the port binds every
   address by default"), state that fact in the map, neutrally, where it belongs. The map says what is; the findings
   file says what is wrong with it.

**D. Not settled.** Add to the map file's `## Open questions` (at the end of the file; create it with the line
"These are gaps in this pass. A line that was read is stated above and is not repeated here." if the file has none),
one bullet each, worded as "was not read" or "was not traced". Remove an existing open question the report answers,
and put the answer where it belongs.

**E. For other slices.** Do not act on these. Copy them, unchanged, to the end of your findings file under
`## For other slices`.

## The map's style

- It records what can be reached: the path or port, whether it is on by default and the conf property or cargo
  feature that turns it on, how a caller is authenticated, what authorizes them, what untrusted input it takes, and
  the limits (sizes, rates, timeouts).
- One checked fact per sentence. Short plain sentences, present tense, common words. No praise, no "should", no
  speculation, no dates, no status words ("new", "recently", "now"), no review vocabulary ("finding", "the reviewer").
- Exact names in backticks: paths, properties, services (`org.moqui.x.YServices.verb#Noun`), permissions, files
  (`crates/moqui-host/src/http.rs`). Line numbers only where they help a reader find a thing in a long file; they go
  stale.
- Do not restate what another map file holds; link to it (`[Token routes](Attack-Surface-Routes.md#token-routes)`).
  The files are: Web, Routes, Admin, Tools, AI, Git, Mail, Files, SSH, Comms, Cluster-Edge, Clients, Data, Outbound,
  Process, Scripts, Dev, Apps-BOSS, Apps-PASS (each `Attack-Surface-<name>.md`; Scripts and Dev may not exist yet).
- Text that is already in the file and is right stays as it is. Do not reword for taste, do not reorder existing
  sections, do not delete a true statement. Where the old text and a new fact overlap, change the old sentence rather
  than adding a second one that says nearly the same.
- A sentence in the map that calls a service "`allow-remote=\"false\"`" as if that kept it unreachable is wrong:
  nothing reads that attribute (`runtime/components/base/framework/xsd/service-definition-3.xsd` says so). A service is
  reached from outside only through a screen transition, a REST resource (`*.rest.xml`), a web script, a token route,
  the PASS authority's route table, or an agent tool exposure. When you meet such a sentence in your file, keep the
  attribute if you like but do not let it stand as the control; say what does reach the service, if the report or the
  code tells you, else leave the sentence and add one open question for the file.
- Keep the file under 100 KB. If the reports would take it past that, write the most exposed surfaces in full
  (anonymous and internet-facing first, then any signed-in user, then privileged) and summarize the rest by family.
- Keep lines as the file has them (long single-line paragraphs and table rows are the file's convention).

## The findings file

One entry for each C item, in the order of severity as you now judge it:

```
### <short title>
- Source: slice-<N> C<k>
- Severity: Critical | High | Medium | Low | Info   (yours, after the re-check; say if you changed it and why)
- Verdict: confirmed | likely | not confirmed | refuted
- Where: <path:line>
- Reached by: <who, which request>
- What happens: <two or three sentences>
- Evidence: <the lines you read, quoted and trimmed>
- Re-check: <what you read to try to refute it, and what you found>
- Suggested fix: <one or two sentences>
```

Severity guide: Critical, an unauthenticated caller gets code execution, another user's session, or bulk data. High,
an anonymous write or read of private data, or a low-privilege user reaching another organization's data or a
privileged action. Medium, needs a signed-in victim's click, an administrator's mistake, or leaks limited data. Low,
hardening. Info, worth writing down.

"confirmed" means you read the code path end to end and found no guard. "likely" means the cited lines say so but a
part of the path was not read. Say which part.

## Your final reply

At most 20 lines: the map file's size before and after, how many A items you wrote, changed or refused, how many B
corrections you made, the C verdicts as counts, and one line for each item you refuted or downgraded. Do not paste
the map text or the findings.
