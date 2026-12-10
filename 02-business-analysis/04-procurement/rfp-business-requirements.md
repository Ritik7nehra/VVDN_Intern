# RFP Business Requirements: Document Capture and Workflow Platform

> **Illustrative sample.** A representative requirements section for a Request for Proposal, written for the fictional *Project Meridian*. Not a real solicitation.

## 1. How a BA contributes to a solicitation
| Document | Use when | BA contribution |
|---|---|---|
| **RFI** (Request for Information) | The market, options or feasibility are not yet understood | Question set to learn capabilities and pricing models; no commitment ([RFI template](rfi-question-set.md)) |
| **RFQ** (Request for Quotation) | Requirements are fixed and price is the main differentiator (e.g. scanners, scanning service by volume) | Precise specification, quantities, delivery terms ([RFQ template](rfq-template.md)) |
| **RFP** (Request for Proposal) | Need is clear, solution approach varies, quality matters as much as price | Business requirements, evaluation criteria and weights, scoring guide (this document) |

## 2. Background and scope (for the solicitation)
The Authority seeks a document capture and workflow solution to ingest scanned and digital HR documents, validate and route them to HR queues, and provide audit and reporting. Context: [BRD](../01-requirements/business-requirements-document.md).

## 3. Requirements
Requirement language: **Mandatory (M)** = failure to meet disqualifies or must be met before go-live; **Desirable (D)** = scored.

| ID | Type | Requirement | Traces to | Response format |
|---|---|---|---|---|
| RFP-M01 | M | Ingest PDF/TIFF from a monitored folder, a mailbox and a web upload | FR-05 | Yes/No + description |
| RFP-M02 | M | Classify documents from barcodes and from a naming convention | FR-06 | Yes/No + description |
| RFP-M03 | M | Validate metadata against reference data; quarantine failures with reason codes | FR-07, FR-08 | Yes/No + demo |
| RFP-M04 | M | Rule-based routing configurable by administrators without code | FR-09, FR-23 | Yes/No + demo |
| RFP-M05 | M | Role-based access to object and field level, including masking | FR-11, FR-12 | Yes/No + description |
| RFP-M06 | M | Immutable audit of state changes and document views, exportable | FR-13, FR-14 | Yes/No + sample export |
| RFP-M07 | M | Single sign-on with the Authority's identity provider | NFR-06 | Yes/No + standards supported |
| RFP-M08 | M | Encryption in transit and at rest; data hosted in an approved region | NFR-05 | Yes/No + attestation |
| RFP-D01 | D | Native reporting or open connector for Power BI | FR-15, FR-16 | Description |
| RFP-D02 | D | Optional OCR data extraction with confidence scores | GAP-05 | Description + accuracy evidence |
| RFP-D03 | D | Retention schedule support with disposition workflow | FR-20 | Description |
| RFP-D04 | D | WCAG 2.1 AA conformance report | NFR-04 | Conformance report |
| RFP-D05 | D | Sandbox environment for UAT and release testing | Section UAT | Description |

## 4. Vendor qualifications
References from two comparable public-sector or large-employer deployments; implementation team CVs; support model and hours; roadmap and release cadence; financial standing.

## 5. Evaluation approach
| Criterion | Weight | Scored by |
|---|---|---|
| Functional fit (mandatory + desirable) | 35% | BA, HR SMEs, via scripted demo |
| Security, privacy and compliance | 20% | Security, Legal |
| Implementation approach, team and plan | 15% | PMO, BA |
| Support, training and handover | 10% | HR, IT Support |
| Total cost of ownership (5 years) | 20% | Finance |

Scoring scale 0–5 with defined anchors (0 = not offered, 3 = meets, 5 = exceeds with evidence). Evaluators score independently, then moderate. Use the [scorecard workbook](vendor-evaluation-scorecard.xlsx).

## 6. Timeline (template)
Issue → clarification deadline → submission deadline → evaluation → scripted demos → reference checks → award recommendation → contract. Dates are set by Procurement.

## 7. Scripted demonstration scenarios
1. Ingest a mixed batch with one low-DPI scan, one unknown employee ID and one duplicate; show quarantine reasons.
2. A Hiring Manager attempts to open a restricted document; show denial and the audit entry.
3. An administrator changes a routing rule in production; show second-admin approval.
4. Produce a queue-ageing report from the demo data.

## 8. Pricing form (structure)
Licences per user/role; implementation; configuration and training; annual support; volume-based charges; optional OCR; exit and data-return costs.
