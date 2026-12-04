# Manufacturing executed scenarios

December 4, 2026. The activity index points to its related observed scenarios. Feature descriptions preserve the check that actually ran. The app ledger distinguishes a posted operation from a preview or render. Server-screen scenarios exercised mounted actions while the regression group also includes service rules.

| Activity | Executed scenarios |
|---|---|
| MFG-01 | [ManufacturingAccess](#manufacturingaccess), [ManufacturingWorkOrdersWalk](#manufacturingworkorderswalk), [ManufacturingPlanningWalk](#manufacturingplanningwalk) |
| MFG-02 | [ManufacturingMethods](#manufacturingmethods), [ManufacturingMethodsWalk](#manufacturingmethodswalk), [ProductMethods](#productmethods) |
| MFG-03 | [ManufacturingMethods](#manufacturingmethods), [ManufacturingMethodsWalk](#manufacturingmethodswalk), [ProductMethods](#productmethods) |
| MFG-04 | [ManufacturingMethods](#manufacturingmethods), [ProductMethods](#productmethods), [ProductStandardCosts](#productstandardcosts) |
| MFG-05 | [ManufacturingWorkCentersWalk](#manufacturingworkcenterswalk), [ManufacturingWorkCenters](#manufacturingworkcenters), [WorkCenters](#workcenters) |
| MFG-06 | [ManufacturingPolicyWalk](#manufacturingpolicywalk), [ProductionPolicy](#productionpolicy) |
| MFG-07 | [ManufacturingWorkOrders](#manufacturingworkorders), [ManufacturingWorkOrdersWalk](#manufacturingworkorderswalk), [ProductionOrders](#productionorders), [ProductionChanges](#productionchanges) |
| MFG-08 | [ManufacturingWorkOrders](#manufacturingworkorders), [ManufacturingWorkOrdersWalk](#manufacturingworkorderswalk), [ProductionOrders](#productionorders) |
| MFG-09 | [ManufacturingMaterialsWalk](#manufacturingmaterialswalk), [ProductionMaterials](#productionmaterials), [WarehouseProductionWalk](#warehouseproductionwalk) |
| MFG-10 | [ManufacturingQuantitiesWalk](#manufacturingquantitieswalk), [ProductionQuantities](#productionquantities), [WarehouseProductionWalk](#warehouseproductionwalk) |
| MFG-11 | [ManufacturingQuantitiesWalk](#manufacturingquantitieswalk), [ProductionQuantities](#productionquantities), [ManufacturingShopFloorWalk](#manufacturingshopfloorwalk) |
| MFG-12 | [ManufacturingQualityWalk](#manufacturingqualitywalk), [ProductionQuality](#productionquality) |
| MFG-13 | [ManufacturingQualityWalk](#manufacturingqualitywalk), [ProductionQuality](#productionquality) |
| MFG-14 | [ManufacturingChangesWalk](#manufacturingchangeswalk), [ProductionChanges](#productionchanges) |
| MFG-15 | [ManufacturingChangesWalk](#manufacturingchangeswalk), [ProductionChanges](#productionchanges) |
| MFG-16 | [ProductionChanges](#productionchanges), [ProductionOrders](#productionorders) |
| MFG-17 | [SupportedAssembly](#supportedassembly), [ManufacturingChangesWalk](#manufacturingchangeswalk) |
| MFG-18 | [ManufacturingShopFloorWalk](#manufacturingshopfloorwalk), [ManufacturingShopFloor](#manufacturingshopfloor) |
| MFG-19 | [ManufacturingShopFloorWalk](#manufacturingshopfloorwalk), [ManufacturingShopFloor](#manufacturingshopfloor), [ProductionShopFloor](#productionshopfloor) |
| MFG-20 | [ManufacturingShopFloorWalk](#manufacturingshopfloorwalk), [ProductionShopFloor](#productionshopfloor) |
| MFG-21 | [ManufacturingDowntime](#manufacturingdowntime), [ProductionDowntime](#productiondowntime), [MaintenanceOutageWalk](#maintenanceoutagewalk) |
| MFG-22 | [ManufacturingScheduleWalk](#manufacturingschedulewalk), [ManufacturingSchedule](#manufacturingschedule), [ProductionSchedule](#productionschedule) |
| MFG-23 | [ManufacturingPlanningWalk](#manufacturingplanningwalk), [SupplyPlanning](#supplyplanning), [ManufacturingPlanning](#manufacturingplanning) |
| MFG-24 | [ManufacturingPlanningWalk](#manufacturingplanningwalk), [SupplyPlanning](#supplyplanning) |
| MFG-25 | [ManufacturingSubcontractWalk](#manufacturingsubcontractwalk), [ManufacturingSubcontracting](#manufacturingsubcontracting), [ProductionSubcontract](#productionsubcontract) |
| MFG-26 | [ManufacturingSubcontractWalk](#manufacturingsubcontractwalk), [WarehouseProductionWalk](#warehouseproductionwalk), [ProductionSubcontract](#productionsubcontract) |
| MFG-27 | [ManufacturingCostsWalk](#manufacturingcostswalk), [ProductionCosts](#productioncosts), [ProductionCostClose](#productioncostclose) |
| MFG-28 | [ManufacturingCostCloseWalk](#manufacturingcostclosewalk), [ProductionCosts](#productioncosts), [ProductionCostClose](#productioncostclose) |
| MFG-29 | [ManufacturingReportsWalk](#manufacturingreportswalk), [ProductionReports](#productionreports), [ManufacturingReports](#manufacturingreports), [ProductionCostClose](#productioncostclose) |
| MFG-30 | [ManufacturingWorkOrders](#manufacturingworkorders), [ManufacturingShopFloorWalk](#manufacturingshopfloorwalk) |
| MFG-31 | [ManufacturingMethodsWalk](#manufacturingmethodswalk), [RecordFiles](#recordfiles), [ManufacturingQualityWalk](#manufacturingqualitywalk) |
| MFG-32 | [ManufacturingMaterialsWalk](#manufacturingmaterialswalk), [ManufacturingAccess](#manufacturingaccess), [ManufacturingPlanningWalk](#manufacturingplanningwalk), [RecordMap](#recordmap) |

## MaintenanceOutageWalk

- Passed · Named server screen transitions · an equipment-fault stop in Manufacturing shows once in Downtime with its production context
- Passed · Named server screen transitions · the work order takes the compressor out of service at Start, linking the open outage, and completes with it still down and a follow-up
- Passed · Named server screen transitions · ending the production stop restores nothing; a Restore without a reason names the open follow-up
- Passed · Named server screen transitions · the supervisor restores the compressor from Downtime with the follow-up open; Manufacturing shows it available

## ManufacturingAccess

- Passed · Regression (server/service or render) · a Manufacturing user gets the context; a user without the root group is refused it, the app and its shared screens
- Passed · Regression (server/service or render) · each group holds exactly the capabilities of its permissions, the administrator every one in its own plants
- Passed · Regression (server/service or render) · a user's plants, work centers and drop-downs are their organization's, and the plant preference never widens them
- Passed · Regression (server/service or render) · another organization's or a forged record is refused like a missing one, by the record check and the reads
- Passed · Regression (server/service or render) · a capability on a record is refused for a user without its permission and passes for one with it, on the same record
- Passed · Regression (server/service or render) · the screens a group guards refuse a Manufacturing user without it
- Passed · Regression (server/service or render) · the reader is refused the reason codes' save by the screen transition the resource administrator saves with
- Passed · Regression (server/service or render) · no Mantle REST run path, no Commons or Projects task change of a run's operation and no event of a run (F10, F37-F39)
- Passed · Regression (server/service or render) · Manufacturing's record panels serve its own records of the user's plants only (SEC-BAP-89)

## ManufacturingChangesWalk

- Passed · Named browser scenarios C · the planner reads the amendment remap and the amendments on the Changes tab
- Passed · Named browser scenarios C · the planner walks a split's Allocation, Disposition and Confirm steps
- Passed · Named browser scenarios C · the supervisor opens Disassembly with its kit choice
- Passed · Named browser scenarios C · SplitWorkOrder and Disassembly fit 390 px

## ManufacturingCostCloseWalk

- Passed · Named browser scenarios C · a finance approver without the Accounting launcher opens the Cost close tab and sees why it cannot post yet
- Passed · Named browser scenarios C · the cost estimator sees that the cost close is Accounting's
- Passed · Named browser scenarios C · Accounting's finance approver opens the cost close queue under Inventory
- Passed · Named browser scenarios C · the Cost close tab fits 390 px

## ManufacturingCostsWalk

- Passed · Named browser scenarios D · the cost estimator sees the frozen estimate and no actual cost, and requests the review of a run with costs
- Passed · Named browser scenarios D · the finance reader sees the actual cost and no review action
- Passed · Named browser scenarios D · a work order's costs fit 390 px

## ManufacturingDowntime

- Passed · Regression (server/service or render) · an operator reports a robot fault on line A with a maintenance request; the supervisor opens it in Manufacturing
- Passed · Regression (server/service or render) · a no-material stop's row offers no maintenance; a robot fault's row offers it
- Passed · Regression (server/service or render) · a supervisor's correction shows the original stop in the history
- Passed · Regression (server/service or render) · a stop longer than its reason's threshold waits for the supervisor's approval on Downtime
- Passed · Regression (server/service or render) · a follow-up task of the maintenance request opens in Manufacturing's WorkItemDetail; a run's operation does not

## ManufacturingMaterialsWalk

- Passed · Named browser scenarios D · a material handler opens a work order's components and materials, with Stage stock
- Passed · Named browser scenarios D · the components and materials of a work order fit 390 px

## ManufacturingMethods

- Passed · Regression (server/service or render) · the engineer builds a routing from two templates, one with a published instruction, and a BOM consuming at its second operation
- Passed · Regression (server/service or render) · the approver finds the request in Approvals and releases the routing, which reads it; then the engineer's BOM
- Passed · Regression (server/service or render) · released lines are kept: a change is a draft replacement that the next release stamps
- Passed · Regression (server/service or render) · where used shows a component's methods, and DEMO_PA's kit read only with its Kit components link
- Passed · Regression (server/service or render) · a CSV import of two versions with one bad unit applies the good one and names the other
- Passed · Regression (server/service or render) · the method pages render the demo method for the engineer with their actions, and for the reader without

## ManufacturingMethodsWalk

- Passed · Named browser scenarios C · the engineer publishes an instruction, starts a routing and asks for its release
- Passed · Named browser scenarios C · the approver sees a method release request in Approvals and opens the method
- Passed · Named browser scenarios C · the BOM list and the demo method fit 390 px for a reader (3 examples)

## ManufacturingPlanning

- Passed · Regression (server/service or render) · a sales demand for a made product yields a make suggestion and a buy suggestion for its component
- Passed · Regression (server/service or render) · converting the make suggestion from the screen makes a draft work order; converting it again answers it
- Passed · Regression (server/service or render) · after a recalculation the last plan is stale and nothing of it converts; the new plan nets the draft
- Passed · Regression (server/service or render) · the scheduler reads the plan without its actions
- Passed · Regression (server/service or render) · the plan snapshot prints the plan's version and suggestions, with CSV, for the plant's planning users only

## ManufacturingPlanningWalk

- Passed · Named browser scenarios C · the planner recalculates the plant, sees make and buy suggestions, explains the make and converts it
- Passed · Named browser scenarios C · the scheduler reads the plan with no Recalculate, Schedule or Convert
- Passed · Named browser scenarios C · the suggestions fit 390 px

## ManufacturingPolicyWalk

- Passed · Named browser scenarios C · the administrator sets an organization default and a plant override; the trace names each value's source
- Passed · Named browser scenarios C · the administrator adds a reason code and deactivates it; it is kept as inactive

## ManufacturingQualityWalk

- Passed · Named browser scenarios C · the inspector finds the weld inspection and opens it with Submit result and no Verify
- Passed · Named browser scenarios C · the work order's Quality tab shows the weld gate pending and what it holds
- Passed · Named browser scenarios C · the inspection station shows one step with Pass and Fail, and it and the Quality tab fit 390 px

## ManufacturingQuantitiesWalk

- Passed · Named browser scenarios D · the operator sees the output plan and opens Record quantities with its fields
- Passed · Named browser scenarios D · the supervisor opens Scrap and loss
- Passed · Named browser scenarios D · Quantities and Scrap and loss fit 390 px

## ManufacturingReports

- Passed · Regression (server/service or render) · Home shows the plant's Kpis this month, each opening its report with the same filters, and counts the completed
- Passed · Regression (server/service or render) · a reader gets the cost report's quantities and no money columns, on screen and in the export; a financial reader the amounts
- Passed · Regression (server/service or render) · each report renders for a reader with its scope and as-of time, and the performance report its factors
- Passed · Regression (server/service or render) · each report and Capacity print with the same filters as html-print

## ManufacturingReportsWalk

- Passed · Named browser scenarios D · a reader opens Home's OEE Kpi and sees its three factors for the plant this month
- Passed · Named browser scenarios D · a reader's cost report has the quantities and no money columns; a financial reader's has the amounts
- Passed · Named browser scenarios D · a report fits 390 px

## ManufacturingSchedule

- Passed · Regression (server/service or render) · the scheduler's drag of an operation to line B previews its conflict, and the Move form commits it at a free time
- Passed · Regression (server/service or render) · a move over a conflict needs a supervisor: the scheduler asks, the supervisor approves, and line B's capacity is unchanged
- Passed · Regression (server/service or render) · an offline time on line A previews the operation it moves in FacilityDetail, with Move them as previewed
- Passed · Regression (server/service or render) · Capacity shows nominal, calendar-adjusted, downtime, booked and available hours and names the missing data
- Passed · Regression (server/service or render) · the terminal twin previews and applies the same move
- Passed · Regression (server/service or render) · Reschedule on WorkOrderDetail's Operations previews a move of an operation

## ManufacturingScheduleWalk

- Passed · Named browser scenarios C · the scheduler drags an operation to line B, sees the conflict in the preview and commits a free time through Move
- Passed · Named browser scenarios C · Show conflicts lists the schedule's conflicts
- Passed · Named browser scenarios C · the schedule fits 390 px

## ManufacturingShopFloor

- Passed · Regression (server/service or render) · the handler finds Assemble on the board and by a scan, acknowledges its instruction and starts it, switching timers
- Passed · Regression (server/service or render) · machine runtime is recorded apart from labor, valued at line A's machine rate
- Passed · Regression (server/service or render) · completion waits for its predecessor, naming it; the output operation completes 5 good and 1 scrap with its receipt
- Passed · Regression (server/service or render) · the supervisor approves the handler's week on ProductionTime, writing the labor event; reopening writes the reversal
- Passed · Regression (server/service or render) · Today lists the handler's due operation from the Manufacturing source, not as a task with Mark done
- Passed · Regression (server/service or render) · the terminal twins: the station's board and the operation's forms render in tui

## ManufacturingShopFloorWalk

- Passed · Named browser scenarios C · at phone width the handler scans Assemble, acknowledges it, starts it switching timers, records machine time and completes it
- Passed · Named browser scenarios C · Test and pack's refused completion keeps what was entered, then it completes with the receipt; its week is approved

## ManufacturingSubcontractWalk

- Passed · Named browser scenarios C · the planner asks for an operation of the walk's work order to be done by a supplier
- Passed · Named browser scenarios C · the buyer converts the request in Supply planning into a draft purchase order line
- Passed · Named browser scenarios C · the buyer reads the order line's price on the record; the planner reads the order and no price
- Passed · Named browser scenarios C · the outside-processing worklist fits 390 px

## ManufacturingSubcontracting

- Passed · Regression (server/service or render) · the planner requests outside processing from SubcontractOperations; a reader cannot
- Passed · Regression (server/service or render) · a buyer converts it through the Planning mount's convertSuggestions to a draft service PO line; the scheduler may not
- Passed · Regression (server/service or render) · a run planner without the buyer grant sees no purchase price on the screens; the buyer does
- Passed · Regression (server/service or render) · a buyer can save the price basis of an ordered subcontract with a planner's custody facility
- Passed · Regression (server/service or render) · the demo places the draft order for the buyer, not for the planner
- Passed · Regression (server/service or render) · Supplier360, OrderDetail and ShipmentDetail show the demo subcontract with the Manufacturing context
- Passed · Regression (server/service or render) · the demo operation's agreement is on its order; an operation on a purchase line with no agreement names the order

## ManufacturingWorkCenters

- Passed · Regression (server/service or render) · a resource administrator makes a facility a line work center with two slots and a capacity per hour for DEMO_1_1
- Passed · Regression (server/service or render) · an operator reads the work center without its rate or Take offline; a cost reader sees the rate
- Passed · Regression (server/service or render) · the calendar shows line A's work hours on weekdays and its shutdown day, read only
- Passed · Regression (server/service or render) · the Centers list shows each center's slots and load; Equipment and EquipmentDetail show no book or cost

## ManufacturingWorkCentersWalk

- Passed · Named browser scenarios C · the resource administrator makes a new line a work center with two slots and a capacity per hour for DEMO_1_1
- Passed · Named browser scenarios C · an operator reads line A without its rate or an edit action; the calendar shows its shift and shutdown day
- Passed · Named browser scenarios C · Centers and the Work center tab fit 390 px

## ManufacturingWorkOrders

- Passed · Regression (server/service or render) · a planner reviews a draft of DEMO_1_1 with what is producible now, creates it and releases it
- Passed · Regression (server/service or render) · a short run waits for a supervisor's staged release; a board move runs the same guard; a bulk release names the blocked run
- Passed · Regression (server/service or render) · Product360's Open runs link, the palette and record links open the work orders

## ManufacturingWorkOrdersWalk

- Passed · Regression browser · a planner walks New work order for DEMO_1_1, creates the draft and releases it

## ProductMethods

- Passed · Regression (server/service or render) · engineers stage components with immutable identity and Products administrators cannot substitute for Manufacturing roles
- Passed · Regression (server/service or render) · approval stamps lines and audit references preserve the approved header despite a later draft edit
- Passed · Regression (server/service or render) · dated replacements preserve old requirements, reject stale approvals and compare by lineage
- Passed · Regression (server/service or render) · kits stay read only in where-used and never become manufacturing BOMs
- Passed · Regression (server/service or render) · resources and hourly rates require separate roles and released operation standards stay unchanged by draft edits
- Passed · Regression (server/service or render) · recursive methods apply feature conditions, add scrap and reject cycles at approval
- Passed · Regression (server/service or render) · method files and native record visibility retain role guards with authorization disabled
- Passed · Regression (server/service or render) · routing dependency and resource changes retain dated evidence and cannot remove an operation referenced by a BOM
- Passed · Regression (server/service or render) · feature applicability uses a complete feature set and missing explicit units refuse invalid legacy branches independently
- Passed · Regression (server/service or render) · release validates the output unit against stock and every routed batch unit
- Passed · Regression (server/service or render) · generic record callbacks guard method child rows, decisions, financial rates and the raw audit source

## ProductStandardCosts

- Passed · Regression (server/service or render) · manual drafts require cost-estimator authority and derive totals from explicit components
- Passed · Regression (server/service or render) · a different approver freezes a dated estimate and PDF without revaluing stock or writing the ledger
- Passed · Regression (server/service or render) · Products administration grants estimation and approval but does not bypass the dated self-approval policy
- Passed · Regression (server/service or render) · a reviewed roll-up refuses changed source inputs, and a saved calculation is idempotent
- Passed · Regression (server/service or render) · missing material inputs remain unvalued and incomplete estimates cannot be approved
- Passed · Regression (server/service or render) · the single calculator rolls up scrap, setup and batch times and separates hourly from percentage overhead
- Passed · Regression (server/service or render) · material basis permissions and missing conversions are findings and never implicit zero prices
- Passed · Regression (server/service or render) · approved standards are a private pricing base and sales snapshots do not replace purchase accounting semantics
- Passed · Regression (server/service or render) · Accounting reviews owned quantities separately from estimates and refuses non-GL actors
- Passed · Regression (server/service or render) · the reviewed Accounting posting is balanced, value-only, atomic and idempotent
- Passed · Regression (server/service or render) · closed periods and changed stock block revaluation before ledger or book facts are created
- Passed · Regression (server/service or render) · dated self-approval is explicit and historical cost readers cannot open financial book events
- Passed · Regression (server/service or render) · the forward cost remains stable through quantity changes
- Passed · Regression (server/service or render) · changing the product on a sales line snapshots its own estimate instead of retaining another product source
- Passed · Regression (server/service or render) · later issues use the forward acquisition cost and cancellation does not repost the revaluation
- Passed · Regression (server/service or render) · partly issued stock splits on revaluation while its earlier issue and original asset keep their cost
- Passed · Regression (server/service or render) · by-product shares allocate the main estimate, quantity is the fallback and only the total is currency-rounded
- Passed · Regression (server/service or render) · non-phantom requirements use stocked subassemblies and their approved cost while phantoms blow through
- Passed · Regression (server/service or render) · intercompany sales leave receipt acquisition at the transfer price instead of the seller standard
- Passed · Regression (server/service or render) · a custom role with shared permissions estimates costs without any application role
- Passed · Regression (server/service or render) · revaluation refuses future and pre-movement dates, negative stock, and a flag disabled after preview
- Passed · Regression (server/service or render) · a partly issued asset split carries outstanding reservations and preserves available quantity
- Passed · Regression (server/service or render) · an unpriced non-phantom subassembly is rolled first with its own routing and cannot hide missing inputs as zero
- Passed · Regression (server/service or render) · a forward unit-cost change below one ledger currency unit still applies with one rounded ledger transaction
- Passed · Regression (server/service or render) · operation cycles round up within the BOM costing lot before its cost is allocated to the estimate quantity

## ProductionChanges

- Passed · Regression (server/service or render) · an approved substitute is issued, the original's demand drops, and an arbitrary product is refused
- Passed · Regression (server/service or render) · a supervisor's own substitute applies at once, and a refused one leaves the line as it was
- Passed · Regression (server/service or render) · with substituteApproval N a draft's substitute applies at once, while a released run's waits for a supervisor
- Passed · Regression (server/service or render) · after the first operation an amendment to a later BOM release remaps the remaining work only; issued facts keep their lines
- Passed · Regression (server/service or render) · strict release refuses an amendment and a substitute of a released run
- Passed · Regression (server/service or render) · a split moves 4 of 10 remaining to a backorder on the same method date, and a retry answers the same runs
- Passed · Regression (server/service or render) · a backorder completes the running source with what it received; issued material stays with it
- Passed · Regression (server/service or render) · a run with postings is cancelled by a reversal or closed out by its residual plan, never deleted
- Passed · Regression (server/service or render) · a run whose only facts are a split's target change or an inspection, or that has started, is reversed here
- Passed · Regression (server/service or render) · a clone is a new draft through create#ProductionOrder with no postings

## ProductionCostClose

- Passed · Regression (server/service or render) · the allocation policy is an effective-dated row a finance administrator stores and the others cannot
- Passed · Regression (server/service or render) · a by-product is received as its own stock at its co-product share of the frozen estimate
- Passed · Regression (server/service or render) · a completed run with material, labor, machine and outside-processing events previews its absorption, overhead, co-product split and variance
- Passed · Regression (server/service or render) · a closed period is refused, and the close is not posted outside the cost close
- Passed · Regression (server/service or render) · a cost estimator can request the review but not preview or post, and the GL poster cannot post
- Passed · Regression (server/service or render) · the close posts once, closing the run in the same transaction, and a retry answers the first post
- Passed · Regression (server/service or render) · the cost report reads a posted close: closed, the output allocation, the variance and its transaction
- Passed · Regression (server/service or render) · a labor event after the close is previewed and posted as an adjustment
- Passed · Regression (server/service or render) · time on an unapproved timesheet and an unvalued event block the close
- Passed · Regression (server/service or render) · the variance of a subcontract bill whose match was unapplied is reversed at the close (F115)
- Passed · Regression (server/service or render) · the period close lists the runs awaiting their cost close and the production WIP

## ProductionCosts

- Passed · Regression (server/service or render) · two issues, a return of one unused component and an output receipt each write one event linked to its hook's transaction, and a retried issue writes none
- Passed · Regression (server/service or render) · material without a cost is issued unvalued and not posted, and its return or an output receipt without a cost is refused (F13)
- Passed · Regression (server/service or render) · a cost estimator reads the frozen estimate and no actuals, a financial reader both, a production reader neither
- Passed · Regression (server/service or render) · a review request sets the run's review status and notifies Accounting with the run and its revision

## ProductionDowntime

- Passed · Regression (server/service or render) · an operator reports an equipment fault with a maintenance request: a corrective maintenance and a linked request
- Passed · Regression (server/service or render) · an equipment fault records one outage of the robot; a second fault links it, and a retry answers the first
- Passed · Regression (server/service or render) · closing the stop leaves its request, maintenance and outage open and starts no timer
- Passed · Regression (server/service or render) · a no-material stop records no outage and suggests no maintenance
- Passed · Regression (server/service or render) · a supervisor's correction keeps the original interval and reporter; the operator may not correct
- Passed · Regression (server/service or render) · a stop longer than its reason's approval threshold waits for a supervisor's approval once it has ended
- Passed · Regression (server/service or render) · each refusal fails for its reason on parameters a permitted user passes with

## ProductionMaterials

- Passed · Regression (server/service or render) · the materials show required, issued, returned and remaining, the free stock, the shortage and held stock apart
- Passed · Regression (server/service or render) · a planner adds, changes and removes a manual line of a draft; release keeps it; a method line and others are refused
- Passed · Regression (server/service or render) · a backflush preview shows its lots, oldest expiry first, and issues once; a manual policy previews nothing
- Passed · Regression (server/service or render) · a shortfall with held stock issues nothing, even where issue beyond on hand is allowed; the shortage is noticed
- Passed · Regression (server/service or render) · a target change scales the method's material lines and keeps a manual line unless asked (F-P7-10)

## ProductionOrders

- Passed · Regression (server/service or render) · a planner releases a covered draft through the transition, and the run keeps the policy of its release
- Passed · Regression (server/service or render) · a short draft waits for a supervisor's staged release, and the short line's issue stays blocked until covered
- Passed · Regression (server/service or render) · the staged policy of a line releases a short draft without an approval, its short line blocked
- Passed · Regression (server/service or render) · a later release of the method is found and a re-explosion offered, then the reviewed draft releases
- Passed · Regression (server/service or render) · a released run held before start resumes as released; started, held and resumed it runs again
- Passed · Regression (server/service or render) · an unposted draft is cancelled and an unposted release unreleased; complete, close and generic moves are refused
- Passed · Regression (server/service or render) · the seeded transitions carry their permission: a task takes them only with it
- Passed · Regression (server/service or render) · a bulk release of three runs names the blocked one and releases the others
- Passed · Regression (server/service or render) · another organization reaches no run, and a reader changes nothing
- Passed · Regression (server/service or render) · the draft header, equipment and people are stored with the revision; a released header is not
- Passed · Regression (server/service or render) · the operations of a released run show their readiness and predecessors; a draft shows the routing's

## ProductionPolicy

- Passed · Regression (server/service or render) · with no policy every value is the built-in default, the flags off, and the trace names it
- Passed · Regression (server/service or render) · an organization default and a plant override of the overproduction tolerance resolve with each value's source
- Passed · Regression (server/service or render) · a stale, back-dated, invalid or unpermitted change is refused, and another organization is out of reach
- Passed · Regression (server/service or render) · a change of one form's group leaves the other groups' fields as they were
- Passed · Regression (server/service or render) · an issue within the over-consumption tolerance passes and one beyond it is refused; with no policy, the remainder
- Passed · Regression (server/service or render) · a run keeps the policy of its release: a later change reaches neither its read nor its issue guard
- Passed · Regression (server/service or render) · reason codes are added, changed by dated rows and deactivated, never deleted; a refused row leaves the others

## ProductionQuality

- Passed · Regression (server/service or render) · output of a run whose final template applies is received held, and complete is refused while it is pending
- Passed · Regression (server/service or render) · an inspector records and submits, cannot verify, and a verifier verifies
- Passed · Regression (server/service or render) · a disposition releases five, reserved first to the pegged order item, and scraps one through the loss path
- Passed · Regression (server/service or render) · an in-process failure blocks the dependent operation's start, the resume and the completion, naming the inspection
- Passed · Regression (server/service or render) · a template revision leaves the released run's gate as it was
- Passed · Regression (server/service or render) · an operation naming a template that is not published blocks the release, naming it
- Passed · Regression (server/service or render) · a run released before its gates were kept keeps P16's rule; a gated run reads its gates only
- Passed · Regression (server/service or render) · an unrelease counts the gates' inspections as facts, and ends the gates once there are none

## ProductionQuantities

- Passed · Regression (server/service or render) · a run for 10 receives 6 good, records 1 process loss and the scrap of an issued component (a cost event, no stock movement) and shows 3 remaining
- Passed · Regression (server/service or render) · scrapping a received and a held output asset of the open run issues each back to the run, not to shrinkage
- Passed · Regression (server/service or render) · a target cut below the good quantity is refused, and a cut to 9 writes a delta that rewrites the lines
- Passed · Regression (server/service or render) · output beyond the overproduction tolerance waits for a supervisor, then is received
- Passed · Regression (server/service or render) · a loss above its reason's threshold waits for a supervisor, who approves it; another is refused
- Passed · Regression (server/service or render) · complete is refused until the quantities reconcile, then succeeds, and a retry posts nothing twice
- Passed · Regression (server/service or render) · Finish remainder records the rest as an approved loss; unissued material needs its variance accepted
- Passed · Regression (server/service or render) · under the completeOnFinalReceipt flag the final output receipt completes the run in the same transaction
- Passed · Regression (server/service or render) · a draft's by-product is planned, estimated by quantity and received at that share (impl-manufacturing P15)

## ProductionReports

- Passed · Regression (server/service or render) · OEE for a work center shows its three factors from its downtime and counted units, a reworked unit counted once
- Passed · Regression (server/service or render) · a reader without financial read gets the quantities and no money columns; a financial reader gets the costs
- Passed · Regression (server/service or render) · a work center whose calendar cannot be read is a named partition: the report is incomplete and the center is not counted as zero
- Passed · Regression (server/service or render) · each report answers its scope, as-of time and units with the run's figures
- Passed · Regression (server/service or render) · a user without PRODUCTION_VIEW is refused, another organization's reader sees none of these runs, and a facility outside the scope is refused
- Passed · Regression (server/service or render) · OEE's quality does not count held output as good: a completion of 1 good and 1 held counts 2 units, 1 good
- Passed · Regression (server/service or render) · the WIP value of a plant whose open work order has no cost yet says so

## ProductionSchedule

- Passed · Regression (server/service or render) · the load of line one by day: work hours less the holiday, the stop as downtime, bookings prorated over work hours
- Passed · Regression (server/service or render) · a move to the alternate line conflicts on capacity; the scheduler asks for an override and a supervisor applies it
- Passed · Regression (server/service or render) · refusals and conflicts of a move: qualification, calendar, holiday, revision, started work, readers and outsiders
- Passed · Regression (server/service or render) · an offline block of line one previews the operation it moves, applies the move and is withdrawn
- Passed · Regression (server/service or render) · the schedule's lanes, operations and rights; unschedule takes an operation off it
- Passed · Regression (server/service or render) · a center's work hours a day, the work days a routing lead time counts in (F82)
- Passed · Regression (server/service or render) · an operation that runs past the range counts only its part inside it; a calendar's holiday starts in its zone

## ProductionShopFloor

- Passed · Regression (server/service or render) · the queue shows the operations by state, and a start waits for the skill override and the acknowledgment
- Passed · Regression (server/service or render) · machine runtime is recorded apart from labor, valued at the work center's rate, and unvalued without one
- Passed · Regression (server/service or render) · completion waits for its predecessor and the evidence; the output operation completes 5 good and 1 scrap with its receipt
- Passed · Regression (server/service or render) · the run's supervisor approves the week, which writes the labor event; reopening writes the reversal; the flag off writes none
- Passed · Regression (server/service or render) · the labor event follows its entry: approved again a new recording, a work type change re-valued, an hours change a delta, the deletion keeps the events
- Passed · Regression (server/service or render) · a work order's completion refuses operations not completed on the shop floor until the supervisor closes them
- Passed · Regression (server/service or render) · an operator's assignment and a schedule preview read the person's skills (mantle.humanres.ability.PartySkill)
- Passed · Regression (server/service or render) · Today leaves out a production run and its operations and keeps plain Mantle's items
- Passed · Regression (server/service or render) · the operation reads are refused outside the user's organizations and without a production permission

## ProductionSubcontract

- Passed · Regression (server/service or render) · a planner requests outside processing; the reader, a draft run, a non-service and a second request are refused
- Passed · Regression (server/service or render) · a buyer converts both requests into one draft order of the supplier; the planner cannot; a second conversion answers the line
- Passed · Regression (server/service or render) · store changes the agreement before the order, and only the buyer's fields after it
- Passed · Regression (server/service or render) · components dispatched to the vendor-custody facility stay the organization's; the materials show them there
- Passed · Regression (server/service or render) · the output receipt issues the components, holds the output, accepts the service once and writes the accrual once
- Passed · Regression (server/service or render) · the supplier's bill matches against the accepted quantity and writes the price variance once
- Passed · Regression (server/service or render) · a run reader without a buyer's permission sees no purchase price; the buyer and a financial reader do
- Passed · Regression (server/service or render) · with the service-acceptance rule on a line with nothing accepted is refused; off it matches its ordered quantity

## RecordFiles

- Passed · Regression (server/service or render) · the demo request's files list with their type, size and who added them, and the upload's type options
- Passed · Regression (server/service or render) · an upload to the request goes through create#RequestContent, two files at once
- Passed · Regression (server/service or render) · an upload to the task goes through create#WorkEffortContent
- Passed · Regression (server/service or render) · an upload is kept under the content root settings, whatever the user's own content-root preferences say
- Passed · Regression (server/service or render) · download answers the file; inline only for a picture or a PDF
- Passed · Regression (server/service or render) · a product's file is downloaded only from its own content folder or as a component's image (SEC-BAP-138)
- Passed · Regression (server/service or render) · remove takes the file's row and the file away
- Passed · Regression (server/service or render) · a record type without a content entity takes no file, with a clear error; an entity that is no record type shows none (SEC-BOS-87)
- Passed · Regression (server/service or render) · a record the user may not see shows no files and takes none
- Passed · Regression (server/service or render) · the request's folder in the records drive: each file's place there, the folder's other files, a file's versions
- Passed · Regression (server/service or render) · a new version of a record's file with its note, a past one restored, a past one downloaded
- Passed · Regression (server/service or render) · Add from Files: a copy of a drive file on the record, with its content row
- Passed · Regression (server/service or render) · the record folder's versions and files: refused outside the record's folder
- Passed · Regression (server/service or render) · a record's Files tab in the terminal loads the app's RecordFiles panel on that record

## RecordMap

- Passed · Regression (server/service or render) · a facility's map under Maintenance: the resource administrator's Save location goes through Mantle's adapter, and the reader sees the place with neither Choose location nor Open in Maps
- Passed · Regression (server/service or render) · a contact admin and a Sales account editor may choose their account's address location; a Sales reader of the same organization may not
- Passed · Regression (server/service or render) · an equipment map's links go to the BOSS screens the user may open: the van's facility to Maintenance's FacilityDetail, not the van itself

## SupplyPlanning

- Passed · Regression (server/service or render) · a sales demand yields a make suggestion, the sub-assembly netted against its stock, and buys for the components
- Passed · Regression (server/service or render) · an obsolete product and a product with no source are exceptions, never a silent zero
- Passed · Regression (server/service or render) · the demand and supply of a suggestion explain it, the kit assembly run shown and not netted
- Passed · Regression (server/service or render) · converting the make suggestion creates a draft run with its supply links; a second conversion answers that run
- Passed · Regression (server/service or render) · conversion needs PRODUCTION_PLAN, a run needs SUPPLY_PLAN_RUN, and another organization's plan is unavailable
- Passed · Regression (server/service or render) · a new run nets the draft run on the line and supersedes the last, whose suggestions are refused as stale
- Passed · Regression (server/service or render) · the schedule's option nets held quantity whose inspection is due within the lead time; off, it is not netted
- Passed · Regression (server/service or render) · a second facility's surplus is a transfer suggestion, shown and not converted here
- Passed · Regression (server/service or render) · an active schedule that is due runs as the user who kept it, and its next run moves on by its interval
- Passed · Regression (server/service or render) · a reservation's unavailable part and a transfer in transit are each counted once
- Passed · Regression (server/service or render) · a schedule whose user can no longer sign in is named on it, the other schedules still run, and a runner without METHOD_VIEW gets the made product named

## SupportedAssembly

- Passed · Regression (server/service or render) · a kit reversal is refused naming each forward repost flag while it is off
- Passed · Regression (server/service or render) · an older kit, a product that is not a kit, another organization and a reader are refused
- Passed · Regression (server/service or render) · the newest DEMO_PA kit is reversed with dated reversing entries in an open period, and WIP nets to zero
- Passed · Regression (server/service or render) · the older pack is then the newest and reverses too; a kit unit already sold is refused

## WarehouseProductionWalk

- Passed · Named browser scenarios A · the run shows its frozen lines on their operation and its cost basis
- Passed · Named browser scenarios A · the subcontract's output is received from the vendor facility and the service line accepted
- Passed · Named browser scenarios A · the run shows the output at a provisional cost and returns an unused filter as a new receipt

## WorkCenters

- Passed · Regression (server/service or render) · a resource administrator makes a line a work center and a new line under the plant; people capacity is unchanged
- Passed · Regression (server/service or render) · capacities are dated rows: two parallel slots replace one, a quantity per hour for a product, and bad ones are refused
- Passed · Regression (server/service or render) · ending a dated row: a future one is withdrawn at its start and can be added again; an end before now is refused
- Passed · Regression (server/service or render) · an alternate is another work center of the organization; the center itself, a foreign one and a duplicate are refused
- Passed · Regression (server/service or render) · a rate needs cost authority; an operator reads the center without its rate and a cost reader with it
- Passed · Regression (server/service or render) · the load of a released operation counts its standard hours against the center's two slots
