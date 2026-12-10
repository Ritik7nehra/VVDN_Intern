"""
Single source of truth for the sample case study ("Project Meridian").

Every requirement, rule, story, test case, gap and role defined here is used to
generate the CSV / Markdown artifacts, so IDs and traceability stay consistent.
All content is illustrative and fictional (Northfield Regional Authority).
"""

# --------------------------------------------------------------------------- #
# Business requirements
# --------------------------------------------------------------------------- #
BR = [
    # id, title, statement, priority, primary stakeholder
    ("BR-01", "Digital requisition and approval",
     "Hiring managers can raise a job requisition in one system and route it for approval without email or paper.",
     "Must", "Hiring Managers, HR"),
    ("BR-02", "Unified document intake",
     "Paper (scanned) and digital HR documents enter through one intake and are classified automatically.",
     "Must", "HR Coordinators"),
    ("BR-03", "Mandatory validated metadata",
     "Every document carries validated metadata (employee ID, document type, received date, requisition ID where relevant).",
     "Must", "HR, Records"),
    ("BR-04", "Rule-based routing",
     "Validated documents reach the correct HR work queue by document type and employee category with no manual triage.",
     "Must", "HR Specialists"),
    ("BR-05", "Role-based access and data protection",
     "Access follows least privilege; restricted document types and sensitive fields are visible only to authorised roles.",
     "Must", "HR Leadership, Security"),
    ("BR-06", "Complete audit trail",
     "Approvals, record changes and document access are logged and cannot be altered by end users.",
     "Must", "Auditors, HR Leadership"),
    ("BR-07", "Operational visibility",
     "Leaders and queue owners see cycle time, queue ageing, SLA compliance and quality in near real time.",
     "Must", "HR Operations Lead, Portfolio Manager"),
    ("BR-08", "Exception handling and rework",
     "Poor-quality scans and metadata failures are quarantined with a reason code, an owner and a rework path.",
     "Must", "HR Coordinators"),
    ("BR-09", "Notifications and SLA reminders",
     "Approvers and queue owners are reminded before an SLA is breached and escalated after.",
     "Should", "Hiring Managers, Approvers"),
    ("BR-10", "Records retention compliance",
     "Retention class is assigned at intake and items due for disposition are flagged for review.",
     "Should", "Records, Legal"),
    ("BR-11", "Onboarding visibility for new hires",
     "New hires see the tasks and documents still outstanding after offer acceptance.",
     "Should", "New Hires, HR"),
    ("BR-12", "Supportability and handover",
     "The solution ships with training, in-app help and an administrator runbook so operations can run it independently.",
     "Must", "HR, IT Support"),
]

# --------------------------------------------------------------------------- #
# Functional requirements
# --------------------------------------------------------------------------- #
FR = [
    # id, br, title, description, moscow
    ("FR-01", "BR-01", "Requisition form",
     "System provides a requisition form with mandatory fields: position title, department, budget code, headcount, justification.", "Must"),
    ("FR-02", "BR-01", "Threshold-based approval chain",
     "System builds the approval chain from the requisition budget according to BRL-01 and shows live status to the requester.", "Must"),
    ("FR-03", "BR-01", "Approve / reject / request changes",
     "Approvers can approve, reject or return a requisition for changes; a comment is mandatory on reject and return.", "Must"),
    ("FR-04", "BR-01", "Approval delegation",
     "An approver can delegate approvals to a named delegate for a date range; delegation is logged.", "Should"),
    ("FR-05", "BR-02", "Multi-channel intake",
     "System ingests documents from the scanner drop-folder, a monitored intake mailbox and a web upload form.", "Must"),
    ("FR-06", "BR-02", "Automatic classification",
     "System classifies each document by cover-sheet barcode, falling back to the filename convention in BRL-07.", "Must"),
    ("FR-07", "BR-03", "Metadata validation",
     "System validates metadata against reference data (employee exists, document type in controlled list, date valid).", "Must"),
    ("FR-08", "BR-03", "Quarantine on validation failure",
     "Documents failing validation are quarantined and never reach a work queue; the failure reason is recorded.", "Must"),
    ("FR-09", "BR-04", "Queue routing",
     "System routes validated documents to the HR queue defined by the routing table (document type x employee category).", "Must"),
    ("FR-10", "BR-04", "Priority routing",
     "Time-bound documents (offer acceptance, identity verification) are flagged priority and sorted to the top of the queue.", "Must"),
    ("FR-11", "BR-05", "Role-based permissions",
     "System enforces the roles-and-permissions matrix for every object and action.", "Must"),
    ("FR-12", "BR-05", "Sensitive field masking",
     "Government ID numbers and date of birth are masked for roles without restricted-document access.", "Must"),
    ("FR-13", "BR-06", "State-change logging",
     "System logs every state change with user, timestamp, previous and new value.", "Must"),
    ("FR-14", "BR-06", "Document access logging",
     "System logs every view and download of a document, including restricted documents.", "Must"),
    ("FR-15", "BR-07", "Requisition performance dashboard",
     "Dashboard shows approval cycle time, SLA compliance and volume by department and month.", "Must"),
    ("FR-16", "BR-07", "Document processing dashboard",
     "Dashboard shows queue ageing, first-pass yield, exception reasons and scan quality by channel.", "Must"),
    ("FR-17", "BR-08", "Exception queue",
     "System lists quarantined items with reason code, age and owner, and supports assignment.", "Must"),
    ("FR-18", "BR-08", "Rework loop",
     "A corrected document can be resubmitted against the original item and is re-validated automatically.", "Must"),
    ("FR-19", "BR-09", "SLA reminders and escalation",
     "System reminds the owner 24 hours before SLA breach and escalates to the owner's manager on breach.", "Should"),
    ("FR-20", "BR-10", "Retention tagging",
     "System assigns a retention class at classification and flags items due for disposition review.", "Should"),
    ("FR-21", "BR-11", "Onboarding checklist generation",
     "On offer acceptance the system generates the onboarding checklist for the employee category.", "Should"),
    ("FR-22", "BR-11", "New-hire status view",
     "New hires see outstanding tasks and received documents; restricted details are not shown.", "Should"),
    ("FR-23", "BR-12", "Administrator configuration console",
     "Administrators maintain routing rules and reference data in a console with a change log and second-admin approval in production.", "Must"),
    ("FR-24", "BR-12", "Contextual help",
     "Each screen links to the relevant quick-reference guide.", "Could"),
]

NFR = [
    ("NFR-01", "Availability", "Service available 99.5% during business hours (07:00-19:00 local), excluding planned maintenance."),
    ("NFR-02", "Performance", "95th-percentile page response under 3 seconds with 100 concurrent users."),
    ("NFR-03", "Throughput", "Intake pipeline processes at least 500 documents per hour."),
    ("NFR-04", "Accessibility", "User interfaces conform to WCAG 2.1 level AA."),
    ("NFR-05", "Security", "Data is encrypted in transit and at rest; no shared accounts."),
    ("NFR-06", "Identity", "Single sign-on with the organisation's identity provider."),
    ("NFR-07", "Auditability", "Audit logs retained per organisational retention policy and exportable to CSV."),
    ("NFR-08", "Compatibility", "Supports the two latest versions of the major desktop browsers and current mobile browsers."),
]

# --------------------------------------------------------------------------- #
# Business rules
# --------------------------------------------------------------------------- #
BRL = [
    # id, category, rule, linked FRs
    ("BRL-01", "Approval", "Requisitions up to $50,000 annual budget need Hiring Manager + HR approval; above $50,000 and up to $150,000 add Department Head; above $150,000 add Finance Approver.", "FR-02"),
    ("BRL-02", "Approval", "A user cannot approve a requisition they created (segregation of duties).", "FR-02, FR-03"),
    ("BRL-03", "Approval", "An approval request unanswered for 2 business days escalates to the approver's delegate or manager.", "FR-19"),
    ("BRL-04", "Metadata", "Every document requires employee ID, document type and received date; pre-hire documents also require requisition ID.", "FR-07"),
    ("BRL-05", "Metadata", "Document type must come from the controlled document-type list.", "FR-07"),
    ("BRL-06", "Scan quality", "Scans must be at least 300 DPI, PDF or TIFF, no larger than 25 MB, and legible (quality score of 70 or above).", "FR-07, FR-08"),
    ("BRL-07", "Naming", "Filename convention: {EmployeeID}_{DocType}_{YYYYMMDD}_{Seq}.pdf  e.g. E104233_OFFERACC_20260312_01.pdf", "FR-06"),
    ("BRL-08", "Duplicates", "A document with the same employee, type and received date as an existing item is flagged as a possible duplicate, never overwritten.", "FR-07, FR-08"),
    ("BRL-09", "Access", "Restricted document types (identity verification, background check, medical) are visible only to HR Specialists and HR Operations Leads.", "FR-11, FR-12"),
    ("BRL-10", "Access", "Hiring Managers see only requisitions from their own department and the non-restricted documents of their candidates.", "FR-11"),
    ("BRL-11", "Exceptions", "Exception items are assigned within 1 business day and resolved within 3 business days.", "FR-17, FR-19"),
    ("BRL-12", "Priority", "Offer-acceptance and identity-verification documents are priority items with a 1 business day routing SLA.", "FR-10"),
    ("BRL-13", "Retention", "Retention class is set per document type; disposition requires HR Operations Lead approval.", "FR-20"),
    ("BRL-14", "Administration", "Production configuration changes are logged and require approval from a second administrator.", "FR-23"),
]

# --------------------------------------------------------------------------- #
# User stories (with Gherkin acceptance criteria)
# --------------------------------------------------------------------------- #
US = [
    {
        "id": "US-01", "role": "Hiring Manager", "frs": ["FR-01"], "points": 5, "priority": "Must",
        "want": "create a job requisition in a single form", "so": "I do not have to chase HR with emails and paper",
        "ac": [
            ("Submit a complete requisition", "Given I am a Hiring Manager in the Finance department\nWhen I complete all mandatory fields and submit\nThen the requisition is created with status \"Pending Approval\"\nAnd I receive a confirmation with the requisition ID"),
            ("Block an incomplete requisition", "Given I leave the budget code empty\nWhen I submit the requisition\nThen submission is blocked\nAnd the budget code field shows \"Required\""),
        ],
    },
    {
        "id": "US-02", "role": "Approver", "frs": ["FR-02", "FR-03"], "points": 5, "priority": "Must",
        "want": "approve, reject or return a requisition with a comment", "so": "the requester knows exactly what to do next",
        "ac": [
            ("Approve within authority", "Given a $40,000 requisition awaits my approval as Hiring Manager\nWhen I select Approve\nThen it moves to HR approval\nAnd the action is logged with my name and timestamp"),
            ("Comment required on reject", "Given I select Reject\nWhen I do not enter a comment\nThen the action is blocked with the message \"A comment is required\""),
            ("No self-approval", "Given I created a requisition\nWhen the approval chain is built\nThen I am not listed as an approver on it"),
        ],
    },
    {
        "id": "US-03", "role": "Approver", "frs": ["FR-04"], "points": 3, "priority": "Should",
        "want": "delegate my approvals while I am away", "so": "requisitions do not stall during leave",
        "ac": [
            ("Delegate for a date range", "Given I am an approver\nWhen I delegate to a colleague from 1 June to 14 June\nThen new approval tasks in that range go to my delegate\nAnd the delegation appears in the audit log"),
        ],
    },
    {
        "id": "US-04", "role": "HR Coordinator", "frs": ["FR-05", "FR-06"], "points": 8, "priority": "Must",
        "want": "drop scanned batches into the intake folder and have them classified automatically", "so": "I stop sorting and renaming files by hand",
        "ac": [
            ("Ingest and classify by barcode", "Given a scanned PDF with a valid cover-sheet barcode is placed in the intake folder\nWhen the ingestion job runs\nThen the document is classified with the barcode's document type\nAnd it appears in the processing log"),
            ("Fallback to filename", "Given a PDF without a barcode but named E104233_OFFERACC_20260312_01.pdf\nWhen the ingestion job runs\nThen the document type is taken from the filename"),
            ("Email and web channels", "Given a document arrives by the intake mailbox or the web form\nWhen ingestion runs\nThen it follows the same validation as scanned documents"),
        ],
    },
    {
        "id": "US-05", "role": "HR Coordinator", "frs": ["FR-07", "FR-08"], "points": 8, "priority": "Must",
        "want": "invalid documents to be stopped before they reach a queue", "so": "specialists only work with clean items",
        "ac": [
            ("Unknown employee", "Given a document references employee ID E999999 that does not exist\nWhen validation runs\nThen the document is quarantined with reason \"UNKNOWN_EMPLOYEE\""),
            ("Low-quality scan", "Given a scan below 300 DPI or a quality score under 70\nWhen validation runs\nThen the document is quarantined with reason \"LOW_QUALITY\""),
            ("Possible duplicate", "Given a document with the same employee, type and date already exists\nWhen validation runs\nThen the new document is flagged \"POSSIBLE_DUPLICATE\" and the original is untouched"),
        ],
    },
    {
        "id": "US-06", "role": "HR Specialist", "frs": ["FR-09"], "points": 5, "priority": "Must",
        "want": "see only the documents for my queue", "so": "I can start work without triage",
        "ac": [
            ("Route by type and category", "Given a validated benefits-enrolment form for a full-time employee\nWhen routing runs\nThen the item appears in the Benefits queue"),
            ("Unmapped type", "Given a document type with no routing rule\nWhen routing runs\nThen the item goes to the Exception queue with reason \"NO_ROUTING_RULE\""),
        ],
    },
    {
        "id": "US-07", "role": "HR Specialist", "frs": ["FR-10"], "points": 3, "priority": "Must",
        "want": "time-bound documents at the top of my queue", "so": "offers and identity checks are never missed",
        "ac": [
            ("Priority flag", "Given an offer-acceptance document is routed\nWhen I open my queue\nThen it shows a Priority badge and sorts above standard items"),
        ],
    },
    {
        "id": "US-08", "role": "Hiring Manager", "frs": ["FR-11", "FR-12"], "points": 5, "priority": "Must",
        "want": "restricted documents to stay hidden from me", "so": "candidate privacy is protected and the organisation stays compliant",
        "ac": [
            ("Restricted type hidden", "Given I am a Hiring Manager\nWhen I open a candidate record containing an identity-verification document\nThen the document is not listed to me"),
            ("Sensitive fields masked", "Given I can see a candidate summary\nWhen the record contains a government ID number\nThen the number is masked"),
        ],
    },
    {
        "id": "US-09", "role": "Auditor", "frs": ["FR-13", "FR-14"], "points": 5, "priority": "Must",
        "want": "a searchable audit trail of changes and document access", "so": "I can evidence compliance without asking IT for extracts",
        "ac": [
            ("Trace a requisition", "Given a requisition has been approved\nWhen I search the audit log by requisition ID\nThen I see each state change with user, timestamp, previous and new value"),
            ("Trace document views", "Given a restricted document was opened\nWhen I search the audit log by document ID\nThen the viewer and time are listed"),
        ],
    },
    {
        "id": "US-10", "role": "HR Operations Lead", "frs": ["FR-15", "FR-16"], "points": 8, "priority": "Must",
        "want": "dashboards of cycle time, queue ageing and first-pass yield", "so": "I can manage by facts and show progress to leadership",
        "ac": [
            ("Cycle time view", "Given requisitions have been approved over several months\nWhen I open the requisition dashboard\nThen I see average approval days by month and department"),
            ("Ageing view", "Given items are waiting in queues\nWhen I open the processing dashboard\nThen I see counts of open items by queue and age band (0-1, 2-3, 4+ days)"),
        ],
    },
    {
        "id": "US-11", "role": "HR Coordinator", "frs": ["FR-17"], "points": 5, "priority": "Must",
        "want": "an exception queue with reasons and owners", "so": "nothing is lost between teams",
        "ac": [
            ("Work the exception list", "Given quarantined items exist\nWhen I open the Exception queue\nThen each item shows reason code, age and assigned owner\nAnd I can assign an unowned item to myself"),
        ],
    },
    {
        "id": "US-12", "role": "HR Coordinator", "frs": ["FR-18"], "points": 5, "priority": "Must",
        "want": "to resubmit a corrected document against the original item", "so": "rework keeps its history",
        "ac": [
            ("Resubmit and revalidate", "Given an item was quarantined as LOW_QUALITY\nWhen I upload a corrected scan against it\nThen validation re-runs\nAnd on success the item is routed and the exception is closed"),
        ],
    },
    {
        "id": "US-13", "role": "Queue Owner", "frs": ["FR-19"], "points": 3, "priority": "Should",
        "want": "a reminder before an SLA breach", "so": "I can act before the target is missed",
        "ac": [
            ("Reminder then escalation", "Given an item has 24 hours left on its SLA\nWhen the reminder job runs\nThen I receive a reminder\nAnd on breach my manager is notified"),
        ],
    },
    {
        "id": "US-14", "role": "HR Operations Lead", "frs": ["FR-20"], "points": 3, "priority": "Should",
        "want": "retention classes applied automatically", "so": "disposition reviews are driven by data, not memory",
        "ac": [
            ("Tag on classification", "Given a document is classified as a type with retention class R7\nWhen classification completes\nThen the retention class and disposition date are stored on the item"),
        ],
    },
    {
        "id": "US-15", "role": "New Hire", "frs": ["FR-21", "FR-22"], "points": 5, "priority": "Should",
        "want": "to see what I still need to complete after accepting my offer", "so": "I arrive on day one with everything done",
        "ac": [
            ("Checklist on acceptance", "Given my offer acceptance is recorded\nWhen the workflow runs\nThen an onboarding checklist for my employee category is created\nAnd I can see open and completed tasks"),
        ],
    },
    {
        "id": "US-16", "role": "Platform Administrator", "frs": ["FR-23"], "points": 5, "priority": "Must",
        "want": "to maintain routing rules and reference data in a console", "so": "changes do not need a developer",
        "ac": [
            ("Second-admin approval", "Given I change a routing rule in production\nWhen I save the change\nThen it stays pending until a second administrator approves it\nAnd both actions are logged"),
        ],
    },
    {
        "id": "US-17", "role": "Any user", "frs": ["FR-24"], "points": 2, "priority": "Could",
        "want": "a help link on each screen", "so": "I find the right guide without asking for support",
        "ac": [
            ("Contextual link", "Given I am on the requisition form\nWhen I select Help\nThen the requisition quick-reference guide opens"),
        ],
    },
    {
        "id": "US-18", "role": "Hiring Manager", "frs": ["FR-02", "FR-15"], "points": 3, "priority": "Should",
        "want": "to see where my requisition is in the approval chain", "so": "I can follow up with the right person",
        "ac": [
            ("Live status", "Given my requisition is pending Department Head approval\nWhen I open it\nThen I see completed steps, the current approver and elapsed days"),
        ],
    },
]

# --------------------------------------------------------------------------- #
# Test cases
# --------------------------------------------------------------------------- #
# id, title, type, FRs, US, priority, preconditions, steps, expected
TC = [
    ("TC-001", "Create requisition with all mandatory fields", "Functional", "FR-01", "US-01", "High", "Logged in as Hiring Manager", "Open requisition form; complete all mandatory fields; Submit", "Requisition created, status Pending Approval, confirmation shows ID"),
    ("TC-002", "Block requisition with missing budget code", "Negative", "FR-01", "US-01", "High", "Logged in as Hiring Manager", "Leave budget code blank; Submit", "Submission blocked; field shows Required"),
    ("TC-003", "Approval chain for budget <= $50,000", "Functional", "FR-02", "US-02", "High", "Requisition of $40,000 submitted", "Open approval chain", "Chain = Hiring Manager, HR"),
    ("TC-004", "Approval chain for $50,001-$150,000", "Functional", "FR-02", "US-02", "High", "Requisition of $120,000 submitted", "Open approval chain", "Chain adds Department Head"),
    ("TC-005", "Approval chain for budget > $150,000", "Functional", "FR-02", "US-02", "High", "Requisition of $200,000 submitted", "Open approval chain", "Chain adds Finance Approver"),
    ("TC-006", "Approver approves requisition", "Functional", "FR-03", "US-02", "High", "Task awaiting approver", "Select Approve", "Moves to next step; action logged"),
    ("TC-007", "Reject requires comment", "Negative", "FR-03", "US-02", "High", "Task awaiting approver", "Select Reject; leave comment empty; confirm", "Blocked with 'A comment is required'"),
    ("TC-008", "Return for changes notifies requester", "Functional", "FR-03", "US-02", "Medium", "Task awaiting approver", "Select Return with comment", "Requester notified; status Returned"),
    ("TC-009", "Self-approval is prevented", "Security", "FR-02, FR-03", "US-02", "High", "User is both requester and in approver group", "Submit requisition; inspect chain", "Requester is not an approver on own requisition"),
    ("TC-010", "Delegation routes new tasks", "Functional", "FR-04", "US-03", "Medium", "Delegation set for date range", "Submit requisition during range", "Task assigned to delegate; delegation logged"),
    ("TC-011", "Ingest scan by cover-sheet barcode", "Functional", "FR-05, FR-06", "US-04", "High", "Valid scanned PDF with barcode", "Place file in intake folder; run job", "Classified with barcode doc type; log entry created"),
    ("TC-012", "Ingest scan by filename fallback", "Functional", "FR-06", "US-04", "High", "PDF without barcode, valid filename", "Place file; run job", "Doc type taken from filename"),
    ("TC-013", "Ingest from intake mailbox", "Functional", "FR-05", "US-04", "Medium", "Email with PDF attachment", "Send to intake mailbox; run job", "Document ingested and validated"),
    ("TC-014", "Ingest from web upload", "Functional", "FR-05", "US-04", "Medium", "Logged-in user", "Upload PDF via web form", "Document ingested and validated"),
    ("TC-015", "Quarantine unknown employee", "Negative", "FR-07, FR-08", "US-05", "High", "Document references E999999", "Run ingestion", "Quarantined, reason UNKNOWN_EMPLOYEE"),
    ("TC-016", "Quarantine invalid document type", "Negative", "FR-07, FR-08", "US-05", "High", "Document type not in controlled list", "Run ingestion", "Quarantined, reason INVALID_DOCTYPE"),
    ("TC-017", "Quarantine low-DPI scan", "Negative", "FR-07, FR-08", "US-05", "High", "Scan at 150 DPI", "Run ingestion", "Quarantined, reason LOW_QUALITY"),
    ("TC-018", "Quarantine oversize file", "Negative", "FR-08", "US-05", "Medium", "File larger than 25 MB", "Run ingestion", "Quarantined, reason FILE_TOO_LARGE"),
    ("TC-019", "Flag possible duplicate", "Negative", "FR-07, FR-08", "US-05", "High", "Existing item with same employee/type/date", "Ingest second copy", "Flagged POSSIBLE_DUPLICATE; original unchanged"),
    ("TC-020", "Missing mandatory metadata", "Negative", "FR-07", "US-05", "High", "Document without received date", "Run ingestion", "Quarantined, reason MISSING_METADATA"),
    ("TC-021", "Route by type and category", "Functional", "FR-09", "US-06", "High", "Validated benefits form, full-time employee", "Run routing", "Item appears in Benefits queue"),
    ("TC-022", "Unmapped type goes to exceptions", "Negative", "FR-09", "US-06", "Medium", "Doc type without routing rule", "Run routing", "Item in Exception queue, NO_ROUTING_RULE"),
    ("TC-023", "Priority badge and sort", "Functional", "FR-10", "US-07", "High", "Offer-acceptance doc routed", "Open HR Specialist queue", "Priority badge; sorted above standard items"),
    ("TC-024", "Restricted document hidden from Hiring Manager", "Security", "FR-11", "US-08", "High", "Candidate has identity-verification doc", "Open candidate as Hiring Manager", "Restricted document not listed"),
    ("TC-025", "Government ID masked", "Security", "FR-12", "US-08", "High", "Record has government ID number", "View as Hiring Manager", "Number masked"),
    ("TC-026", "Hiring Manager sees only own department", "Security", "FR-11", "US-08", "High", "Requisitions exist in two departments", "Open requisition list as Hiring Manager", "Only own-department requisitions shown"),
    ("TC-027", "Audit log records state change", "Functional", "FR-13", "US-09", "High", "Requisition approved", "Search audit log by requisition ID", "Entries show user, timestamp, old and new value"),
    ("TC-028", "Audit log records restricted doc view", "Security", "FR-14", "US-09", "High", "HR Specialist opens restricted doc", "Search audit log by document ID", "View event with user and time"),
    ("TC-029", "Audit log cannot be edited", "Security", "FR-13", "US-09", "High", "Logged in as any non-admin and as admin", "Attempt to edit or delete a log row", "Action not available; no change possible"),
    ("TC-030", "Requisition dashboard figures", "Functional", "FR-15", "US-10", "High", "Test data with known cycle times", "Open requisition dashboard", "Average approval days match hand calculation"),
    ("TC-031", "Processing dashboard ageing bands", "Functional", "FR-16", "US-10", "High", "Test items of known ages", "Open processing dashboard", "Counts per queue and age band match test data"),
    ("TC-032", "Exception queue shows reason, age, owner", "Functional", "FR-17", "US-11", "High", "Quarantined items exist", "Open Exception queue", "Reason, age, owner columns populated"),
    ("TC-033", "Resubmit corrected scan", "Functional", "FR-18", "US-12", "High", "Item quarantined LOW_QUALITY", "Upload corrected scan against item", "Revalidated; routed; exception closed"),
    ("TC-034", "SLA reminder at 24 hours", "Functional", "FR-19", "US-13", "Medium", "Item with 24h left", "Run reminder job", "Owner receives reminder"),
    ("TC-035", "Escalation on SLA breach", "Functional", "FR-19", "US-13", "Medium", "Item past SLA", "Run escalation job", "Owner's manager notified"),
    ("TC-036", "Retention class assigned", "Functional", "FR-20", "US-14", "Medium", "Document of type with class R7", "Classify document", "Retention class and disposition date stored"),
    ("TC-037", "Onboarding checklist on acceptance", "Functional", "FR-21, FR-22", "US-15", "Medium", "Offer accepted", "Record acceptance; open new-hire view", "Checklist for employee category visible"),
    ("TC-038", "Second-admin approval for production change", "Security", "FR-23", "US-16", "High", "Admin edits routing rule in production", "Save change", "Pending until second admin approves; both logged"),
    ("TC-039", "Contextual help link", "Usability", "FR-24", "US-17", "Low", "On requisition form", "Select Help", "Requisition quick-reference opens"),
    ("TC-041", "Requester sees live approval status", "Functional", "FR-02", "US-18", "Medium", "Requisition pending Department Head approval", "Open requisition as requester", "Completed steps, current approver and elapsed days are shown"),
    ("TC-040", "Intake throughput of 500 documents/hour", "Performance", "FR-05", "US-04", "Medium", "500 test documents staged", "Drop batch; time to completion", "All processed within 60 minutes (NFR-03)"),
]

TC.sort(key=lambda t: t[0])

# --------------------------------------------------------------------------- #
# KPIs
# --------------------------------------------------------------------------- #
KPIS = [
    ("KPI-01", "Requisition approval cycle time", "Average calendar days from submission to final approval", "FR-02, FR-15", "BR-01, BR-07"),
    ("KPI-02", "First-pass yield", "Documents that pass validation without exception / documents received", "FR-07, FR-16", "BR-03, BR-07"),
    ("KPI-03", "Queue ageing", "Open items older than 2 days, by queue", "FR-09, FR-16", "BR-04, BR-07"),
    ("KPI-04", "Rework rate", "Documents resubmitted after exception / documents received", "FR-17, FR-18", "BR-08"),
    ("KPI-05", "SLA compliance", "Items routed within SLA / items routed", "FR-10, FR-19", "BR-04, BR-09"),
    ("KPI-06", "Time to route", "Average hours from receipt to routing into a queue", "FR-09", "BR-04"),
    ("KPI-07", "Scan quality pass rate", "Scans meeting BRL-06 / scans received", "FR-07", "BR-03"),
]

# --------------------------------------------------------------------------- #
# Gap analysis
# --------------------------------------------------------------------------- #
# id, category, area, current, target, impact(1-5), effort(1-5), risk, recommendation, BR
GAPS = [
    ("GAP-01", "Efficiency", "Requisitions", "Requisitions are raised on paper/Word forms and approved by email chains.", "Single digital requisition with automatic approval routing.", 5, 3, "Medium", "Implement requisition workflow with threshold-based approval chain (FR-01..FR-03).", "BR-01"),
    ("GAP-02", "Risk", "Audit", "No reliable record of who approved what and when; email is the evidence.", "Immutable audit log of state changes and document access.", 5, 2, "High", "Enable platform audit logging from day one (FR-13, FR-14).", "BR-06"),
    ("GAP-03", "Efficiency", "Intake", "Staff open, read and classify each scanned file manually.", "Barcode/filename classification at intake.", 5, 3, "Medium", "Cover-sheet barcodes plus filename fallback (FR-06).", "BR-02"),
    ("GAP-04", "Quality", "Metadata", "File names and metadata are inconsistent; the same document type has many labels.", "Controlled document-type list and naming convention (BRL-05, BRL-07).", 4, 2, "Medium", "Publish the naming standard; validate at intake (FR-07).", "BR-03"),
    ("GAP-05", "Efficiency", "Data entry", "Metadata is retyped from scans into a spreadsheet.", "Metadata captured from barcode/cover sheet and validated against reference data.", 4, 4, "Medium", "Phase 1 barcode capture; evaluate OCR in phase 2.", "BR-03"),
    ("GAP-06", "Risk", "Routing", "One coordinator knows where each document goes; no written routing rules.", "Documented routing table executed by the platform.", 5, 2, "High", "Define routing table with HR; configure rules (FR-09).", "BR-04"),
    ("GAP-07", "Risk", "Security", "Shared mailbox and network folder are open to the whole HR team, including restricted documents.", "Role-based access with restricted document types.", 5, 3, "High", "Roles-and-permissions matrix; masking (FR-11, FR-12).", "BR-05"),
    ("GAP-08", "Efficiency", "SLA", "No SLA targets or reminders; stalled approvals are found by complaint.", "SLA targets with reminders and escalation.", 4, 2, "Medium", "Configure reminders and escalation (FR-19).", "BR-09"),
    ("GAP-09", "Quality", "Scan quality", "Illegible or low-resolution scans are discovered when a specialist opens them.", "Quality gate at intake with a rework loop.", 4, 2, "Medium", "Validate DPI/size/quality; quarantine with reason (FR-08, FR-18).", "BR-08"),
    ("GAP-10", "Visibility", "Reporting", "Reports are hand-built from spreadsheets once a month.", "Self-service Power BI dashboards on live data.", 4, 3, "Medium", "Build requisition and processing dashboards (FR-15, FR-16).", "BR-07"),
    ("GAP-11", "Compliance", "Retention", "No retention class on documents; disposal is ad hoc.", "Retention class assigned at intake; disposition review list.", 3, 3, "Medium", "Retention tagging (FR-20); legal to confirm schedule.", "BR-10"),
    ("GAP-12", "User experience", "Onboarding", "New hires email HR to ask what is outstanding.", "Self-service onboarding checklist.", 3, 3, "Low", "Generate checklist on acceptance (FR-21, FR-22).", "BR-11"),
    ("GAP-13", "Change readiness", "Training", "No role-based training or quick-reference guides exist.", "Training for HR staff, hiring managers and employees before go-live.", 4, 2, "Medium", "Training plan and guides (see 07-training-and-change).", "BR-12"),
    ("GAP-14", "Risk", "Support", "Configuration knowledge would sit with the delivery team after go-live.", "Documented admin runbook and a trained internal administrator.", 4, 2, "High", "Runbook, shadowing and second-admin approval (FR-23).", "BR-12"),
]

# --------------------------------------------------------------------------- #
# Roles and permissions
# --------------------------------------------------------------------------- #
ROLES = [
    ("EMP", "Employee / New Hire"),
    ("HM", "Hiring Manager"),
    ("DH", "Department Head"),
    ("FIN", "Finance Approver"),
    ("HRC", "HR Coordinator"),
    ("HRS", "HR Specialist"),
    ("HRL", "HR Operations Lead"),
    ("PADM", "Platform Administrator"),
    ("BA", "Business Analyst"),
    ("AUD", "Auditor"),
]

# Permission letters: C create, R read, U update, D delete, A approve, X configure.
# "R*" = read within own scope (own department / own record).
OBJECTS = [
    "Requisition",
    "Onboarding checklist",
    "Standard HR document",
    "Restricted HR document",
    "Exception queue item",
    "Operational dashboards",
    "Reference data / routing rules",
    "Workflow configuration",
    "Audit log",
    "User and role management",
]

PERMS = {
    "Requisition":                   {"EMP": "-",   "HM": "CRU*", "DH": "R*A",  "FIN": "RA",  "HRC": "RU",  "HRS": "RUA", "HRL": "R",   "PADM": "R",  "BA": "R",  "AUD": "R"},
    "Onboarding checklist":          {"EMP": "R*U*", "HM": "R*",  "DH": "-",    "FIN": "-",   "HRC": "CRU", "HRS": "CRU", "HRL": "R",   "PADM": "R",  "BA": "R",  "AUD": "R"},
    "Standard HR document":          {"EMP": "CR*", "HM": "R*",  "DH": "-",    "FIN": "-",   "HRC": "CRU", "HRS": "CRU", "HRL": "R",   "PADM": "-",  "BA": "-",  "AUD": "R"},
    "Restricted HR document":        {"EMP": "C",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "-",   "HRS": "CRU", "HRL": "R",   "PADM": "-",  "BA": "-",  "AUD": "R"},
    "Exception queue item":          {"EMP": "-",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "RU",  "HRS": "RU",  "HRL": "RU",  "PADM": "R",  "BA": "R",  "AUD": "R"},
    "Operational dashboards":        {"EMP": "-",   "HM": "R*",  "DH": "R*",   "FIN": "R",   "HRC": "R",   "HRS": "R",   "HRL": "R",   "PADM": "R",  "BA": "R",  "AUD": "R"},
    "Reference data / routing rules":{"EMP": "-",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "-",   "HRS": "-",   "HRL": "R",   "PADM": "RUX", "BA": "R",  "AUD": "R"},
    "Workflow configuration":        {"EMP": "-",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "-",   "HRS": "-",   "HRL": "-",   "PADM": "RUX", "BA": "R",  "AUD": "R"},
    "Audit log":                     {"EMP": "-",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "-",   "HRS": "-",   "HRL": "R",   "PADM": "R",  "BA": "-",  "AUD": "R"},
    "User and role management":      {"EMP": "-",   "HM": "-",   "DH": "-",    "FIN": "-",   "HRC": "-",   "HRS": "-",   "HRL": "-",   "PADM": "CRUDX", "BA": "-", "AUD": "R"},
}

# Documents types for the processing flow
DOCTYPES = [
    # code, name, restricted, retention class, target queue, priority
    ("OFFERACC", "Offer acceptance", False, "R7", "Offers", True),
    ("IDVERIFY", "Identity verification", True, "R7", "Compliance", True),
    ("BGCHECK", "Background check consent", True, "R7", "Compliance", False),
    ("W4TAX", "Tax withholding form", False, "R7", "Payroll", False),
    ("DIRDEP", "Direct deposit form", False, "R7", "Payroll", False),
    ("BENENR", "Benefits enrolment", False, "R7", "Benefits", False),
    ("MEDDECL", "Medical declaration", True, "R10", "Compliance", False),
    ("EMPCONT", "Employment contract", False, "R10", "Offers", False),
    ("POLICYACK", "Policy acknowledgement", False, "R3", "Onboarding", False),
    ("EMERCON", "Emergency contact", False, "R3", "Onboarding", False),
    ("EDUCERT", "Education certificate", False, "R7", "Compliance", False),
    ("REQFORM", "Requisition supporting document", False, "R3", "Recruitment", False),
]

DEPARTMENTS = ["Finance", "Operations", "Information Technology", "Public Works",
               "Community Services", "Legal", "Planning", "Human Resources"]
