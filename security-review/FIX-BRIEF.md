# Brief: fixing a group of Medium security findings

You are one of several agents fixing the Medium findings of the security review in
`plans/Security-Review-Medium.md` (full text of each finding: where, how reached, what happens, evidence, suggested
fix). Low findings folded into your group are in `plans/Security-Review-Low.md` (short form; the reviewers' full
evidence is in `plans/security-review-evidence/slice-*.md`). Your prompt names your group, its findings, and where
you work. Paths below that start with `plans/security-review-evidence/` are always in the MAIN tree,
`<mr-moqui>/plans/security-review-evidence/` (git-ignored), even if you work in a worktree.

## Before you start
- Read `AGENTS.md` and follow it (READMEs on your paths, `docs/dev/Practices-Rust.md` for Rust,
  `docs/dev/Practices-App-Dev.md` for entities/services/screens, `.agents/skills/building/SKILL.md`,
  `.agents/skills/testing/SKILL.md`, the `docs/dev/JS-*.md` references before assuming a script API exists).
- Look at how the High and the first Medium fixes were done: `git show 65c92a57a`, `git show 7c4f19833`,
  `git show dbedc701c` (a focused change, a regression test, a commit message that says what is now refused).

## For each finding
1. Re-read the cited code. Most findings are "reported": nobody checked them a second time, and line numbers have
   shifted. Look for a guard the reviewer may have missed. If the finding does not hold, record it as refuted, with
   the reason and the lines, and move on.
2. Fix it, the way its "Suggested fix" says unless the code shows a better place for it. Prefer one rule in a shared
   place over many local patches when several findings share a mechanism. Keep the change small and in the style of
   the code around it; no unrelated refactoring.
3. Add a regression test that would have caught it: a Rust unit test, or a rule spec in the component's `test/`
   (one holder and one non-holder, one refusal; see the testing skill). No screen sweeps, no walks. The user allows
   raising a component's `test/budget` for reasonable additional regression tests from these fixes (reviewed at the
   end): raise it only by what the new tests need, and record in your notes which budget, from what to what, and why.
   The 15-second limit for a single spec still applies. Acceptance tests are not run and not added.
4. Commit on your branch (or, in a component repo, in that repo), one commit per finding or per shared fix. Message:
   a first line saying what is now refused or changed (as `65c92a57a`: "A GET of a transition that changes data ... is
   refused when another site started it"), a body that names the SEC ids and says why and how, and the line
   `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.

## Deferring
Defer, with a note, a fix that needs a design beyond the finding's suggestion, changes behavior for users in a way
the finding does not name, or needs files another group owns (the groups are listed at the end). Do not guess at a
product decision: write the question in your notes.

## Your notes file (keep it current as you go, so a stop loses nothing)
`plans/security-review-evidence/fixes-<GROUP>.md`, one section per finding:
- **Status:** fixed / refuted / deferred / partly fixed, and the commit hash.
- **Fix:** one or two sentences in the style of the existing **Fix:** lines of `plans/Security-Review-Medium.md`
  (what is refused now, the function names, the test names), ready to paste.
- **Map:** what the area's map file in `docs/security/Attack-Surface-*.md` should now say, if anything.
- **Test:** the test, and that it failed before the fix (state how you checked) and passes after.
Do NOT edit `plans/Security-Review*.md` or `docs/security/*`: the lead does that after merging all groups.

## Building and testing
- Build only when `.rs` files changed; `CARGO_BUILD_JOBS=4` (or `-j 4`). In a worktree you have your own `target/`;
  never point at the main tree's `target/` (see memory: no shared target across worktrees).
- While working: the specs and Rust tests of what you touched (`./moq test <component> --spec ...`,
  `cargo test -p <crate> <filter>`; `--nobuild` when no `.rs` changed). Before handing back: `./moq test-framework`
  once for framework work, `./moq test-apps` for application work. Report failures as they are; if one is not yours
  (it fails on master too), say so.
- Do not run `./moq test-all`, `./moq accept*`, or `cargo fmt` on whole crates (the tree is not rustfmt-clean;
  format only new files).
- Another Moqui server holds ports 8080/8443/2222 on this machine; never stop it. If you start a server use 8091/2232.
- Embedded Postgres needs its socket path under 108 bytes (`<runtime>/db/embedded/.s.PGSQL.5432`). If a worktree
  path is too deep, say so in your notes and use the workaround in
  `<agent-memory>/embedded-pg-socket-path-length.md`.
- Tests that spawn `git` disable askpass, credential helpers and global config: use the `git_in` helper pattern of
  `crates/moqui-core/src/resource/git/server/tests.rs`.
- A full `./moq test` uses one database for all specs; a failure seen only in a full run may come from another
  spec's leftovers (memory: moqui-test-spec-interference).

## Code rules worth repeating
- Service failures are recorded through the message facade and returned, as in Java (`ec.message.addError`, the Rust
  equivalents), not as a Rust `Err` that aborts the caller; see memory `service-errors-in-message-facade.md`.
- Failure tolerance: in a loop over independent items, log an error naming the item and go on; stay strict only where
  it protects security or data.
- When you add a script host member, add it to the `docs/dev/JS-*.md` reference and to
  `crates/moqui-devkit/src/typegen/moqui-host.d.ts`.

## Limits
- Do not spawn subagents or helpers of your own.
- Work only on your group's findings. If you find a new weakness, write it in your notes under "New", do not fix it.
- When you are done, end with a short report: per finding its status and commit, the test results, and anything the
  lead must decide or merge carefully.

## The groups (who owns what)
- G1 sign-in gate and lockout (`user/login.rs`, `UserServices.xml` password paths, `Login.xml`, rate-limit conf,
  `public/Account.js`, XMPP sign-in). G2 credentials and identity administration (factor services, `user_keys.rs`,
  `admin/Access.js`). G3 generic data access and stored secrets (`moqui-entity` `sensitive.rs`, `query_rest.rs`,
  `search_form.rs`, `document.rs`, `data_writer.rs`, `derived.rs`, service REST `find_entity`). G4 script host and
  expression-bearing inputs. G5 outbound address guard and TLS. G6 git hosting. G7 host request limits, DAV, SSH,
  TURN, SIP. G8 comms, chat, mail sending, AI approvals. G9 applications (mr-boss, mr-mantle, mr-pass, mr-marble),
  `podman/`, the demo component.
