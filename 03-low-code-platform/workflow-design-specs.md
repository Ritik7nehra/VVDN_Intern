# Low-Code Workflow Design Specifications

> **Illustrative sample** for the fictional *Project Meridian*. Platform-agnostic: the specs describe forms, workflow logic, data and security so they can be configured in any enterprise low-code platform.

## Why low-code here
| Need | Why low-code fits | Watch-outs |
|---|---|---|
| Approval chains and forms | Native workflow and form designers; changes by trained admins | Governance: who may change a live workflow? (BRL-14) |
| Role-based security | Built-in roles and field masking | Over-permissive defaults; review against the [matrix](roles-and-permissions-matrix.md) |
| Audit | Platform audit log | Ensure retention and export |
| Integration (SSO, HR master data) | Connectors | Reference-data freshness for validation |
| Reporting | Connector to Power BI | Data minimisation |

## Workflow 1: Job requisition approval
**Trigger:** Hiring Manager submits requisition (FR-01).
```mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> PendingApproval: Submit (mandatory fields valid)
  PendingApproval --> PendingApproval: Approve (next approver, BRL-01)
  PendingApproval --> Returned: Return with comment
  PendingApproval --> Rejected: Reject with comment
  Returned --> PendingApproval: Resubmit
  PendingApproval --> Approved: Final approval
  Approved --> [*]
  Rejected --> [*]
```
| Element | Specification |
|---|---|
| Data | Position title, department, budget code, headcount, annual budget, justification, status, approval history |
| Chain logic | ≤ $50k: Hiring Manager → HR · ≤ $150k: + Department Head · > $150k: + Finance Approver (BRL-01) |
| Guards | Requester cannot approve own requisition (BRL-02); comment mandatory on reject/return (FR-03) |
| Timers | Reminder at 24 h, escalate at 2 business days (BRL-03) |
| Notifications | Task assigned, reminder, outcome to requester |
| Logging | Every transition: user, time, old/new status (FR-13) |

## Workflow 2: Document intake, validation and routing
```mermaid
flowchart TD
  A[File arrives: scanner folder / mailbox / web] --> B[Classify: barcode, else filename]
  B --> C{Doc type known?}
  C -- no --> X[Exception: INVALID_DOCTYPE]
  C -- yes --> D{Metadata valid? employee exists, date valid}
  D -- no --> X
  D -- yes --> E{Quality OK? DPI, size, score}
  E -- no --> X
  E -- yes --> F{Duplicate?}
  F -- yes --> X2[Flag POSSIBLE_DUPLICATE]
  F -- no --> G[Apply retention class]
  G --> H{Routing rule exists?}
  H -- no --> X3[Exception: NO_ROUTING_RULE]
  H -- yes --> I[Route to queue; set priority if time-bound]
  X --> J[Exception queue: assign owner within 1 day]
  X2 --> J
  X3 --> J
  J --> K[Coordinator corrects and resubmits] --> B
```
| Element | Specification |
|---|---|
| Reference data | Document types (code, restricted, retention, queue, priority); employee master; routing table. See [document types](../05-document-processing/standards/document-types.csv) |
| Reason codes | INVALID_DOCTYPE, MISSING_METADATA, UNKNOWN_EMPLOYEE, LOW_QUALITY, FILE_TOO_LARGE, POSSIBLE_DUPLICATE, NO_ROUTING_RULE, UNCLASSIFIED (no barcode or valid filename) |
| SLA | Priority routing within 1 business day (BRL-12); exceptions assigned in 1, resolved in 3 business days (BRL-11) |
| Security | Restricted types visible only to HR Specialists and HR Operations Leads (BRL-09) |

## Workflow 3: Onboarding checklist
**Trigger:** offer-acceptance document routed and confirmed (FR-21).
Generate tasks by employee category (policy acknowledgement, tax and direct-deposit forms, benefits enrolment, emergency contact, identity verification). New hire sees open/closed tasks without restricted detail (FR-22). Reminder 3 days before start date for open tasks.

## Forms: usability standards
Mandatory fields marked; inline validation with plain-language messages; keyboard operable; WCAG 2.1 AA (NFR-04); contextual help link (FR-24).

## Configuration checklist for each release
- [ ] Reference data loaded and reviewed (document types, routing table, departments)
- [ ] Roles match the matrix; restricted types verified in test
- [ ] Reminders and escalation timers set
- [ ] Audit logging on; retention confirmed
- [ ] Dashboards connected and refresh scheduled
