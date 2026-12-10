# Business Requirements Document (BRD)
**Project Meridian: HR Hiring Workflow and Document Processing Modernisation**
Version 1.0 · Status: Approved for design · Owner: Business Analyst

> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

## 1. Purpose
This document states *what* the business needs from Project Meridian and *why*. It is written for sponsors, HR leadership and the delivery team, and is the parent of the [functional requirements](functional-requirements.md), [business rules](business-rules-catalog.md) and [user stories](user-stories-and-acceptance-criteria.md).

## 2. Background and problem statement
Northfield Regional Authority (fictional) hires through a paper-based process. Hiring managers raise requisitions on forms and chase approvals by email. New-hire documents arrive as scanned PDFs in a shared mailbox and network folder; coordinators open, classify, rename and re-key every file before a specialist can act on it. Discovery workshops and shadowing sessions found five recurring problems:

1. **Slow and opaque approvals**: no one can see where a requisition is, and nothing is escalated.
2. **Manual document handling**: classification, renaming and data entry consume coordinator time and introduce errors.
3. **Quality found late**: unreadable scans are discovered by specialists, not at intake.
4. **Weak control**: broad access to restricted documents and no audit trail.
5. **No management information**: reporting is a monthly spreadsheet exercise.

See the [gap analysis](../03-gap-analysis/gap-analysis.md) for the scored detail and the [As-Is process](../02-process-modeling/as-is-process.md).

## 3. Business objectives and success measures
| # | Objective | Measure (see KPIs) | Target |
|---|---|---|---|
| O1 | Shorten and make visible the requisition approval cycle | KPI-01 Approval cycle time | Baseline in discovery; target agreed with sponsor |
| O2 | Stop bad documents at the door | KPI-02 First-pass yield, KPI-07 Scan quality pass rate | First-pass yield of 90% or higher within 3 months of go-live |
| O3 | Remove manual triage | KPI-06 Time to route | Routed within 1 business day (priority) / 2 business days (standard) |
| O4 | Control access and prove it | BR-05, BR-06 | 100% of restricted documents behind role-based access; audit trail complete |
| O5 | Manage by facts | KPI-03 Queue ageing, KPI-05 SLA compliance | Dashboards live at go-live |

## 4. Scope
**In scope:** job requisition and approval; document intake (scanner, mailbox, web); classification, validation, routing; exception handling; role-based access; audit; dashboards; onboarding checklist; training and handover.
**Out of scope (this release):** payroll integration; applicant tracking and candidate sourcing; full OCR data extraction (evaluated for phase 2); employee self-service for non-onboarding HR requests.

## 5. Stakeholders
See the [stakeholder register and RACI](../05-stakeholder-engagement/stakeholder-register-and-raci.md).

## 6. Business requirements
| ID | Requirement | Statement | Priority | Primary stakeholder |
|---|---|---|---|---|
| BR-01 | Digital requisition and approval | Hiring managers can raise a job requisition in one system and route it for approval without email or paper. | Must | Hiring Managers, HR |
| BR-02 | Unified document intake | Paper (scanned) and digital HR documents enter through one intake and are classified automatically. | Must | HR Coordinators |
| BR-03 | Mandatory validated metadata | Every document carries validated metadata (employee ID, document type, received date, requisition ID where relevant). | Must | HR, Records |
| BR-04 | Rule-based routing | Validated documents reach the correct HR work queue by document type and employee category with no manual triage. | Must | HR Specialists |
| BR-05 | Role-based access and data protection | Access follows least privilege; restricted document types and sensitive fields are visible only to authorised roles. | Must | HR Leadership, Security |
| BR-06 | Complete audit trail | Approvals, record changes and document access are logged and cannot be altered by end users. | Must | Auditors, HR Leadership |
| BR-07 | Operational visibility | Leaders and queue owners see cycle time, queue ageing, SLA compliance and quality in near real time. | Must | HR Operations Lead, Portfolio Manager |
| BR-08 | Exception handling and rework | Poor-quality scans and metadata failures are quarantined with a reason code, an owner and a rework path. | Must | HR Coordinators |
| BR-09 | Notifications and SLA reminders | Approvers and queue owners are reminded before an SLA is breached and escalated after. | Should | Hiring Managers, Approvers |
| BR-10 | Records retention compliance | Retention class is assigned at intake and items due for disposition are flagged for review. | Should | Records, Legal |
| BR-11 | Onboarding visibility for new hires | New hires see the tasks and documents still outstanding after offer acceptance. | Should | New Hires, HR |
| BR-12 | Supportability and handover | The solution ships with training, in-app help and an administrator runbook so operations can run it independently. | Must | HR, IT Support |

## 7. Assumptions, constraints and dependencies
**Assumptions**
- A low-code platform with workflow, forms, role-based security and audit logging is available to the programme.
- Scanners can write PDFs to a monitored folder and print barcode cover sheets.
- HR will confirm the controlled document-type list and routing table during design.

**Constraints**
- Go-live must avoid the annual budget-approval and peak-hiring windows.
- Restricted documents must never be exposed to users outside the roles in BRL-09.

**Dependencies**
- Identity provider for single sign-on (NFR-06).
- HR employee master data as the reference for employee-ID validation.
- Records/Legal confirmation of retention classes (BR-10).

## 8. Risks
| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Routing rules are undocumented and differ between coordinators | High | High | Run a routing-rules workshop; HR signs off the table (BRL-05, FR-09) |
| Scan quality is worse than assumed; exception volume overwhelms coordinators | Medium | High | Measure a sample batch in discovery; size the exception queue; add scanner settings guidance |
| Users keep emailing documents outside the system | Medium | Medium | Close the shared mailbox for HR documents at go-live; targeted training |
| Role design too permissive | Medium | High | Least-privilege matrix, reviewed by Security and Audit before UAT |
| Low adoption by hiring managers | Medium | High | Quick-reference guide, short briefing sessions, sponsor messaging |

## 9. Glossary
| Term | Meaning |
|---|---|
| Requisition | A request to fill a position, with budget and justification |
| Quarantine / exception | A document that failed validation and is held with a reason code |
| First-pass yield | Share of documents that pass validation with no exception |
| Restricted document | A document type visible only to authorised HR roles (BRL-09) |
| Approver | Task role held by whichever user the approval chain assigns (Hiring Manager, Department Head, Finance Approver, HR Specialist) |
| Queue owner | Task role of the person responsible for a work queue |

## 10. Approval
| Role | Name | Decision | Date |
|---|---|---|---|
| Executive Sponsor | *(name)* | | |
| HR Operations Lead | *(name)* | | |
| Portfolio Manager | *(name)* | | |
| Business Analyst | *(name)* | | |
