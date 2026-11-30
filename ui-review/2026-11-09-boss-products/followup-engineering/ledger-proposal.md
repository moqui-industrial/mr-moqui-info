# Engineering coverage ledger proposal

Proposed replacements for the current §6 rows, based on the final saved engineering receipts. This is an ignored evidence artifact, not a plan edit. Each activity remains `exercised / partial` because these are representative activities and recovery branches, not a complete role × route × mode matrix. Coordinator-owned terminal observations still need their final receipts merged as noted below. Actual 200% zoom is now **user-excluded**, not an unresolved tooling attempt.

| Activity | Status | Outcome / recovery / mode gaps | Evidence / findings |
| --- | --- | --- | --- |
| PRD-12 — Stock/policy | exercised / partial | Policy/tracking save/reload, three projection horizons and scoped kit ATP=3 passed. Standard Summary/Projection/Policy returned the owned product without foreign stock. Cancel and invalid minimum preserved input/no rows; corrected 2/5/3 policy survived loss of facility scope, with facility owner restored. Products Movements/Reservations direct routes omit operational content; real Warehouse routes show the owning views. Coordinator observed actual terminal 15 on-hand / 12 ATP / 3 held, three projected quantities of 12, and policy 9→10→9 with reloads. Remaining stock permutations unsampled. | 007, 016, 026; stock-kit/projection; followup-standard-stock-finance, followup-stock-recovery, followup-boundaries; coordinator terminal receipt |
| PRD-13 — Methods | exercised / partial | Import/revise/release method/routing walk passed. Equipment and skill requirements persisted with quantities; negative quantity refused while retaining the draft. Saved draft/released operation readback now names both resources and counts, with durations only for authorized viewers. Actual Products and Manufacturing editor/reader counterparts passed; 390px retains two columns and has no page overflow. Minute-based routing was consumed by the costing lot. Remaining resource/type and terminal edit permutations unsampled. | 028; method walk; followup-routing-resources/readback-after/manufacturing-resources/routing-phone; ProductsMethods 21/21 |
| PRD-14 — Cost roll-up | exercised / partial | Purchased and manufactured roll-ups passed: main 146.25, materials 101.25, by-product allocation 48.75, substock 11 and raw 4. Changed efficiency refused stale save/no extra draft and was restored to 100. A 500g and 0.5kg lot both gave USD2.00; temporary dated USD→EUR 0.8 gave EUR1.60, while incompatible units and missing FX were named. Minute routing reconciled material16 + labor18 + machine4.50 + overhead2.25 = USD40.75. New calculations remained previews with no stock/GL rows. Remaining basis/mode permutations unsampled. | manufactured-review; followup-rollup-unit-currency, followup-minute-cost-components; separate estimator/approver |
| PRD-15 — Standard/finance handoff | exercised / partial | Independent standard approvals and PDF outputs passed. Revaluation Cancel/stale preview wrote nothing; exactly one authorized disposable post changed unit cost10→8 at unchanged quantity5, balanced ledger10/10, and identical retry created no extra event. Manufactured approval created zero stock/GL events. Standard valuation denies cost-read-only and permits the GL holder with Preview available. No further post was invoked; additional postings intentionally excluded. Merge coordinator's actual terminal preview receipt before closing mode continuation. | finance-recovery/outcome; manufactured-review; followup-standard-stock-finance |
| PRD-20 — Import/resume | exercised / partial | Actual UTF8 quoted upload, durable mapping and partial apply→correct failed row→resume passed, as did sales/supplier kinds and opposite-role refusals. A real edit grant revoked after validated preview refused Apply/Confirm with a named authority error and no Product; restored membership allowed the same run to apply one row once. Over-2MiB, over-5000-row and malformed UTF8 inputs refused by name, followed by successful Unicode staging. Actor-private/stale/cancel/idempotency and CSV outputs passed earlier. Merge coordinator's terminal upload/paste continuation; remaining input-format permutations unsampled. | 013, 029; resumed-import-file-retry/kinds; followup-import-revoked, followup-import-limits, followup-import-cleanup |
| PRD-21 — Catalog checks | exercised / partial | Home/readiness/retry/rerun, filtered three errors / three issues, independent unavailable record while a known product continues, zero-issue results and severity-bearing CSV without Retry passed. Prepared one disposable missing-name record with exactly one required-fields error for the coordinator's actual terminal fix/rerun. Preparation is not terminal interaction proof; merge that final receipt. Remaining check/data/mode permutations unsampled. | 011, 025; resumed-checks-recovery-after; followup-tui-check-fixture |
| PRD-22 — Settings/consumers | exercised / partial | Existing four flags persisted/restored; stale/invalid currency refused. Isolated future EUR start, duplicate-start refusal, canceled JPY and changed GBP invalidating a prepared import→revalidate/apply passed; prior defaults restored. Variant/identifier/cost consumers sampled. This engineering followup changed no catalog settings. Merge catalog agent's restored batch-limit receipt and coordinator's actual terminal settings continuation; remaining consumer permutations unsampled. | settings-dated recovery; catalog settings/cost evidence; sibling and coordinator receipts |
| PRD-23 — Access/scope | exercised / partial | Owner/store/facility reads and outputs, valid-payload Products mutation refusals with forged appRoot, and real Commerce/Warehouse/Purchasing positives passed. Direct Products Movements/Reservations return200 parent-only with operational values absent, versus real Warehouse200 owning views. Forged Products repairCost returns named500 and leaves cost8/quantity5 unchanged; catalog-only valuation choice helpers403 versus owning Accounting/Warehouse holders200 with nonempty options. Live revoked import grant after preview refused, then restored grant succeeded. Prior temporary profile/location/grants and new facility owner/FX/grants restored. Full role × route × mode matrix unsampled. | 006, 007, 015–017, 024; boundaries/paired bytes; followup-boundaries, followup-import-revoked |
| PRD-24 — Cross-app/modes | exercised / partial | Admin Settings/Health and Insights report/attention reach the intended Products context; one Back now verified for all four, including Health's exact query-bearing origin. Catalog-only Insights denied. Manufacturing is a second resource-readback consumer, with editor/reader duration separation; Commerce stock, shared Chatter and translation recovery consumers passed earlier. Standard stock/valuation authority pair and native 390px resource readback observed. Merge coordinator's actual terminal continuations; unsampled mode branches remain explicit. Actual200% zoom is user-excluded. | 002, 008, 018, 023, 026, 028; history-live; followup-health-back, followup-manufacturing-resources, followup-standard-stock-finance, followup-routing-phone |

## Coordinator receipts still to merge

- Actual terminal nested Stock/BOM navigation after PRD-UI-026; a TUI render or prepared path alone is not keyboard proof.
- Actual terminal finance preview only; no additional post.
- Actual terminal import: truthful file-upload availability and pasted staging.
- Actual terminal `UI_TUI_CHECK_FOLLOW` edit/name correction and checks rerun to zero.
- Actual terminal catalog settings preparation/edit/restore. Variant batchLimit restoration belongs to the catalog agent; this worker did not change it.

## Exact focused verification

PRD-UI-028 reused existing `ProductsMethods` fixtures/renders. The original missing-resource-text assertion failed on baseline; final green was **21 features passed, 0 failed/ignored/skipped, 2 specs, 12.95s wall, 4.6s mr-boss feature time** (`products-method-resources-red.log`, `products-method-resources-green.log`). Final two-column mobile refinement and resource-owner name filtering were peer-reviewed by the pricing worker. No new registered acceptance journey was added.

The final scratch `EngineeringFollowup` runs each passed 1/1:

| Final log | Feature seconds | Purpose |
| --- | ---: | --- |
| followup-boundaries.log | 0.21 | Direct owning-context routes, choices and repair refusal |
| followup-health-back.log | 2.97 | Actual Health→Products→one Back |
| followup-import-revoked.log | 3.83 | Live grant revocation/refusal/restoration/apply once |
| followup-import-limits.log | 3.32 | File size/row/UTF8 limits then valid staging |
| followup-standard-stock-finance.log | 0.62 | Standard stock and valuation authority pair; no post |
| followup-rollup-unit-currency.log | 3.67 | Grams/kilograms/datelimited FX and missing bases |
| followup-routing-resources.log | 8.48 | Persist equipment/skill, negative recovery; baseline readback defect |
| followup-routing-readback-after.log | 3.47 | Corrected Products draft/released/editor/reader readback |
| followup-stock-recovery.log | 6.15 | Cancel, invalid minimum, lost facility scope and restore |
| followup-manufacturing-resources.log | 3.89 | Manufacturing editor/reader second consumer |
| followup-minute-cost-components.log | 2.36 | Minute routing cost components; preview only |
| followup-routing-phone.log | 2.76 | Final two-column 390×844 readback; no page overflow |
| followup-tui-check-fixture.log | 0.01 | Preparation only: one missing-name check issue |
| followup-import-cleanup.log | 0.00 | Restore early aborted disposable account membership |

The first twelve are outcome probes; the final two are preparation/cleanup. Old `failed-*.png/.txt` files retained alongside final green receipts include selector/harness failures, not additional unresolved product findings. `EngineeringFollowup.oneoff.spec.js` records the scratch probe provenance. No full gates or builds were run by this worker during this followup.

## Cleanup and boundaries

- The previously authorized finance post remains the only revaluation post. Final Standard probe still found one BOSS_PRD_PACK book event; neither new cost preview saved a draft or created product stock/ledger rows.
- Temporary future-dated FX records were deleted in `finally`; no existing exchange rate was changed. The disposable stock facility owner was restored to Services. Original BOSS stock/cost data was not changed by these followup probes.
- Both the final revoked-import account membership and an earlier aborted disposable account100051 membership were restored. Temporary earlier boundary grants, supplier profile, asset location and work-center efficiency100 were already restored in their prior receipts.
- Disposable products, equipment, skill, route100044, BOM100153, approved standards and import rows/accounts remain as review fixtures in the isolated review DB. They were not all deleted and should not be described as such.
- This worker changed no user preference or catalog setting in the followup. The coordinator separately reported terminal stock minimum9→10→9 with reloads. Other agents' settings restores require their own receipts.
- No owned test/build process is running. The coordinator retains the disposable server. No push, physical printing or external delivery occurred. Actual200% zoom is expressly user-excluded.

## Static-lead disposition deltas

- `Newer shared tabs/inherited transitions`: replace old “InventoryValuation repairCost/choice branches unprobed” with the exact refusal/holder outcomes above. The owning repair mutation was deliberately not executed because it would add a financial write; no Products bypass was observed.
- `Warehouse-only Stock tabs`: direct Movements/Reservations are now observed to omit their operational content in Products despite HTTP200; real Warehouse holders show the views. Do not claim all three routes return403. The previous Locations relocation/refusal pair remains valid.
- History/Health: replace “Health return not sampled” with the native one-Back exact-origin receipt.
- Role/mode completeness: retain bounded unsampled matrix wording; replace actual200% zoom “unverified” with “user-excluded this pass.”

## Final coordinator terminal closure

Coordinator subsequently reported actual terminal stock/policy, method tabs, finance preview (quantity5, cost8, zero adjustment, no Post), import pasted staging and checks fix/rerun to zero passed. Settings Catalog consecutive saves/restoration and Variant1000→999→1000 with F5 passed after PRD-UI-034; copy fields retained. Its existing ProductsCatalog regression passed14/14 (new feature0.21s;6.4s feature time/14.12s wall), screen lint1280files/35076sites/0parse failures. `settings-terminal-after.log` archives the settings retest.

Actual terminal routing release then confirmed PRD-UI-035, while Qvt release counterparts were correct. Nine success responses now clear the terminal's hidden historical date. Existing ProductsMethods regression passed21/21 (13.4s feature time/20.96s wall on debug), final lint1280files/35085sites/0parse failures. Independent peer review approved both settings and routing batches. Coordinator's final terminal Save/F5 showed the new routing operation, one released/zero drafts, and empty asOfDate without fresh Go; routing commit0ccbe6b4. See `routing-redirect-lead/disposition.txt` and `tui-routing-before-after.log` for the mode distinction and final receipts.

The main disposable server is now stopped and all terminal clients closed by the coordinator. This worker has no remaining processes, planned tests, probes or source edits. Full end gates remain coordinator-owned. The separate Retail40.75 terminal roll-up outcome should be merged only from the coordinator's own final receipt; this worker supplied its exact fixture inputs but did not observe that interaction.

The PRD034 regression subsequently received a test-only isolation refinement: its three policy cases now use a dedicated internal organization, created through the existing scoped administrator fixture helper, instead of Services. This removes shared-history/order sensitivity without changing product behavior, cases, assertions or restoration. Standard full-suite workers already use separate database copies and run their specs/features serially; no parallel policy race was found. Focused release ProductsCatalog passed14/14 (new feature0.13s;3.3s feature time/20.27s wall including worker restore), independent catalog peer approved, and diff check passed. Receipt: `settings-isolated-org-green.log`. No new UI finding, builds or full gates were introduced.
