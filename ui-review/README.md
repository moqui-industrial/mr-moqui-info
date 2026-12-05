# UI review

Evidence of the UI review passes ([docs/dev/UI-Review.md](https://github.com/moqui/mr-moqui/blob/master/docs/dev/UI-Review.md)):
screenshots, captured responses, logs and manifests. The findings are in mr-moqui's `plans/ui-review-*.md` and
[plans/archive/UI-Refinement.md](https://github.com/moqui/mr-moqui/blob/master/plans/archive/UI-Refinement.md).

[December 5 BOSS recheck of eleven findings](2026-12-05-boss-eleven/README.md) records the fixes, screen rechecks and test results for eight P2s and three P3s.

[December 5 BOSS review branches](2026-12-05-boss-branches/README.md) covers the remaining branches across 15 application ledgers, the three confirmed P1 fixes, and the disk-backed test fixture correction.

[December 5 BOSS finding fixes](2026-12-05-boss-fixes/README.md) records the fixes and screen rechecks for the seven findings from the verification pass.

[December 5 BOSS finding verification](2026-12-05-boss-verification/README.md) follows the changed screens across 15 application ledgers and records the release retests and open findings.

[December 4 BOSS continuation](2026-12-04-boss-continuation/README.md) records the remaining 219 numbered activities, 15 additional P1 fixes and their retests.

[December 4 BOSS application review](2026-12-04-boss/README.md) covers the 15 application ledgers, the P1 fixes and their retests.

Until 2026-11-29 this was mr-moqui's ignored `plans/ui-refinement-evidence/`, which the plans and these files still
name. Each run there is a directory here with its date in front of its name:

| Directory | Former name |
| --- | --- |
| `2026-11-08-boss-waves-1-3/` | `boss-waves-1-3` |
| `2026-11-09-boss-waves-4-8/` | `boss-waves-4-8` |
| `2026-11-09-boss-products/` | `boss-products` |
| `2026-11-09-boss-projects/` | `boss-projects` |
| `2026-11-16-boss-drawers-commons/` | `boss-drawers-commons` |
| `2026-11-25-basic-comms/` | `basic-comms` |
| `2026-11-25-closeout-d10e22f/` | `closeout-d10e22f` |
| `2026-11-25-dashboards/` | `dashboards` |
| `2026-11-25-dev-aide-authoring/` | `deva-20261125` |
| `2026-11-25-dev-aide-workspace/` | `devw-20261125` |
| `2026-11-25-round-runtime/` | `round-20261125` |
| `2026-11-25-shared-gallery/` | `shared-gallery` |
| `2026-11-25-system-ai-integrations/` | `system-ai-integrations` |
| `2026-11-25-tools/` | `tools-20261125` |
| `2026-11-26-fresh-719e/` | `fresh-719e` |
| `2026-11-26-inspection-fa75/` | `inspection-fa75` |
| `2026-11-26-next-8eaf/` | `next-8eaf` |
| `2026-11-26-recheck-0b75/` | `recheck-0b75` |
| `2026-11-26-recheck-8eaf/` | `recheck-8eaf` |
| `2026-11-26-recheck-c89/` | `recheck-c89` |
| `2026-11-27-pass-2320/` | `pass-2320` |
| `2026-11-29-desktop-offline-harbor/` | `nov29` |

What was not kept:

- Screenshots: every one that a `plans/ui-review-*.md` or a run's own files name is here; of the rest, six for each
  run.
- The Postgres dumps of a quarantined test database (`boss-products`) and a 2 MB filler upload input
  (`boss-waves-4-8/wave-4/inputs/quota-2m.txt`).
- In the two full acceptance logs (`boss-waves-1-3/accept-boss-fixtures.log`,
  `boss-waves-4-8/checks/final-boss-acceptance.log`), the server's log lines; the spec results and the summary are
  as run.

Local paths are written as `<mr-moqui>`, `<moquiwork>`, `<tmp>`, `<home>` and `<user>`.
