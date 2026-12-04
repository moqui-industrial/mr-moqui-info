# Purchasing named scenarios

Each named scenario ran individually on December 4 against a fresh embedded database, local mail capture, the supplied release binary and the reviewed BOSS source. The feature names identify which actions used screen transitions and which used services or rendered screens. Browser screenshots and downloaded files are separate evidence. In total, 78 features ran in 15 named scenarios.

## PurchasingAgreementsWalk

4 features: 4 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 26.49s

- a buyer starts a blanket agreement, adds its item and term and sends it; a purchase approver approves it and its PDF is stored  PASSED (0.73s)
- CreatePurchaseOrder's agreement release makes two draft orders at the agreement's price; a third over the cap is refused and one within the tolerance passes; OrderDetail and Supplier360 show them  PASSED (1.22s)
- a changed cap shows in AgreementDetail's history and the print as of the approval shows the old cap; PriceExplain chooses the agreement's price; a template has no balance  PASSED (0.72s)
- an expired agreement takes no new release and its orders stay  PASSED (0.11s)

## PurchasingApprovalsWalk

5 features: 5 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 24.43s

- an order over the first band goes to the purchase approver and then the administrator; one who may not take a step is refused  PASSED (0.62s)
- the approval waiting shows in Purchasing's Approvals and the Commons inbox and is decided from the inbox; a superseded revision's is refused naming the current one  PASSED (0.90s)
- a refused purchase order is Rejected, with the reason on its decision  PASSED (0.19s)
- a bulk approval of three orders with one stale names it and approves the other two  PASSED (0.34s)
- a purchase order to a supplier awaiting approval gets the policy's Stop, and passes once the supplier is approved from Supplier360  PASSED (0.47s)

## PurchasingAwardWalk

4 features: 4 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 26.94s

- three suppliers quote an RFQ of 12; Common Fasteners' quote in a currency without a rate shows Not comparable  PASSED (2.26s)
- 10 split across two quotes: blocked Brightline's group fails by name, Ziddleman's is placed; the retry places Brightline's  PASSED (0.44s)
- a double commit of the award answers the first result and places nothing more  PASSED (0.05s)
- the close cancels Common Fasteners' quote as Not awarded with a regret notice; the 2 uncovered stay for the next run  PASSED (0.22s)

## PurchasingBillsWalk

6 features: 6 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 23.10s

- a buyer uploads a bill for 8 at a higher price; only the 7 accepted are eligible, and the match holds it on its price  PASSED (0.15s)
- a buyer without the match group cannot apply; the buyer who holds it applies the 7 and the bill is held  PASSED (0.10s)
- the buyer asks for the hold's release; no buyer releases it; finance releases it and approves the bill  PASSED (0.31s)
- a second upload with the same supplier reference is refused, naming the first  PASSED (0.04s)
- a service line's bill matches only after its acceptance  PASSED (0.29s)
- the legacy backfill from Purchasing links a bill line with one receipt and names one with two  PASSED (0.37s)

## PurchasingDropShipWalk

5 features: 5 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 24.94s

- a line reserved at Ziddleman's drop-ship facility makes a purchase order to Ziddleman whose parent is the customer order, shipping to the customer; the ZIRET_WH line stays  PASSED (1.13s)
- with the gate on the purchase order waits for a purchase approver, and once approved goes out by email  PASSED (0.51s)
- Confirm delivery with a tracking code ships the delivery and the customer shipment with the code, invoicing the customer once; a retry changes nothing  PASSED (0.28s)
- Drop-ship from supplier on a warehouse line of DEMO_3_1 makes the same kind of purchase order  PASSED (0.24s)
- ZIRET_WH's stock is unchanged, and the supplier's bill matches against the confirmed delivery  PASSED (0.12s)

## PurchasingOrdersWalk

6 features: 6 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 19.85s

- a buyer creates a purchase order from Retail to Ziddleman at its supplier price and places it; an obsolete line is refused  PASSED (0.34s)
- with the approval gate on a placed prepaid order is not auto-approved and its creator cannot approve it  PASSED (0.29s)
- a purchase approver approves it, and send mails the PDF to the order address, keeps it and marks it Sent; a second send mails no one  PASSED (0.51s)
- a buyer holds the order and only a purchase approver releases it; a credit hold on another order stays  PASSED (0.13s)
- a draft service order like Manufacturing's outside-processing conversion is placed and approved here  PASSED (0.46s)
- a partly received order closes its remainder with a reason, records the cancelled quantity in its history and completes  PASSED (0.21s)

## PurchasingPerformanceWalk

7 features: 7 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 27.45s

- an evaluation scores on-time delivery from the first acknowledged date, else the required date, and quality from rejections; two receipts are Insufficient data and blocked from nothing  PASSED (1.21s)
- a recalculation makes a new evaluation and keeps the earlier one; under a response rule only the scored supplier is warned  PASSED (0.29s)
- a purchase request followed to its order, receipt and bill shows in the tracker, the payment withheld from a buyer  PASSED (1.16s)
- Commitments counts the request's reservation, its order and its actual once; a buyer sees them withheld  PASSED (0.10s)
- Spend shows committed and billed as separate measures, withheld from a reader  PASSED (0.34s)
- Supplier360's Performance tab, Product360's Purchase history tab, the statement and the scorecard policies render  PASSED (1.00s)
- each report prints as html-print with its snapshot and filters  PASSED (0.76s)

## PurchasingReceivingWalk

5 features: 5 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 28.91s

- an expected receipt (ASN) for a purchase order part asked twice opens the same receipt  PASSED (0.22s)
- a buyer without the receive group cannot receive; one with it receives 8 of 10 into quarantine from Purchasing  PASSED (0.20s)
- the inspector accepts 7 and rejects 1; Receipts shows 10, 8 received, 7 accepted, 1 rejected and 8 held  PASSED (0.33s)
- the held quantity stays until the disposition releases the accepted units and scraps the rejected one  PASSED (0.29s)
- a receipt past its due date raises the late-receipt notice to the organization's buyers  PASSED (0.01s)

## PurchasingReplenishmentRoutesWalk

3 features: 3 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 38.96s

- a customer-order shortage converted to a purchase order keeps its sales line, and its receipt offers to reserve for it  PASSED (3.26s)
- a customer-order shortage takes the drop-ship route from SupplyPlanning, its sales line bought from the supplier  PASSED (1.82s)
- under the request policy a buy becomes a purchase request for approval, whose demand is not suggested again  PASSED (0.83s)

## PurchasingReplenishmentWalk

4 features: 4 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 23.14s

- a purchased component's shortage is a buy suggestion; the buyer converts it, the planner may not, a second is covered  PASSED (0.51s)
- a planner sets a minimum and up-to-maximum rule from ReorderRules and from Policy, and the plan orders up to it  PASSED (0.18s)
- SuggestLevels names a product without demand history and applies the rest  PASSED (0.14s)
- a snoozed rule still shows its shortage in the plan and the rule list  PASSED (0.47s)

## PurchasingRequestsWalk

8 features: 8 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 23.81s

- a requester files a request for Retail with three lines, two with suppliers, and submits it for approval  PASSED (0.33s)
- the approval makes three requirements with the organization's role and reserves the commitment  PASSED (0.12s)
- RequestSourcing makes a draft order for each supplier and names the line with no supplier; after its supplier is chosen the retry makes only that order  PASSED (0.65s)
- a second conversion of the same lines is refused as already sourced  PASSED (0.04s)
- approving a sourced order converts the request's reservation, so the amount is not counted twice  PASSED (0.13s)
- a Projects work item linked to the request completes and the request stays In Progress  PASSED (0.08s)
- the Items tab shows in the Commons and Projects contexts, with Create purchase order for a buyer only  PASSED (0.73s)
- the buyer completes the sourced request from RequestDetail with a reason; a second complete is refused  PASSED (0.26s)

## PurchasingReturnsWalk

4 features: 4 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 25.57s

- the rejected unit is returned with the supplier's RMA; a second return of the receipt and lot past what it allows is refused  PASSED (0.31s)
- Warehouse ships it and the return shows ReturnShipped; unbilled, it needs no credit and leaves the receipt's match  PASSED (0.30s)
- with one unit billed, a return of three released units is credited for the billed one only  PASSED (0.55s)
- a replacement for the rejected unit opens a linked purchase order with its expected receipt and completes the return  PASSED (0.50s)

## PurchasingRevisionsWalk

7 features: 7 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 33.20s

- a buyer starts a change of the partly received, sent order: it holds with a Change reason  PASSED (0.36s)
- OrderChanges shows the received quantity and refuses a cut below it  PASSED (0.59s)
- a receipt posted while the change is reviewed fails the revision with ReceiptInProgress, and nothing changes  PASSED (0.17s)
- the applied revision adjusts the expected receipt and waits for its approval; the approval releases the hold and the resend stores its PDF  PASSED (0.35s)
- the order printed as of a time before the new revision shows the earlier revision's quantities  PASSED (0.10s)
- a supplier's phone confirmation with a later date is recorded, and the original due date stays for on-time delivery  PASSED (0.11s)
- reminders to three suppliers with one bad address name it and mark the other two sent  PASSED (0.67s)

## PurchasingSourcingWalk

5 features: 5 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 29.14s

- an RFQ from an approved request goes to three suppliers; the bad address is named, two are sent, the PDF is on the RFQ  PASSED (1.46s)
- a material edit after the send needs a new send, and the earlier RFQ prints as of its send time  PASSED (0.30s)
- a buyer enters two suppliers' prices with evidence; a price change is in the history; an expired quote cannot be placed  PASSED (0.54s)
- publishing a quoted price makes the supplier price with its dates; the buyer without supplier-price edit is refused  PASSED (0.12s)
- the RFQ is in no Commons or Projects request list, and the palette opens it in QuoteRequestDetail  PASSED (0.39s)

## PurchasingSuppliersWalk

5 features: 5 passed, 0 failed, 0 ignored, 0 skipped; 1 specs in 31.56s

- a buyer creates a supplier organization, and a duplicate candidate brings back the existing supplier instead  PASSED (0.51s)
- the buyer is assigned to the supplier from a date and sets its currency and Incoterm, and is refused its terms  PASSED (0.23s)
- a dated purchase block shows on Supplier360 and cancels no order  PASSED (0.23s)
- PriceExplain explains Ziddleman's tier for Retail, and a user without supplier-price read sees none  PASSED (0.25s)
- an administrator starts a buying policy row from a date, and the earlier row stays with its history  PASSED (0.33s)
