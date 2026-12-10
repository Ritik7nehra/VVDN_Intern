# Functional and Non-Functional Requirements
> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

Each functional requirement traces to a business requirement and is covered by at least one user story and one test case. The full chain is in the [traceability matrix](requirements-traceability-matrix.csv).

## Functional requirements
| ID | BR | Title | Requirement | MoSCoW | User stories | Test cases |
|---|---|---|---|---|---|---|
| FR-01 | BR-01 | Requisition form | System provides a requisition form with mandatory fields: position title, department, budget code, headcount, justification. | Must | US-01 | TC-001, TC-002 |
| FR-02 | BR-01 | Threshold-based approval chain | System builds the approval chain from the requisition budget according to BRL-01 and shows live status to the requester. | Must | US-02, US-18 | TC-003, TC-004, TC-005, TC-009, TC-041 |
| FR-03 | BR-01 | Approve / reject / request changes | Approvers can approve, reject or return a requisition for changes; a comment is mandatory on reject and return. | Must | US-02 | TC-006, TC-007, TC-008, TC-009 |
| FR-04 | BR-01 | Approval delegation | An approver can delegate approvals to a named delegate for a date range; delegation is logged. | Should | US-03 | TC-010 |
| FR-05 | BR-02 | Multi-channel intake | System ingests documents from the scanner drop-folder, a monitored intake mailbox and a web upload form. | Must | US-04 | TC-011, TC-013, TC-014, TC-040 |
| FR-06 | BR-02 | Automatic classification | System classifies each document by cover-sheet barcode, falling back to the filename convention in BRL-07. | Must | US-04 | TC-011, TC-012 |
| FR-07 | BR-03 | Metadata validation | System validates metadata against reference data (employee exists, document type in controlled list, date valid). | Must | US-05 | TC-015, TC-016, TC-017, TC-019, TC-020 |
| FR-08 | BR-03 | Quarantine on validation failure | Documents failing validation are quarantined and never reach a work queue; the failure reason is recorded. | Must | US-05 | TC-015, TC-016, TC-017, TC-018, TC-019 |
| FR-09 | BR-04 | Queue routing | System routes validated documents to the HR queue defined by the routing table (document type x employee category). | Must | US-06 | TC-021, TC-022 |
| FR-10 | BR-04 | Priority routing | Time-bound documents (offer acceptance, identity verification) are flagged priority and sorted to the top of the queue. | Must | US-07 | TC-023 |
| FR-11 | BR-05 | Role-based permissions | System enforces the roles-and-permissions matrix for every object and action. | Must | US-08 | TC-024, TC-026 |
| FR-12 | BR-05 | Sensitive field masking | Government ID numbers and date of birth are masked for roles without restricted-document access. | Must | US-08 | TC-025 |
| FR-13 | BR-06 | State-change logging | System logs every state change with user, timestamp, previous and new value. | Must | US-09 | TC-027, TC-029 |
| FR-14 | BR-06 | Document access logging | System logs every view and download of a document, including restricted documents. | Must | US-09 | TC-028 |
| FR-15 | BR-07 | Requisition performance dashboard | Dashboard shows approval cycle time, SLA compliance and volume by department and month. | Must | US-10, US-18 | TC-030 |
| FR-16 | BR-07 | Document processing dashboard | Dashboard shows queue ageing, first-pass yield, exception reasons and scan quality by channel. | Must | US-10 | TC-031 |
| FR-17 | BR-08 | Exception queue | System lists quarantined items with reason code, age and owner, and supports assignment. | Must | US-11 | TC-032 |
| FR-18 | BR-08 | Rework loop | A corrected document can be resubmitted against the original item and is re-validated automatically. | Must | US-12 | TC-033 |
| FR-19 | BR-09 | SLA reminders and escalation | System reminds the owner 24 hours before SLA breach and escalates to the owner's manager on breach. | Should | US-13 | TC-034, TC-035 |
| FR-20 | BR-10 | Retention tagging | System assigns a retention class at classification and flags items due for disposition review. | Should | US-14 | TC-036 |
| FR-21 | BR-11 | Onboarding checklist generation | On offer acceptance the system generates the onboarding checklist for the employee category. | Should | US-15 | TC-037 |
| FR-22 | BR-11 | New-hire status view | New hires see outstanding tasks and received documents; restricted details are not shown. | Should | US-15 | TC-037 |
| FR-23 | BR-12 | Administrator configuration console | Administrators maintain routing rules and reference data in a console with a change log and second-admin approval in production. | Must | US-16 | TC-038 |
| FR-24 | BR-12 | Contextual help | Each screen links to the relevant quick-reference guide. | Could | US-17 | TC-039 |

## Non-functional requirements
| ID | Category | Requirement |
|---|---|---|
| NFR-01 | Availability | Service available 99.5% during business hours (07:00-19:00 local), excluding planned maintenance. |
| NFR-02 | Performance | 95th-percentile page response under 3 seconds with 100 concurrent users. |
| NFR-03 | Throughput | Intake pipeline processes at least 500 documents per hour. |
| NFR-04 | Accessibility | User interfaces conform to WCAG 2.1 level AA. |
| NFR-05 | Security | Data is encrypted in transit and at rest; no shared accounts. |
| NFR-06 | Identity | Single sign-on with the organisation's identity provider. |
| NFR-07 | Auditability | Audit logs retained per organisational retention policy and exportable to CSV. |
| NFR-08 | Compatibility | Supports the two latest versions of the major desktop browsers and current mobile browsers. |

## System roles
Roles are defined in the [roles-and-permissions matrix](../../03-low-code-platform/roles-and-permissions-matrix.md). Requirements FR-11 and FR-12 are verified by test cases TC-024 to TC-026.
