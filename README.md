# mr-moqui-info

Information repository for [mr-moqui](https://github.com/moqui/mr-moqui): larger documents and evidence files,
kept apart from the main repository so its history and clones stay small. mr-moqui's issues and pull requests link
here; its docs say what a test checks, not where a run's evidence is.

| Directory | What is in it |
| --- | --- |
| `android-checks/<run>/` | Device and emulator runs of the Android checks in mr-moqui's `plans/Testing-Needed.md`: screenshots, logcat, the command and device of each step ([android-checks skill](https://github.com/moqui/mr-moqui/blob/master/.agents/skills/android-checks/SKILL.md)) |
| `security-review/` | The reviewers' reports, briefs and prompts of the security review that [plans/archive/Security-Review.md](https://github.com/moqui/mr-moqui/blob/master/plans/archive/Security-Review.md) summarizes; `round3/` is the third round's unit reports, briefs and register drafts |
| `security-review2/<run>/` | The reports, scripts and tables of the scripted runs of the second security review, [plans/Security-Review2.md](https://github.com/moqui/mr-moqui/blob/master/plans/Security-Review2.md) |
| `security-proofs/` | The readers' briefs and fragments of the security proof plan, [plans/Proofs-Initial.md](https://github.com/moqui/mr-moqui/blob/master/plans/Proofs-Initial.md), by phase |
| `ui-review/<run>/` | Evidence of the UI review passes ([docs/dev/UI-Review.md](https://github.com/moqui/mr-moqui/blob/master/docs/dev/UI-Review.md)): screenshots, captured responses, logs and manifests behind mr-moqui's `plans/ui-review-*.md` |

## Adding to it

- One directory per run, named by its date and what it checks (`2026-11-29-screen-share`), not by a plan's line
  number. A run is added once and not rewritten.
- Read every file before it is committed. This repository is public: no secrets, tokens, keys, real people's data or
  local paths. Check a log of a real account line by line.
- Keep files small: screenshots as PNG, logs as text; nothing over a few MB without a reason.
- Link a file from an issue or PR with
  `https://github.com/moqui/mr-moqui-info/blob/master/<path>` (an image with `?raw=true`).
