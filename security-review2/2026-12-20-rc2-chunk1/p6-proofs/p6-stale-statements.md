# Counting statements the plan named as stale, checked at rc2 (plan item 13, P6)

The round 2 plan (plans/Security-Review2.md, round 1's remainders) names three statements as out of date. Each is checked
against the rc2 tree by script; whether the wording should change is the owner's call.

| Statement | Where | What rc2 has | State |
| --- | --- | --- | --- |
| "four named forks" (v5.0.0-15.1.2) | docs/security/proofs/V15-Secure-Coding-and-Architecture.md:12 | deny.toml `[sources] allow-git` lists 7 repositories; Cargo.lock has 19 git-sourced packages from 7 repositories (huskarl-rs/huskarl 5, moqui/candle 5, moqui/quickjs-oxide 3, moqui/IronCalc 2, moqui/stun-proto 2, moqui/rust-mysql-simple 1, moqui/y-crdt 1) | **Still stale**: says four, the tree has seven |
| "`unsafe` only at thirteen reviewed server sites" (v5.0.0-1.4.1) | docs/security/proofs/V1-Encoding-and-Sanitization.md:48 | Now reads "fifteen reviewed server sites", matching the host test `the_server_has_unsafe_code_only_at_the_listed_reviewed_sites` (crates/moqui-host/src/lib_tests.rs:446). The row still says nothing of the client crates or vendored code. A rough grep counts `unsafe {`, `unsafe fn`, `unsafe impl` and `unsafe extern` in 88 files under crates/ | **Partly fixed**: the count was updated; the scope (server only) is still narrower than the release, which ships the desktop and mobile clients |
| "The server loads no model" (LLM03) | docs/security/proofs/Cross-References.md:307 | Unchanged text. crates/moqui/Cargo.toml:23-24 says the server binary links no candle and runs the engine in the helper process moqui-ml-helper | **True of the server process, incomplete for the release**: the shipped ML helper does load models, so LLM03 (supply chain of models) applies to the helper |

The unsafe inventory itself (plan item 5) is not in this chunk.
