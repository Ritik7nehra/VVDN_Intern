# Stakeholder Register, Engagement Strategy and RACI

> **Illustrative sample.** Roles are representative; no real people or organisations.

## Register
| Stakeholder | Interest | Influence | Interest level | Engagement strategy | Cadence |
|---|---|---|---|---|---|
| Executive Sponsor | Outcomes, budget, risk | High | High | Manage closely: monthly steering update, decisions log | Monthly |
| Portfolio Manager | Alignment to portfolio, benefits tracking | High | High | Manage closely: benefits and dependency review | Fortnightly |
| Project Manager | Schedule, scope, risks | High | High | Partner: weekly BA/PM sync, shared RAID log | Weekly |
| HR Operations Lead | Efficiency, control, adoption | High | High | Co-design: workshop lead, UAT sign-off | Weekly |
| HR Specialists | Daily work, queue clarity | Medium | High | Involve: workshops, UAT testers | Per sprint |
| HR Coordinators | Intake and exception work | Medium | High | Involve: shadowing, UAT, champions | Per sprint |
| Hiring Managers | Speed, visibility | Medium | Medium | Consult: requisition design, short briefings | Per milestone |
| Department Heads / Finance | Approval burden, budget control | High | Low | Keep satisfied: approval-chain review, concise updates | Per milestone |
| IT Security | Access, data protection | High | Medium | Consult: roles matrix review, security testing | Per milestone |
| Legal / Records | Retention, compliance | Medium | Low | Consult: retention schedule, restricted types | As needed |
| Platform vendor / admin team | Configuration, support | Medium | High | Collaborate: technical analysis, handover | Weekly |
| Employees / New hires | Clear tasks, privacy | Low | Medium | Inform: onboarding comms, FAQ | At launch |

```mermaid
quadrantChart
  title Power / interest
  x-axis Low interest --> High interest
  y-axis Low influence --> High influence
  quadrant-1 Manage closely
  quadrant-2 Keep satisfied
  quadrant-3 Monitor
  quadrant-4 Keep informed
  Sponsor: [0.9, 0.95]
  Portfolio Manager: [0.8, 0.85]
  HR Ops Lead: [0.9, 0.8]
  Department Heads: [0.3, 0.8]
  IT Security: [0.5, 0.75]
  HR Specialists: [0.85, 0.5]
  Hiring Managers: [0.55, 0.5]
  Legal Records: [0.3, 0.5]
  New hires: [0.5, 0.2]
```

## RACI for business-analysis activities
R = Responsible · A = Accountable · C = Consulted · I = Informed

| Activity | BA | PM | Portfolio Mgr | HR Ops Lead | HR staff | Hiring Mgrs | IT / Platform | Security |
|---|---|---|---|---|---|---|---|---|
| Stakeholder analysis and plan | R | A | C | C | I | I | I | I |
| Process discovery workshops | R | A | I | C | C | C | C | I |
| As-Is / To-Be models | R | I | I | A | C | C | C | I |
| Gap analysis | R | C | C | A | C | C | C | C |
| Requirements (BRD/FRD/stories) | R | C | I | A | C | C | C | C |
| Roles and permissions design | R | I | I | A | C | C | C | C |
| Procurement requirements (RFP/RFQ/RFI) | R | A | C | C | I | I | C | C |
| Dashboard requirements and build | R | I | C | A | C | C | C | I |
| Test cases and UAT | R | A | I | C | R | C | C | C |
| Training materials and delivery | R | C | I | A | C | C | I | I |
| Admin handover | C | A | I | C | I | I | R | I |

## Managing resistance (patterns and responses)
| Signal | Likely cause | Response |
|---|---|---|
| "The spreadsheet works fine." | Loss of control or familiarity | Show the key-person and audit risk with their own data; involve them in rule design |
| Low workshop attendance | Time pressure | Shorter, role-specific sessions with pre-reads |
| Requirements keep changing | No decision owner | Name an accountable owner per area; keep a decision log |
