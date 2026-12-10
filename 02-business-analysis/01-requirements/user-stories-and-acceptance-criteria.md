# User Stories and Acceptance Criteria

> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.


Stories follow *As a / I want / so that*. Acceptance criteria use Given/When/Then so they translate directly into UAT scripts. Estimates are relative story points. Definition of ready: story has acceptance criteria, linked requirement and an agreed priority. Definition of done: criteria demonstrated in UAT, no open high-severity defects.

| Story | Role | Priority | Points | Requirements | Test cases |
|---|---|---|---|---|---|
| US-01 | Hiring Manager | Must | 5 | FR-01 | TC-001, TC-002 |
| US-02 | Approver | Must | 5 | FR-02, FR-03 | TC-003, TC-004, TC-005, TC-006, TC-007, TC-008, TC-009 |
| US-03 | Approver | Should | 3 | FR-04 | TC-010 |
| US-04 | HR Coordinator | Must | 8 | FR-05, FR-06 | TC-011, TC-012, TC-013, TC-014, TC-040 |
| US-05 | HR Coordinator | Must | 8 | FR-07, FR-08 | TC-015, TC-016, TC-017, TC-018, TC-019, TC-020 |
| US-06 | HR Specialist | Must | 5 | FR-09 | TC-021, TC-022 |
| US-07 | HR Specialist | Must | 3 | FR-10 | TC-023 |
| US-08 | Hiring Manager | Must | 5 | FR-11, FR-12 | TC-024, TC-025, TC-026 |
| US-09 | Auditor | Must | 5 | FR-13, FR-14 | TC-027, TC-028, TC-029 |
| US-10 | HR Operations Lead | Must | 8 | FR-15, FR-16 | TC-030, TC-031 |
| US-11 | HR Coordinator | Must | 5 | FR-17 | TC-032 |
| US-12 | HR Coordinator | Must | 5 | FR-18 | TC-033 |
| US-13 | Queue Owner | Should | 3 | FR-19 | TC-034, TC-035 |
| US-14 | HR Operations Lead | Should | 3 | FR-20 | TC-036 |
| US-15 | New Hire | Should | 5 | FR-21, FR-22 | TC-037 |
| US-16 | Platform Administrator | Must | 5 | FR-23 | TC-038 |
| US-17 | Any user | Could | 2 | FR-24 | TC-039 |
| US-18 | Hiring Manager | Should | 3 | FR-02, FR-15 | TC-041 |

## US-01: Create a job requisition in a single form

**As a** Hiring Manager  
**I want** create a job requisition in a single form  
**So that** I do not have to chase HR with emails and paper

*Priority: Must · Points: 5 · Requirements: FR-01*

**AC1: Submit a complete requisition**
```gherkin
Given I am a Hiring Manager in the Finance department
When I complete all mandatory fields and submit
Then the requisition is created with status "Pending Approval"
And I receive a confirmation with the requisition ID
```

**AC2: Block an incomplete requisition**
```gherkin
Given I leave the budget code empty
When I submit the requisition
Then submission is blocked
And the budget code field shows "Required"
```

## US-02: Approve, reject or return a requisition with a comment

**As a** Approver  
**I want** approve, reject or return a requisition with a comment  
**So that** the requester knows exactly what to do next

*Priority: Must · Points: 5 · Requirements: FR-02, FR-03*

**AC1: Approve within authority**
```gherkin
Given a $40,000 requisition awaits my approval as Hiring Manager
When I select Approve
Then it moves to HR approval
And the action is logged with my name and timestamp
```

**AC2: Comment required on reject**
```gherkin
Given I select Reject
When I do not enter a comment
Then the action is blocked with the message "A comment is required"
```

**AC3: No self-approval**
```gherkin
Given I created a requisition
When the approval chain is built
Then I am not listed as an approver on it
```

## US-03: Delegate my approvals while I am away

**As a** Approver  
**I want** delegate my approvals while I am away  
**So that** requisitions do not stall during leave

*Priority: Should · Points: 3 · Requirements: FR-04*

**AC1: Delegate for a date range**
```gherkin
Given I am an approver
When I delegate to a colleague from 1 June to 14 June
Then new approval tasks in that range go to my delegate
And the delegation appears in the audit log
```

## US-04: Drop scanned batches into the intake folder and have them classified automatically

**As a** HR Coordinator  
**I want** drop scanned batches into the intake folder and have them classified automatically  
**So that** I stop sorting and renaming files by hand

*Priority: Must · Points: 8 · Requirements: FR-05, FR-06*

**AC1: Ingest and classify by barcode**
```gherkin
Given a scanned PDF with a valid cover-sheet barcode is placed in the intake folder
When the ingestion job runs
Then the document is classified with the barcode's document type
And it appears in the processing log
```

**AC2: Fallback to filename**
```gherkin
Given a PDF without a barcode but named E104233_OFFERACC_20260312_01.pdf
When the ingestion job runs
Then the document type is taken from the filename
```

**AC3: Email and web channels**
```gherkin
Given a document arrives by the intake mailbox or the web form
When ingestion runs
Then it follows the same validation as scanned documents
```

## US-05: Invalid documents to be stopped before they reach a queue

**As a** HR Coordinator  
**I want** invalid documents to be stopped before they reach a queue  
**So that** specialists only work with clean items

*Priority: Must · Points: 8 · Requirements: FR-07, FR-08*

**AC1: Unknown employee**
```gherkin
Given a document references employee ID E999999 that does not exist
When validation runs
Then the document is quarantined with reason "UNKNOWN_EMPLOYEE"
```

**AC2: Low-quality scan**
```gherkin
Given a scan below 300 DPI or a quality score under 70
When validation runs
Then the document is quarantined with reason "LOW_QUALITY"
```

**AC3: Possible duplicate**
```gherkin
Given a document with the same employee, type and date already exists
When validation runs
Then the new document is flagged "POSSIBLE_DUPLICATE" and the original is untouched
```

## US-06: See only the documents for my queue

**As a** HR Specialist  
**I want** see only the documents for my queue  
**So that** I can start work without triage

*Priority: Must · Points: 5 · Requirements: FR-09*

**AC1: Route by type and category**
```gherkin
Given a validated benefits-enrolment form for a full-time employee
When routing runs
Then the item appears in the Benefits queue
```

**AC2: Unmapped type**
```gherkin
Given a document type with no routing rule
When routing runs
Then the item goes to the Exception queue with reason "NO_ROUTING_RULE"
```

## US-07: Time-bound documents at the top of my queue

**As a** HR Specialist  
**I want** time-bound documents at the top of my queue  
**So that** offers and identity checks are never missed

*Priority: Must · Points: 3 · Requirements: FR-10*

**AC1: Priority flag**
```gherkin
Given an offer-acceptance document is routed
When I open my queue
Then it shows a Priority badge and sorts above standard items
```

## US-08: Restricted documents to stay hidden from me

**As a** Hiring Manager  
**I want** restricted documents to stay hidden from me  
**So that** candidate privacy is protected and the organisation stays compliant

*Priority: Must · Points: 5 · Requirements: FR-11, FR-12*

**AC1: Restricted type hidden**
```gherkin
Given I am a Hiring Manager
When I open a candidate record containing an identity-verification document
Then the document is not listed to me
```

**AC2: Sensitive fields masked**
```gherkin
Given I can see a candidate summary
When the record contains a government ID number
Then the number is masked
```

## US-09: A searchable audit trail of changes and document access

**As a** Auditor  
**I want** a searchable audit trail of changes and document access  
**So that** I can evidence compliance without asking IT for extracts

*Priority: Must · Points: 5 · Requirements: FR-13, FR-14*

**AC1: Trace a requisition**
```gherkin
Given a requisition has been approved
When I search the audit log by requisition ID
Then I see each state change with user, timestamp, previous and new value
```

**AC2: Trace document views**
```gherkin
Given a restricted document was opened
When I search the audit log by document ID
Then the viewer and time are listed
```

## US-10: Dashboards of cycle time, queue ageing and first-pass yield

**As a** HR Operations Lead  
**I want** dashboards of cycle time, queue ageing and first-pass yield  
**So that** I can manage by facts and show progress to leadership

*Priority: Must · Points: 8 · Requirements: FR-15, FR-16*

**AC1: Cycle time view**
```gherkin
Given requisitions have been approved over several months
When I open the requisition dashboard
Then I see average approval days by month and department
```

**AC2: Ageing view**
```gherkin
Given items are waiting in queues
When I open the processing dashboard
Then I see counts of open items by queue and age band (0-1, 2-3, 4+ days)
```

## US-11: An exception queue with reasons and owners

**As a** HR Coordinator  
**I want** an exception queue with reasons and owners  
**So that** nothing is lost between teams

*Priority: Must · Points: 5 · Requirements: FR-17*

**AC1: Work the exception list**
```gherkin
Given quarantined items exist
When I open the Exception queue
Then each item shows reason code, age and assigned owner
And I can assign an unowned item to myself
```

## US-12: To resubmit a corrected document against the original item

**As a** HR Coordinator  
**I want** to resubmit a corrected document against the original item  
**So that** rework keeps its history

*Priority: Must · Points: 5 · Requirements: FR-18*

**AC1: Resubmit and revalidate**
```gherkin
Given an item was quarantined as LOW_QUALITY
When I upload a corrected scan against it
Then validation re-runs
And on success the item is routed and the exception is closed
```

## US-13: A reminder before an SLA breach

**As a** Queue Owner  
**I want** a reminder before an SLA breach  
**So that** I can act before the target is missed

*Priority: Should · Points: 3 · Requirements: FR-19*

**AC1: Reminder then escalation**
```gherkin
Given an item has 24 hours left on its SLA
When the reminder job runs
Then I receive a reminder
And on breach my manager is notified
```

## US-14: Retention classes applied automatically

**As a** HR Operations Lead  
**I want** retention classes applied automatically  
**So that** disposition reviews are driven by data, not memory

*Priority: Should · Points: 3 · Requirements: FR-20*

**AC1: Tag on classification**
```gherkin
Given a document is classified as a type with retention class R7
When classification completes
Then the retention class and disposition date are stored on the item
```

## US-15: To see what I still need to complete after accepting my offer

**As a** New Hire  
**I want** to see what I still need to complete after accepting my offer  
**So that** I arrive on day one with everything done

*Priority: Should · Points: 5 · Requirements: FR-21, FR-22*

**AC1: Checklist on acceptance**
```gherkin
Given my offer acceptance is recorded
When the workflow runs
Then an onboarding checklist for my employee category is created
And I can see open and completed tasks
```

## US-16: To maintain routing rules and reference data in a console

**As a** Platform Administrator  
**I want** to maintain routing rules and reference data in a console  
**So that** changes do not need a developer

*Priority: Must · Points: 5 · Requirements: FR-23*

**AC1: Second-admin approval**
```gherkin
Given I change a routing rule in production
When I save the change
Then it stays pending until a second administrator approves it
And both actions are logged
```

## US-17: A help link on each screen

**As a** Any user  
**I want** a help link on each screen  
**So that** I find the right guide without asking for support

*Priority: Could · Points: 2 · Requirements: FR-24*

**AC1: Contextual link**
```gherkin
Given I am on the requisition form
When I select Help
Then the requisition quick-reference guide opens
```

## US-18: To see where my requisition is in the approval chain

**As a** Hiring Manager  
**I want** to see where my requisition is in the approval chain  
**So that** I can follow up with the right person

*Priority: Should · Points: 3 · Requirements: FR-02, FR-15*

**AC1: Live status**
```gherkin
Given my requisition is pending Department Head approval
When I open it
Then I see completed steps, the current approver and elapsed days
```

---
*Backlog total: 18 stories, 86 points.*
