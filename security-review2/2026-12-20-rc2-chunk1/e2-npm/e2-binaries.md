# Bundled and downloaded binaries (plan item 2, E2): versions and how each is checked

From mr-moqui rc2. Versions are what the build files pin; advisories for these were not looked up here (osv.dev is
not reachable from this workspace), so each row is a lead for a check against the vendor's own security notes.

| Binary | Version pinned | Source | Check on download | Note |
| --- | --- | --- | --- | --- |
| Embedded PostgreSQL | 18.6.0 (`.cargo/config.toml:106`, `POSTGRESQL_VERSION`) | theseus-rs builds on GitHub, via `scripts/pg-payload.sh` | SHA-256 pinned per target in `scripts/pg-payload.sha256` (5 targets) | Pinned in the repository: good (threat model I59) |
| CEF (desktop app) | 156.0.30 with Chromium 156.0.8078.96 | CEF binary archive (download URL not traced here; the crate`s build fetches it) | SHA-256 pinned in `crates/moqui-desktop/cef-archives.sha256` (macOS arm64, Linux x64) | Pinned. Chromium 156 is a few majors behind the snapshot used here (162); a reader should compare with Chrome's stable security fixes at release time |
| Chromium (server PDF, browser worker, tests) | not pinned: `./moq chromium-download` takes the current Stable position (chromiumdash.appspot.com), or a snapshot with `--latest` or a revision | commondatastorage.googleapis.com snapshots | trust on first download: the SHA-256 is recorded in `~/.cache/moqui/downloads.sha256` and later downloads are compared with it | This run: snapshot 1778674 (Chromium 162.0.8230.0, `--latest`), because chromiumdash.appspot.com is refused here. Snapshots are development builds, not Stable releases. Lead: nothing in the repository fixes which Chromium a release ships with |
| OpenSearch | 3.4.0 (`.cargo/config.toml:112`, `MOQUI_OPENSEARCH_VERSION`) | artifacts.opensearch.org | the published `.sha512` beside the archive, and trust on first download in `downloads.sha256` (`scripts/moq/opensearch.sh:140-226`) | Not downloaded here |
| ML helper, GPL helper | built from source (`MOQ_ML_HELPER=0 MOQ_GPL_HELPER=0` here) | this repository and mr-gpl-helper | n/a | See `../e6-helper/e6-helper.md` for the GPL helper's pin |

`scripts/check-packages.sh` (in the check pipeline) checks the packages' feature sets, not these binaries.
