# End-of-Wave-8 gates — source-verified coordinator checklist

Prepared without running builds, tests, runtime or commit commands. Execute only after Wave8 work and the final 034/follow-up changes are frozen. Root owns execution; children run no test processes. Keep the same process visibility used by the coordinator for every test/runtime invocation, with setup serialized; the earlier cross-sandbox PID-liveness cleanup destroyed live scratch workers and invalidated a baseline.

## Environment and order

From the repository root, this helper is a proposed command prefix, not an executed change. It isolates each gate from the manual review runtime and its capture observer without changing the already-running server's environment.

```sh
review_gate() {
  env -u MOQUI_RUNTIME -u MOQUI_FRAMEWORK -u MOQUI_CONF \
    -u mail_capture_sends -u boss_ui_review_mail_capture -u UPDATE_GOLDEN \
    CARGO_BUILD_JOBS=4 RUST_TEST_THREADS=2 MOQ_TEST_WORKERS=2 "$@"
}
```

Do not set global `mail_capture_sends=true` for the framework gate: mail tests include actual local wire delivery and set their own capture state. Component served-client suites declare capture where needed. Keep the runtime-only review capture addon out of the normal test inventory; it belongs only to `<tmp>/boss-ui-review-data`. Do not dump `.env` or credentials into gate logs.

Run sequentially, with no competing build, test factory startup, source edits or review-runtime restart:

```sh
# Rust Practices requires workspace clippy after the core Rust change.
review_gate cargo lint

# Build release once at the end; current release must include the earlier Rust 027 preparation change.
review_gate ./moq build --release

# Framework gate includes cargo test --workspace and base/dev regression/client phases.
review_gate ./moq test-framework --release --nobuild

# Application gate includes BOSS AND Mantle and the other installed application regressions/served clients.
review_gate ./moq test-apps --release --nobuild

# Explicit offline BasicComms bundled-screen check is not part of test-framework's fixed offline list.
review_gate ./moq test-client --release --nobuild basic-comms --offline --spec ShellSync

# The desktop crate is outside the workspace; its generated bundled source changed in this pass.
review_gate env CARGO_TARGET_DIR="$PWD/target" cargo test --manifest-path crates/moqui-desktop/Cargo.toml

# Changed acceptance fixture: selected spec plus its whole component acceptance suite.
review_gate ./moq accept mr-boss --release --nobuild --spec CommonsClientFixtures
review_gate ./moq accept mr-boss --release --nobuild

# The positional path is an OUTPUT REPORT FILE, never a screen XML path.
review_gate ./moq run --release --nobuild lint --screens \
  "$PWD/ui-review/2026-11-09-boss-waves-4-8/checks/final-screen-lint.txt"
```

The selected fixture features 5/6/7 already ran locally, but the final full spec is an inexpensive final-state check; the component's complete acceptance obligation remains mandatory because that spec was modified. If the final full component run demonstrably discovers/runs CommonsClientFixtures itself, that can supply the full-spec coverage rather than rerunning an unchanged passing spec again. It is not listed among `acceptance/client/suite.js` server fixtures, so the component's server-acceptance phase currently discovers it normally. Keep PASS linked in the normal source inventory: Wave7's fixture deliberately requires `component://mr-pass/component.xml`. Do not aim these acceptance commands at the live retained review database.

## Checks already covered versus additional commands

- `./moq test-framework` runs `cargo test --workspace` even with `--nobuild`; the flag skips rebuilding the moqui executable for its JavaScript phases, not the native test phase. Do not add a duplicate `cargo test -p moqui-core` after its full workspace pass unless a failure/change requires a targeted rerun.
- `cargo lint` is required by Practices-Rust for the core Rust work. `cargo lint-min` is required when moqui-host changes; 027's current owning change is core, so do not add it solely for this change. `scripts/check-packages.sh` is the broader package matrix, not an extra mandatory blanket gate for the current core/UI edit. Reassess if later source changes touch host/features.
- Format only any newly edited Rust files with `rustfmt --edition 2021 --config-path rustfmt.toml <exact files>` before freezing; preserve already formatted files and avoid `cargo fmt` across the workspace. There were no currently uncommitted `.rs` paths when this checklist was prepared, but 027's committed Rust still requires final release/native/lint verification.
- No separate whole-Mantle suite is needed after test-apps passes: its application inventory includes mr-mantle. Existing focused PartyAccounts 5/5 and later 034 focused checks are useful evidence; they do not replace the final application gate.
- Do not run `test-all`, `accept-all`, ignored Rust acceptance, browser media acceptance or external-provider tests by default. Only the changed BOSS acceptance component is required here. The user requested full gates only at endWave8.

## Generated files and source freeze

- Mail.qvue/Compose.qvue are among the six desktop-bundled screens. Their regenerated `crates/moqui-desktop/shell/js/bundled-screens.js` was inspected and must match final sources. The existing native `bundled_screens_are_precompiled` test checks this in the framework gate. If another edit touches those bundled sources, regenerate with the documented `UPDATE_GOLDEN=1 cargo test -p moqui-core --lib bundled_screens_are_precompiled`, inspect the diff, then run ShellSync sequentially after generation.
- Settings/Calls.qvue is standalone, not Calls/Call.qvue or Calls/Dialer.qvue, so 030 alone does not require a new desktop bundled copy. Its existing focused actual-method regression and live pending/Cancel checks are the correct local coverage.
- 032 changes the generic m-check template: `runtime/base-component/webroot/screen/webroot/js/WebrootVue.qvt.render.js` must carry its matching precompiled hash/render. Its current inspected diff changes only m-check's two conditional label slots. The native widget precompile check passed 1/1; the framework gate validates final copies. CSS and the BOSS per-topic/channel tooltips are separate source changes.
- 027/028 static goldens were regenerated by the existing statics tests and independently reviewed. Final gates should VERIFY goldens with UPDATE_GOLDEN unset. Regenerate only an expected source-caused mismatch, inspect it, then rerun the affected check; never use regeneration to hide an unexplained gate failure.
- No code/test/template/budget writes during final gates. If a correction changes source, invalidate only the affected completed gate(s) and rerun after the source is frozen again. Keep framework/app results and manual evidence separate; no new UI screenshot baseline suite.

## Exit evidence

Retain command lines, exit results, failure detail, component serial budgets and final lint report. Initial failures and targeted corrected retries remain recorded; do not turn a partial retry into a full-pass claim. No budget increases. Distinguish missing external service/media/zoom/browser capability from product failures. Run the ordinary diff checks in each changed repository and record framework/BOSS/Mantle commit IDs only after the coordinator commits. Manual screenshot/DOM retests and output bytes remain necessary alongside passing automated checks; the existing ledger preserves untested variants.

Sources: `.agents/skills/building/SKILL.md`, `.agents/skills/testing/SKILL.md`, `docs/Build-Test.md` (suite discovery, Rust lints and two suites), `docs/dev/Practices-Rust.md`, `crates/moqui-desktop/README.md`, `moq` framework/apps/accept dispatch and the active review plan's verification rules. No commands above were executed by this worker.
