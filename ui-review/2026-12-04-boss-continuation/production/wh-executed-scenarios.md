# Warehouse executed scenarios

December 4, 2026. The activity index points to its related observed scenarios. Feature descriptions preserve the check that actually ran. The app ledger distinguishes a posted operation from a preview or render. Server-screen scenarios exercised mounted actions while the regression group also includes service rules.

| Activity | Executed scenarios |
|---|---|
| WH-01 | [WarehouseAccess](#warehouseaccess), [WarehouseReceivingWalk](#warehousereceivingwalk) |
| WH-02 | [WarehouseFacilities](#warehousefacilities), [WarehouseFacilitiesWalk](#warehousefacilitieswalk), [MaintenanceEquipment](#maintenanceequipment) |
| WH-03 | [WarehousePoliciesWalk](#warehousepolicieswalk), [WarehouseOperationPolicy](#warehouseoperationpolicy), [WarehousePolicies](#warehousepolicies), [WarehousePolicy](#warehousepolicy) |
| WH-04 | [WarehouseInventoryWalk](#warehouseinventorywalk), [WarehouseInventory](#warehouseinventory), [WarehouseStockChecks](#warehousestockchecks) |
| WH-05 | [WarehouseInventoryWalk](#warehouseinventorywalk), [WarehouseTraceability](#warehousetraceability), [WarehouseExpiry](#warehouseexpiry), [WarehouseAdjustmentsWalk](#warehouseadjustmentswalk) |
| WH-06 | [WarehouseInventory](#warehouseinventory), [WarehouseMoves](#warehousemoves), [WarehouseTraceability](#warehousetraceability) |
| WH-07 | [WarehouseMovesWalk](#warehousemoveswalk), [WarehouseMoves](#warehousemoves) |
| WH-08 | [WarehouseAdjustmentsWalk](#warehouseadjustmentswalk), [WarehouseAdjustments](#warehouseadjustments), [WarehouseExpiry](#warehouseexpiry) |
| WH-09 | [WarehouseAdjustmentsWalk](#warehouseadjustmentswalk), [WarehouseAdjustments](#warehouseadjustments) |
| WH-10 | [WarehouseReceiving](#warehousereceiving), [WarehouseReceivingWalk](#warehousereceivingwalk), [WarehouseReceiptFinishWalk](#warehousereceiptfinishwalk) |
| WH-11 | [WarehouseReceiving](#warehousereceiving), [WarehouseReceivingWalk](#warehousereceivingwalk), [WarehouseReceiptFinishWalk](#warehousereceiptfinishwalk) |
| WH-12 | [WarehouseReceiptFinishWalk](#warehousereceiptfinishwalk), [WarehouseReceiving](#warehousereceiving) |
| WH-13 | [WarehouseInspectionWalk](#warehouseinspectionwalk), [WarehouseInspections](#warehouseinspections), [WarehouseQuality](#warehousequality) |
| WH-14 | [WarehousePutawayWalk](#warehouseputawaywalk), [WarehousePutaway](#warehouseputaway) |
| WH-15 | [WarehouseCountsWalk](#warehousecountswalk), [WarehouseCounts](#warehousecounts) |
| WH-16 | [WarehouseCountsWalk](#warehousecountswalk), [WarehouseCounts](#warehousecounts) |
| WH-17 | [WarehouseCountsWalk](#warehousecountswalk), [WarehouseCounts](#warehousecounts) |
| WH-18 | [WarehousePicking](#warehousepicking), [ShipmentPick](#shipmentpick) |
| WH-19 | [WarehousePickingWalk](#warehousepickingwalk), [WarehousePicking](#warehousepicking), [ShipmentPick](#shipmentpick) |
| WH-20 | [WarehousePickingWalk](#warehousepickingwalk), [Replenishment](#replenishment), [ReplenishmentRoutes](#replenishmentroutes) |
| WH-21 | [WarehousePackingWalk](#warehousepackingwalk), [WarehousePacking](#warehousepacking) |
| WH-22 | [WarehousePackingWalk](#warehousepackingwalk), [WarehousePacking](#warehousepacking), [SupportedAssembly](#supportedassembly) |
| WH-23 | [WarehouseShippingWalk](#warehouseshippingwalk), [WarehouseShipping](#warehouseshipping), [ProductPackaging](#productpackaging) |
| WH-24 | [WarehouseShippingWalk](#warehouseshippingwalk), [WarehouseShipping](#warehouseshipping) |
| WH-25 | [WarehouseShippingWalk](#warehouseshippingwalk), [WarehouseShipping](#warehouseshipping) |
| WH-26 | [WarehouseReturnsWalk](#warehousereturnswalk), [WarehouseReturns](#warehousereturns) |
| WH-27 | [WarehouseReturnsWalk](#warehousereturnswalk), [WarehouseReturns](#warehousereturns) |
| WH-28 | [WarehouseTransfersWalk](#warehousetransferswalk), [WarehouseTransfers](#warehousetransfers) |
| WH-29 | [WarehouseTransfersWalk](#warehousetransferswalk), [WarehouseTransfers](#warehousetransfers) |
| WH-30 | [WarehouseTransfersWalk](#warehousetransferswalk), [WarehouseProductionWalk](#warehouseproductionwalk), [WarehouseProduction](#warehouseproduction) |
| WH-31 | [WarehouseProductionWalk](#warehouseproductionwalk), [WarehouseProduction](#warehouseproduction), [ProductionMaterials](#productionmaterials) |
| WH-32 | [WarehouseReportsWalk](#warehousereportswalk), [WarehouseReports](#warehousereports) |
| WH-33 | [WarehouseMovesWalk](#warehousemoveswalk), [WarehousePutawayWalk](#warehouseputawaywalk), [WarehouseCountsWalk](#warehousecountswalk), [WarehousePickingWalk](#warehousepickingwalk), [WarehousePackingWalk](#warehousepackingwalk), [WarehouseReceiptFinishWalk](#warehousereceiptfinishwalk) |
| WH-34 | [RecordFiles](#recordfiles), [ProductLabels](#productlabels), [WarehouseShippingWalk](#warehouseshippingwalk), [RecordMap](#recordmap) |
| WH-35 | [WarehouseAccess](#warehouseaccess), [WarehouseFacilitiesWalk](#warehousefacilitieswalk), [WarehouseReportsWalk](#warehousereportswalk), [RecordMap](#recordmap) |
| WH-36 | [ManufacturingMaterialsWalk](#manufacturingmaterialswalk), [WarehouseProductionWalk](#warehouseproductionwalk) |

## MaintenanceEquipment

- Passed · Regression (server/service or render) · EquipmentDetail under Maintenance shows the resource administrator its identity and warranty, no book; a finance reader's carries the Book
- Passed · Regression (server/service or render) · the Equipment list finds the scope's equipment with its custodian and warranty, and asset tags carry the equipment's link
- Passed · Regression (server/service or render) · the facility tree names no ancestor outside the scope; Facilities and FacilityDetail show the rooms, zone and features
- Passed · Regression (server/service or render) · Product360 under Maintenance lists the model's spare parts; Employee360 shows a custodian's work card and their equipment

## ManufacturingMaterialsWalk

- Passed · Named browser scenarios D · a material handler opens a work order's components and materials, with Stage stock
- Passed · Named browser scenarios D · the components and materials of a work order fit 390 px

## ProductLabels

- Passed · Regression (server/service or render) · labels use existing codes, decode packs and preserve independent selection failures
- Passed · Regression (server/service or render) · a catalog reader cannot request prices or another operators label job
- Passed · Regression (server/service or render) · all approved matrix and linear symbols preserve the selected code and print layout (4 examples)
- Passed · Regression (server/service or render) · identifier changes invalidate a reviewed preview and do not silently replace its selected source
- Passed · Regression (server/service or render) · rendering freezes a PDF while a missing PDF renderer retains the selection and a named outcome
- Passed · Regression (server/service or render) · a refused local printer retains the exact rendered selection and reports a retryable job outcome

## ProductPackaging

- Passed · Regression (server/service or render) · identifier checks are shared by the writer, validate GTIN digits and reject equivalent product and pack codes
- Passed · Regression (server/service or render) · a dated packaging relationship changes no stock and scan normalization follows its quantity and unit
- Passed · Regression (server/service or render) · a packaging successor retains the earlier size and stale reviews cannot overwrite it
- Passed · Regression (server/service or render) · nested packs normalize through every level and cyclic or nonpositive relationships are refused
- Passed · Regression (server/service or render) · a GS1 product lookup and Warehouse scan share the resolver while ambiguous identities are never guessed
- Passed · Regression (server/service or render) · catalog administration configures dated assignment policy while generation remains a preview until confirmed
- Passed · Regression (server/service or render) · changing an identifier retains its previous scan alias and disabling assignment does not hide existing codes
- Passed · Regression (server/service or render) · ownership and catalog edit authority hold with artifact authorization disabled and used stock units cannot be reinterpreted
- Passed · Regression (server/service or render) · plain retail scans use the same canonical GTIN as GS1

## ProductionMaterials

- Passed · Regression (server/service or render) · the materials show required, issued, returned and remaining, the free stock, the shortage and held stock apart
- Passed · Regression (server/service or render) · a planner adds, changes and removes a manual line of a draft; release keeps it; a method line and others are refused
- Passed · Regression (server/service or render) · a backflush preview shows its lots, oldest expiry first, and issues once; a manual policy previews nothing
- Passed · Regression (server/service or render) · a shortfall with held stock issues nothing, even where issue beyond on hand is allowed; the shortage is noticed
- Passed · Regression (server/service or render) · a target change scales the method's material lines and keeps a manual line unless asked (F-P7-10)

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

## Replenishment

- Passed · Regression (server/service or render) · a snooze needs a future date, a reason and STOCK_POLICY_PLAN, and is audit-logged
- Passed · Regression (server/service or render) · a sales shortage is a buy; a rule orders up to its maximum or its reorder quantity; a snoozed rule still shows
- Passed · Regression (server/service or render) · a buyer converts buys to one draft order per supplier; a retry answers it; a competitor is DemandAlreadyCovered
- Passed · Regression (server/service or render) · the next plan counts the converted draft lines as supply
- Passed · Regression (server/service or render) · suggested levels come from demand history and lead time; one without history is named; rows apply one by one
- Passed · Regression (server/service or render) · reorder-rule rows import through store#ProductFacilityPolicy with a row result each

## ReplenishmentRoutes

- Passed · Regression (server/service or render) · under the request policy a buy becomes a submitted purchase request, a line per customer line and one for the rest; a competitor is DemandAlreadyCovered and an order route refused
- Passed · Regression (server/service or render) · an approved purchase request's demand is not suggested again; its drop-ship line moves the customer line (F-P10-7); a cancelled request's coverage ends
- Passed · Regression (server/service or render) · the drop-ship route moves a customer-order shortage's sales line to the supplier and buys it; no customer line and an order not approved are refused
- Passed · Regression (server/service or render) · a customer-order shortage converted to a draft order keeps its sales line, and its receipt reserves the received stock for it
- Passed · Regression (server/service or render) · held stock of a bought product is netted within its supplier's lead time where the schedule says so
- Passed · Regression (server/service or render) · an approved request line in another unit is supply in the stock unit (F-P14b-4)

## ShipmentPick

- Passed · Regression (server/service or render) · inventory, two pick containers and a shipment assigned to one of them
- Passed · Regression (server/service or render) · pick part of the shipment into the container by scan; a container with no shipment and an unknown product are refused
- Passed · Regression (server/service or render) · pick the rest directly for the shipment, with a warning when too much is asked
- Passed · Regression (server/service or render) · shipment and route segment edits, package route segments
- Passed · Regression (server/service or render) · complete the pack
- Passed · Regression (server/service or render) · a manual incoming shipment: items by hand, ensured remaining quantity and receive the whole shipment

## SupportedAssembly

- Passed · Regression (server/service or render) · a kit reversal is refused naming each forward repost flag while it is off
- Passed · Regression (server/service or render) · an older kit, a product that is not a kit, another organization and a reader are refused
- Passed · Regression (server/service or render) · the newest DEMO_PA kit is reversed with dated reversing entries in an open period, and WIP nets to zero
- Passed · Regression (server/service or render) · the older pack is then the newest and reverses too; a kit unit already sold is refused

## WarehouseAccess

- Passed · Regression (server/service or render) · Warehouse opens to its groups: a holder gets the context and an area read, others are refused
- Passed · Regression (server/service or render) · each group holds exactly its permissions' capabilities, and money shows only with financial read
- Passed · Regression (server/service or render) · a user's facilities are their organization's, and neither a chosen nor a given facility widens them
- Passed · Regression (server/service or render) · nothing outside the root grants widens the scope: an active organization, a bare grant, no organization
- Passed · Regression (server/service or render) · another organization's record is refused like a missing one, by the record check and by an area's reads
- Passed · Regression (server/service or render) · a write is refused for its permission: the reader may not move stock the mover may
- Passed · Regression (server/service or render) · the Mantle stock entry points and REST mutators are not authorized for a Warehouse user alone (F3)
- Passed · Regression (server/service or render) · a Warehouse-only user's record links open Warehouse screens, and only for records it may see

## WarehouseAdjustments

- Passed · Regression (server/service or render) · an adjuster previews and posts a count of one lot bucket with a reason, and a retry answers the first
- Passed · Regression (server/service or render) · a movement after the preview refuses the adjustment, and its value shows only with financial read
- Passed · Regression (server/service or render) · a backdated adjustment into a closed period is refused, and the default period posts
- Passed · Regression (server/service or render) · a scrapped expired lot moves to the morgue, posts once to the scrap account and is a scrap inventory
- Passed · Regression (server/service or render) · extending a lot's expiry needs LOT_EXPIRY_EXTEND and keeps the old and new values with the reason
- Passed · Regression (server/service or render) · unpacking 2 cases into 24 units carries the lot and the unit cost, nets to zero, and a retry posts nothing twice
- Passed · Regression (server/service or render) · a count posts on the assets the preview named, oldest received first; equipment and scrap reasons are refused
- Passed · Regression (server/service or render) · a repack refuses held and ownerless stock, shows an unknown cost as unavailable, and nets exactly with a remainder
- Passed · Regression (server/service or render) · Adjustments previews a count of an asset, with its value only for financial read
- Passed · Regression (server/service or render) · an adjuster posts the previewed count once, and a retry of the same operation posts nothing more
- Passed · Regression (server/service or render) · a backdated adjustment into a closed period is refused
- Passed · Regression (server/service or render) · a scrapped expired lot moves to the morgue, posts once to the demo's scrap account and is not a count
- Passed · Regression (server/service or render) · the quality manager extends a lot's expiry with a reason, the adjuster may not, and the correction is listed
- Passed · Regression (server/service or render) · unpacking 2 cases into 24 units carries the lot and the unit cost and nets to zero, once
- Passed · Regression (server/service or render) · Repack offers the packs of every level by the repack's resolver, and Adjustments offers no scrap reason

## WarehouseAdjustmentsWalk

- Passed · Named browser scenarios A · an adjuster previews and posts a count of one lot bucket with a reason
- Passed · Named browser scenarios A · a backdated adjustment into a closed period is refused
- Passed · Named browser scenarios A · the adjuster scraps the expired lot's morgue stock from the Lots expiry list, once, and it is not a count
- Passed · Named browser scenarios A · a mover unpacks 2 cases into 24 units with the lot carried, and financial read shows the unit cost netting to zero

## WarehouseCounts

- Passed · Regression (server/service or render) · a counter plans and starts a blind count of a bin and enters it without an expected quantity
- Passed · Regression (server/service or render) · a reviewer reviews the count and sees its variance; an adjuster posts it; CountVariance is the reviewer's
- Passed · Regression (server/service or render) · the Due find lists the demo schedule's pick bins, and Home counts the queue and the assignee's work
- Passed · Regression (server/service or render) · Request a count on Assets plans a count of the selected stock; a manager adds a count schedule row
- Passed · Regression (server/service or render) · a post dated in ORG_ZIZI_RETAIL's closed June 2024 is refused whole, and posts when dated now
- Passed · Regression (server/service or render) · the count scan names no quantity, and an immediate posting is not a count
- Passed · Regression (server/service or render) · the count quick create plans a count for the count group, and the reader and count reviewer cannot open it (P18)
- Passed · Regression (server/service or render) · a pick-face type every 30 days, the annual date and a location just at zero each come due, the earlier date winning
- Passed · Regression (server/service or render) · a blind count snapshots its scope and a counter never receives an expected quantity
- Passed · Regression (server/service or render) · counting saves observations only; a move during counting is found at review and a recount resolves it
- Passed · Regression (server/service or render) · the approved lines post once per asset, the uncounted line is unchanged, a failed line is named, a retry posts nothing twice
- Passed · Regression (server/service or render) · the count-entry import saves its good rows and names the bad ones; a preview saves nothing
- Passed · Regression (server/service or render) · a planned count changes its scope and cancels; the variance report and the due notice reach their users only
- Passed · Regression (server/service or render) · a post finds stock changed or moved since the review (STOCK_MOVED), a moved asset is counted again, a line is its count's

## WarehouseCountsWalk

- Passed · Named browser scenarios B · the Due find lists the pick bins the schedule makes due
- Passed · Named browser scenarios B · a counter starts the planned blind count and enters it without an expected quantity
- Passed · Named browser scenarios B · on a phone Handheld Count shows one line at a time at handheld density

## WarehouseExpiry

- Passed · Regression (server/service or render) · with no expiry policy expired stock is reserved and issued as before
- Passed · Regression (server/service or render) · with the gate on reservation skips expired stock, and with only expired stock names the shortfall
- Passed · Regression (server/service or render) · with the gate on issue refuses an expired asset with its date, and a fresh one issues
- Passed · Regression (server/service or render) · with the gate on a return to a supplier still ships expired stock
- Passed · Regression (server/service or render) · expired stock still moves, with its date as a warning, and near-expiry stock is warned with its date
- Passed · Regression (server/service or render) · a narrower tracking row cannot lift a wider row's expiry block

## WarehouseFacilities

- Passed · Regression (server/service or render) · a reader lists their organization's facilities as a tree by parent, searched ignoring case
- Passed · Regression (server/service or render) · FacilityDetail's "Overview" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Children" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Locations" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Products" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Schedules" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Files" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's "Conversation" tab renders for a reader, without edit actions, and for the facility admin with them
- Passed · Regression (server/service or render) · FacilityDetail's terminal level draws its tabs as links, the current one primary
- Passed · Regression (server/service or render) · the Locations tab leaves out a closed location until asked, and shows each type's status
- Passed · Regression (server/service or render) · a facility admin builds a facility with an area, receiving, quarantine, staging and pick locations and their statuses
- Passed · Regression (server/service or render) · closing a location that holds stock is refused, naming the stock; an empty one closes
- Passed · Regression (server/service or render) · a reader or an operator reads the facility but cannot edit it
- Passed · Regression (server/service or render) · the "facilityTypes" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "locationTypes" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "reorderMethods" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "abcClasses" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "assetStatuses" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "owners" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "parents" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "capacityUoms" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "locations" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · the "products" choice answers its options and the label of a selected value outside the page
- Passed · Regression (server/service or render) · an unknown choice and another organization's facility locations are refused
- Passed · Regression (server/service or render) · EquipmentDetail's Warehouse context shows the forklift's identity, operator and maintenance, and refuses stock
- Passed · Regression (server/service or render) · editing a facility whose parent the user cannot see keeps the parent
- Passed · Regression (server/service or render) · the Warehouse administrator edits its own organization's facility, not another's (FACILITY_ALL_ORGANIZATIONS is ADMIN's, SEC-BAP-86)
- Passed · Regression (server/service or render) · a facility editor creates a facility under a parent, and a user without FACILITY_EDIT is refused alike
- Passed · Regression (server/service or render) · a parent cycle is refused, and a change that leaves out the parent keeps it
- Passed · Regression (server/service or render) · locations keep capacity and pick sequence, and each location type's asset status is audit-logged
- Passed · Regression (server/service or render) · closing location "STOCK" is refused, naming its "stock" blocker
- Passed · Regression (server/service or render) · closing location "EQUIP" is refused, naming its "equipment" blocker
- Passed · Regression (server/service or render) · closing location "TOTE" is refused, naming its "container" blocker
- Passed · Regression (server/service or render) · closing location "PICK" is refused, naming its "reservation" blocker
- Passed · Regression (server/service or render) · closing location "COUNT" is refused, naming its "count" blocker
- Passed · Regression (server/service or render) · closing location "POLICY" is refused, naming its "productLocation" blocker
- Passed · Regression (server/service or render) · removing a product's location policy through store#ProductFacilityPolicy lets its location close
- Passed · Regression (server/service or render) · a location with only a depleted asset or departed equipment closes with its reason audit-logged, and refuses as a destination
- Passed · Regression (server/service or render) · another organization's location is refused like a missing one
- Passed · Regression (server/service or render) · a blank parent keeps the stored one, an unchanged one is not checked again, and clearParent removes it
- Passed · Regression (server/service or render) · a facility with no owner is its nearest owning ancestor's: the editor of that organization changes it, another's is refused
- Passed · Regression (server/service or render) · FACILITY_ALL_ORGANIZATIONS works in another organization's facility, and an owner change needs a reason
- Passed · Regression (server/service or render) · equipment counted by quantity with none on hand does not block, and a closed facility's location is refused

## WarehouseFacilitiesWalk

- Passed · Named browser scenarios B · the facility admin builds a facility with an area, receiving, quarantine, staging and pick locations and their statuses
- Passed · Named browser scenarios B · closing a location that holds stock is refused, naming the stock
- Passed · Named browser scenarios B · a reader opens the facility and reads its locations, with no edit action
- Passed · Named browser scenarios B · Facilities and FacilityDetail fit 390 px

## WarehouseInspectionWalk

- Passed · Named browser scenarios B · an inspector opens the inspection from Inspections, records its readings and submits the result
- Passed · Named browser scenarios B · a quality manager verifies it and releases the accepted part
- Passed · Named browser scenarios B · a Warehouse reader opens the inspection on a phone, with no Inspection area

## WarehouseInspections

- Passed · Regression (server/service or render) · an inspector records readings and submits through QualityInspection, and Inspections lists it
- Passed · Regression (server/service or render) · an inspector cannot verify; the quality manager verifies, releases part and scraps the rest
- Passed · Regression (server/service or render) · Today and Home show the inspections assigned to the inspector
- Passed · Regression (server/service or render) · a change to a published characteristic on InspectionTemplates starts a new row

## WarehouseInventory

- Passed · Regression (server/service or render) · a reader lists their organization's assets, grouped and by lot across locations, with no cost
- Passed · Regression (server/service or render) · financial read adds cost to the asset list, the ledger and the trace
- Passed · Regression (server/service or render) · an asset's ledger reaches its receipt and its sale, with the source documents and no cost for a reader
- Passed · Regression (server/service or render) · an asset's detail offers an adjuster only its name and comments, and the edit is audited
- Passed · Regression (server/service or render) · a receiver creates a lot the reader then finds; a reader may not create one
- Passed · Regression (server/service or render) · a mover creates an empty container at their facility, not at another organization's; a reader may not
- Passed · Regression (server/service or render) · a trace of the received lot reaches its purchase and its sale, shows Unknown for stock with no receipt, and no cost
- Passed · Regression (server/service or render) · Product360 and Availability under Warehouse: physical tabs, master read only, stock in the reader's facilities
- Passed · Regression (server/service or render) · an export gets every row on one page, and a lot is traced and found by its printed number
- Passed · Regression (server/service or render) · EquipmentDetail shows the equipment's files and notes once under Warehouse

## WarehouseInventoryWalk

- Passed · Named browser scenarios A · a reader finds a lot's stock across locations and follows an asset's ledger to its receipt
- Passed · Named browser scenarios A · a trace of the received lot reaches its shipments and shows Unknown provenance, without cost
- Passed · Named browser scenarios A · an adjuster edits an asset's name, with nothing else to edit, and finds it in the audit
- Passed · Named browser scenarios A · the Inventory lists fit 390 px

## WarehouseMoves

- Passed · Regression (server/service or render) · a mover moves part of an asset to a bin, and a retry with the same operation answers the first move
- Passed · Regression (server/service or render) · a move is refused without STOCK_MOVE, outside the user's facilities, to another facility or a closed bin
- Passed · Regression (server/service or render) · a move of quarantined stock into a pick bin is refused; it moves between quarantine locations (F8)
- Passed · Regression (server/service or render) · a partial move of reserved stock into quarantine re-reserves what it carried onto the held asset (F38)
- Passed · Regression (server/service or render) · a relocation of five assets with one invalid names it and moves the other four
- Passed · Regression (server/service or render) · an asset away from a container is not attached (F9); one where it is attaches and detaches without moving
- Passed · Regression (server/service or render) · a container moves with all its contents or not at all
- Passed · Regression (server/service or render) · the reservation repair posts what its preview named, and refuses a stale preview or a user without the permission
- Passed · Regression (server/service or render) · a partial move cannot change a status that has no flow to the new one; a receiving hold is put away
- Passed · Regression (server/service or render) · a move into a container holding another owner's stock is refused, as an attach is
- Passed · Regression (server/service or render) · Move lists a location's stock with reserved and available, and a reader sees it with no move
- Passed · Regression (server/service or render) · a mover moves part of an asset, and a retry of the same operation moves nothing more
- Passed · Regression (server/service or render) · a move of quarantined stock into a pick bin is refused
- Passed · Regression (server/service or render) · Relocate of five assets with one invalid moves the other four and names it
- Passed · Regression (server/service or render) · a container takes stock where it is, refuses stock away from it, and moves with all its contents
- Passed · Regression (server/service or render) · the Handheld area mounts Move at handheld density with the user's recent moves, and its Home scans

## WarehouseMovesWalk

- Passed · Named browser scenarios A · at handheld density on a phone Move keeps the scan focus and 48 px controls
- Passed · Named browser scenarios A · a mover scans an asset and a bin and moves part of it, and the focus comes back to the scan
- Passed · Named browser scenarios A · a move of quarantined stock into a pick bin is refused
- Passed · Named browser scenarios A · at the desk Move lists a quarantine location's stock and warns it stays quarantined

## WarehouseOperationPolicy

- Passed · Regression (server/service or render) · with no policy row the operation and reservation policy are Mantle's defaults, and locations come from their types
- Passed · Regression (server/service or render) · a manager sets organization and facility operation policy; each value names its source and a change keeps history
- Passed · Regression (server/service or render) · operation policy refuses "a planner"
- Passed · Regression (server/service or render) · operation policy refuses "a reader"
- Passed · Regression (server/service or render) · operation policy refuses "another organization"
- Passed · Regression (server/service or render) · operation policy refuses "four steps"
- Passed · Regression (server/service or render) · operation policy refuses "a negative tolerance"
- Passed · Regression (server/service or render) · operation policy refuses "a location of the wrong type"
- Passed · Regression (server/service or render) · operation policy refuses "a location of another facility"
- Passed · Regression (server/service or render) · operation policy refuses "a location for the organization"
- Passed · Regression (server/service or render) · operation policy refuses "an unknown backorder choice"
- Passed · Regression (server/service or render) · a facility reservation default without a store, overridden by a store's own setting for its orders only
- Passed · Regression (server/service or render) · Mantle's reservation of a storeless order reads the facility default, and keeps FIFO where there is none
- Passed · Regression (server/service or render) · the facility default's automatic timing holds a placed storeless order until approval, and Mantle's stays at placement
- Passed · Regression (server/service or render) · checkReserve honors a store's own No Auto Reserve (F96), and reserves a storeless order as before
- Passed · Regression (server/service or render) · a store's reservation settings change through the field-scoped service, for a manager of its organization
- Passed · Regression (server/service or render) · the reservation check preview names a reservation on held stock without changing it
- Passed · Regression (server/service or render) · a manager keeps a pool with dated members; the preview names reservations a member's end leaves unqualified
- Passed · Regression (server/service or render) · a change starting after a scheduled row carries that row's values, not today's
- Passed · Regression (server/service or render) · a pool member keeps a scheduled end when re-saved without one, and a store must be the pool's organization's
- Passed · Regression (server/service or render) · closed locations: no default, refused when newly named, a close blocked by the policy naming it

## WarehousePacking

- Passed · Regression (server/service or render) · the Pack task shows the picked shipment's lines and the facility's cartons, with actions only for the packer
- Passed · Regression (server/service or render) · ShipmentDetail opens Pack and refuses another organization's; the kit's MaterialIssueReceipt lists its components
- Passed · Regression (server/service or render) · BoxTypes and FacilityDetail's Box types tab list the demo cartons; the facility admin edits them
- Passed · Regression (server/service or render) · the packing slip, the package contents and the inserts print, and Zizi's books cost kits from their components
- Passed · Regression (server/service or render) · a picked shipment packs into two boxes with their weights; Complete pack makes the invoice and requests no label
- Passed · Regression (server/service or render) · a package reopened while its invoice is in process leaves the invoice, and a reduced line is put back
- Passed · Regression (server/service or render) · a package whose invoice is final stays closed
- Passed · Regression (server/service or render) · the DEMO_PA kit packs at its components' cost and leaves no work in process
- Passed · Regression (server/service or render) · a later pack of the same kit at another unit cost is received on its own asset, and WIP still nets to zero
- Passed · Regression (server/service or render) · a package holding one product from two assets is reopened only for a named asset (F287)
- Passed · Regression (server/service or render) · with the flag off a kit is received with no cost, as before; its unreserved components are issued (F282)
- Passed · Regression (server/service or render) · box types, carrier codes and a facility's box types are kept by the facility administrator
- Passed · Regression (server/service or render) · a package with no box type is not weighed and says why, and its weight entered by hand completes the pack (P18)

## WarehousePackingWalk

- Passed · Named browser scenarios B · a packer packs the picked shipment into two cartons with their weights and completes the pack; no label is bought
- Passed · Named browser scenarios B · Zizi's invoice is final at pack, so reopening the package is refused and it stays closed
- Passed · Named browser scenarios B · the demo kit's components pack from MaterialIssueReceipt and make the kit
- Passed · Named browser scenarios B · on a phone Handheld Pack keeps the scan focus at handheld density and fits the screen

## WarehousePicking

- Passed · Regression (server/service or render) · a wave from three ready orders previews the held one as excluded and creates two loads, each with its result
- Passed · Regression (server/service or render) · a picker picks one line into the cart and short-picks another: Short, a recount, on-hand unchanged
- Passed · Regression (server/service or render) · a cancelled balance shows in put back, and nothing moves until the picker confirms
- Passed · Regression (server/service or render) · finishing the shipment names what is outstanding until it is backordered, then it is picked
- Passed · Regression (server/service or render) · a new outgoing shipment needs SHIPMENT_LOAD_EDIT and an order that is not held
- Passed · Regression (server/service or render) · a pick face below its minimum lists its bulk source and is replenished through the move guard
- Passed · Regression (server/service or render) · a face whose bulk is split over two assets gets a move per source, each within that asset's stock
- Passed · Regression (server/service or render) · a manual load with its bin, a picker and the cart; busy equipment and a picked shipment's removal are refused
- Passed · Regression (server/service or render) · the picker's picklist still open from an earlier day is a Today item, and Home counts the picking queue
- Passed · Regression (server/service or render) · OrderDetail shows the Warehouse fulfillment of the order's outgoing shipment
- Passed · Regression (server/service or render) · the Pick task lists the picklist's line at its reserved location, and Short and Finish for the picker

## WarehousePickingWalk

- Passed · Named browser scenarios B · a picker opens the picklist, picks part of the line and short-picks the rest: Short, a recount, on-hand unchanged
- Passed · Named browser scenarios B · on a phone Handheld Pick keeps the scan focus at handheld density and fits the screen
- Passed · Named browser scenarios B · the move group opens the pick-face moves of the facility

## WarehousePolicies

- Passed · Regression (server/service or render) · a reader reads the effective policy at their facility with its sources and cannot change it
- Passed · Regression (server/service or render) · a manager sets a facility to two-step receipt and a facility reservation default; each change keeps history
- Passed · Regression (server/service or render) · the preview names the store's own reservation order for that store's orders only
- Passed · Regression (server/service or render) · a store that leaves its timing unset takes the facility default, named as the source
- Passed · Regression (server/service or render) · pools and tracking exceptions stay in the user's organizations
- Passed · Regression (server/service or render) · each policy choice answers a selected value outside its page, and an unknown choice is refused
- Passed · Regression (server/service or render) · the settings screen "Settings/Index" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/StockPolicies/OperationPolicy" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/StockPolicies/TrackingPolicy" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/StockPolicies/ProductTrackingExceptions" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/StockPolicies/PolicyPreview" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/ReservationPolicies/FacilityReservation" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/ReservationPolicies/StoreReservation" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/ReservationPolicies/ReservationCheck" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/AssetPools/PoolList" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · the settings screen "Settings/AssetPools/PoolDetail" renders for a reader without the change actions a manager has
- Passed · Regression (server/service or render) · a manager has the change action of each screen
- Passed · Regression (server/service or render) · FacilityDetail's Policies tab renders on its own: a manager changes the facility's rows, a reader reads them

## WarehousePoliciesWalk

- Passed · Named browser scenarios A · a manager sets ZIRET_WH to two-step receipt and the trace names the facility as its source
- Passed · Named browser scenarios A · a manager makes a product lot required by a product exception
- Passed · Named browser scenarios A · a manager sets a facility reservation default with no store; the store's own setting wins for its orders
- Passed · Named browser scenarios A · a reader reads the effective policy and its sources without the change actions

## WarehousePolicy

- Passed · Regression (server/service or render) · the warehouse writer validates facility and location levels, replenishment and manual ABC class and audits the changes
- Passed · Regression (server/service or render) · tracking inherits by scope and date, retains history and cannot weaken an inherited expiry prohibition
- Passed · Regression (server/service or render) · catalog editing and Products administration never substitute for warehouse planning authority (2 examples)
- Passed · Regression (server/service or render) · strict owner reads exclude another owners stock and demand at the same custody facility while legacy availability is preserved
- Passed · Regression (server/service or render) · a stock planner may change product exceptions but cannot replace all-product tracking defaults

## WarehouseProduction

- Passed · Regression (server/service or render) · a run is created from the released BOM with its own lines; no PatMfgBom row; a retry answers the first draft
- Passed · Regression (server/service or render) · release freezes the lines on their operations with the standard; a later BOM release leaves them; a draft re-explodes
- Passed · Regression (server/service or render) · two components issue in two operations as two issuances; a retry answers the first; held and foreign stock refused
- Passed · Regression (server/service or render) · an unused component returns as a new receipt at its cost, into its asset or a new one; the issuance is unchanged
- Passed · Regression (server/service or render) · output is received into quarantine with generated serials at the run's frozen standard cost, inspected
- Passed · Regression (server/service or render) · subcontract output is received from the vendor facility: components issued there, the service line accepted once
- Passed · Regression (server/service or render) · with no standard, output in parts takes its share of the net WIP and the last the rest; a return after it is trued up
- Passed · Regression (server/service or render) · cost lines round the unit cost down so the last unit's remainder is never negative, serials and parts alike

## WarehouseProductionWalk

- Passed · Named browser scenarios A · the run shows its frozen lines on their operation and its cost basis
- Passed · Named browser scenarios A · the subcontract's output is received from the vendor facility and the service line accepted
- Passed · Named browser scenarios A · the run shows the output at a provisional cost and returns an unused filter as a new receipt

## WarehousePutaway

- Passed · Regression (server/service or render) · Putaway queues the receiving stock, explains the default bin's refusal for capacity and suggests the rule's bin
- Passed · Regression (server/service or render) · a mover puts away to the suggestion and the hold is released; another bin needs a reason; a retry moves nothing more
- Passed · Regression (server/service or render) · Handheld Putaway shows the scan, Home counts the queue, and the sheet prints it
- Passed · Regression (server/service or render) · PutawayRules lists and tests the rules; a facility admin adds one and a mover cannot
- Passed · Regression (server/service or render) · a two-step receipt queues its stock in receiving, and Putaway lists it there
- Passed · Regression (server/service or render) · a putaway rule takes FACILITY_EDIT in the facility's organization; a change ends one row and starts the next
- Passed · Regression (server/service or render) · Putaway tries the default first, explains its refusal for capacity and suggests the rule's bin
- Passed · Regression (server/service or render) · when no location fits, the stock stays where it is with the reason named
- Passed · Regression (server/service or render) · storage types, an unmeasured unit, weight capacity and quarantine are checked and explained
- Passed · Regression (server/service or render) · a mover puts away to the suggestion and the hold is released; another bin needs a reason; a retry answers once
- Passed · Regression (server/service or render) · a one-step receipt posts to the resolved destination, and a rule naming a location blocks its close
- Passed · Regression (server/service or render) · putaway takes only available and on-hold stock, and releases a hold only from receiving or staging
- Passed · Regression (server/service or render) · queued stock counts only earlier claims on its default bin, and a rule's capacity holds at a default it names

## WarehousePutawayWalk

- Passed · Named browser scenarios A · at handheld density on a phone Putaway keeps the scan focus and 48 px controls
- Passed · Named browser scenarios A · a scanned unit no location fits stays in receiving with the reason named
- Passed · Named browser scenarios A · at the desk Putaway queues the receiving stock, explains the pick bin's refusal and puts the sealant away

## WarehouseQuality

- Passed · Regression (server/service or render) · a change to a published template item starts a new row, and an earlier inspection keeps the items it used
- Passed · Regression (server/service or render) · a receipt that needs inspection lands in quarantine with its inspection, and its held quantity goes to matching
- Passed · Regression (server/service or render) · an inspector saves readings and submits; an inspector cannot verify, and nobody verifies what they submitted
- Passed · Regression (server/service or render) · a quality manager releases part, reserved to the waiting order, and scraps the rest
- Passed · Regression (server/service or render) · pegged demand is reserved before an earlier waiting order, and scrap#Asset keeps its own permission
- Passed · Regression (server/service or render) · a forged demand peg is refused, and a pegged order that already holds reservations keeps them
- Passed · Regression (server/service or render) · stock a disposition keeps held is inspected again, and a draft is cancelled with its reason

## WarehouseReceiptFinishWalk

- Passed · Named browser scenarios B · a receiver receives part of the sealant with one unit rejected and a lot, then closes the remainder with a reason
- Passed · Named browser scenarios B · at handheld density on a phone Receive keeps the scan focus and fits the screen

## WarehouseReceiving

- Passed · Regression (server/service or render) · a part has one open receipt: a second request opens it, a retry answers the first, a buyer may ask
- Passed · Regression (server/service or render) · part of a part is received with one rejected unit and a generated lot range; a double submit answers the first
- Passed · Regression (server/service or render) · a PO line in dozens is received in each: Mantle counts it in stock units, so the part stays open until closed
- Passed · Regression (server/service or render) · an order line in the stock unit, or in a unit with no conversion, is counted as before (factor 1)
- Passed · Regression (server/service or render) · serialized stock needs one unique serial per accepted unit; a count that does not match is refused
- Passed · Regression (server/service or render) · the receipt steps post to the default location, the receiving location or quarantine; over-receipt is refused
- Passed · Regression (server/service or render) · a short receipt is closed with a reason: the remainder is cancelled, the order completes, only a self-biller is billed
- Passed · Regression (server/service or render) · a short receipt is backordered: it keeps what arrived and the remainder goes to the part's next receipt
- Passed · Regression (server/service or render) · Purchasing's close needs PURCHASE_ORDER_EDIT; a revision moves the open receipt, never below what arrived
- Passed · Regression (server/service or render) · receive all as expected needs confirmation; an ad hoc receipt needs a reason and keeps it
- Passed · Regression (server/service or render) · a backorder of a receipt that received nothing cancels it; a close at a receipt leaves another receipt's remainder
- Passed · Regression (server/service or render) · an ad hoc cost needs financial read, else the product's last cost is used; receipts check the open period
- Passed · Regression (server/service or render) · NewReceipt opens a part's one open receipt; a second request opens the same one; a reader is refused
- Passed · Regression (server/service or render) · ReceiptDetail shows the lines and receipts, with Receive for a receiver only
- Passed · Regression (server/service or render) · Receive posts a line with a rejected unit; a double submit answers the first; a short serial count is refused
- Passed · Regression (server/service or render) · Finish closes the remainder with a reason and delivers the receipt; the order is complete
- Passed · Regression (server/service or render) · Supplier360 in Warehouse shows the supplier's receipts and rejections with no prices; Handheld mounts Receive

## WarehouseReceivingWalk

- Passed · Regression browser · a receiver opens the part's receipt with New receipt, and a second New receipt opens the same one

## WarehouseReports

- Passed · Regression (server/service or render) · stock at a past date for a lot shows its opening, receipts, issues, adjustments, moves and closing
- Passed · Regression (server/service or render) · the history reads a revaluation split's pair as one row and keeps each row's balance
- Passed · Regression (server/service or render) · a receipt with no location later moved reads at no location before the move and at its bin after (F381)
- Passed · Regression (server/service or render) · history from before a facility's first movement is incomplete, not zero
- Passed · Regression (server/service or render) · stock at a date is scoped to the user's organizations and the caller's facilities, with totals by unit
- Passed · Regression (server/service or render) · the cut-off is the end of a day in the user's zone, on a pinned clock at a day boundary
- Passed · Regression (server/service or render) · operations history lists each document and product with its quantities and totals by unit, never across units
- Passed · Regression (server/service or render) · operations history filters by operation, party, carrier, product and the document date, in the scope
- Passed · Regression (server/service or render) · the ledger filters by shipment for the history's drill to its movements
- Passed · Regression (server/service or render) · stock at a past date for a lot shows its opening, receipts, issues, adjustments and closing
- Passed · Regression (server/service or render) · history from before the demo's first movement is flagged incomplete, never zero
- Passed · Regression (server/service or render) · operations history never adds incompatible units
- Passed · Regression (server/service or render) · a Warehouse user without financial read is refused InventoryValuation's values; the quantity reports are complete
- Passed · Regression (server/service or render) · the report index, the exports and the drop-downs
- Passed · Regression (server/service or render) · the reports refuse another organization's facility and a user without Warehouse
- Passed · Regression (server/service or render) · Home has a card per queue, the Today source's items as Your work and the facility's quantity indicators

## WarehouseReportsWalk

- Passed · Named browser scenarios B · a reader finds a lot's stock at a past date with its opening, receipts, issues, adjustments and closing
- Passed · Named browser scenarios B · before the demo's first movement the opening is unknown and the history flagged incomplete
- Passed · Named browser scenarios B · operations history totals each unit apart and opens a receipt
- Passed · Named browser scenarios B · a reader without financial read is refused the valuation's values and offered the quantity reports
- Passed · Named browser scenarios B · on a phone Stock at date fits the screen

## WarehouseReturns

- Passed · Regression (server/service or render) · an approved RMA's label request prepares its package once, and the return's files are record files
- Passed · Regression (server/service or render) · the RMA in two boxes: a dock rejection and quarantine with an inspection per box, settling nothing
- Passed · Regression (server/service or render) · inspection restocks one returned unit and scraps the other
- Passed · Regression (server/service or render) · a supplier return of a rejected, expired lot issues the quarantined asset and ships, setting ReturnShipped
- Passed · Regression (server/service or render) · a partial release keeps returned-to-supplier stock out of the match once, and held stock on hold needs disposition authority
- Passed · Regression (server/service or render) · Returns lists the returns of the user's facilities, and NewReturn is for those who receive or dispose
- Passed · Regression (server/service or render) · ReturnDetail shows the Warehouse context with receiving and no settlement action
- Passed · Regression (server/service or render) · ReturnReceipt receives a box with a dock rejection into quarantine with its inspection, settling nothing
- Passed · Regression (server/service or render) · SupplierReturnShipment sends back the quarantined stock under its disposition and ships it, setting ReturnShipped
- Passed · Regression (server/service or render) · no Warehouse group may authorize a return, and a return shipment's record link opens its Returns screen
- Passed · Regression (server/service or render) · a return of an organization that does not settle returns separately shows why it is not received, and a supplier item with no stock named offers the facility's stock
- Passed · Regression (server/service or render) · a receiver opens a customer return against their facility's organization's sale, not another organization's

## WarehouseReturnsWalk

- Passed · Named browser scenarios B · a receiver receives the RMA in two boxes, a unit rejected at the dock, into quarantine with an inspection per box
- Passed · Named browser scenarios B · a quality manager sends back the supplier return's quarantined lot and a shipper ships it, setting Shipped
- Passed · Named browser scenarios B · on a phone Returns fits the screen

## WarehouseShipping

- Passed · Regression (server/service or render) · Ship shows the packed shipment's addresses, rates and packages to the shipper, and nothing to a reader
- Passed · Regression (server/service or render) · labels are bought, a failed print keeps them and offers a reprint, and the shipment ships
- Passed · Regression (server/service or render) · the label preview opens a stored label URL only when the server would fetch it (SEC-BAP-126)
- Passed · Regression (server/service or render) · Carriers shows the test gateway with its account masked, edits for the Warehouse admin, and rates in CarrierTest
- Passed · Regression (server/service or render) · Printers, the facility's Printers tab, the label sheets and the manifest
- Passed · Regression (server/service or render) · InvoiceDetail's Warehouse context shows the shipment's invoice, with amounts only for financial read
- Passed · Regression (server/service or render) · a two-package shipment is rated by the local rules and by the test carrier's weight and zone table
- Passed · Regression (server/service or render) · a gateway the shipment's lookup does not offer rates and buys nothing for it, though it serves the carrier (SEC-BAP-101)
- Passed · Regression (server/service or render) · both packages' labels are bought once through the test carrier; a retry answers the first
- Passed · Regression (server/service or render) · a label timeout asks the carrier before retrying and buys no second label
- Passed · Regression (server/service or render) · a refused label and an invalid address fail without shipping
- Passed · Regression (server/service or render) · a method with no gateway ships with a manual tracking code and cost, and its deliveries are recorded by hand
- Passed · Regression (server/service or render) · an open inspection holds dispatch; a label refund before ship reverses nothing, and after ship is refused
- Passed · Regression (server/service or render) · a gateway that cannot be asked after a timeout is sent again only when a person says so
- Passed · Regression (server/service or render) · a queued label is pending; the next request asks the carrier and completes it, buying no second label
- Passed · Regression (server/service or render) · a print failure leaves the posted result and offers a reprint; the printer bindings need the facility admin
- Passed · Regression (server/service or render) · a printer serves one organization's facilities, and a reprint sends only a job printed at its facility since the binding (SEC-BAP-103)
- Passed · Regression (server/service or render) · a return label is requested on the same recorded gateway path

## WarehouseShippingWalk

- Passed · Named browser scenarios A · a shipper rates the packed shipment, buys its labels, prints them (the print fails, Reprint is offered) and ships it
- Passed · Named browser scenarios A · PackageTracking lists the shipped packages, and a delivery is recorded by hand
- Passed · Named browser scenarios A · on a phone PackageTracking fits the screen

## WarehouseStockChecks

- Passed · Regression (server/service or render) · a transfer's ShipmentItemDetail multiplies receipts by issuances and issuances by receipts (F10)
- Passed · Regression (server/service or render) · receive#EntireShipment then receives nothing more and delivers the transfer 3 short (F10)
- Passed · Regression (server/service or render) · moving all of a reserved asset into quarantine re-reserves the order on other available stock (F13)
- Passed · Regression (server/service or render) · with no other stock the order's reservation becomes not available (F13)
- Passed · Regression (server/service or render) · moving part of a reserved asset into quarantine carries the reservation beyond ATP onto the held asset (F13)

## WarehouseTraceability

- Passed · Regression (server/service or render) · the ledger names each row's source, its document, the correction chain and the revaluation split
- Passed · Regression (server/service or render) · the ledger filters by source, facility and asset, answers cost with financial read and refuses another organization's asset
- Passed · Regression (server/service or render) · a trace from the lot reaches its purchase receipt, its sale and a restricted node, without cost for a reader
- Passed · Regression (server/service or render) · an asset with no receipt shows Unknown provenance with its first known movement, and cost with financial read
- Passed · Regression (server/service or render) · a finance user's trace carries nothing of the other organization's stock: no product, quantity, date or cost
- Passed · Regression (server/service or render) · a shipment root reaches the receipts that also name a work effort
- Passed · Regression (server/service or render) · a trace is cycle-safe and bounded
- Passed · Regression (server/service or render) · an asset's metadata changes, audited, with stock adjust authority only; nothing else changes
- Passed · Regression (server/service or render) · a lot and a container are created with their authority, refusing duplicates, bad dates and others' facilities
- Passed · Regression (server/service or render) · stock totals count on hand by status and what shipped transfers still carry to the facility
- Passed · Regression (server/service or render) · an asset's files are hosted by AssetContent

## WarehouseTransfers

- Passed · Regression (server/service or render) · a transfer goes between two facilities of one owner; the same facility, two owners and an outsider are refused
- Passed · Regression (server/service or render) · the origin picks and issues from two assets of different cost, and ships short of the line nobody sent
- Passed · Regression (server/service or render) · in transit: the destination shows the transfer in transit, nothing on hand, the transfer account holds its value
- Passed · Regression (server/service or render) · the destination receives in two parts, each piece at its issuance's cost and owner; nothing more than in transit
- Passed · Regression (server/service or render) · a stock request is approved into a requirement, allocated by transfer and shows its progress
- Passed · Regression (server/service or render) · within the request's facility the allocation is a guarded move; another request type needs no facility
- Passed · Regression (server/service or render) · components dispatched to a vendor-custody facility by move stay the organization's; unused ones come back
- Passed · Regression (server/service or render) · picked stock of two assets is sent without naming them; a rejected piece keeps its value at the transfer account
- Passed · Regression (server/service or render) · Transfers lists the transfer and the subcontract dispatch, and custody at supplier keeps the dispatch and its stock
- Passed · Regression (server/service or render) · a transfer's detail offers sending to the issue group and the move by dispatch to the move group only
- Passed · Regression (server/service or render) · a stock request's detail shows its progress, approval for the stock policy capability only, and Home its transfers
- Passed · Regression (server/service or render) · a stock request's item is added at a RequestDetail mount only by a Warehouse user of its facility (SEC-BAP-116)

## WarehouseTransfersWalk

- Passed · Named browser scenarios B · the origin sends the transfer's stock and ships it; it is in transit and not yet at the destination
- Passed · Named browser scenarios B · the destination receives the transfer in two parts and it is delivered
- Passed · Named browser scenarios B · a planner approves the stock request and the move group allocates it by a transfer
- Passed · Named browser scenarios B · components dispatched to the vendor-custody facility by move stay the organization's, under custody at supplier
