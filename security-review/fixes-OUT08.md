# SEC-OUT-08: no Docker API call over plain http to a host that is not loopback

## SEC-OUT-08
- **Status:** fixed, commit `01a057178` on branch `worktree-agent-abba0923545a55e7c`.
- **Fix:** `DockerHost::of` (`crates/moqui-git/src/ci/driver/docker.rs`) refuses `hostProtocol` `http` (or empty) to a
  `hostAddress` that is not loopback (`moqui_lib::net::loopback_host`: `localhost`, 127.0.0.0/8, `::1`,
  `::ffff:127.x`) before anything is sent, for CI runs and for the new Rust service
  `org.moqui.dev.InstanceServices.call#DockerApi` (`call_docker_api`, `allow-remote="false"`, `INSTANCE_ADMIN` unless
  authorization is disabled, refused in sim mode, fence `RemoteCall`), through which `init#`, `start#`, `stop#`,
  `remove#InstanceDocker`, `get#DockerStatus` and `get#DockerLog` now make every Docker call (unix socket, https with
  the row's `tlsCaCert`/`tlsClientCert`/`tlsClientKey`, or loopback http); the registry-only check in
  `init#InstanceDocker` is gone, now general. Tests: `plain_http_to_another_host_is_refused_before_anything_is_sent`,
  `plain_http_to_this_machine_is_accepted_in_its_mapped_form_too`,
  `the_docker_api_call_answers_the_host_and_needs_instance_admin` (docker_tests.rs),
  `no_docker_call_goes_over_plain_http_to_another_host` and
  `docker_services_call_the_host_admin_api_and_keep_the_container_id` (moqui-git `service/script_ports_tests.rs`),
  `loopback_hosts_are_this_machine_only` (moqui-lib `net.rs`).
- **Map:** edited in this branch (the lead asked for these map lines in this part):
  - `docs/security/Attack-Surface-Outbound.md` rows "CI Docker driver" and "Instance Docker Engine API": the transport
    is now `call#DockerApi` on `DockerHost`; plain http only to loopback (`localhost`, 127.0.0.0/8, `::1`,
    `::ffff:127.x`), refused otherwise before anything is sent; auth column names the TLS client certificate; notes
    column: `INSTANCE_ADMIN`, not remote, refused in sim mode, fence `RemoteCall`.
  - `docs/security/Attack-Surface-Tools.md` "Docker Engine API" bullet: calls go through `call#DockerApi` on the CI
    driver's client; unix, https with the TLS fields, or loopback-only plain http (SEC-OUT-08). The stale "writes the
    whole request, with each Env value, to the server log" is replaced by "logs the image and the names of the Env
    entries and host settings, not their values (SEC-TLS-09)". The registry-token bullet adds "as every Docker call
    does".
  - `docs/security/Attack-Surface-Git.md:99` (Pipelines intro): "plain HTTP to this machine only; plain HTTP to
    another host is refused, SEC-OUT-08". `:131`: "`http` is taken only to a loopback `hostAddress` ..., and to any
    other host `DockerHost::of` refuses it before anything is sent, for a CI run and for the hosted-instance services'
    `call#DockerApi` (SEC-OUT-08)".
  - Also `docs/interfaces/Pipelines.md` protocol table (http row: loopback only) with a line on `call#DockerApi`, and
    the `ServerEntities.xml` InstanceHost comments (TLS fields serve both; the `LocalDockerTLS` example shows them).
- **Test:** failed before / passes after. Checked by switching the new guard off (an env-gated `SEC_OUT08_OFF` arm,
  removed before commit) and running the two refusal tests: both FAILED, with
  `192.0.2.10: HTTP POST http://192.0.2.10:2375/v1.40/containers/create failed` (CI driver) and
  `Error connecting to Docker host H1: HTTP POST http://192.0.2.10:2375/v1.40/images/create failed` (init#InstanceDocker:
  the image pull with its `X-Registry-Auth` was sent over plain http). With the guard on, all 13
  `ci::driver::docker` and `service::script_ports` tests of moqui-git pass, the unix socket test
  (`a_host_is_reached_over_a_unix_socket`) and the TLS PEM test (`a_host_row_that_cannot_be_reached_says_why`)
  included.

## Runs
- `cargo test -p moqui-git --lib -- ci::driver::docker service::script_ports`: 13 passed.
- `cargo test -p moqui-lib --lib net::`: 4 passed. `cargo test -p moqui-core --lib -- service::script_ports_tests
  service::registry_token`: 10 passed.
- `cargo lint`: clean.
- `./moq test-framework`: everything passed except `cargo test --workspace` (exit 101), from one failure:
  moqui-host `it` `acme::https_starts_for_a_name_set_up_with_acme_and_answers_only_its_challenge` ("no HTTPS
  listener": something answered on its free port during the full run). Rerun alone: passes (1 passed). Unrelated
  flake. Other lines: scripts/moq-test.sh, moqui test (framework), moqui test demo, test-client webroot --offline,
  dev-aide --offline, --serve (framework, 158 features) all passed.

## Behaviour changes (user visible)
- Plain http to a non-loopback Docker host is refused for hosted instances and CI runs (the owner's decision).
- The hosted-instance services now send under the API version `/v1.40/...` (as the CI driver), not unversioned paths.
- A bare IPv6 `hostAddress` is now bracketed in the URL (it was an invalid URL before).
- `hostProtocol` is read case-insensitively.
- `start#`, `stop#`, `remove#InstanceDocker` report "No InstanceHost found for AppInstance ..." as an error instead of
  failing in the script.
- A connection failure is one message error from `call#DockerApi` ("Error connecting to Docker host H: ..."); in
  `init#InstanceDocker` a failed image pull connection now stops before the container create (the service facade does
  not run a service after an error, as in Java), where before it tried the create too.
- `call#DockerApi` adds `reasonPhrase` to the planned outputs, so the services keep their messages.
- Defaults kept: `adminPort` 2375 for the hosted-instance services when the row has none (CI keeps the scheme's port).

## Specs that use an InstanceHost (would they break?)
- `runtime/components/base/tools/test/HostedInstances.spec.js`: no http host (it checks a missing host type). Unaffected.
- mr-mantle `test/smithy/SmithyDeployments.spec.js` (`SDP_FAKE`) and `test/smithy/SmithyPipelines.spec.js` (`SPL_FAKE`):
  `hostTypeId` `fake`, which never reaches `DockerHost`. Unaffected.
- No spec in base, dev, or the addon repos (mr-boss, mr-home, mr-mantle, mr-marble, mr-pass) has a non-fake host type
  or plain http to a non-loopback host. Rust tests: moqui-git `ci_tests.rs` uses `fake` hosts only.

## New
- None found.
