# Accounting, Manufacturing, Purchasing and Warehouse

| Ledger | Primary activities indexed | Supporting families |
| --- | ---: | ---: |
| Accounting | 32 | 12 |
| Manufacturing | 32 | 17 |
| Purchasing | 31 | 25 |
| Warehouse | 36 | 13 |

The 131 primary activity records include earlier witnessed branches. The [supporting inventory](supporting-surfaces.md) links each of the 67 families to the relevant evidence. December browser receipts include [Accounting scenarios](browser-scenarios.json), [named role and rule results](accounting-rules.json), [financial UI actions](accounting-branch-actions.json), [transaction readbacks](accounting-transactions.json), [partially paid run recovery](payment-run-resume.json) and the [asset disposal comparison](asset-disposal.json). Manufacturing records the [mixed BOM import and its recovery](mfg-02-import.json). Purchasing and Accounting share the [separate portal authority check](pass-remote.json). Warehouse records [two different workers following their assigned records](warehouse-work.json).

The review used the desktop and phone widths, terminal sizes and named roles recorded in the specific receipts. The local portal, payment, printer and mail fixtures establish the displayed results within their configured scope. Real bank submission, production SMTP, physical printer/scanner operation, public carrier delivery and statutory filing were outside these fixtures. The Accounting ledger also identifies rule-only checks and deferred product functions. The browser and rule counts report their individual named cases.

[Final finance screen comparisons](remaining-finance-screens.json) cover duplicate activation, posted chart edits, stale organization copy, self-approved payment run, budget and report support, two issued invoice PDFs and the repeat-print finding ACC-UI-047.

[Projects follow-up](projects-branches.json) records the seven delegated calendar, board, timeline, time, staffing and budget cases. [Accounting cross-check](accounting-crosscheck.json) records the Purchasing legacy-match action and the Sales credit-exposure rule. [Sales change 100011 and Accounting's new credit hold](ACC-18-changed-release.json) records the same order through release, quantity increase and reload.
