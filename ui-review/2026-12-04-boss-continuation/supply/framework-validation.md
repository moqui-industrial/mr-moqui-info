# Framework validation

The included-form identity fix and its Rust regression were committed as `68c56ec03504cd1b25d0e6ac61c06a7ff764927c` on `59296ae71`. No release binary was replaced. The browser positive and negative controls and the Rust regression for the corrected debug binary are in the first December 4 review run.

| Check | Result |
| --- | --- |
| `cargo lint` and `cargo lint-min`, `CARGO_BUILD_JOBS=4` | Both passed. |
| Framework crate | `moqui-core` 2,611 passed, four ignored in the full run. The included-form regression and the existing row-specific disabled control regression passed. |
| `./moq test-framework --debug --nobuild` on the corrected debug binary | The original workspace run stopped at the old moqui-git job-token expectation. The fetched upstream correction `59296ae71` fixed that exact test. It passed independently on the new checkout (1/1). |
| Independent workspace remainder | `cargo test --workspace --no-fail-fast` with the single old moqui-git test skipped completed. Its sole failing target was `moqui-host --test it`. Seven DevAide fixtures rooted under `/tmp` resolved their repository as `tmp` instead of `my-site` or said `no root my-site`. `/tmp/.git` exists on the host. Their paths were relative to `/tmp` instead of the fixture component. The SECA case failed alone with the same error. Setting `TMPDIR=/var/tmp` did not relocate it because `tests/common/mod.rs::temp_dir` uses `/tmp` whenever it exists. |
| Framework server specs | Patched debug run was 1,226/1,227. `MapsPackages` failed the first package's revision check after the replacement at line 352. All eight features passed on each of two separate patched debug runs and two supplied release runs. Supplied optimized release server specs passed 1,227/1,227 in 41.81 seconds. Several debug spec/component times exceeded budget. |
| Other framework legs | Shell regression passed, demo 12/12, webroot offline 670/670, DevAide offline 86/86, served clients 169/169. The ordinary served proof leg reported 63 passed and 11 skipped. Two debug served-client budgets failed. The optimized comparison for basic-comms, framework and example passed 164/164 in 65.23 seconds; basic-comms 17.3s/12s and framework 5.6s/5s remained above their base budgets. |

The seven DevAide integration failures were `a_db_form_converts_to_a_site_extension`, `a_rules_fixture_becomes_a_spec_that_passes`, `a_site_seca_runs_after_its_save`, `a_try_saved_as_a_spec_passes`, `an_entity_save_relinks_and_adds_its_column`, `autodoc_shows_a_doc_and_exports_a_tree_into_the_site` and `the_screen_tree_orders_moves_and_removes`.
