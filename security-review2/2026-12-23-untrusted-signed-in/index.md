# What a signed-in user and untrusted content reach

The reading units of [Security-Review2](https://github.com/moqui/mr-moqui/blob/master/plans/Security-Review2.md) (groups A, B, C10 and
D, the changed files on no unit's list, and our forks of dependencies) with passes P3, P8 and P9. The question to each reader: what
can the author of a file, page, message, radio frame or answer, or a signed-in user with a given role, do that they should not? By AI
readers (Claude) for the project's owner, on 2026-12-23; the changes that followed were made and reviewed on 2026-12-23 and 24. **By
reading only**: the readers built, ran and sent nothing.

This folder has what was read and how, not what was found. The register in Security-Review2 has the findings that are fixed, each with
its id, severity and state, and the open Low ones as counts by area. It wins where the two differ.

## What is here

- `coverage.csv`: a row for each unit and entry, with its component and how far it was read: `whole` (to its end), `traced` (followed
  from its caller or its input to the check that decides it), `sampled` (opened or listed and not followed) or `not read`. An entry is
  a file, a screen's transition (`file #transition`), a command or export of the apps (`file name`), a REST method (`path method`), a
  component of the Android manifest, or, in P3, an entity that holds or names a credential. An entry that several readers held has its
  deepest reading, and it is there once for each unit that listed it.
- `scripts/`: what made the readers' lists. `snapshot.sh` clones the tree that a wave reads; `lists.py` and `split.py` make the lists of
  waves 1 to 4 and of the seal and vault; `credentials.py` those of P3; `unread.py` and `units6.py` those of wave 6, from what no list
  had named; `coverage.py` compares a reader's table with its list, and `left.py` finds what was only sampled or not reached, for the
  readers after. `lists.py` runs `screens.py` and `other_entries.py`, which it expects beside it: they are in
  [the anonymous surface's scripts](../2026-12-22-anonymous-surface/scripts/). The last lines of `units6.py`, which wrote a list of
  findings for the readers, are left out.
- **Not here:** the reports of the readers, checkers and reviewers. They describe Low findings that are open, so they are kept
  privately until those are fixed.

## The commits read

Each wave read clones of its own, all of 2026-12-23. The letters are those of the register's Coverage table.

| Wave | | mr-moqui | mr-mantle | mr-boss | mr-marble | mr-pass |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | a | `27a4089c3bdd` | `6edb171dcef5` | `70eeb8c7b059` | `9d0246187c78` | `984a098bd773` |
| 2, 3 | b | `260eca3d8c50` | `6edb171dcef5` | `70eeb8c7b059` | `9d0246187c78` | `984a098bd773` |
| 4 | c | `6c54af9aea50` | `f5785bd6bd6c` | `f4f2d655f713` | `9d0246187c78` | `f0267f87f989` |
| 5 | d | `30d05ccbce63` | `0f3fe6213f11` | `3f6ad4d5e653` | `fba471d9f3b8` | `f0267f87f989` |
| 6 | e | `83d497229878` | `3f62e488b371` | `36bfc18f77fc` | `0c3f4c9cb4ea` | `e1c819149d59` |

mr-l10n was at `9c6a9f02e8dd` and mr-gpl-helper at `e1082598ea1c` in all of them. Later waves read the code with the fixes that were in
by then.

## The units

| Unit | Wave | What | Whole | Traced | Sampled | Not read |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| A20, A21 | 1, 6 | Local models: files, helper, runtime, the model API, our Candle fork | 332 | 15 | 32 | 98 |
| A22, E6 | 1 | Media and audio, and the GPL helper's media half | 50 | | | |
| A23, E6 | 1 | Mesh radios, and the GPL helper's radio half | 56 | 1 | 4 | |
| A24 | 6 | Bridges, XMPP between servers, calls and SIP | 58 | 57 | | |
| A25 | 4 | MCP, A2A and the gateway | 44 | 31 | 11 | |
| A26 | 4 | Agent Code | 28 | 1 | | |
| A27 | 1 | The presenter and the browser worker | 30 | 1 | 1 | |
| A28 | 6 | Listeners, links between servers, load shedding, the script host | 39 | 86 | | |
| A29 | 3, 4 | The seal, the vault, managed instances | 138 | | 1 | |
| B18 | 1 | The desktop app's web tabs and vault fill | 103 | 24 | 24 | |
| B19, B20 | 1, 4 | The phone and desktop apps | 264 | 75 | 115 | |
| B21 | 2 | Workbooks and co-editing | 37 | 1 | 3 | |
| B22 | 4 | Configuration, install, upgrade, administration | 90 | 8 | | |
| B23 | 4 | Maps and location sharing | 66 | 9 | 2 | |
| B24 | 4 | The terminal | 36 | 42 | 3 | |
| B25 | 4 | Dev AIDE and Dev HEMP | 172 | 26 | 9 | |
| B26 | 4 | The framework's services and screens | 424 | 141 | 241 | |
| B27 | 4 | Agents and models | 111 | 11 | 2 | |
| C10 | 3 | The forum and Smithy for signed-in users | 190 | 84 | 14 | |
| D16 | 2 | Marble | 358 | 1,742 | 432 | |
| D17 | 3 | Mantle's services | 465 | 173 | 23 | |
| D18 | 3 | BOSS | 153 | 1,153 | 327 | |
| D19 | 2, 3 | Access rules across Mantle, BOSS and Marble | 384 | 353 | 26 | |
| D20 | 2 | Mantle's REST root | 22 | 408 | | |
| Changed, framework | 6 | Files changed since round 1 on no unit's list | 271 | 485 | 48 | |
| Changed, applications | 6 | The same in Mantle, BOSS, Marble and PASS | 166 | 181 | 112 | |
| E1 | 6 | Our forks of quickjs-oxide, IronCalc, stun-proto, rust-mysql-simple and yrs, against their upstreams | 133 | 42 | | 88 |
| E3, E4 | 6 | Release scripts, containers, units, conf | 45 | 41 | 2 | |
| P3 | 5 | Stored credentials, from their making to their end | 165 | 75 | 14 | 2 |
| **All rows** | | | **4,430** | **5,266** | **1,446** | **188** |

The register counts D20 and E1 a little otherwise: an entry with no place of its own, or read at two commits, is not a row of its own
here.

P9, the second reading, has no rows of this kind: five readers started from a person and what they want, not from a list. Three took
untrusted content (a file from a stranger; a page or a radio nearby; another app or program on the device), two took Marble (what a
person can change; what a person can see). They followed 169 paths to a sound end.

## How it was done

1. **Lists.** A script gave each reader its files and entry points, with their lines: for a new or never-read area all of them, for the
   others what had changed since round 1. Where a first reader could not finish a unit, what was left went to another one.
2. **First reading.** 94 readers, each with one list and one brief. They accounted for every entry of the list, looked for the guard
   that would make a finding nothing before writing it, and were told that none is a good answer. They wrote down no request, input or
   steps that reproduce a fault.
3. **Check (P8).** In 22 checks, a checker who had not written the findings got only the claim and its place, not the report, and tried
   to refute it from the code: does it hold, who reaches it, how bad is it, and what must a fix leave working. The High ones went
   first. Most findings above Info were checked so, and others by the reviewer of the fix. A few were refuted, and one could not be
   settled by reading.
4. **Second reading (P9).** The five readers above were not shown the first reports.
5. **Changes.** Each was made by a writer and read by a reviewer who had not written it before it was merged; corrections were read
   again. There are about a hundred such reviews.

## Counts

As of 2026-12-24, those of the register:

| Severity | Fixed or accepted | Open |
| --- | ---: | ---: |
| High | 15 | 0 |
| Medium | 112 | 0 |
| Low | 55, of which 3 accepted | 171 |
| Info | | 122 |

The open Low ones by area, as the register has them:

| ADM | AI | BAP | BOS | CLI | CLU | COM | DAT | DEV | FIL | GIT | MAR | OUT | PSF | PSS | SCR | SUP | TLS |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 5 | 19 | 20 | 18 | 23 | 7 | 14 | 20 | 10 | 9 | 3 | 5 | 4 | 3 | 1 | 1 | 2 | 7 |

The register's list of this reading is not complete yet: some rows are added later, and its counts change with them.

## What was not read, or only sampled

- **Sampled most:** in Marble the pages of assets, accounting reports, manufacturing and shipments; in BOSS many screens of People, and
  the settings and report pages of Accounting, Warehouse and Purchasing; in the framework the screens under Llm, the pages of Tools, and
  the shell's style sheets and libraries. They were followed to the services that they call; what the pages show was not read line by
  line.
- **Not read:** 98 files of the Candle fork and 88 of the other forks, most of them tests, benchmarks, examples, GPU kernels and
  manifests; two entities of P3; `ring` and the build scripts of dependencies; the MySQL driver's `transmute` of a lifetime.
- **Read once:** all but the units that P9 took again: A22, A23, A27, B18 to B20, B23's files and D16.
- **Read by change only:** what was merged on December 23 and 24 beside the fixes.
- **Not begun:** P7, whether several small findings together make a larger one; and the final pin, at which every entry of the register
  is read again at the release's commits.

## What was not tested

Nothing was run in the reading, so times, amounts and races are judged from the text. A fix of a High finding has, by rule, no test that
names what it closed; the ordinary specs of the same pages and services run. What depends on a device, a browser, a radio, a GPU, another
server or a real provider is for a person to try: [Security-Review2, Untested
changes](https://github.com/moqui/mr-moqui/blob/master/plans/Security-Review2.md#untested-changes) and
[Testing-Needed](https://github.com/moqui/mr-moqui/blob/master/plans/Testing-Needed.md).
