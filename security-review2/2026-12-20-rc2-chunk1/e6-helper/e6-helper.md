# mr-gpl-helper, scripted part (plan item 6, E6: advisories and deny.toml only, as David added)

mr-gpl-helper at v0.1.0-rc2 (01ffdc557bb9), lock of 106 packages. cargo-deny 0.22.3 with the helper's own deny.toml
(licenses, bans, sources; it has no `[advisories]` table, so cargo-deny's defaults apply), database as in
`../e1-cargo/e1-advisories.md`.

| Run | advisories | bans | licenses | sources |
| --- | --- | --- | --- | --- |
| default features (`gpl-helper-default.txt`) | ok, 0 | ok | ok (3 warnings: the FFmpeg and libloading exceptions not met without the `ffmpeg` feature) | ok (2 warnings) |
| `--all-features`, five targets (`gpl-helper-allfeatures.txt`) | ok, 0 | ok | ok (1 warning: an allowed licence not met) | ok (3 warnings) |

No ring, OpenSSL or native-tls in the lock.

## Leads

1. **git sources not explicitly allowed.** The helper's deny.toml has no `[sources] allow-git`, so cargo-deny warns on
   `moqui-mesh`, `moqui-helper` and `moqui-media` from `git+https://github.com/moqui/mr-moqui?rev=9bcf668b7`. They are
   pinned by commit, which is good; an `allow-git` line (or `unknown-git = "deny"` as mr-moqui has) would make a new
   git source fail.
2. **The pin is 1,879 commits behind rc2.** 9bcf668b7 (2026-12-08) is an ancestor of mr-moqui rc2 (23d8178a6). Between
   them, 20 files of `crates/moqui-mesh`, `crates/moqui-media` and `crates/moqui-helper` changed (243+/56-), mostly
   comments in the protocol files but 91 lines in `moqui-helper/src/process/supervise.rs` and 110 in its tests. Built
   through `./moq build` the helper is patched to the checkout's crates (Cargo.toml:42-45 says so), but
   `cargo install --git https://github.com/moqui/mr-gpl-helper` (which the ChatBridges screen tells admins to run) builds
   against the 2026-12-08 code. Whether the helper side uses any of the changed supervise code is for the E6 reader.
3. The whole reading of the unit (the FFmpeg path, Landlock, the Meshtastic parser) stays a reviewer's.
