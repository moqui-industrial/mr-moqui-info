# Brief for a map writer, second round (read this first)

Repository: `<mr-moqui>` (MR Moqui, a Rust rebuild of the Moqui framework; crates in
`crates/`, components in `runtime/components/{base,addon,dev}`). A security review is bringing the attack surface map
up to date. The map is `docs/security/Attack-Surface.md` (the index) and one `docs/security/Attack-Surface-<Area>.md`
file for each area. In the first round a reviewer read one slice of the code and wrote a report with lists A (what
the map lacks, as draft text with quoted evidence), B (what in the map is stale or wrong), C (suspected weaknesses),
D (not settled) and E (notes for other slices). For your area the report was never applied. You write it into the map
file.

## Budget: small on purpose

- **About 45 tool calls and no more than 55.** Count as you go.
- **No sub-agents, no forks, no helpers of any kind.**
- Read the report's A, B and D lists and your map file first (use `grep -n '^## \|^### '` on each to find the parts,
  then Read with offset and limit; lines can be very long). Then edit, a section at a time, so a stop leaves the file
  correct.
- The reviewer quoted the code for each item. Trust an item whose quote is specific and plainly supports it. Read the
  code yourself only where an item is vague, where its quote does not show what it claims, or where it contradicts
  the map and you cannot tell which is right. Spend at most ten tool calls on such checks.
- The weaknesses' verdicts are not your job in this round: do not check or rate the C list.

## Hard rules

- You edit exactly one repository file: the map file named in your prompt. No other file, no git command that
  changes anything, no `cargo`, no `./moq`, no tests, no server.
- `grep` here is ugrep; patterns such as `.\{0,120\}` on files with very long lines fail. Use `grep -n -F`, or
  `awk 'index($0,"text"){print NR": "substr($0,index($0,"text")-80,300)}'`.

## What to do with each list

- **A.** Write each item into the map file in the section it belongs to (make a `##` or `###` section when none
  fits; a route goes in a table row where the file has such a table, a service family in a paragraph or a short
  bullet list). The reviewer's draft is a start; the words are yours to fix to the style below. An item that plainly
  belongs in another map file is left out: name it in your final reply.
- **B.** Change the stale or wrong sentence, as small a change as states the truth.
- **C.** A weakness does not go into the map as a weakness. Where one rests on a plain fact about what is reachable
  (for example "this transition has no `method`, so it runs on a GET", "this service checks no ownership", "the port
  binds every address by default"), state that fact in the map, neutrally, where it belongs, if the map does not have
  it yet. Skip the rest.
- **D.** Add each to `## Open questions` at the end of the file (create it with the line "These are gaps in this
  pass. A line that was read is stated above and is not repeated here." if the file has none), worded as "was not
  read" or "was not traced". Remove an existing open question the report answers, and put the answer where it
  belongs.
- **E.** Ignore.

## The map's style

- It records what can be reached: the path or port, whether it is on by default and the conf property or cargo
  feature that turns it on, how a caller is authenticated, what authorizes them, what untrusted input it takes, and
  the limits (sizes, rates, timeouts).
- One checked fact per sentence. Short plain sentences, present tense, common words. No praise, no "should", no
  speculation, no dates, no status words ("new", "now", "recently"), no review vocabulary ("finding", "the
  reviewer", "the report").
- Exact names in backticks: paths, properties, services (`org.moqui.x.YServices.verb#Noun`), permissions, files
  (`crates/moqui-host/src/http.rs`). Line numbers only where they help find a thing in a long file.
- Text already in the file that is right stays as it is: do not reword for taste, do not reorder existing sections,
  do not delete a true statement. Where old text and a new fact overlap, change the old sentence rather than adding a
  second that says nearly the same.
- Do not restate what another map file holds; link to it. The files are `Attack-Surface-<name>.md` for Web, Routes,
  Admin, Tools, AI, Git, Mail, Files, SSH, Comms, Cluster-Edge, Clients, Data, Outbound, Process, Scripts, Dev,
  Apps-BOSS and Apps-PASS. These anchors exist and are the ones to link for shared rules:
  `Attack-Surface-Web.md#csrf` (the session token is checked on POST, PUT, PATCH and DELETE only; a transition with
  actions and no `method` runs on a GET with no query string; a `read-only` transition also takes URL parameters),
  `Attack-Surface-Web.md#services-and-allow-remote`, `Attack-Surface-Web.md#login-lockout-and-passwords`,
  `Attack-Surface-Data.md#entity-authorization-and-row-filters`, `Attack-Surface-Outbound.md#the-internal-address-guard`,
  `Attack-Surface-Scripts.md#who-can-author-code-that-runs`.
- Nothing reads a service's `allow-remote` attribute. Where your file says a service is `allow-remote="false"` as if
  that kept it unreachable, change the sentence so the attribute is not the control: say what does reach the
  service if the report or the surrounding text tells you, else drop the attribute from the sentence and link
  `Attack-Surface-Web.md#services-and-allow-remote` once in the section.
- Keep the file under 100 KB. If the report would take it past that, write the most exposed surfaces in full
  (anonymous and internet-facing first, then any signed-in user, then privileged) and summarize the rest by family.
- Keep lines as the file has them (long single-line paragraphs and table rows are the file's convention).

## Your final reply

At most 12 lines: the map file's size before and after, how many tool calls you used, how many A items you wrote and
B corrections you made, any item you left out and why, and any item you found wrong when you checked it.
