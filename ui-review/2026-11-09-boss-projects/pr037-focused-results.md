# PR-UI-037 focused verification

The shared static row package omitted availability keys for links inside section/container cell wrappers. The cached template treated missing keys as disabled. The fix retains assembled node ancestry and projects only the active branch of action-free sections. Unsupported nested forms, iterations and sections with actions retain missing availability keys and remain disabled. Transition permission checks are unchanged.

The existing Disabled Rows fixture and existing availability feature were extended on the same render. The meaningful before run failed because the exact nested-control key read by the cached template was absent (`None`, expected `Some(false)`). Final assertions cover allowed row A, denied row B, attribute and XML conditions, true/fail branches, inactive-key absence, excluded section actions, no action-value leak, and the independent cell following the excluded section.

Commands ran from `<mr-moqui>`.

```sh
CARGO_BUILD_JOBS=4 cargo test -p moqui-core --lib screen::tests::statics::cached_templates_get_request_and_row_specific_disabled_controls -- --exact
```

Before: expected failure, 0 passed / 1 failed, 0.18s test time. Final after: 1 passed / 0 failed / 0 ignored, 0.14s test time.

```sh
CARGO_BUILD_JOBS=4 cargo test -p moqui-core --lib screen::tests::statics::
```

After: 38 passed / 0 failed / 0 ignored, 1.17s test time. No `UPDATE_GOLDEN` was used; PR037 required no generated expectation changes.

```sh
CARGO_BUILD_JOBS=4 cargo clippy -p moqui-core --all-targets -- -D warnings
```

Passed, exit 0, 36.84s.

```sh
CARGO_BUILD_JOBS=4 ./moq build --debug -- -j4
```

Passed, exit 0, 22.50s. Existing linker warning: `__eh_frame` exceeds compact-unwind offset encoding size. No compile failure. This command updated the debug binary; the coordinator owns the subsequent release build and full gates.

```sh
git diff --check -- crates/moqui-core/src/screen/statics.rs crates/moqui-core/src/screen/tests/statics.rs crates/moqui-core/src/screen/testdata/Static/Static/Disabled.xml
```

Passed with no output. Three owned files, 142 insertions / 25 deletions before staging.

Coordinator independently reviewed the source. The coordinator subsequently reported actual browser success: static Settings/Time General Office Offer → reload 9 offered → QuickTime choice present → Stop offering → reload 8; sibling merged WorkItemTypes Research Offer → QuickCreate choice present → Stop offering → reload 6. Temporary settings were restored, browser tabs closed and server stopped. These live observations are separate from the focused regression and lint results above.
