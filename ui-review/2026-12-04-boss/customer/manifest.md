# Customer operations UI review

The December 4 browser and terminal pass covered all 87 numbered activities and both supporting-inspection rows in Commerce, Customer Service, Sales and Marketing. Each register gives the observed extent and names the next unverified branch.

| Register | Numbered activities | Supporting rows | Exercised / partial | Inspected only |
| --- | ---: | ---: | ---: | ---: |
| Commerce | 33 | 0 | 27 | 6 |
| Customer Service | 35 | 0 | 33 | 2 |
| Sales | 9 | 1 | 8 | 2 |
| Marketing | 10 | 1 | 11 | 0 |
| **Total** | **87** | **2** | **79** | **10** |

These statuses describe the full planned activities. Bounded branches include a completed store creation, facility binding, clone, publication and withdrawal, a mixed import with independent order outcomes, customer case filing and reply, return request, case reopening, an RFQ converted to a quote, a declined campaign and a released send. Counts for complete, self-contained regression features are in the [four-walk result](golden.log).

## Runtime and evidence

The disposable staff runtime used port 8191 with local capture. The separate public runtime on 8192 served the ZIZI_PORTAL Support and Account mounts. Identifiers apply within their own database. These receipts used the preexisting release binary, framework revision 5ecb33cae and mr-boss revision e8a8f1d9 at the beginning of the batch. Later corrections are recorded by their owning review. The local machine used America/Chicago. The reports identify their own effective times and time zones.

Desktop browser receipts record the user, interaction, visible result, route and dimensions. Some include the browser’s requested color scheme; only measured rendered dark mode is counted. The five actual terminal samples were 120 × 40. The app ledgers link their activity receipts. The snapshots below show representative states.

## Customer Service roles

The reader, Support manager and receivables-capable return actor could look up Joe Public on the same Retail customer search. The separate Services actor’s search returned no matches. No identification value was present on this fixture. Both tested Retail roles could recover the expected service overview from an initially unavailable Contact pane, filed as CS-UI-003.

- [Return actor with receivables capability](CS-34-ar.json)
- [Customer Service manager](CS-34-manager.json)
- [Separate service organization](CS-34-services.json)
- [Service reader](CS-34-reader.json)

## Additional workflow evidence

- [First publication](COM-13-publish.json)
- [Verified-account view without map action](COM-33-verified.json)
- [Warehouse map entry from the store](COM-33-map.json)
- [Customer administrator](CS-32-manager.json)
- [Anonymous visitor](CS-32-public.json)
- [Schedule and approval request](MKT-02-scheduled.json)
- [New campaign](MKT-02-create.json)
- [Incomplete customer return](CS-33-submit.json)
- [Online sales report before export](COM-32-export.json)

## Selected screenshots

- [Online sales in confirmed dark mode, 390 × 844](COM-01-appearance-2.png)
- [Cloned store after reload](COM-04-saved-3.png)
- [DEMO_PA after publication](COM-13-publish-7.png)
- [DEMO_PA after withdrawal](COM-13-withdraw-7.png)
- [Independent applied and failed import rows](COM-30-mixed-2.png)
- [Named customer map, no position set](COM-33-guest-2.png)
- [Unavailable Contact pane on first entry](CS-02-overview-reader-1.png)
- [Same customer after choosing Overview](CS-02-overview-reader-2.png)
- [Persisted internal note](CS-05-posted-2.png)
- [Reopened staff case](CS-12-complete-3.png)
- [Customer reply on the filed case](CS-32-saved-9.png)
- [HTTP 500 after omission of required return evidence](CS-33-submit-8.png)
- [Requested return in My returns](CS-33-saved-9.png)
- [Wingtip quote after reload](SAL-07-quote-3.png)
- [Delivery to the single masked recipient](MKT-01-delivery-2.png)
- [Campaign decision after reload](MKT-02-refused-2.png)

## Open findings and continuations

CS-UI-001 tracks the generic HTTP 500 on a public return missing required evidence. CS-UI-003 tracks the initially unavailable Contact pane. Both P2 findings remain open. CS-UI-002 was a cross-app P1. The Maintenance reviewer corrected the missing currency field and verified the formerly blocked USD 120 decision with its history and consent. [Retest](../production/mnt09-consented.json).

Normal browser interactions were used for role comparisons. Remaining examples include paid subscription renewal and cancellation, an eligible recovery cart, a positioned customer map pin, provider-dependent SMS delivery, and the unexercised recovery, actor and mode combinations listed against each activity.
