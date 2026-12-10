# UAT Test Cases

> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

The same cases are in [`test-cases.csv`](test-cases.csv) for execution tracking. Status is **Not Run** because this is a prepared test set, not a record of executed results.

**Mix:** Functional: 23, Negative: 9, Performance: 1, Security: 7, Usability: 1 · **Total:** 41

| ID | Title | Type | Req. | Story | Priority | Preconditions | Steps | Expected result |
|---|---|---|---|---|---|---|---|---|
| TC-001 | Create requisition with all mandatory fields | Functional | FR-01 | US-01 | High | Logged in as Hiring Manager | Open requisition form; complete all mandatory fields; Submit | Requisition created, status Pending Approval, confirmation shows ID |
| TC-002 | Block requisition with missing budget code | Negative | FR-01 | US-01 | High | Logged in as Hiring Manager | Leave budget code blank; Submit | Submission blocked; field shows Required |
| TC-003 | Approval chain for budget <= $50,000 | Functional | FR-02 | US-02 | High | Requisition of $40,000 submitted | Open approval chain | Chain = Hiring Manager, HR |
| TC-004 | Approval chain for $50,001-$150,000 | Functional | FR-02 | US-02 | High | Requisition of $120,000 submitted | Open approval chain | Chain adds Department Head |
| TC-005 | Approval chain for budget > $150,000 | Functional | FR-02 | US-02 | High | Requisition of $200,000 submitted | Open approval chain | Chain adds Finance Approver |
| TC-006 | Approver approves requisition | Functional | FR-03 | US-02 | High | Task awaiting approver | Select Approve | Moves to next step; action logged |
| TC-007 | Reject requires comment | Negative | FR-03 | US-02 | High | Task awaiting approver | Select Reject; leave comment empty; confirm | Blocked with 'A comment is required' |
| TC-008 | Return for changes notifies requester | Functional | FR-03 | US-02 | Medium | Task awaiting approver | Select Return with comment | Requester notified; status Returned |
| TC-009 | Self-approval is prevented | Security | FR-02, FR-03 | US-02 | High | User is both requester and in approver group | Submit requisition; inspect chain | Requester is not an approver on own requisition |
| TC-010 | Delegation routes new tasks | Functional | FR-04 | US-03 | Medium | Delegation set for date range | Submit requisition during range | Task assigned to delegate; delegation logged |
| TC-011 | Ingest scan by cover-sheet barcode | Functional | FR-05, FR-06 | US-04 | High | Valid scanned PDF with barcode | Place file in intake folder; run job | Classified with barcode doc type; log entry created |
| TC-012 | Ingest scan by filename fallback | Functional | FR-06 | US-04 | High | PDF without barcode, valid filename | Place file; run job | Doc type taken from filename |
| TC-013 | Ingest from intake mailbox | Functional | FR-05 | US-04 | Medium | Email with PDF attachment | Send to intake mailbox; run job | Document ingested and validated |
| TC-014 | Ingest from web upload | Functional | FR-05 | US-04 | Medium | Logged-in user | Upload PDF via web form | Document ingested and validated |
| TC-015 | Quarantine unknown employee | Negative | FR-07, FR-08 | US-05 | High | Document references E999999 | Run ingestion | Quarantined, reason UNKNOWN_EMPLOYEE |
| TC-016 | Quarantine invalid document type | Negative | FR-07, FR-08 | US-05 | High | Document type not in controlled list | Run ingestion | Quarantined, reason INVALID_DOCTYPE |
| TC-017 | Quarantine low-DPI scan | Negative | FR-07, FR-08 | US-05 | High | Scan at 150 DPI | Run ingestion | Quarantined, reason LOW_QUALITY |
| TC-018 | Quarantine oversize file | Negative | FR-08 | US-05 | Medium | File larger than 25 MB | Run ingestion | Quarantined, reason FILE_TOO_LARGE |
| TC-019 | Flag possible duplicate | Negative | FR-07, FR-08 | US-05 | High | Existing item with same employee/type/date | Ingest second copy | Flagged POSSIBLE_DUPLICATE; original unchanged |
| TC-020 | Missing mandatory metadata | Negative | FR-07 | US-05 | High | Document without received date | Run ingestion | Quarantined, reason MISSING_METADATA |
| TC-021 | Route by type and category | Functional | FR-09 | US-06 | High | Validated benefits form, full-time employee | Run routing | Item appears in Benefits queue |
| TC-022 | Unmapped type goes to exceptions | Negative | FR-09 | US-06 | Medium | Doc type without routing rule | Run routing | Item in Exception queue, NO_ROUTING_RULE |
| TC-023 | Priority badge and sort | Functional | FR-10 | US-07 | High | Offer-acceptance doc routed | Open HR Specialist queue | Priority badge; sorted above standard items |
| TC-024 | Restricted document hidden from Hiring Manager | Security | FR-11 | US-08 | High | Candidate has identity-verification doc | Open candidate as Hiring Manager | Restricted document not listed |
| TC-025 | Government ID masked | Security | FR-12 | US-08 | High | Record has government ID number | View as Hiring Manager | Number masked |
| TC-026 | Hiring Manager sees only own department | Security | FR-11 | US-08 | High | Requisitions exist in two departments | Open requisition list as Hiring Manager | Only own-department requisitions shown |
| TC-027 | Audit log records state change | Functional | FR-13 | US-09 | High | Requisition approved | Search audit log by requisition ID | Entries show user, timestamp, old and new value |
| TC-028 | Audit log records restricted doc view | Security | FR-14 | US-09 | High | HR Specialist opens restricted doc | Search audit log by document ID | View event with user and time |
| TC-029 | Audit log cannot be edited | Security | FR-13 | US-09 | High | Logged in as any non-admin and as admin | Attempt to edit or delete a log row | Action not available; no change possible |
| TC-030 | Requisition dashboard figures | Functional | FR-15 | US-10 | High | Test data with known cycle times | Open requisition dashboard | Average approval days match hand calculation |
| TC-031 | Processing dashboard ageing bands | Functional | FR-16 | US-10 | High | Test items of known ages | Open processing dashboard | Counts per queue and age band match test data |
| TC-032 | Exception queue shows reason, age, owner | Functional | FR-17 | US-11 | High | Quarantined items exist | Open Exception queue | Reason, age, owner columns populated |
| TC-033 | Resubmit corrected scan | Functional | FR-18 | US-12 | High | Item quarantined LOW_QUALITY | Upload corrected scan against item | Revalidated; routed; exception closed |
| TC-034 | SLA reminder at 24 hours | Functional | FR-19 | US-13 | Medium | Item with 24h left | Run reminder job | Owner receives reminder |
| TC-035 | Escalation on SLA breach | Functional | FR-19 | US-13 | Medium | Item past SLA | Run escalation job | Owner's manager notified |
| TC-036 | Retention class assigned | Functional | FR-20 | US-14 | Medium | Document of type with class R7 | Classify document | Retention class and disposition date stored |
| TC-037 | Onboarding checklist on acceptance | Functional | FR-21, FR-22 | US-15 | Medium | Offer accepted | Record acceptance; open new-hire view | Checklist for employee category visible |
| TC-038 | Second-admin approval for production change | Security | FR-23 | US-16 | High | Admin edits routing rule in production | Save change | Pending until second admin approves; both logged |
| TC-039 | Contextual help link | Usability | FR-24 | US-17 | Low | On requisition form | Select Help | Requisition quick-reference opens |
| TC-040 | Intake throughput of 500 documents/hour | Performance | FR-05 | US-04 | Medium | 500 test documents staged | Drop batch; time to completion | All processed within 60 minutes (NFR-03) |
| TC-041 | Requester sees live approval status | Functional | FR-02 | US-18 | Medium | Requisition pending Department Head approval | Open requisition as requester | Completed steps, current approver and elapsed days are shown |
