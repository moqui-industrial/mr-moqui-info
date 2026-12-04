# Maintenance executed scenarios

December 4, 2026. The activity index points to its related observed scenarios. Feature descriptions preserve the check that actually ran. The app ledger distinguishes a posted operation from a preview or render. Server-screen scenarios exercised mounted actions while the regression group also includes service rules.

| Activity | Executed scenarios |
|---|---|
| MNT-01 | [MaintenanceCorrectiveWalk](#maintenancecorrectivewalk), [MaintenanceChecklistWalk](#maintenancechecklistwalk), [MaintenanceWorkOrdersWalk](#maintenanceworkorderswalk), [MaintenanceWorkOrders](#maintenanceworkorders) |
| MNT-02 | [MaintenanceShareLocation](#maintenancesharelocation), [LocationRecordShares](#locationrecordshares) |
| MNT-03 | [MaintenanceIntakeWalk](#maintenanceintakewalk), [MaintenancePhoneWalk](#maintenancephonewalk), [MaintenanceRequests](#maintenancerequests), [MaintenanceIntake](#maintenanceintake), [RecordMap](#recordmap) |
| MNT-04 | [MaintenancePreventiveWalk](#maintenancepreventivewalk), [MaintenancePlansWalk](#maintenanceplanswalk), [MaintenancePlans](#maintenanceplans), [MaintenanceGeneration](#maintenancegeneration), [MaintenanceChecklistWalk](#maintenancechecklistwalk) |
| MNT-05 | [MaintenanceBookingWalk](#maintenancebookingwalk), [MaintenancePhoneWalk](#maintenancephonewalk), [ResourceBookingPolicy](#resourcebookingpolicy), [MaintenanceScheduling](#maintenancescheduling) |
| MNT-06 | [MaintenanceCostWalk](#maintenancecostwalk), [MaintenanceCosts](#maintenancecosts) |
| MNT-07 | [MaintenanceOutageWalk](#maintenanceoutagewalk), [MaintenanceOutages](#maintenanceoutages) |
| MNT-08 | [MaintenancePartsWalk](#maintenancepartswalk), [MaintenanceMaterials](#maintenancematerials), [MaintenanceExpenseRouting](#maintenanceexpenserouting) |
| MNT-09 | [MaintenanceCustomerRepairWalk](#maintenancecustomerrepairwalk), [MaintenanceWorkOrders](#maintenanceworkorders) |
| MNT-S | [RecordFiles](#recordfiles), [MaintenanceCorrectiveWalk](#maintenancecorrectivewalk), [MaintenanceRecordAccess](#maintenancerecordaccess), [RecordMap](#recordmap) |

## LocationRecordShares

- Passed · Regression (server/service or render) · the assigned technician shares until no later than the planned end; the link is mailed only by send, with the share's own secret, once
- Passed · Regression (server/service or render) · another technician, another organization's assigned technician, no customer, an overdue work order and a delivery are refused
- Passed · Regression (server/service or render) · the work order's completion stops its share: the guest page refuses the link, and the mail kept for the queue no longer holds the secret
- Passed · Regression (server/service or render) · a cancellation stops the work order's share too
- Passed · Regression (server/service or render) · the guest link alone taken out blanks its mail, the share going on; an omitted end is within max-share-hours

## MaintenanceBookingWalk

- Passed · Named browser scenarios C · two people ask for Room 101 at overlapping times: the first waits for approval, the second is answered the conflict
- Passed · Named browser scenarios C · the resource approver approves it from Commons' approvals inbox on a phone, and its organizer is told
- Passed · Named browser scenarios C · the organizer moves the approved meeting and it waits for approval again; the approver approves the new time
- Passed · Named browser scenarios C · the approver's resource calendar shows the room booked and the demo blackout blocked, with nothing to drag

## MaintenanceChecklistWalk

- Passed · Named browser scenarios C · the planner makes the compressor's service from the AC-200 procedure; the supervisor approves it
- Passed · Named browser scenarios C · the technician works the checklist on a phone: the group's steps, the oil change once Prepare is done, the filter
- Passed · Named browser scenarios C · the pressure reading fails; a recheck with a photo fails again, and both stay on the step
- Passed · Named browser scenarios C · the supervisor amends the filter step to need a photo; it reopens and the technician answers it again
- Passed · Named browser scenarios C · the supervisor waives the pressure step with a reason, completes and closes the work; the checks, the waiver and the printed checklist stay

## MaintenanceCorrectiveWalk

- Passed · Named browser scenarios D · a planner creates corrective work on the compressor and on a room with no equipment, and assigns the technician
- Passed · Named browser scenarios D · Manufacturing's equipment page shows the compressor available while its work order is only planned
- Passed · Named browser scenarios D · the technician starts the compressor's work on a phone, records time, and Today lists it with no Mark done
- Passed · Named browser scenarios D · the technician completes the work with an explicit finish and the supervisor closes it
- Passed · Named browser scenarios D · offboarding the technician in Admin lists their open work orders under Maintenance for reassignment

## MaintenanceCostWalk

- Passed · Named server screen transitions · a belt is issued to the repair, the technician's two hours are approved and the rewind is accepted
- Passed · Named server screen transitions · maint.cost reads the repair's parts, labor and outside service with their sources, never a person's rate
- Passed · Named server screen transitions · the planner's WorkOrderDetail has no Costs tab, and the tab and the report are refused to them
- Passed · Named server screen transitions · the support project's money shows the repair as a project cost

## MaintenanceCosts

- Passed · Regression (server/service or render) · labor is approved hours at the class's costing rate, the root's and the step's once; hours with no rate and unapproved hours are apart
- Passed · Regression (server/service or render) · parts are issued less returned at cost; an accepted and billed service counts once, from its bill, in its own currency; a planner is answered no amount
- Passed · Regression (server/service or render) · planned work over the cost threshold or with an unpriced part waits for a supervisor; under both thresholds it is approved; the policy's save keeps the threshold
- Passed · Regression (server/service or render) · the cost reader's Costs tab prices the belt's approved hours at the class's costing rate, and shows its estimate
- Passed · Regression (server/service or render) · the cost report shows the scope's costs by currency with the hours apart and the rewind pending; its CSV and print carry the same
- Passed · Regression (server/service or render) · a repair charged to a project shows in the project's money as a cost (Projects' owner contract)

## MaintenanceCustomerRepairWalk

- Passed · Named server screen transitions · the agent records the customer's consent and adds the repair: it is a work order the technician sees as a customer repair
- Passed · Named server screen transitions · the technician starts it, issues a gasket and completes it; the agent is told and the case stays open
- Passed · Named server screen transitions · the technician stores the intervention report; the agent sends it to the customer and closes the case herself

## MaintenanceExpenseRouting

- Passed · Regression (server/service or render) · a part issued to a work order posts to the mapped expense with its facility, cost centre and project, not WIP
- Passed · Regression (server/service or render) · an ordinary work effort of the same owner still posts to WIP
- Passed · Regression (server/service or render) · a supplies part issued to a work order posts to the mapped expense, not as a fixed asset; elsewhere as before
- Passed · Regression (server/service or render) · a receipt to managed work that names no issuance yet is credited to the mapped expense, never WIP
- Passed · Regression (server/service or render) · with no mapping the issue is refused by name; an issue that reaches posting goes to the error journal and does not post
- Passed · Regression (server/service or render) · a return credits the issuance's expense with the same dimensions at the original cost, posted once
- Passed · Regression (server/service or render) · Posting defaults maps maintenance expense by kind and facility; a row is ended, not rewritten, and never before now

## MaintenanceGeneration

- Passed · Regression (server/service or render) · the job and a planner make one occurrence and one ad hoc work order of an obligation; the key is unique and a retry answers the first
- Passed · Regression (server/service or render) · one failing plan in a batch is named and the others generated; a retired procedure blocks its plan
- Passed · Regression (server/service or render) · a cancelled order counts as no completion: the obligation is open again and its work made again
- Passed · Regression (server/service or render) · missed due dates are coalesced into one catch-up; its completion counts for each, late, and the plan moves on
- Passed · Regression (server/service or render) · a reopened order makes no second next order and its completion counts once
- Passed · Regression (server/service or render) · a meter plan's work completes with its reading, the new baseline; a stale meter is blocked until a reading
- Passed · Regression (server/service or render) · a skip and a correction keep their reasons; a reader and another organization may not generate
- Passed · Regression (server/service or render) · a person who runs the generation job generates in their own scope, never the job's
- Passed · Regression (server/service or render) · a change of a calendar plan's interval leaves the earlier obligations under their own term
- Passed · Regression (server/service or render) · a plan's work reminds its assignee of its due date; taken off it, they have none

## MaintenanceIntake

- Passed · Regression (server/service or render) · a requester reports a problem with one target and reads only their own requests, a safe summary
- Passed · Regression (server/service or render) · two targets are refused, in the report and in link#RequestRecord
- Passed · Regression (server/service or render) · triage creates one work order: triage twice links one order, and a second report of the fault joins it
- Passed · Regression (server/service or render) · a rejected report keeps its reason
- Passed · Regression (server/service or render) · a reported problem is its reporter's, its people's and Maintenance's, not every member's of its organization
- Passed · Regression (server/service or render) · a mail to the team's plus-tag address makes one request, the sender its reporter, an unknown asset left for triage
- Passed · Regression (server/service or render) · request#ProductionMaintenance twice makes one root under the organization's policy, its request linked
- Passed · Regression (server/service or render) · the triage notice goes to the organization's planners by the target's name; a work order's completion moves no request

## MaintenanceIntakeWalk

- Passed · Named server screen transitions · the requester reports the compressor's oil leak from Commons with a photo and follows it there
- Passed · Named server screen transitions · the planner creates the work order; a second report of the same fault is added to it at triage
- Passed · Named server screen transitions · an operator's equipment fault stop in Manufacturing appears in Retail's Requests and is made one work order
- Passed · Named server screen transitions · the requester follows the work order's state in Commons and never sees its time

## MaintenanceMaterials

- Passed · Regression (server/service or render) · a planner plans the model's suggested part, changes a line and plans supplies; a technician's plan is refused
- Passed · Regression (server/service or render) · an assigned technician without the stock permission is refused; one with it issues twice, each a new issuance, and supplies
- Passed · Regression (server/service or render) · a return above what is left of an issuance is refused; a partial one is a receipt at the original cost naming it

## MaintenanceOutageWalk

- Passed · Named server screen transitions · an equipment-fault stop in Manufacturing shows once in Downtime with its production context
- Passed · Named server screen transitions · the work order takes the compressor out of service at Start, linking the open outage, and completes with it still down and a follow-up
- Passed · Named server screen transitions · ending the production stop restores nothing; a Restore without a reason names the open follow-up
- Passed · Named server screen transitions · the supervisor restores the compressor from Downtime with the follow-up open; Manufacturing shows it available

## MaintenanceOutages

- Passed · Regression (server/service or render) · an equipment-fault stop records the press's one outage; a second fault Maintenance records links it
- Passed · Regression (server/service or render) · a technician records an outage only from work assigned to them; a reader of another organization is refused
- Passed · Regression (server/service or render) · closing the production stop restores nothing; end# restores the press with its disposition
- Passed · Regression (server/service or render) · a correction keeps the original interval; the row in force is the one counted and linked
- Passed · Regression (server/service or render) · no work order ends another's outage; restoring with a follow-up open lists it, needs a reason and leaves it open

## MaintenancePartsWalk

- Passed · Named server screen transitions · the planner creates the compressor's work order, charges it to Services and adds the suggested parts
- Passed · Named server screen transitions · the technician with the stock grant issues two filters and returns one; the work order shows one used
- Passed · Named server screen transitions · Accounting's journal shows the issue as maintenance expense with the facility and cost centre, the return the same way
- Passed · Named server screen transitions · with the mapping ended in Posting defaults the next issue stops with the named exception; a new mapping lets it go

## MaintenancePhoneWalk

- Passed · Named browser scenarios D · the technician's work order and its Procedure, Time and Parts tabs fit a phone, with its status and actions
- Passed · Named browser scenarios D · a requester reports a problem from Commons' Report a problem on a phone
- Passed · Named browser scenarios D · the resource administrator records a reading of the van's odometer on a phone
- Passed · Named browser scenarios D · the resource approver approves a booking of Room 101 from BookingRequests on a phone

## MaintenancePlans

- Passed · Regression (server/service or render) · Plans lists the planner's plans with their due; PlanDetail explains the compressor's next threshold over the model default
- Passed · Regression (server/service or render) · the plan choices offer the model's defaults and counting meters and the holiday calendars, each with a selected value
- Passed · Regression (server/service or render) · Due maintenance offers November's filter change; the plan's history, its work, PM compliance and the job's state read as kept (P14)

## MaintenancePlansWalk

- Passed · Named server screen transitions · the planner finds the three draft plans and activates each from PlanDetail; a reader may not activate one
- Passed · Named server screen transitions · DueExplanation names the compressor's last reading, increment and next threshold, and the stale counter's age
- Passed · Named server screen transitions · a change of the room plan's interval needs a reason, starts the next term and keeps the earlier one
- Passed · Named server screen transitions · a new plan for the van names a procedure that does not apply and is refused activation; with no procedure it is activated

## MaintenancePreventiveWalk

- Passed · Named server screen transitions · the planner generates this month's work: the filter change is made, the stale meter blocked with a request for a reading
- Passed · Named server screen transitions · two missed months of a room plan are coalesced into one catch-up; its completion leaves both obligations late

## MaintenanceRecordAccess

- Passed · Regression (server/service or render) · an equipment write is the resource administrator's: the planner is refused, and Retail's forklift is refused to both
- Passed · Regression (server/service or render) · a work order is read by a work reader of its organization and the technician assigned to it, not a resource administrator, another technician or Retail (P3)
- Passed · Regression (server/service or render) · a maintenance request is a planner's of its organization, not a technician's or Retail's; a requester reports in Commons only (P4)
- Passed · Regression (server/service or render) · a procedure is read by a reader of its organization's procedures, not a resource administrator, a technician with no work of it or Retail; it is changed by an author only (P6)
- Passed · Regression (server/service or render) · recording and restoring an outage is the supervisor's: the planner is refused, and Retail's forklift is refused to both
- Passed · Regression (server/service or render) · issuing a part is the assigned technician's with the stock grant: one without it is refused, and another owner's stock is
- Passed · Regression (server/service or render) · a preventive plan is read by a maintenance reader of its organization, not a resource administrator, a technician or Retail; it is made by a planner only (P13)
- Passed · Regression (server/service or render) · a booking policy and a blackout are the resource administrator's: the planner is refused, and Retail's facility is refused to both
- Passed · Regression (server/service or render) · a plan's work is generated by a planner of its organization, not a reader or Retail; PM compliance is a reader's of their organizations (P14)
- Passed · Regression (server/service or render) · booking requests are their approver's: a planner is refused the list and the decision, and a room the approver does not approve is refused
- Passed · Regression (server/service or render) · a work order's checklist is read by its technician, not another or Retail's planner; a waiver is a supervisor's
- Passed · Regression (server/service or render) · a work order's purchases are its planner's: a resource administrator and Retail are refused; a technician asks for nothing and a planner links no unrequested line; the receiving supervisor opens no Warehouse
- Passed · Regression (server/service or render) · the stack providers answer a work order's card and a caller's work to its planner, not a resource administrator, Retail or a requester; Comms offers Report a problem to a reporter only
- Passed · Regression (server/service or render) · the equipment import is the resource administrator's: the planner reads it and runs none, Retail's planner gets no Services import; readiness is the administrator's
- Passed · Regression (server/service or render) · a customer repair's report is stored by its technician and sent by the claim's agent; the customer's unit is read through it (P12)
- Passed · Regression (server/service or render) · Report a problem from a chat message reads it under Comms' room check with the user's own filters: a room of Retail's record is refused, a public room's message filed
- Passed · Regression (server/service or render) · a work order's costs are the cost reader's: the planner and the supervisor are refused, Retail is refused, and only the cost reader has the tab and the report
- Passed · Regression (server/service or render) · work status and the reports catalogue are a reader's, not a technician's; Retail's planner gets no Services report (P17)

## MaintenanceRequests

- Passed · Regression (server/service or render) · Requests lists the planner's open maintenance requests, triaged and not, with the adoption queue
- Passed · Regression (server/service or render) · RequestDetail under Maintenance shows the planner the reported fault and its triage; Retail's planner is refused
- Passed · Regression (server/service or render) · the reporter follows a maintenance request in Commons: its work order's name and status, never its time, people or another report
- Passed · Regression (server/service or render) · Report a problem is in the requester's + menu and makes their request

## MaintenanceScheduling

- Passed · Regression (server/service or render) · Resources, a resource's policy and Blackouts render for the resource administrator with the demo's rooms and blackout
- Passed · Regression (server/service or render) · EquipmentDetail's Schedule and FacilityDetail's Schedules show a resource's policy and availability under Maintenance
- Passed · Regression (server/service or render) · BookingRequests renders for Room 101's approver with the shift handover waiting; the calendar's terminal twin lists its day
- Passed · Regression (server/service or render) · a ResourceBooking card in Commons' inbox opens BookingRequests; a card that is no approval opens its record as before
- Passed · Regression (server/service or render) · Admin's lifecycle participant lists the rooms a leaver approves; the resource administrator hands them over

## MaintenanceShareLocation

- Passed · Regression (server/service or render) · the repair's assigned technician shares their location with its customer; another organization's technician is refused
- Passed · Regression (server/service or render) · the link is mailed by sendLink once the technician confirmed, and a share stopped instead (Not now) sends nothing

## MaintenanceWorkOrders

- Passed · Regression (server/service or render) · a planner's corrective order is approved on create; planned work over the threshold waits for a supervisor
- Passed · Regression (server/service or render) · a retried create answers the first root; changed input under the key, a stale write and another organization's work are refused
- Passed · Regression (server/service or render) · Start is refused to an unassigned technician; assigned, they start it and record their own time on it in progress
- Passed · Regression (server/service or render) · Complete is refused with a running timer and writes the entered finish; a supervisor closes the work
- Passed · Regression (server/service or render) · Cancel keeps the work's time and files; a planner may not cancel started work, a supervisor may with a reason
- Passed · Regression (server/service or render) · approved work is held by a supervisor with a reason and resumes where it was; a planner may not hold it; planned work is a planner's or a supervisor's to hold
- Passed · Regression (server/service or render) · an AssetMaintenance has one work order: adoption makes it once, and closed history or one linked to other work is refused
- Passed · Regression (server/service or render) · WorkOrderDetail shows the technician their assigned work order and their own time, not the team's total
- Passed · Regression (server/service or render) · WorkOrders lists the planner's open work with its saved finds; Retail's planner and an unassigned technician find none of it
- Passed · Regression (server/service or render) · Commons treats a work order as no task: its task check and Today's Mark done refuse it, and Maintenance's Today lists it
- Passed · Regression (server/service or render) · Admin's offboarding lists a technician's open work orders under Maintenance's participant and not under Projects', naming who moves them for an identity operator
- Passed · Regression (server/service or render) · Manufacturing's equipment read counts work in process as in maintenance, not a planned work order
- Passed · Regression (server/service or render) · the equipment's Maintenance tab, the facility's Work orders tab, the work order's History and the Work policy each show their records
- Passed · Regression (server/service or render) · Assign and schedule ranks the team's technicians for the work's window: one on leave that week below the free ones

## MaintenanceWorkOrdersWalk

- Passed · Regression browser · a planner creates and assigns a work order, the technician starts it, records time and completes it, the supervisor closes it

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

## ResourceBookingPolicy

- Passed · Regression (server/service or render) · the managed room's policy: a holder of the edit permission sets it, another user cannot, and it reads back in words
- Passed · Regression (server/service or render) · adjacent bookings of the managed room are accepted; one longer than two hours or past the horizon is refused
- Passed · Regression (server/service or render) · a hidden event is Busy with no title; allowConflicts alone books nothing over it, the override with a reason does
- Passed · Regression (server/service or render) · a booking over an outage is refused with allowConflicts and says only that the compressor is out of service
- Passed · Regression (server/service or render) · approval required with no approver blocks; an approver added makes it requested, and ending them with it waiting needs another
- Passed · Regression (server/service or render) · an unmanaged room behaves as before: its approver's fallback, a conflict refused and allowConflicts booking it
- Passed · Regression (server/service or render) · a blackout of the building flags the approved booking of its room, cancels nothing and refuses a booking under it
- Passed · Regression (server/service or render) · Manufacturing's offline time is a planned block written by record#; a supervisor corrects it and the withdraw ends the row in force
