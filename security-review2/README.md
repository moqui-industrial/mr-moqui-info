# Security review, round 2: evidence

Reports, scripts and tables of the scripted runs of
[plans/Security-Review2.md](https://github.com/moqui/mr-moqui/blob/master/plans/Security-Review2.md) in mr-moqui. That
document has the findings, their ids, severity and state. A report here is what its run saw on its day: a **lead with a
judgment note, not a verdict**, and some leads were closed as mistaken or accepted when read again (the plan's register
and its "Closed leads" say which).

| Run | Read | What it holds |
| --- | --- | --- |
| [2026-12-20-rc2-chunk1](2026-12-20-rc2-chunk1/index.md) | tag `v0.1.0-rc2` | Advisories (Cargo, npm, Gradle's declared list), the webroot libraries, pipelines and deploy defaults, the GPL helper, localized text, secrets in history, the check-first specs, the proofs and the threat model's named code. Found `kill -KILL -<pgid>` becoming `kill(-1)` |
| [2026-12-20-master-chunk2](2026-12-20-master-chunk2/index.md) | master of that day | The kill fix, every entry point as a table, what the demo's John Doe reaches, a request corpus, the proofs from another address, custom search rules. [chunk2-proposal.md](2026-12-20-master-chunk2/chunk2-proposal.md) is what the run was asked to do |
| [2026-12-21-master-chunk3](2026-12-21-master-chunk3/index.md) | master of that day | Native code and `unsafe`, limits, round 1's fixes read again and searched for variants, the community Semgrep rules, notes on proof tests |
| [2026-12-22-anonymous-surface](2026-12-22-anonymous-surface/index.md) | master of that day | A reading, not a scripted run: what a caller with no sign-in can reach, by component and then again by an attacker's route, in four waves. Every High, Medium and Low finding of the readers is fixed; some Info ones are open |
| [2026-12-23-untrusted-signed-in](2026-12-23-untrusted-signed-in/index.md) | master of that day, in six waves | A reading: what untrusted content and a signed-in user reach, by unit, and some units again by an attacker's route. What was read and how far, the lists' scripts and the counts. The reports are kept privately until their open Low findings are fixed |

Each `index.md` has the pinned commits, the tools with their versions, the commands and what did not run. The runs were
made in cloud containers by an AI reviewer (Claude), from the plan, with the project owner's approval of each chunk.

## About the copies

- Copied on 2026-12-22. The one change is to local paths: a home directory is `~` and the work directory `<work>`.
- The reports say "unreleased security information: keep inside the project". The owner decided on 2026-12-22 to record
  all of it openly, as SECURITY.md says for before 0.1.0.
- `../plan.md` and `../../setup-notes.md`, which the reports name, were the session's own notes and are not here. The plan
  they follow is Security-Review2.
- Left out, as bulk that a script here or a command in an index makes again: the SARIF files, `lint-screens-report.txt`,
  `proofs.json` and `run.log` of each proof run (its `proofs.md` is here), the kill trace, `rows.json`, `scan2.json` and
  `s15.json` of the history pass, the raw list of unbounded reads, and the list of security-related messages.
- Left out because they hold people's email addresses: the release audit's report (`./moq release-audit`) and gitleaks's
  JSON (its result is in `secrets/secrets.md`).
