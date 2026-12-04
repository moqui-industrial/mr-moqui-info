# BOSS UI review · December 4, 2026

The 15 app ledgers cover 16 applications. The review began on the supplied release build, framework `5ecb33cae`, mr-boss `e8a8f1d9` and Mantle `8bf3624c`. Reviewers used fresh disposable demo databases. Records with the same numeric ID on different instances can represent different transactions. Desktop, narrow browser and 120-column terminal observations identify their role and surface in the linked receipts.

## First live reviews

The numeric columns count whole numbered activities. A partially exercised activity has a live result and at least one named outstanding branch. An inspection records what the role could see. A fully exercised activity met the scope in its ledger. Blocked counts refer to the whole activity. Missing fixtures, devices, recipient roles and untested recovery steps are recorded on individual rows.

| Application | Numbered | Exercised | Partial | Inspected only | Blocked | Supporting inspection |
|---|---:|---:|---:|---:|---:|---|
| [Admin](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-admin.md) | 9 | 1 | 8 | 0 | 0 | inspected |
| [Commerce](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-commerce.md) | 33 | 0 | 27 | 6 | 0 | — |
| [Customer Service](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-customer-service.md) | 35 | 0 | 33 | 2 | 0 | — |
| [Insights](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-insights.md) | 7 | 0 | 7 | 0 | 0 | inspected |
| [Maintenance](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-maintenance.md) | 9 | 0 | 9 | 0 | 0 | exercised / partial |
| [Manufacturing](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-manufacturing.md) | 32 | 0 | 31 | 1 | 0 | — |
| [Marketing](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-marketing.md) | 10 | 0 | 10 | 0 | 0 | exercised / partial |
| [People](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-people.md) | 10 | 1 | 9 | 0 | 0 | exercised / partial |
| [Purchasing](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-purchasing.md) | 31 | 0 | 23 | 8 | 0 | — |
| [Sales](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-sales.md) | 9 | 0 | 7 | 2 | 0 | exercised / partial |
| [Warehouse](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-warehouse.md) | 36 | 0 | 28 | 8 | 0 | — |
| **Numbered total** | **221** | **2** | **192** | **27** | **0** | |
| **Supporting total** | **6** | **0** | **4** | **2** | **0** | |

## Previously reviewed applications

Four earlier ledgers contain 105 numbered activities. This pass revisited 34 distinct IDs. Each earlier result retains its original date.

| Application | Current sample | Examples |
|---|---:|---|
| [Accounting](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-accounting.md) | 6 | Posted journal, restored approval preference and tolerance, independent hold release, payment approval, closed-period keyboard recovery and terminal 1099 results. |
| [Drawers, Commons and Comms](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-drawers-commons.md) | 13 | Launcher, private contacts through locking, public file-link revocation, calendar credential revocation, and a saved Knowledge whiteboard reopened in Comms. |
| [Products](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-products.md) | 7 | Product spot check, dated cost approvals and mounted price outputs. |
| [Projects](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-projects.md) | 8 | Home, repository access, diff view, staffing and time-offering retests. |

## P1 corrections

| Finding | Verified outcome |
|---|---|
| [ADM-UI-001](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-admin.md) | Operations and Backup specialists opened the three authorized tab panels on a fresh database after the grant correction. |
| [PUR-UI-001 and PUR-UI-002](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-purchasing.md) | The order filter applied and survived Back. Independent request approval and refusal both persisted. |
| [WH-UI-001](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-warehouse.md) | The Warehouse receiver, reader and mover submitted the standalone receipt, stock request and transfer forms. Manufacturing posted downtime through the same repaired framework path on the rebuilt debug executable. |
| [MFG-UI-002](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-manufacturing.md) | A buyer saved subcontract pricing without changing planner-owned vendor custody. |
| [CS-UI-002](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-customer-service.md) | The service agent selected a charge currency and saved the previously blocked warranty decision for the organization without a default. Maintenance recorded the same handoff on MNT-09. |
| [PPL-UI-001](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-people.md) | The payroll operator opened a saved run and returned to its list on the same host. |
| [MFG-UI-003](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-manufacturing.md) and [MNT-UI-001](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-maintenance.md) | The planner opened a complete traveler and pick sheet. The technician opened work instructions with signoff. |

## Findings left open

New P2 findings cover a return-photo submission that returns HTTP 500 (CS-UI-001), the initial Customer360 pane (CS-UI-003), the inspection-template filter label (MFG-UI-001), dates displayed as milliseconds (PRD-UI-041), completion marks on a cancelled purchase-order draft (PUR-UI-003), and a delivery marked Not known after the send service skipped it (INS-UI-001). DC-UI-046 records two private-contact form fields with the same Name label at P3. Accounting’s earlier ACC-UI-041 keyboard issue and ACC-UI-028 terminal feedback remain open on the retested branches. The prior ledgers retain their other findings and outstanding variants.

## Evidence and verification

- [Purchasing, Warehouse and Products](supply/review-results.md) include cross-app receipts and the focused framework regressions.
- [Customer operations](customer/manifest.md) covers Commerce, Customer Service, Marketing and Sales.
- [Production regression receipts](production/regressions.txt) accompany the Manufacturing, Maintenance and Projects ledger entries.
- [Admin](coordinator/ADM.md), [People](coordinator/PPL.md), [Accounting](coordinator/ACC.md), [Insights](coordinator/INS.md) and [Commons and Comms](coordinator/DC.md) identify each activity and its observations. [Insights delivery and alert receipts](coordinator/insights/README.md) include the SMTP capture from a loopback relay.
- [Focused Admin and People regressions](coordinator/targeted-regressions.txt) passed 28 of 28. The browser walks and the targeted specialist-panel regression passed. Additional focused application and framework checks are recorded with their findings. No acceptance suite ran.
