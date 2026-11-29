# Batch 2, agent P: SEC-PSF-04, framework half (PASS islands precompiled)

Branch `worktree-agent-a064b03764dfcafa3` (worktree `.claude/worktrees/agent-a064b03764dfcafa3`), from master 7d6b5ef79.

## SEC-PSF-04 (shell CSP: 'unsafe-eval'), framework half
- **Status:** framework half done (commits below); the PASS half (switch the four island places to the runtime build,
  drop `'unsafe-eval'`) is for agent A, edits listed at the end.
- **Fix:** A `.qvue` asked for as `<path>.qvue?_qvt=bundle` (a screen whose qvue is a `template="false"` text, or a
  `.qvue` file under a screen) is answered with the file compiled by the vendored Vue compiler
  (`vue_check::qvue_make`, `vue_check::served_qvue`; `screen/qvue_bundle.rs`): a script registering
  `moqui.qvtBundled[<request path without .qvue>]`, `text/javascript`, an `ETag`, `X-Moqui-Qvt: bundled-qvue`, the plain
  request's `Cache-Control`; kept with the definition (a file's by location) and checked by the text's hash, a failure
  kept too (500); a templated qvue has no bundle (404). On the runtime build of Vue, a page whose `qvt.handles` lists
  `bundled-qvue` loads a `.qvue` (also one the server negotiates for a `.qvt` request) with a script element and
  `moqui.bundledComponent(path)` (`WebrootVue.qvt.js` `loadComponent`, `moqui.loadBundledQvue`), never `parseVue` or
  `new Function`; `WebrootPublic.qvt.js`'s page and island roots, and `moqui.NotFound`/`EmptyComponent`, are render
  functions. Tests: moqui-core `a_qvue_asked_for_as_its_bundle_is_compiled_and_named_by_its_path`; webroot offline
  `WebrootPublic.runtime.spec.js` (a runtime-build page mounts the bundled island with `eval` and `Function` stubbed to
  throw; a negotiated qvue loads as its bundle; a runtime page without `bundled-qvue` gets none).
- **Map:** Attack-Surface-Web (qvt client): "`<path>.qvue?_qvt=bundle`: the screen's `template="false"` qvue or a
  `.qvue` file under a screen, compiled on the server (the file's script runs once in a standalone runtime with no `ec`,
  under the compiler's deadline and memory cap), the screen's render and authorization as for the plain `.qvue`".
  Apps-PASS (after A's half): "shell CSP: script-src 'self' (no 'unsafe-eval'); the islands load on the runtime build
  of Vue as bundled qvue".
- **Test:** the Rust test fails before (the `?_qvt=bundle` request was the raw text, 200 with no `X-Moqui-Qvt`); the
  client spec fails before (no `moqui.qvueBundleUrl`, and `loadComponent` on the runtime build answered none for a
  `.qvue`; the roots had string templates the runtime build cannot mount).

## Compiled PASS islands (checked)
All eight PASS `.qvue` files compile with `qvue_make`, and each `make` gives a component with a render and no template
left (a scratch run of the made-bundle check over copies of the files, not committed): Shop `Purchase`, `Cart`; Forum
`Compose`, `Topics/TopicDetail`; Smithy `Islands/JobLog`, `DiffReview`, `Composer`, `Editor`. They use `m-html-view`,
`m-rich-text` (precompiled in `WebrootVue.qvt.render.js`), `m-code-editor`, `m-diff-view` (`WebrootCode.js`, `Vue.h`).

## Runtime template compiles reachable from a PASS island page (step 4)
Scripts on an island page: Vue, Quasar (+ lang, icon set), `MoquiLib.js`, `MoquiL10n.js`, `WebrootVue.qvt.render.js`,
`WebrootVue.qvt.js`, `WebrootPublic.qvt.js`, and for Smithy's diff/editor `WebrootCode.js`; loaded later by components:
CodeMirror, Tiptap, marked, DOMPurify, highlight.js. None of the vendored libraries has `eval(` or `new Function`.
- `MoquiLib.js` `parseVue` (`new Function`, line ~707): only `loadComponent`'s fetch path for a `.qvue`. On the runtime
  build with `bundled-qvue` a `.qvue` (named, by render modes, or negotiated from `.qvt`) goes to the bundle; without
  it, none. Not reached.
- `MoquiLib.js` `evalComponentJs` (`new Function`, ~680/683): a `.qjs`, or a response starting `define(`. On the
  runtime build a `.qjs` (named or negotiated) is none before any evaluation. Not reached.
- `mergedFragmentComponent` (a string template): the `merged-fragment` handler, which throws on the runtime build. An
  island loads its route by `renderModes: ['qvue']`, so only a `.qvt` screen inside an island (an `m-dynamic-container`
  or `m-subscreens-active` pointing at a qvt screen) would ask; no PASS island has one. Not reached; such a screen would
  not load (it does not evaluate anything either).
- `moqui.NotFound`, `moqui.EmptyComponent`: were string templates; now render functions (same output).
- `WebrootPublic.qvt.js` `ROOT_TEMPLATE`/`ISLAND_TEMPLATE`: now render functions (`renderRoot`, `renderIsland`,
  `moqui.publicRenders`).
- The `m-*` components: precompiled while their template hashes match (`client_components_are_precompiled` golden);
  `WebrootCode.js`'s are `Vue.h`.
- A `.qvue` script that sets a template at run time (in `created`, or a component made in a method) would not be
  compiled; none of the eight does.
Nothing on the island path still needs `'unsafe-eval'`.

## PASS-side edits for agent A (mr-pass, after this branch merges)
Use `handles: ['static-template', 'bundled-qvue']` (not `['static-template']` as the plan said): `bundled-qvue` is what
turns on the bundle load, so the desktop shell (runtime build, no bundles from the server) keeps answering none.
1. `screen/Shop/ShopCart.js:122` `'/libs/vue/vue.global.prod.js'` -> `'/libs/vue/vue.runtime.global.prod.js'`;
   `:140-143` `qvt: { build: 'compiler', handles: ['merged-fragment', 'static-template'] }` ->
   `qvt: { build: 'runtime', handles: ['static-template', 'bundled-qvue'] }`.
2. `screen/Smithy/SmithyIssues.js:252` `"/libs/vue/vue.global.prod.js"` -> `"/libs/vue/vue.runtime.global.prod.js"`;
   `:273` and `:297` `qvt: {build: "compiler", handles: ["merged-fragment", "static-template"]}` ->
   `qvt: {build: "runtime", handles: ["static-template", "bundled-qvue"]}`.
3. `screen/Shared/Compose.html.fancy:2` in `composeConfig`
   `qvt:{build:'compiler',handles:['merged-fragment','static-template']}` ->
   `qvt:{build:'runtime',handles:['static-template','bundled-qvue']}`; `:4` `<script src="/libs/vue/vue.global.prod.js">`
   -> `<script src="/libs/vue/vue.runtime.global.prod.js">`.
4. `screen/Shared/TopicEnhance.html.fancy:1` in `streamConfig` the same `qvt` change; `:3` the same script change.
5. `screen/Shared/Headers.js:14` `'script-src': ["'self'", "'unsafe-eval'"]` -> `'script-src': ["'self'"]`; the comment
   at `:10-11` ("'unsafe-eval' stays while the islands compile their templates in the browser") -> "The islands run on
   the runtime build of Vue, loaded as bundled qvue, so scripts need no 'unsafe-eval'."
6. `test/Shop/ShopAccess.spec.js:233` the policy text `script-src 'self' 'unsafe-eval';` -> `script-src 'self';`.
- No server-side change is needed for the islands: `Purchase.qvue`/`Cart.qvue` are files under the Shop screen (the
  file answer), the Smithy and Forum ones are `template="false"` texts (the screen answer). The bundle's name is the
  request path, which is the route's `basePath` plus `.qvue`, under every site mount.
- Check (one render each, in the specs that already render them): the island pages still carry the configs and
  scripts (`ShopCart.spec.js:142`, `SmithyReview.spec.js:200` read the script list); `ShopCheckoutWalk` (the Shop's
  regression golden-path client walk) gets `/shop/Purchase.qvue` plain, which is unchanged, and its browser now mounts
  the purchase island from the bundle, so that walk is the end-to-end check of the runtime build. A check that
  `/shop/Purchase.qvue?_qvt=bundle` answers `X-Moqui-Qvt: bundled-qvue` fits beside that `session().get`.

## Commits
- 9b0f89a61 server: the `.qvue?_qvt=bundle` answer (`qvue_bundle.rs`, `vue_check::qvue_make`/`served_qvue`), Rust test
  and the island golden.
- 9f40efe11 client: `loadComponent` on the runtime build with `bundled-qvue`; `NotFound`/`EmptyComponent` render
  functions; docs/ui/Qvt-Client.md "Bundled qvue".
- 044549eca `WebrootPublic.qvt.js` roots as render functions; `WebrootPublic.runtime.spec.js`.

## Test results
- `cargo lint`: clean. `cargo test -p moqui-core --lib screen::`: 500 passed.
- `./moq test-framework` (release): cargo test stopped at the moqui-git flake
  `ci::claim_tests::registrations_at_once_do_not_pass_the_pools_runner_cap` (293/294; passes alone); then
  `cargo test --workspace --no-fail-fast`: 5636 passed, 0 failed. moq-test.sh 430/430; moqui test (framework) 655/655;
  demo 12/12; webroot offline 482/482 (25 specs, incl. WebrootPublic.runtime); dev-aide offline 49/49; --serve
  (framework) 162/162. No budget raised (webroot client 12.5 s of 48 for the three specs run alone).
- Failed before: the client spec's island case fails (times out) with the old `WebrootPublic.qvt.js` (checked); the
  Rust test's first asserts cannot hold on the old code (no code read `_qvt`).

## Follow-up: the bundle's name through a site route (after the merge)
- **Found by A's PASS half:** through a PASS site route `/shop/Purchase.qvue?_qvt=bundle` registered as
  `qvtBundled["/Shop/Purchase"]` (the server named it by the resolved screen path), while the client looks it up by the
  public `basePath` `/shop/Purchase`, so the island never mounted (ShopCheckoutWalk).
- **Commit:** 511629342 (on master 09815bc01).
- **Fix:** the served script names itself: the loading script element's `data-moqui-bundle` (set by
  `moqui.loadBundledQvue`, the path the client asked for), else its own URL path (`document.currentScript.src`) without
  `.qvue`, extra path and query (`vue_check::served_qvue(make)` takes no name; `qvue_bundle::bundle_name` is gone). The
  script and its `ETag` now depend on the text alone, so the same file served for two paths is one script, one tag.
- **Tests:** moqui-core `a_qvue_asked_for_as_its_bundle_is_compiled_and_named_by_its_path` runs the served bundle with
  a stand-in `document.currentScript` loaded from `https://site.example/shop/Island.qvue?...` (the screen is `/Island`)
  and finds it under `/shop/Island`; from `/shop/Island.qvue/extra`; and under a loader's `data-moqui-bundle`; and the
  same text for `/Loose.qvue` is the same body and ETag. Golden `WebrootPublic.island.bundle.js` updated. Webroot
  offline `WebrootPublic.runtime.spec.js`: the island's `basePath` is `/shop/Island` while the bundle was served for
  `/Island`, and it mounts, registered under `/shop/Island` and not `/Island`; a bundle loaded by a plain script element
  (no name) registers under its own path. Both fail on the old script (it registered the literal `/Island`).
- **Results:** moqui-core bundle tests 4/4; webroot offline 486/486 (25 specs; webroot 40.5 s of 48); `cargo lint` clean.
- **For A:** no PASS edit changes; the island configs as listed above now mount through the site routes.

## New
- None found.
