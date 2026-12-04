# Purchasing, Warehouse and Products review

The December 4 activity tables in the three application plans name outstanding steps by activity. The shared release instance used a fresh seeded database on port 8191. The Warehouse and Manufacturing framework retests used a second fresh database on 8195 and the rebuilt default debug executable. Identical numeric IDs can denote different records across these instances.

| Application | Current-run coverage | Confirmed findings |
| --- | --- | --- |
| Purchasing | 31 of 31 activity IDs visited. 23 exercised in part, 8 inspected. Buyer and receiver reopened shipment 100054 for the same order. Manufacturing and Purchasing reconciled 0.25 service acceptance on PO 100052:01. | PUR-UI-001 and PUR-UI-002 fixed and retested. PUR-UI-003 remains open at P2. |
| Warehouse | 36 of 36 activity IDs visited. 28 exercised in part, 8 inspected. Count BOSS_WH_COUNT posted one adjustment. Four hinges were packed into package 1 and shipment BOSS_WH_SHIP_PACK reached Packed. | WH-UI-001 fixed and retested for three Warehouse roles and Manufacturing. |
| Products | Seven current-run activities. PRD-01 passed its named spot check. PRD-02, 07, 15, 22, 23 and 24 exercised in part. Sales and Commerce mounted price outputs returned HTML and PDF. Independent and author approvals were checked with the dated exception off and on. | PRD-UI-041 remains open at P2. Settings history displays epoch milliseconds after two edits. |

## Evidence by finding

- PUR-UI-001. The purchase-order filter had no submit control. After correction buyer, filter-only administrator and combined filter/all-organizations actor applied a permitted organization, opened an order and returned to the active filter. See [before](pur30-combined-no-submit.png), [filtered](pur30-combined-filtered.json) and [after Back](pur30-combined-back.json).
- PUR-UI-002. An independent purchase-request approval returned HTTP 400 because the form generated a retry key longer than 40 characters. The same blocked request later approved. The final bounded key preserved request/revision/actor identity and the new approval and reasoned refusal both persisted. See [before](pur05-review-decision-messages.json), [approval](pur05-final-approve-result.json) and [refusal](pur05-final-refuse-result.json).
- PUR-UI-003. A fresh draft order canceled before placement showed checkmarks for placement, approval, sending and completion. Its history and document section showed it was never sent. See [canceled clone](../production/pur14-clone-cancelled.json).
- WH-UI-001. Standalone transfer, receipt and stock-request forms were disabled for the same actors who could use the ordinary dialogs. Their compiled template and per-request availability keys differed. The corrected transfer and stock request persisted; two receipt entries returned the same shipment. Manufacturing also posted stop 100000. See [before](wh28-quick-compare.json), [after](wh28-quick-after-compare.json), [transfer](wh28-quick-persist.json), [receipt](wh10-quick-reopened.json), [stock request](wh29-quick-persist.json) and [Manufacturing evidence](../production/).
- PRD-UI-041. Catalog Settings’ current policy showed a readable date and its history table showed raw epoch values. The active settings and approval decisions were correct. See [dated edit](prd22-other-saved.png) and [restored configuration](prd22-final-restore.json).

## Verification and open branches

The three initial browser regressions passed. The extended purchase-order browser regression passed after the filter correction. PurchasingRequests passed all four features after the decision correction. Both focused framework cases passed and the final screen-expression lint found zero parse failures across 2,449 files. The default debug server build succeeded. An initial Lite-with-devtools build failed in unrelated terminal feature guards before the default build. See [test outcomes](supply-regressions.txt).

Inspection-only rows, untaken branches and variants are identified in the application plans. These include Purchasing bill matching, Warehouse partial transfer receiving and stock allocation, a supplier map with saved coordinates, and Products finance preview/post. The inventory accountant reached the dated estimate’s valuation handoff and saw that revaluation was disabled in Accounting configuration. See [valuation result](prd15-finance-revalue.json).

The catalog and warehouse working-facility settings were restored. Eight temporary memberships were ended and the two ad-hoc grants removed; two empty review groups remain in the disposable database as history. See [cost and Purchasing scope roles](temporary-role-restore.json), [price and Sales roles](temporary-price-role-restore.json) and [working facility](wh01-facility-restored.json).
