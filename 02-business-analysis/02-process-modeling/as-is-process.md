# As-Is Process: Hiring Requisition and HR Document Handling

> **Illustrative sample.** Part of *Project Meridian*, a fictional case study. No real organisation data.

![As-Is process](as-is-process.png)

## How it works today
```mermaid
flowchart LR
  subgraph HM[Hiring Manager]
    A1[Complete paper / Word requisition] --> A2[Email approvers, chase by phone]
  end
  subgraph AP[Approvers]
    A3[Approve by email or sign paper]
  end
  subgraph HC[HR Coordinator]
    B1[Scan batch to shared folder] --> B2[Open each file, classify by eye]
    B2 --> B3[Rename file, no standard] --> B4[Re-key details into spreadsheet]
    B4 --> B5[Email file to specialist]
  end
  subgraph HS[HR Specialist]
    C1[Open attachment] --> C2{Illegible or incomplete?}
    C2 -- yes, found late --> C3[Email coordinator to rescan]
    C2 -- no --> C4[Process document]
  end
  A2 --> A3 --> C4
  B5 --> C1
  C3 -.-> B1
```

## Observations (from shadowing and sampled batches)
| # | Observation | Consequence | Gap |
|---|---|---|---|
| 1 | Approval status lives in inboxes | Requesters cannot see where a requisition is | GAP-01, GAP-08 |
| 2 | No record of approvals beyond email | Weak audit evidence | GAP-02 |
| 3 | Coordinators classify and rename every file by hand | Time spent on low-value work; inconsistent names | GAP-03, GAP-04 |
| 4 | Metadata retyped from scans | Transcription errors | GAP-05 |
| 5 | Routing known by one coordinator | Key-person risk | GAP-06 |
| 6 | Shared folder open to whole team | Restricted documents exposed | GAP-07 |
| 7 | Bad scans found by specialists | Rework loop returns to the start | GAP-09 |
| 8 | Reporting built monthly by hand | Decisions on stale data | GAP-10 |

## Process data to capture in discovery
Volumes per document type, touch time per step, rework rate from a sampled batch, and requisition approval durations from email timestamps. These become the **baseline** for the KPIs in the [traceability matrix](../01-requirements/requirements-traceability-matrix.md).
