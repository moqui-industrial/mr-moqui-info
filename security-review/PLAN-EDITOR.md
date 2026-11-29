# Brief for a plan editor (read this first)

Repository: `<mr-moqui>`. Two plan documents, `plans/Sealed-Secrets.md` and
`plans/Vault-Instances.md`, describe security work that is not built yet. A reviewer checked both against the code and
against each other and wrote `slice-20.md` (in this directory): section 1 the claims checked, section 2 the secret and
key inventory, section 3 the sign-in paths, section 4 where plaintext leaves the entity facade, section 5 the design
review (D1 to D22), section 6 the proposed edits (E-SS-1 to E-SS-25, E-VI-1 to E-VI-16). You apply that review to one
of the two documents. The owner asked for updates to these documents only: nothing is built, no other file changes.

## Hard rules

- You edit exactly one repository file: the plan named in your prompt. No other file, no git command that changes
  anything, no `cargo`, no `./moq`, no tests.
- Read your plan whole, then the other plan whole (they cite each other; you do not edit the other), then `slice-20.md`
  whole.
- A statement about the code as it is ("what is there now", a file and line, a count, a list of properties or paths)
  goes into the plan only after you have read the code that proves it. The review marks some rows "(sub-pass)": those
  were read by a helper and need your own check most. Where the review and the code disagree, the code wins, and you
  say so in your reply.
- `grep` here is ugrep; use `grep -n -F` for literals.

## What to change

1. **Facts.** Correct every "what is there now" row, list, count and "about line N" the review found stale or
   incomplete (section 1, section 2, section 6's fact edits), after checking each. Keep "about line N" style. Links to
   the map now point at `../docs/security/Attack-Surface-Data.md` for the threat model and field encryption (already
   repointed in part: check each link resolves to an existing heading). Add what the plan does not know exists in the
   code and needs (section 5, D22), in the section that owns it.
2. **Design gaps that have one sound fix.** Where the design as written does not hold, cannot be built, or
   contradicts itself or the other plan, and the review's fix refines the design without undoing a recorded decision,
   change the design text in place and keep it short. Add a row to the plan's Decisions table for each such change
   ("Question | Choice | Why"), with the why in one or two sentences, so the change is visible. Update the phase table
   (work and tests) where a phase's content changes.
3. **Points that are the owner's to decide.** Where the fix would undo or materially change a recorded decision (a
   Decisions row, or text the plan marks as the user's answer), or where the review gives alternatives with real
   trade-offs, do not change the design. Add the point to a new section just before "Not in scope", titled
   `## Open points from the security review`, as a table: `Point | What the review found | Options`, one row each,
   with the section it concerns. The decided design stays as written, with at most a pointer to the open point.
   These are open points, not in-place edits: the canonical form of a username (PRECIS `UsernameCaseMapped` against
   NFKC with case fold); a key for each entity and field against one field key; serving vault screens from their own
   origin; splitting the organization recovery key k of n and whether recovery is on by default for a personal
   shared-key vault; HPKE beside the existing age recipient wraps (`crates/moqui-lib/src/age.rs`) or one construction;
   whether machine access waits for Sealed-Secrets S1; what happens to `SamlFlow`'s encrypted fields while SAML is
   refused. Use your judgment for others of the same kind.
4. **Limits.** A limit the design cannot remove (what a database writer, a single recovery holder, a compromised
   manager or a removed member can still do) is stated where the plan states its limits.
5. **Status line.** The first paragraph's status keeps "plan; nothing built" and gains one sentence: reviewed
   2026-11-15 against the code in the security review, with what changed in a clause (facts of §2 corrected; which
   design sections changed; the open points section).

## Style

- The plans' own style: short plain sentences, present tense for the design ("A lease is signed"), tables where the
  plan has tables, bullets with a bold lead where the plan has them. No "should", no "the review found" inside design
  text (that belongs only in the Open points table and the Decisions "Why"). No dates except the status line and a
  Decisions row's why.
- Keep section numbers and headings stable: other documents link to them. Add subsections at the end of a section, not
  in the middle. Do not renumber.
- Change as little text as states the corrected design. Do not reword what is right. Do not shorten the document by
  dropping content.
- Lines wrap at 120 columns in prose, as the plan has them; table rows stay on one line.
- Do not write anything into the plan that claims a thing is built.

## Your final reply

At most 25 lines: counts of fact corrections, in-place design changes (list them by section in a few words each), open
points (list them), anything in the review you refused because the code or the plan says otherwise, and anything you
could not place.
