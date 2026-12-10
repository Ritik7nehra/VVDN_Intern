# Requirements Traceability Matrix

> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

Forward traceability: business requirement → functional requirement → user story → test case → KPI. The generator fails if any functional requirement lacks a story or test, or any story lacks a test, so coverage is enforced rather than asserted.

| BR | Business requirement | Priority | FRs | Stories | Test cases | KPIs |
|---|---|---|---|---|---|---|
| BR-01 | Digital requisition and approval | Must | FR-01; FR-02; FR-03; FR-04 | US-01; US-02; US-03; US-18 | TC-001; TC-002; TC-003; TC-004; TC-005; TC-006; TC-007; TC-008; TC-009; TC-010; TC-041 | KPI-01 |
| BR-02 | Unified document intake | Must | FR-05; FR-06 | US-04 | TC-011; TC-012; TC-013; TC-014; TC-040 |  |
| BR-03 | Mandatory validated metadata | Must | FR-07; FR-08 | US-05 | TC-015; TC-016; TC-017; TC-018; TC-019; TC-020 | KPI-02; KPI-07 |
| BR-04 | Rule-based routing | Must | FR-09; FR-10 | US-06; US-07 | TC-021; TC-022; TC-023 | KPI-03; KPI-05; KPI-06 |
| BR-05 | Role-based access and data protection | Must | FR-11; FR-12 | US-08 | TC-024; TC-025; TC-026 |  |
| BR-06 | Complete audit trail | Must | FR-13; FR-14 | US-09 | TC-027; TC-028; TC-029 |  |
| BR-07 | Operational visibility | Must | FR-15; FR-16 | US-10; US-18 | TC-030; TC-031 | KPI-01; KPI-02; KPI-03 |
| BR-08 | Exception handling and rework | Must | FR-17; FR-18 | US-11; US-12 | TC-032; TC-033 | KPI-04 |
| BR-09 | Notifications and SLA reminders | Should | FR-19 | US-13 | TC-034; TC-035 | KPI-05 |
| BR-10 | Records retention compliance | Should | FR-20 | US-14 | TC-036 |  |
| BR-11 | Onboarding visibility for new hires | Should | FR-21; FR-22 | US-15 | TC-037 |  |
| BR-12 | Supportability and handover | Must | FR-23; FR-24 | US-16; US-17 | TC-038; TC-039 |  |

**Coverage:** 12 business requirements · 24 functional requirements · 18 user stories · 41 test cases · 7 KPIs.

## KPI definitions
| KPI | Name | Definition | Driven by | Serves |
|---|---|---|---|---|
| KPI-01 | Requisition approval cycle time | Average calendar days from submission to final approval | FR-02, FR-15 | BR-01, BR-07 |
| KPI-02 | First-pass yield | Documents that pass validation without exception / documents received | FR-07, FR-16 | BR-03, BR-07 |
| KPI-03 | Queue ageing | Open items older than 2 days, by queue | FR-09, FR-16 | BR-04, BR-07 |
| KPI-04 | Rework rate | Documents resubmitted after exception / documents received | FR-17, FR-18 | BR-08 |
| KPI-05 | SLA compliance | Items routed within SLA / items routed | FR-10, FR-19 | BR-04, BR-09 |
| KPI-06 | Time to route | Average hours from receipt to routing into a queue | FR-09 | BR-04 |
| KPI-07 | Scan quality pass rate | Scans meeting BRL-06 / scans received | FR-07 | BR-03 |
