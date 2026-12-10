# Roles and Permissions Matrix
> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

Least-privilege design for the low-code HR solution. Verified by test cases TC-024 to TC-026, TC-028, TC-029 and TC-038, and reviewed with Security and Audit before UAT.

## Legend
| Code | Meaning |
|---|---|
| **C** | Create |
| **R** | Read |
| **U** | Update |
| **D** | Delete |
| **A** | Approve (as assigned by the approval chain) |
| **X** | Configure |
| **\*** | Within own scope only (own department, own record, own candidates) |
| **-** | No access |

## Roles
| Code | Role |
|---|---|
| EMP | Employee / New Hire |
| HM | Hiring Manager |
| DH | Department Head |
| FIN | Finance Approver |
| HRC | HR Coordinator |
| HRS | HR Specialist |
| HRL | HR Operations Lead |
| PADM | Platform Administrator |
| BA | Business Analyst |
| AUD | Auditor |

## Matrix
| Object | EMP | HM | DH | FIN | HRC | HRS | HRL | PADM | BA | AUD |
|---|---|---|---|---|---|---|---|---|---|---|
| Requisition | - | CRU* | R*A | RA | RU | RUA | R | R | R | R |
| Onboarding checklist | R*U* | R* | - | - | CRU | CRU | R | R | R | R |
| Standard HR document | CR* | R* | - | - | CRU | CRU | R | - | - | R |
| Restricted HR document | C | - | - | - | - | CRU | R | - | - | R |
| Exception queue item | - | - | - | - | RU | RU | RU | R | R | R |
| Operational dashboards | - | R* | R* | R | R | R | R | R | R | R |
| Reference data / routing rules | - | - | - | - | - | - | R | RUX | R | R |
| Workflow configuration | - | - | - | - | - | - | - | RUX | R | R |
| Audit log | - | - | - | - | - | - | R | R | - | R |
| User and role management | - | - | - | - | - | - | - | CRUDX | - | R |

## Design decisions
- **Restricted documents** (identity verification, background-check consent, medical declaration) are readable only by HR Specialists and the HR Operations Lead (BRL-09). Auditors can read them for audit purposes; every view is logged (FR-14).
- **Hiring Managers** see their own department's requisitions and non-restricted candidate documents (BRL-10).
- **Segregation of duties**: nobody approves what they created (BRL-02); the Platform Administrator can configure but not approve, and cannot read HR documents at all.
- **Business Analyst** has read-only access to configuration and exception data to support testing and analysis, with no access to HR documents.
- **Audit log** is read-only for everyone; there is no delete permission on any role (TC-029).
- **User and role management** is Platform Administrator only; production changes need a second administrator (BRL-14).

## Review checklist (used before each release)
- [ ] No role other than HRS/HRL/AUD can read restricted documents
- [ ] No role has both create and approve on the same requisition
- [ ] No non-administrator role has X (configure)
- [ ] Every role has an owner who confirms the assignments quarterly
- [ ] New roles trace to a requirement or business rule
