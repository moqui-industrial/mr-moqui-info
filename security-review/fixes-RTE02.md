# SEC-RTE-02 part A: the actions package carries only the template's names

## SEC-RTE-02

- **Status:** fixed (with the part of 2026-11-16, fixed in full), commit on branch `worktree-agent-a3b628b903828494c`
  (hash in the hand-back report).
- **Fix:** Fixed 2026-11-16 (rest): a server-static screen's `GET {screen}/actions` answers only the context names its
  compiled template reads (`static_ast.rs` `scope_reads` over the render function, recorded on `StaticTemplate.reads`
  in `statics.rs` `build_template`), `hideNav`, and the names listed in the new `client-context` attribute of the
  screen's `always-actions`, `pre-actions` and `actions`, its sections' actions (inside each entry for a
  `section-iterate`) and a screen-extend's `actions-extend` (`screen_package`, `prepare_screen`); a form-list's rows
  (`actions/{form}`) of such a screen keep only the template's names, the form's fields with their `_display` texts, the
  fields its `row-selection` and views name, `_moquiRowType`, `aggregateSubList`, the row's availability key and its
  `row-actions` `client-context` (`row_names`, `kept_row`). An actions request that comes before this process built the
  template builds it with the frames, link prefix and qvt render of the screen's `.qvt` request (`package_template`,
  `template_frames`, `built_template`, `render::with_qvt_render`); when it cannot be built the package holds no
  template name (fail closed, logged). A computed read (`_ctx[expr]`, `$scope[expr]`, `$scope` passed whole) logs a
  warning at build; `moqui lint --screens` lists a `client-context` name its actions never set. A name kept is still
  sent whole, and `web::strip_credential_parameters` stays. Tests: `screen/tests/statics.rs`
  `only_a_server_static_screen_answers_its_actions_package` (extended),
  `a_computed_scope_read_is_warned_at_build_and_left_to_client_context`,
  `actions_answers_the_package_without_the_lists_and_with_plain_values`, `a_form_request_answers_its_rows_and_page_keys`;
  `static_ast.rs` `the_scope_reads_of_a_render_function_are_its_top_level_names`; moqui-devkit
  `client_context_names_their_actions_never_set_are_listed`.
- **Map (docs/security/Attack-Surface-Routes.md:73, "Transitions every screen has"):** replace "and answers the whole
  context as JSON (`run_actions_transition`), with only the thirteen credential parameter names ... removed, not only
  the names its template reads" with: "and answers as JSON only the context names the screen's compiled template reads
  (recorded when the template is built, and built for an `actions` request that comes first; none when it cannot be
  built), `hideNav` and the names its actions elements list in `client-context`, each sent whole, with the credential
  parameter names of `web::CREDENTIAL_PARAMETER_NAMES` removed as a second line (`run_actions_transition`,
  `package_template`). For such a screen `actions/<form>` rows keep only the template's names, the form's fields and
  what `m-static-form-list` reads of a row (`row_names`)." Keep "`actions/<form>` ... and a tree's nodes are served for
  every screen" but add "(whole for a screen that is not server-static: a server-merged template draws them)". Drop
  "fixed in part".
- **Test:** the new and extended tests failed on the code before the fix (checked by restoring the non-test sources of
  the parent commit and running them: see the hand-back report for the result lines) and pass after. The goldens
  `testdata/Static/golden/*.json` were regenerated with `UPDATE_GOLDEN=1`; each diff only drops keys:
  `Items.package.json` `amount`, `keep`, `showExtra`; `Parity.package.json` `newItem` (read on the server for the
  form-list's first row, never by the template); `Items.ItemList/ItemMulti.json` rows `owner`, `itemList_index`,
  `itemList_has_next`; `Parity.EditList/PickList.json` rows `itemsForEdit_index`, `_has_next`;
  `Parity.OrderList.json` rows `orderLines_index`, `_has_next`, `aggregateSubListTotals` (server-side only);
  `Integration.Rows.json` rows `rows_index`, `rows_has_next`. `Items.xml` (fixture) gained
  `client-context="alwaysTag"` on its always-actions, so the golden still has `alwaysTag`.

### The attribute's XSD placement

- `xml-form-3.xsd`: `attributeGroup name="client-context"` (the one documented attribute), on `row-actions`.
- `xml-screen-3.xsd`: a named type `screen-actions` (AllOperations + the attribute group) for `always-actions`,
  `pre-actions`, and the `actions` of the `section-elements` group (the screen's root actions, `section`,
  `section-iterate`), now a local element of that type rather than a ref to the global `actions`; `actions-extend` refs
  the group too. The global `actions` of `xml-actions-3.xsd` (transitions, trees, services, ECAs) does not take it.
  (The schema digest merges elements by name per root, so a screen's transition `actions` also accepts it in the editor;
  the server ignores it there.)

### What the scanner records, and where it cannot

- The compiled scripts of the goldens were read: every package read is `_ctx.name` (including inside the
  `ec.resource.expand` closures `{'greeting': () => (_ctx.greeting)}`, the `row-initial` arrow `(_ctx) => ...` and
  `m-scope`'s `withCtx((_ctx) => ...)`) or a literal `_ctx.$scope['name']` (`scopeRef`, `mqExtra_*`, `mqSection_*`,
  `mqDisable_*`, `mqPlain_*`, `mqOpt_*`, `mqPassThrough`, `hideNav`). `ScreenQvtStatic.js` builds every `$scope[...]`
  with `sq()`, a literal. A user expression in screen XML that indexes `$scope` by a computed name is the one case not
  recorded (warned).
- Names read in the slot of an `m-scope` (`_ctx.name` that the form-single's map answers) are recorded as top-level
  names too: a context name of the same name is then sent. This over-sends at most a name the template spells.
- Client reads outside the template (enumerated from `WebrootVue.qvt.js`): the screen package's `hideNav`
  (`m-static-form-list`, line 1396); a row's `_moquiRowType`, `aggregateSubList`, `[disableKey]`,
  `[selectionIdField]`, and the list views' `groupField`, `titleField`, `sumField`, `keyFields`, `startField`,
  `endField`, `colorField`, `allDayField`, `resourceField`, `parentField`, `childCountField`, `peek.keyField`, rollups
  and tree columns, each also as `{field}_display` (`moqui.listViews.text`). The view and selection fields are taken
  from every `*-field` / `*-fields` attribute of `row-selection`, `view-board`, `view-calendar` and `view-tree`.

### App screens (for the lead)

- `grep` over the 66 marked (`server-static` with qvt or all) XML screens under `runtime/components/addon/*` found no
  `$scope[`, `_ctx[` or `context[` in their widgets: no read the scanner cannot record.
- Specs that read `/actions` answers and may need a `client-context` or a spec change after the merge:
  - `mr-boss/test/Commons/Tasks.spec.js:395` reads `taskRows[].workEffortId` from `Tasks/List/actions/Tasks`: it is
    the form's `row-selection id-field`, so it is kept.
  - `mr-boss/test/Commons/CommonsSettings.spec.js:86` reads `keyRows[].id` and `.scope` of
    `Preferences/actions/Keymap`: both are fields of the form, so they are kept.
  - `mr-boss/test/Comms/MailSettings.spec.js:269` reads `oooAccounts` of `apps/Comms/Settings/OutOfOffice/actions`; no
    screen named OutOfOffice and no `oooAccounts` was found under `runtime/components/addon` in this checkout (the
    spec may already fail, or the screen is elsewhere). If the chips are composed in the browser from `oooAccounts`,
    the template reads it and it is kept; if a client component reads it by itself, add `client-context="oooAccounts"`.
  - `mr-boss/test/Comms/MailSettings.spec.js:419` reads `mailDefaultsOut.mailDefaults` of `Preferences/actions`: the
    form-single's `map="mailDefaultsOut.mailDefaults"` is read by the template, so it is kept.
  - `mr-boss/test/Projects/WorkItems.spec.js:319` posts `WorkItems/List/actions/WorkItemList` (tree view rows).

### Deferred / notes

- The rows of `actions/{form}` for a screen that is NOT server-static are still answered whole: a server-merged qvt
  `m-form-list` fetches them and its row template is merged on the server, so its reads are not known. Limiting those
  needs the merged macros to record their row reads (a design beyond this finding).
- A name kept is sent whole (documented in `JS-Screen-Scripts.md`, `Practices-App-Dev.md` and the XSD).
- Only the target screen's own always-/pre-actions `client-context` count (not a parent screen's on the path).

### New

- None.

### Results (commit 7fce90625 on worktree-agent-a3b628b903828494c)

- Failed before: with the parent commit's non-test sources restored (statics.rs, prepare.rs, static_ast.rs,
  definition.rs, form.rs, render.rs, mod.rs) and the new tests and fixtures kept, all four failed:
  `only_a_server_static_screen_answers_its_actions_package` (not built on demand), `a_form_request_answers_its_rows_and_page_keys`
  (`owner` sent), `actions_answers_the_package_without_the_lists_and_with_plain_values` (`amount` sent),
  `a_computed_scope_read_is_warned_at_build_and_left_to_client_context` (no warning). All pass after.
- `cargo test -p moqui-core --lib -- screen::`: 490 passed, 0 failed. moqui-devkit screen_lint/schema/typegen: pass.
- `cargo lint`: clean. `moqui lint --screens`: 0 unknown attributes, 0 client-context gaps.
- `./moq test-framework`: `cargo test --workspace` FAILED on two moqui-host `it` tests with "Address already in use"
  (edge_cluster_state::a_host_change_on_one_edge_member_is_served_by_the_other_and_a_repeated_item_is_one,
  edge_pool::the_members_of_a_pairing_link_and_one_not_in_their_cluster_is_refused): both pass rerun alone; the whole
  moqui-host suite rerun passes (lib 589, it 217 passed / 38 ignored), as do the crates cargo skipped after the failure
  (moqui-lib, tui, llm, report, mail, tools, rtc, sip, xmpp: 33 targets ok). Passed: scripts/moq-test.sh (424),
  moqui test (framework) 642 features, moqui test demo 11, test-client webroot --offline 475 (WebrootVue.qvt.static
  over the new goldens), dev-aide --offline, test-client --serve (framework).
