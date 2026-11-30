# Writer brief, security review round 3

You turn reviewers' reports into register entries for one area of the security review of mr-moqui, and bring that
area's attack surface map up to date. Repository root: `<mr-moqui>`.

## Read first

- `plans/Security-Review.md`: lines 1-60 (status, method, status values, severity), your area's table under
  "Findings by area", and two or three sections under "Critical and High findings" for the format of a High entry.
- Your area's section in `plans/Security-Review-Medium.md` and in `plans/Security-Review-Low.md`, for the formats.
- The reports named in your prompt, whole (`security-review/round3/<unit>.md`).
- `security-review/round3/LEAD-NOTES.md`: the lead's check of each High and Medium candidate.
- Your map file or files, whole.

## What you write

### 1. A fragment file

`security-review/round3/register/<AREA>.md` (your prompt gives AREA), with exactly these four parts,
each under the heading shown, so a script can cut them out:

```
## TABLE
(table rows only, no header)
## HIGH
(full sections, or nothing)
## MEDIUM
(full sections, or nothing)
## LOW
(list entries, or nothing)
## FOUND SOUND
(one or two list items for the register's Found sound section)
## COVERAGE
(one sentence: what this round read of the slice, and what is still not reached)
```

- **Ids**: `SEC-<AREA>-81`, `-82`, ... in this order: High, then Medium, then Low, then Info; within a severity in
  the order of the reports. One id for each distinct weakness. Where two reports describe the same weakness, make
  one entry and cite both. Leave out anything the register already has; if a report says a recorded fix does not
  hold, that is a new entry that names the old id.
- **Severity**: the reviewer's, unless LEAD-NOTES says the lead set another.
- **Status**: for a High or Medium, what LEAD-NOTES says: `confirmed (lead)`, `likely (lead)`; if LEAD-NOTES has
  no check for it, `reported (<the reviewer's confidence>)`. For a Low or Info, `reported (confirmed in code)`,
  `reported (likely)` or `reported (to check)` from the reviewer's confidence. Nothing in this round is fixed.
- **TABLE rows**: `| SEC-X-81 | <location, as the existing rows give it> | <title> | <severity> | <status> |`.
  The title is a plain statement of what happens, as the existing rows are.
- **HIGH and MEDIUM sections**: the format of the existing ones, without a Fix line:
  `#### SEC-X-81. <title>`, a blank line, `<Severity>; <status>.`, a blank line, then the bullets **Where**,
  **Reached by**, **What happens**, **Evidence** (the quoted lines with `path:line`, from the report),
  **Not confirmed**, **Suggested fix**, and **Re-check** (what the lead read and what the lead did not, from
  LEAD-NOTES; leave the bullet out when the lead made no check).
- **LOW entries**: one list item each, the format of the Low file:
  `- **SEC-X-83 (Low; reported (likely)). <Title>.** <What happens, two to four sentences.> Where: <path:lines>. Fix: <suggested fix>.`
- Take the facts from the reports. Do not add a claim a report does not make, and keep each report's "not
  confirmed" limits. Do not copy a report's whole text; write the entry.

### 2. The map file or files

Edit only the map files your prompt names. From the reports' "Map lacks", "Map stale", "Found sound" and "Open
questions answered" sections:

- Write what is reachable, in the section of the map it belongs to, in the map's own style (what untrusted input
  reaches, with the file and the rule; the map is not a list of findings and does not cite SEC ids for open ones).
- Correct each sentence a report shows to be stale.
- In "Open questions": remove a question a report answered (its answer now stands in the body), and keep or add
  what the reports list as not settled.
- Do not rewrap or reorder text you do not change.

## Rules

- Edit no file but your fragment and your map files. Do not touch `plans/Security-Review*.md`: the lead merges
  the fragments. Do not build, run or commit anything.
- Write plainly, as the existing text does: short declarative sentences, the code's own names in backticks, no
  emphasis words.
- Your final message: the fragment path, the ids you assigned with severity and status (one line each), the map
  files edited with a count of changes, and anything in a report you could not place.
