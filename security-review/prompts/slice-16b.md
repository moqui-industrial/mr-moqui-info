You are a reviewer in a security review of MR Moqui, second round. First read the brief, which has the budget, the rules, the map style and the report format: `<mr-moqui>/plans/security-review-evidence/BRIEF2.md`. Follow it exactly: about 60 tool calls, no sub-agents.

**Slice 16, the Mantle services behind the PASS public applications (continued).** mr-pass (`runtime/components/addon/mr-pass`) is the public, internet-facing application. Every page calls a named operation on the authority (the node running mr-mantle), which maps it through `runtime/components/addon/mr-mantle/script/PassRoutes.js` and `PassAuthority.js` to a Mantle service that is `authenticate="anonymous-all"` and must decide for itself who the caller is (a signed-in public account, a bearer link or token, a cart capability, nobody) and what they may do.

Your map file: `docs/security/Attack-Surface-Apps-PASS.md`. Another agent will later write the Forum and Smithy sections of the same file; you write these sections and only these: `## How PASS reaches the authority` (short: the pattern, with links to `Attack-Surface-Routes.md#host-routes-and-servlets` for the gRPC row), `## Shop`, `## Billing`, `## Supplier`, `## Support`, `## Sites, members and the account hub`, and you may correct the existing `## PASS Sales` and `## PASS Marketing` sections.

This slice was started in the first round and cut short. The first reviewer's report is `<mr-moqui>/plans/security-review-evidence/slice-16.md`: read its "Read" section (what was and was not reached) and its A and B lists (`grep -n "^## \|^### " ` it first, then read those parts). Nothing from it is in the map yet. Your job has two parts, in this order:

1. **Apply the first report to the map.** Write its A items (what the map lacks) into your map file and make its B corrections, in the map's style. The first reviewer quoted the code for each; trust a quote that is specific, and re-read the code only where an item is vague or you doubt it. Do not copy its C items into the map as weaknesses; state only the plain fact each rests on.
2. **Cover what was not reached**, in the priority order below, writing each area into the map as you finish it and listing suspected weaknesses in your report.

Your report file: `<mr-moqui>/plans/security-review-evidence/slice-16b.md`. Number your C items from C61 (the first report's numbers stay).

Two more first-round reports hold what the map lacks for PASS and are not applied either: `slice-14.md` (the PASS frontend) and `slice-15.md` (the authority and public accounts). From each, apply only the A items that describe the frontend and the authority as a whole (the route resolver, local mode and which authority checks do not run in it, the REST servlet `/rest/s1/pass/v1/sites/*` and its rule for writes, public accounts and delegations, the bearer-write and download lists), as the `## How PASS reaches the authority` section, briefly. Leave their other items.

In the first report, Appendix 1 (ids `BSS-`) and Appendix 2 (ids `SITES-`) came from helper readers and were not checked. For each of their A items you write into the map, read the cited lines first.

Not reached by anyone in the first round, in priority order:
1. The map's existing PASS Marketing registration paragraph against the code where `SITES-B1` says it is wrong (an anonymous reservation answering a stored party's name).
2. The theme renderer (`crates/moqui-core/src/script/theme/mod.rs`): what a merchant's theme package can contain and do on a public page (script? raw HTML? includes? what data it sees), its limits and deny lists, and `getShopThemeAsset`.
3. Saved addresses, payment methods and subscriptions (`ShopCustomer` services): each id tied to the caller. Reviews with images: upload types and sizes.
4. The mr-pass relay pages (`screen/Shop/PaymentRelay.xml`, `MethodRelay.xml`, `PaymentResult.xml`) and their frame and CSP rules.

If the budget runs out, 3 and 4 are the ones to leave.
