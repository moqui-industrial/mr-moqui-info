# High candidate: `kill -KILL -<pgid>` kills every process of the user on procps-ng 4.0.4 (Ubuntu 24.04, Debian 13)

Found while running the proofs (plan item 13), not by a planned check. Unreleased security information: keep it here.

## What happens

Four places in mr-moqui end a child's process group by running the `kill` program with a negative pid and no `--`:

| Site | When it runs | Runs as |
| --- | --- | --- |
| `crates/moqui-host/src/chromium/process.rs:198-204` `kill_tree`, called from `Drop for ChromiumProcess` (:148-152) | every time a PDF (or other server-side) Chromium is dropped, that is after normal use | the server's user |
| `crates/moqui-drivers/src/backup.rs:834-838` `kill_group` | a backup or dump tool (pg_dump) that times out or errors (:793, :803) | the server's user |
| `crates/moqui-git/src/ci/runner/mod.rs:465-474` `end_group` | after every CI step (:459, :676) | the runner: **root** (docs/interfaces/Pipelines.md:369) |
| `crates/moqui-host/src/test_client/cdp.rs:1318-1325` `kill_process_group` | the test client's browsers | the tester |

procps-ng 4.0.4's `kill` (checked here on Ubuntu 24.04 LTS; Debian 13, the base of `podman/Containerfile.build`, likely ships 4.0.4 as well; not checked here) reads
`kill -KILL -12345` as `kill(-1, SIGKILL)`: every process the caller may signal. Reproduced here with a throwaway user:
two `sleep`s in different process groups, `kill -KILL -<first group>` killed both and exited 1; `kill -KILL -- -<group>`
killed only the first. `crates/moqui-host/src/search.rs:462-474` already passes `--` and is not affected.

Seen in this run (strace, `kill-trace` logs in the scratch workspace): the fixture server's PDF Chromium (pid 15233)
was ended with `execve("/usr/bin/kill", ["kill", "-KILL", "-15233"])`, which made `kill(-1, SIGKILL)`; the server, its
Postgres, the spec runner and every other process of the `moq` user died at once (exit 137). That is why the
project's own proof run (`--serve`) and the mantle and BOSS specs were killed here every time once Chromium was
installed (also with `runtime/chromium` moved aside, most likely because the copy in `~/.cache/moqui/embed` was still
used; not traced). On 2026-12-16 the same runs passed because no Chromium was installed, so this path never ran.

## Why it may be High

- **Server:** on a host with procps-ng 4.0.4, the first PDF render's browser ending (`Drop`) kills every process of
  the service user, the server included. Any user who can ask for a PDF (a print, an invoice mail, a report) can stop
  the server, repeatedly. A reader should check which PDF routes need no sign-in, and whether the browser is kept warm
  (in this run the kill came some time after the PDF proof passed).
- **CI runner:** it runs as root and ends each step's group the same way, so after a step on such a host it would (inferred, not run)
  SIGKILL every process on the machine (all but init and itself), well outside the job.
- **Containers:** the runtime image (`podman/Containerfile`, debian:13-slim) installs no procps, so there is no
  `/usr/bin/kill`; the spawn fails and the group is not killed at all (Chromium helpers left running). Not a kill-all,
  but the cleanup the code intends does not happen either. The build and agent images install procps 4.0.4.

## Suggested direction (for the owner)

Signal the group with `rustix::process::kill_process_group` (as `moqui-helper/src/process/spawn.rs:92` and
`term/runas.rs` already do) instead of the `kill` program, or at least pass `--` before the negative pid. A host test
that ends a fake child's group and checks a sibling process of the same user survives would pin it.

## Effect on this run

To finish the proof and spec runs, a wrapper named `kill` was put first in the `moq` user's PATH in this scratch
workspace only (`~/.cargo/bin/kill`), adding `--` before a negative pid. The repository was not changed.
Results that ran with it are marked so in `index.md`.
