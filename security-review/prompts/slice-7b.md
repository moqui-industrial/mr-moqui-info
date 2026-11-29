You are a reviewer in a security review of MR Moqui, second round. First read the brief, which has the budget, the rules, the map style and the report format: `<mr-moqui>/plans/security-review-evidence/BRIEF2.md`. Follow it exactly: about 60 tool calls, no sub-agents.

**Slice 7, mail (continued).** Your map file: `docs/security/Attack-Surface-Mail.md`.

This slice was started in the first round and cut short. The first reviewer's report is `<mr-moqui>/plans/security-review-evidence/slice-7.md`: read its "Read" section (what was and was not reached) and its A and B lists (`grep -n "^## \|^### " ` it first, then read those parts). Nothing from it is in the map yet. Your job has two parts, in this order:

1. **Apply the first report to the map.** Write its A items (what the map lacks) into your map file and make its B corrections, in the map's style. The first reviewer quoted the code for each; trust a quote that is specific, and re-read the code only where an item is vague or you doubt it. Do not copy its C items into the map as weaknesses; state only the plain fact each rests on.
2. **Cover what was not reached**, in the priority order below, writing each area into the map as you finish it and listing suspected weaknesses in your report.

Your report file: `<mr-moqui>/plans/security-review-evidence/slice-7b.md`. Number your C items from C61 (the first report's numbers stay).

Not reached in the first round, in priority order:
1. `send#EmailTemplate` (`runtime/components/base/framework/service/org/moqui/mail/EmailServices.xml`, `anonymous-view`) and the other send services: every way each is reached (grep the screens, REST files and scripts for callers), and who chooses the recipient, the sender and the body. Header injection through a subject, a name or an address taken from input. `send#ScreenRenderEmail` and the `emailScreenAsync` transitions of `runtime/components/base/webroot/template/screen/BasicTransitions.xml` (a `read-only` transition that mails a rendered screen to a request-given address: which screens include it).
2. The draft and send path of the BasicComms Inbox (`runtime/components/base/basic-comms/screen/BasicComms/Inbox/`, the compose and send services): can a user send as an address or an account that is not theirs; `find#Messages` and the draft services' account check.
3. System mail that carries links or tokens (password reset, invitations, share links, the new-device notice): the token's lifetime and single use, and what the link's host is built from (a `Host` header?).
4. MX delivery and the queue (`crates/moqui-mail/src/mx.rs`, `crates/moqui-host/src/smtp_queue.rs`): TLS policy, what a remote MX can make the server do, retry bounds. SPF, DKIM, DMARC and ARC verification of inbound mail and DKIM signing (`mail_dkim_key`): where each result is used and what is trusted on a failure.
5. MIME parsing limits (depth, part count, sizes, header length) for inbound mail and for a synced mailbox.

If the budget runs out, 4 and 5 are the ones to leave.
