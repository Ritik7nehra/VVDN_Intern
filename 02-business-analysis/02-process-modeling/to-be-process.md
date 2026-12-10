# To-Be Process: Digital Requisition and Rule-Driven Document Flow

> **Illustrative sample.** Part of *Project Meridian*, a fictional case study. No real organisation data.

![To-Be process](to-be-process.png)

```mermaid
flowchart LR
  subgraph HM[Hiring Manager]
    T1[Submit digital requisition] --> T9[Track live status]
  end
  subgraph SYS[Low-code platform - automated]
    S1[Build approval chain by budget] --> T2
    S2[Ingest and classify: barcode or filename] --> S3{Valid metadata and scan quality?}
    S3 -- pass --> S4[Route to queue, priority first]
    S5[(Audit log)] --> S6[Power BI dashboards]
  end
  subgraph AP[Approvers]
    T2[Approve / reject / return with comment]
  end
  subgraph HC[HR Coordinator]
    H1[Scan batch with cover sheets]
    H2[Work exception queue]
  end
  subgraph HS[HR Specialist]
    Q1[Process clean items from own queue]
  end
  T1 --> S1
  T2 --> T9
  H1 --> S2
  S3 -- fail: quarantine --> H2 -- resubmit --> S2
  S4 --> Q1
  S1 -.-> S5
  S4 -.-> S5
```

## What changes
| Step | As-Is | To-Be | Requirement |
|---|---|---|---|
| Raise requisition | Paper/Word, email | One digital form with mandatory fields | FR-01 |
| Approve | Email chase | Threshold-based chain, SLA reminders, delegation | FR-02..FR-04, FR-19 |
| Intake | Shared folder, manual sort | Scanner folder, mailbox, web; auto-classify | FR-05, FR-06 |
| Quality | Found by specialist | Gate at intake; quarantine with reason | FR-07, FR-08 |
| Routing | Coordinator knowledge | Routing table executed by platform | FR-09, FR-10 |
| Control | Open folder, no trail | Roles, masking, full audit | FR-11..FR-14 |
| Visibility | Monthly spreadsheet | Live dashboards | FR-15, FR-16 |
| Rework | Email loop | Exception queue and resubmit | FR-17, FR-18 |

## Design principles agreed in workshops
1. **Fail early and visibly**: bad documents stop at intake with a reason, never in a specialist's queue.
2. **Rules as data**: thresholds, SLAs and routing live in the admin console, not in code.
3. **Least privilege**: restricted documents are invisible by default.
4. **Measure from day one**: every state change is logged so KPIs come for free.
