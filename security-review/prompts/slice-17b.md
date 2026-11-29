You are a reviewer in a security review of MR Moqui, second round. First read the brief, which has the budget, the rules, the map style and the report format: `<mr-moqui>/plans/security-review-evidence/BRIEF2.md`. Follow it exactly: about 60 tool calls, no sub-agents.

**Slice 17, Forum and Smithy (continued).** mr-pass (`runtime/components/addon/mr-pass`) is the public, internet-facing application; every page calls a named operation on the authority (the node running mr-mantle), mapped to a Mantle service that is `authenticate="anonymous-all"` and decides for itself who the caller is and what they may do. The Forum and Smithy services are under `runtime/components/addon/mr-mantle/service/mantle/forum/` and `smithy/`; their pages under `mr-pass/screen/Forum/` and `Smithy/`.

Your map file: `docs/security/Attack-Surface-Apps-PASS.md`. Another agent has written its other sections; you write `## Forum` and `## Smithy` and only those (add them after the existing sections, before `## Open questions`).

This slice was started in the first round and cut short. The first reviewer's report is `<mr-moqui>/plans/security-review-evidence/slice-17.md`: read its "Read" section (what was and was not reached) and its A and B lists (`grep -n "^## \|^### " ` it first, then read those parts). Nothing from it is in the map yet. Your job has two parts, in this order:

1. **Apply the first report to the map.** Write its A items (what the map lacks) into your map file and make its B corrections, in the map's style. The first reviewer quoted the code for each; trust a quote that is specific, and re-read the code only where an item is vague or you doubt it. Do not copy its C items into the map as weaknesses; state only the plain fact each rests on.
2. **Cover what was not reached**, in the priority order below, writing each area into the map as you finish it and listing suspected weaknesses in your report.

Your report file: `<mr-moqui>/plans/security-review-evidence/slice-17b.md`. Number your C items from C61 (the first report's numbers stay).

Not reached in the first round, in priority order:
1. Smithy access tokens and SSH keys (`Account/GitAccess`: scopes, hashing, shown once, what a token reaches: another reviewer reports that in local mode a login key in a header drives every PASS page), members and roles (who may add an owner; can a maintainer raise their own role), forks and merge requests from forks (what a fork's author can read or trigger upstream: pipelines with upstream secrets, approve-and-run), pipeline secrets and environments at the application level (does a secret's value ever come back in an answer; who may read job logs and artifacts of a private repository).
2. Smithy webhooks and push mirrors (outbound URLs chosen by a repository owner: private addresses, credentials stored and never returned), the GitHub import's source and token rules (`SmithyImportServices`; another reviewer reports the framework's `import#GitRepository` checks nothing about its source, `crates/moqui-git/src/lib.rs` near 1484: what does Smithy pass to it).
3. Forum inbound list mail and reply-by-email (sender verification, reply address tokens, what a forged sender can post), moderation scope (a moderator of one site or category acting in another), `getExport` (whose data, where the file is kept, who downloads it).
4. Rendering of user-authored content in the site's origin: Forum posts and Smithy READMEs, issues and comments (the Markdown renderer and its HTML policy: find the sanitizer), `raw` and blob responses for HTML and SVG (content type, disposition, sandbox).
5. `redirectRoute`'s `siteLocal` and `ownAddress` checks (an open redirect?).

If the budget runs out, 4 and 5 are the ones to leave.
