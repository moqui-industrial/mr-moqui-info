# BOSS UI review continuation, December 4, 2026

The checkpoint had 27 numbered activities with inspection alone and 192 with partial live evidence. This continuation revisited all 219. The [activity register](coverage.md) links each one to its application ledger. The [checkpoint](../2026-12-04-boss/README.md) covers the earlier 221 numbered entries across these applications, including the two already exercised, and documents the other application ledgers. Supporting inspections are counted separately.

| Application | Inspection only at checkpoint | Partial at checkpoint | Exercised | Exercised with finding | Partial |
| --- | ---: | ---: | ---: | ---: | ---: |
| Admin | 0 | 8 | 8 | 0 | 0 |
| Commerce | 6 | 27 | 28 | 5 | 0 |
| Customer Service | 2 | 33 | 33 | 2 | 0 |
| Insights | 0 | 7 | 7 | 0 | 0 |
| Maintenance | 0 | 9 | 9 | 0 | 0 |
| Manufacturing | 1 | 31 | 32 | 0 | 0 |
| Marketing | 0 | 10 | 8 | 2 | 0 |
| People | 0 | 9 | 9 | 0 | 0 |
| Purchasing | 8 | 23 | 31 | 0 | 0 |
| Sales | 2 | 7 | 9 | 0 | 0 |
| Warehouse | 8 | 28 | 35 | 1 | 0 |
| **Total** | **27** | **192** | **209** | **10** | **0** |

## Reviewer evidence

| Work | Evidence |
| --- | --- |
| Admin, Insights, People, Sales and the Marketing-to-Sales handoff | [Operator receipts and named scenarios](coordinator/README.md) |
| Customer Service, Commerce and Marketing | [Customer operations manifest](customer/manifest.md), [additional Commerce checks](commerce-followup/index.md), [matched public case and files](customer-followup/CS-32-remote-authority.json) |
| Purchasing and supplier portal | [Purchase-to-settlement and supplier evidence](supply/index.md) |
| Warehouse, Manufacturing and Maintenance | [Warehouse](production/wh-executed-scenarios.md), [Manufacturing](production/mfg-executed-scenarios.md), [Maintenance](production/mnt-executed-scenarios.md), [Warehouse cross-app handoffs](warehouse-followup/WH-36-Projects.json) |

## P1 fixes and retests

The checkpoint recorded nine P1 fixes. The continuation confirmed and fixed 15 more.

| Application | Findings | Verified result |
| --- | --- | --- |
| Admin | ADM-UI-003, ADM-UI-004, ADM-UI-005 | Two independently enrolled holders could select and verify each other. A member who replaced a personal key compared the current fingerprints, completed threshold recovery and reopened the original named item in a fresh browser. [Recovery](coordinator/ADM-09-browser-recovery.json) |
| Commerce | COM-UI-001, COM-UI-002 | Published aliases redirected to a live product and withdrawn aliases returned 404. A guest return remained accessible after account verification and produced one USD 7.77 refund after Warehouse receipt. [Commerce ledger](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-commerce.md) |
| Customer Service | CS-UI-004, CS-UI-005, CS-UI-006 | Finance sent the original paid invoice as a copy. A manager corrected the SLA timestamp and saw the old and new values, actor and reason in Analytics. The service administrator reopened Queues and saved both a new queue and a dated rename. [Customer Service ledger](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-customer-service.md) |
| Manufacturing | MFG-UI-005, MFG-UI-006 | The supervisor’s kit reversal withheld cost diagnostics. The three affected print actions produced readable documents. [Manufacturing ledger](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-manufacturing.md) |
| Marketing | MKT-UI-003 | A form-answer rule bound to a published form produced one enrollment and one Sales lead for the same submission. [Cross-app handoff](coordinator/MKT-04-06-joined.json) |
| Purchasing | PUR-UI-004, PUR-UI-006, PUR-UI-007 | Quote comparison exports used the selected quantity, return authorization printed its actual lines, and the buyer invited a second supplier contact. [Purchasing evidence](supply/index.md) |
| Sales | SAL-UI-001 | The reader filtered subscriptions to Orders with no store, reloaded the single matching row and cleared the filter. [Sales ledger](../../../mr-moqui/runtime/components/addon/mr-boss/plan/ui-review-sales.md) |

The application ledgers retain lower-severity observations, including removed-document recovery, preview-host failure feedback, duplicate reversal messages, the Material status-category editor, linked spreadsheet captions, report destinations and date labels. Each dated ledger records the actual role and route.

## Validation and limits

The review used the supplied release, disposable databases, separate role sessions, generated documents, a local carrier, SMTP/POP3 test providers and a separate PASS-only frontend connected to a REST authority. The Android emulator exercised background location. Physical scanner and printer operation, commercial carrier delivery and external production services remain outside these results. The remote catalog compared the same selected variant across the authority, Retail frontend and Digital storefront. [Remote catalog receipt](commerce-followup/COM-13-remote-front.json)

The fetched framework commit `59296ae71` fixed the job-token test expectation. Its targeted rerun passed. Both Rust lints and all 1,227 supplied-release framework server specs passed. Seven debug DevAide fixtures and separate timing overruns are recorded in the [framework validation report](supply/framework-validation.md).

The final combined application run passed 5,084 of 5,086 server features. The BOSS and Mantle assignment-notification assertions each passed twice in isolation. The full run passed all 50 client regressions, all component budgets and 31 proofs with three skipped. Screen lint reported zero parse failures. An earlier stepwise Forum failure passed 13/13 in isolation and passed in the final combined run. [Application validation](production/final-application-validation.md)


Terminal transcripts and downloaded CSV files preserve their original whitespace and line endings. The archived bytes match the captured files.

## Local commits

| Repository | Commit |
| --- | --- |
| mr-moqui | `68c56ec03` |
| mr-boss | `da9ca546` checkpoint and `082cbc42` continuation |
| mr-mantle | `0e9ffa37` production cost fix, `845957cc` invoice-copy fix and `088accc0` guest-account return fix |
| mr-pass | `8654544` |
| mr-moqui-info | `b67f7b8` checkpoint evidence. This directory contains the continuation. |
