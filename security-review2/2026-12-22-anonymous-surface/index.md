# The anonymous surface, read twice

The reading of pass P1 of [Security-Review2](https://github.com/moqui/mr-moqui/blob/master/plans/Security-Review2.md): what a
caller who has not signed in, or who holds only a token or a link, can reach on every port. By AI readers (Claude) for the
project's owner, from 2026-12-22, in three waves and a fourth for
what they had only sampled. **By reading only**: the readers built, ran and sent nothing.

| Wave | Readers | State |
| --- | --- | --- |
| 1, first reading by component | F1 HTTP front, F2 sign-in, F3 webroot and token routes, F4 MCP and agents, F5 PASS Shop, F6 PASS Forum, F7 PASS Smithy, F8 PASS accounts and authority | done 2026-12-22, here |
| 2, first reading by component | F9 model serving, F10 listeners and LAN, F11 bridges, F12 XMPP, F13 mail, SSH, DAV and CI, F14 calls, F15 cluster, edge and management | done 2026-12-22, here |
| 3, second reading by an attacker's route | S1 to S9, who were not shown the first reports | done 2026-12-22, here |
| 4, the 95 entries only sampled | R1 (95) and R2 (the 26 sampled in both readings), who were not shown the others' reports | done 2026-12-23, here |

## What is here

- `first/`, `second/` and `third/`: each reader's report and its table, a row for each entry with how far it was read and the checks seen.
  Some passages of S1 and S2, and the cells about them, are left out here.
- `checklist/checklist.csv`: the 590 entries with their first and second reader; `commits.txt`: the commits read.
  `third-R1.csv`, `third-R2.csv` and `third-commits.txt`: the same for wave 4.
- `briefs/`: what the readers were told; `common-wave1.md` is the first wave's, `common.md` the one after it, which asks for
  no request or steps to be written out. `scripts/`: what makes the checklist. The tables of all screens, transitions and
  other entries, which the scripts make again, are left out as bulk.

## Wave 1

Entries: 548 of the 590; 252 read whole, 233 traced, 63 only sampled (34 in Forum, 28 in Smithy, 1 in agents), none missing.

| Severity | Findings | State |
| --- | ---: | --- |
| Critical | 1 (F2-1) | fixed 2026-12-22, mr-moqui `3581455ac`, untested |
| High | 1 (F3-1, which its reader rated Medium) | fixed in the same commit, untested |
| Medium | 9 (F1-1, F1-2, F3-2, F4-1, F6-1, F6-2, F7-1, F7-2, F8-1) | fixed 2026-12-22; the lead read the cited code again and agreed. The cost named in F6-2, F7-2 and F8-1 was not measured |
| Low | 19 | open; most are the reader's word alone |
| Info | 6 | open |

## Wave 2

Entries: the other 42; 12 read whole, 29 traced, 1 only sampled, none missing.

| Severity | Findings | State |
| --- | ---: | --- |
| Critical, High | 0 | |
| Medium | 14 (F10-1, F11-1 to F11-3, F12-1 to F12-4, F13-1 to F13-3, F14-1, F14-2, F15-1) | fixed 2026-12-22, F14-1 only bounded; the lead read the cited code again and agreed. The cost named in F10-1, F11-3, F12-3, F12-4, F13-3, F14-1, F14-2 and F15-1 was not measured |
| Low | 26 | open; most are the reader's word alone |
| Info | 10 | open |

Four were found by two readers and count once: F11-4 as F12-1, F11-5 as F12-7, F11-6 as F12-9, F14-7 as F12-11.

## Wave 3

Entries: all 590 a second time, by other readers and from the request inward; 161 read whole, 372 traced, 57 only sampled, none
missing. With wave 1's and 2's sampled ones, 95 entries were only sampled in at least one of their two readings: wave 4 read them
again.

The severities are the readers' own; several findings are the same as one of the first reading, and the register joins them.

| Severity | Findings here | State |
| --- | ---: | --- |
| High | 1 (S4-1) | fixed 2026-12-22, untested |
| Medium | 11 | fixed 2026-12-22; the lead read the cited code again and agreed. Costs were not measured |
| Low | 37 | S1-3, S5's E029-2 and E038-1, and S7-4 count as Medium in the register, with S9-3's shared part: fixed, E038-1 only bounded. The others are open; most are the reader's word alone |
| Info | 9 | open |

## Wave 4

Entries: the 95, all traced by R1, and the 26 of them that both readings had only sampled traced by R2 too. Each of the 590 now has
two readings that read it whole or traced it. The readers read the commits of 2026-12-23, after the fixes of the first three waves.
The brief was `common.md` and `second.md`, with the closed leads in `closed-leads.md`.

| Severity | Findings here | State |
| --- | ---: | --- |
| Critical, High, Medium | 0 | |
| Low | 4 (R1-1, R1-2, R2-1, R2-2) | fixed 2026-12-23; the lead read the cited code of the last three again and agreed. R1-1 is a second place of S7-3, and R2-1 raises F15-4 from Info |
| Info | 3 (R1-3, R1-4, R2-3) | R1-3 (the same as S9-7) and R2-3 fixed 2026-12-23; R1-4 open |

The Low findings of the first three waves were fixed on 2026-12-23 too, so where their tables above say open for a Low, the register's
state holds.

A report is what its reader saw at the pinned commits: a **lead, not a verdict**. The register in Security-Review2 has each
finding's id, severity and state, and wins where the two differ. `BASE` in the briefs is the folder the readers worked in. Each
report names its path abbreviations at its start.
