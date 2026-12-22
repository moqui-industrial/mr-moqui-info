# Cargo advisories (plan item 1, E1)

cargo-deny 0.22.3 (crates.io, `cargo install --locked`). RustSec advisory database fetched once with
`cargo deny fetch db`: commit c5d0516f4250, dated 2026-12-19 15:52 +01:00. Every check then ran with `--frozen` (no
network; crates prefetched with `cargo fetch --locked` from crates.io). The repository's own deny.toml applied.

## Result: no advisory in any lock

| Lock | Packages | Run | advisories | sources | bans |
| --- | ---: | --- | --- | --- | --- |
| Cargo.lock (workspace) | 984 | deny.toml's own graph (x86_64-linux, default features) | ok, 0 | ok | ok (1 warning: an unused workspace dependency) |
| Cargo.lock (workspace) | 984 | `--all-features`, targets x86_64/aarch64 Linux, x86_64 Windows MSVC, aarch64/x86_64 macOS | ok, 0 | ok | ok |
| crates/moqui-client-tauri/Cargo.lock | 582 | x86_64-linux | ok, 0 | ok | ok |
| crates/moqui-mobile/Cargo.lock | 746 | `--all-features`, aarch64 and x86_64 Android | ok, 0 | ok | FAILED: 10 `workspace-duplicate` errors (tauri, jni, serde, ...). Expected: the root deny.toml's workspace-dependency rule applied to the app's own small workspace; `deny-apps` skips bans for the apps by design |
| desktop app (lock seeded from the root's at build) | | `./moq deny-apps` (aarch64-apple-darwin, x86_64-linux), and the repo's own run for the other two apps | ok, 0 | ok | not checked by deny-apps |
| helpers/mr-gpl-helper/Cargo.lock | 106 | its own deny.toml, default and `--all-features` over five targets | ok, 0 | ok (2 to 3 warnings: git sources) | ok; licenses ok |

Files: `e1-cargo-deny-*.txt` (one per run), `e1-deny-apps.txt`; the helper's in `../e6-helper/`.

## Notes and leads

1. **ring 0.17.14 is in all three committed locks but compiled nowhere.** deny.toml bans `ring`. It sits in the locks
   as an optional dependency of `hickory-proto`, `quinn-proto` and `rustls-webpki` (features off); `cargo tree -i ring
   --target all --all-features -e all` prints nothing for the workspace and both apps, and the all-features, all-targets
   bans check passes. So the plan's worry (a banned crate in the graph) does not hold at rc2. A reader may still want the
   lock clean, since a feature flip would pull it in silently past nothing but the bans check.
2. **The pipelines run no advisory check** (see `../e3-e4-pipelines-deploy/e3-pipelines.md`); these results hold for
   the database date above only.
3. **Reachability:** with no advisory hit there is nothing to trace. Unmaintained crates count only when the workspace
   names them (`unmaintained = "workspace"`); none were reported.
