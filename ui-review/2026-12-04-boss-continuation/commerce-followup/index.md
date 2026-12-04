# Commerce follow-up

The Commerce staff and public Shop sites used the supplied release in a dedicated demo database on port 8195. The materials below extend the initial and customer follow-up results. The named owner regressions used a separate fresh database.

| Activity | Result | Evidence |
| --- | --- | --- |
| COM-07 | The Retail manager entered Illinois, USD 16.99 and zero shipping into the actual tax preview. It returned USD 0 and explained the basis. The earlier paid pickup checkout used the same basket and jurisdiction. | [Staff preview](com07-illinois-preview.json) and customer/COM-07 public checkout receipt in the continuation. |
| Commerce owner checks | StoreAdmin, StoreAdoption, StoreCheckout, StoreFulfillment, StoreShippingRates, StorePublication, ShopSubscriptions, StoreOperations, SitePages, ThemeAuthoring, ThemeReleases, StoreChannels and EdiX12 passed 95/95. See individual feature names for the cases each exercised. | [Results](business-owners.txt) |

## Store administration

The coordinator retained [workspace and launcher checks](COM-01-settings.json), [store revision recovery](COM-02-settings.json), [facility, staff and notices](COM-03-settings.json), [dated checkout changes](COM-05-settings.json) and [delivery-rate boundaries](COM-06-settings.json).

## Additional Commerce handoffs

The Services manager and the paired Retail catalog actor used a second disposable database. The file-removal and dated owner checks each ran in their own freshly seeded database. Matching numbers across these databases do not identify a shared record.

- **COM-10** The same Retail catalog actor downloaded the same 47-byte file in Commerce and Products. Both SHA-256 values matched. After fixture removal, both mounts refused the selected record. COM-UI-004 records the error presentation. [Commerce bytes](com10-commerce-same-file.json) · [Products bytes](com10-products-same-file.json) · [Removal check](document-removal.txt).
- **COM-11** Retail’s dated selling-price export and six-row trace agree on USD 16.99 for one DEMO_1_1. CSV and XLSX exported the price row. Stock showed 100 on hand and available to promise, with 30 incoming. The Services offer list exported USD 13.50 for one BOSS_PRD_OWN in both formats. The generic Material trace toolbar offered no visible export on this screen; the declared Standard export returned the trace. [Retail price CSV](com11-prices.csv) · [Retail workbook](com11-prices.xlsx) · [PriceTrace CSV](com11-dated-trace.csv) · [Services effective prices](com11-effective.csv) · [Services workbook](com11-effective.xlsx) · [Retail stock](com11-availability.json).
- **COM-12** The Services manager saved a USD 10 prepaid offer, changed its terms from DEC4-1 to DEC4-2 and ended it. The original monthly offer remained available. Separately a verified Shop buyer enrolled in the USD 9 monthly offer; its actual contract kept terms 1 and automatic renewal as its successor changed and ended. [New offer](com12-saved-offer.json) · [Changed offer](com12-revision.json) · [Confirmed end](com12-ended.json) · [Contract before and after](offer-retention.txt).
- **COM-19** The editor retained an unsaved section reorder through a controlled preview-host connection refusal and Undo restored the original order. The authority returned two synthetic cart items for a preview and refused that same preview after expiry. The disconnected frame continued to display Loading the preview (COM-UI-005). [Authority clock](preview-lifetime.txt) · [Disconnected frame](com19-host-unavailable.json) · [Editor recovery](com19-return-to-draft.json).
- **COM-33** The initial Retail map check located Joe & Joe’s scoped address and returned to the customer. A shared Retail actor then retrieved identical bytes from both document mounts. Removing a disposable document after selection produced a safe refusal in both contexts. COM-UI-004 records the duplicate errors and missing list shortcut. [Before and after removal](document-removal.txt) · [Commerce after removal](com10-removed-commerce.json) · [Products after removal](com10-removed-products.json).

The targeted application regressions passed 50/50. The captured names show which roles and read, export and publication contracts they covered. [Application owner results](application-owners.txt).

- **COM-26 and CS-33** Verified account claim, assigned return authorizer, physical receipt, Treasury authority and local refund. [Same-order results](public-return-to-refund.txt).
- **COM-19** A separate, fresh 390px shopping session opened an empty cart through the public storefront. [Independent cart](com19-independent-cart.json).

- **COM-29** The channel operator selected refused 856 document 100004 after Warehouse supplied the missing SSCC on package 01. Commerce reported Produced and 1 of 1 retried. Reopening the integration showed no rejected documents and the original message/order 100051. In a separate timed local-partner handshake the same-message 850 projection linked its order; the 855, 856 and 810 became overdue and were accepted on receipt of their 997s. [Refused document](com29-populated.json) · [Operator result](com29-document-retried.json) · [Reopen](com29-reopen.json) · [Timed owner check](edi-acknowledgements.txt).

## Disposition

Across all review folders, the Commerce ledger records 33 exercised primary activities. COM-UI-001 and COM-UI-002 are verified fixes. COM-UI-003 through COM-UI-006 remain open P2 findings. The price trace CSV returned the six visible calculation steps through the Standard export; the Material toolbar omitted the export action. [Material controls](com11-trace-before.json) · [Trace CSV](com11-dated-trace.csv).

External bank, carrier and trading-partner delivery were simulated locally. The preview outage used a local connection refusal. HTTP owner checks, desktop Chromium and the mobile emulation are identified in their individual receipts.
