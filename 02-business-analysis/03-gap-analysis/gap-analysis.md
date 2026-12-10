# Gap Analysis: Current State vs Target State
> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

## Method
1. **Observe**: shadowed coordinators, specialists and hiring managers; sampled scanned batches; collected the forms and mailboxes in use.
2. **Model**: documented the [As-Is process](../02-process-modeling/as-is-process.md) and agreed the [To-Be process](../02-process-modeling/to-be-process.md) in workshops.
3. **Compare**: for each process step, recorded current state vs target state, the risk of leaving it, and a recommendation linked to a business requirement.
4. **Score**: *Impact* (1–5, judged with HR leadership) and *Effort* (1–5, judged with the delivery team). **Priority score = Impact × (6 − Effort)**, so high-impact, low-effort gaps rank first.
5. **Sequence** into delivery waves: Wave 1 ≥ 15, Wave 2 = 9–14, Wave 3 < 9.

Scores are analyst and stakeholder judgments, not measurements; they are recorded so the reasoning can be challenged and re-scored as facts emerge.

![Impact vs effort](gap-prioritisation.png)

## Summary
- **14 gaps** across efficiency, risk, quality, visibility, compliance, user experience and change readiness.
- **4 gaps carry high risk** (audit, routing knowledge held by one person, open access, support readiness). These are sequenced into Wave 1 because they are cheap to close relative to their exposure.
- The full register, with current/target state for each gap, is in [`gap-register.csv`](gap-register.csv).

## Gaps by wave

### Wave 1: do first
| Gap | Area | Current state | Target state | Risk | Impact | Effort | Score | Recommendation | BR |
|---|---|---|---|---|---|---|---|---|---|
| GAP-02 | Audit | No reliable record of who approved what and when; email is the evidence. | Immutable audit log of state changes and document access. | High | 5 | 2 | 20 | Enable platform audit logging from day one (FR-13, FR-14). | BR-06 |
| GAP-06 | Routing | One coordinator knows where each document goes; no written routing rules. | Documented routing table executed by the platform. | High | 5 | 2 | 20 | Define routing table with HR; configure rules (FR-09). | BR-04 |
| GAP-04 | Metadata | File names and metadata are inconsistent; the same document type has many labels. | Controlled document-type list and naming convention (BRL-05, BRL-07). | Medium | 4 | 2 | 16 | Publish the naming standard; validate at intake (FR-07). | BR-03 |
| GAP-08 | SLA | No SLA targets or reminders; stalled approvals are found by complaint. | SLA targets with reminders and escalation. | Medium | 4 | 2 | 16 | Configure reminders and escalation (FR-19). | BR-09 |
| GAP-09 | Scan quality | Illegible or low-resolution scans are discovered when a specialist opens them. | Quality gate at intake with a rework loop. | Medium | 4 | 2 | 16 | Validate DPI/size/quality; quarantine with reason (FR-08, FR-18). | BR-08 |
| GAP-13 | Training | No role-based training or quick-reference guides exist. | Training for HR staff, hiring managers and employees before go-live. | Medium | 4 | 2 | 16 | Training plan and guides (see 07-training-and-change). | BR-12 |
| GAP-14 | Support | Configuration knowledge would sit with the delivery team after go-live. | Documented admin runbook and a trained internal administrator. | High | 4 | 2 | 16 | Runbook, shadowing and second-admin approval (FR-23). | BR-12 |
| GAP-01 | Requisitions | Requisitions are raised on paper/Word forms and approved by email chains. | Single digital requisition with automatic approval routing. | Medium | 5 | 3 | 15 | Implement requisition workflow with threshold-based approval chain (FR-01..FR-03). | BR-01 |
| GAP-03 | Intake | Staff open, read and classify each scanned file manually. | Barcode/filename classification at intake. | Medium | 5 | 3 | 15 | Cover-sheet barcodes plus filename fallback (FR-06). | BR-02 |
| GAP-07 | Security | Shared mailbox and network folder are open to the whole HR team, including restricted documents. | Role-based access with restricted document types. | High | 5 | 3 | 15 | Roles-and-permissions matrix; masking (FR-11, FR-12). | BR-05 |

### Wave 2: next
| Gap | Area | Current state | Target state | Risk | Impact | Effort | Score | Recommendation | BR |
|---|---|---|---|---|---|---|---|---|---|
| GAP-10 | Reporting | Reports are hand-built from spreadsheets once a month. | Self-service Power BI dashboards on live data. | Medium | 4 | 3 | 12 | Build requisition and processing dashboards (FR-15, FR-16). | BR-07 |
| GAP-11 | Retention | No retention class on documents; disposal is ad hoc. | Retention class assigned at intake; disposition review list. | Medium | 3 | 3 | 9 | Retention tagging (FR-20); legal to confirm schedule. | BR-10 |
| GAP-12 | Onboarding | New hires email HR to ask what is outstanding. | Self-service onboarding checklist. | Low | 3 | 3 | 9 | Generate checklist on acceptance (FR-21, FR-22). | BR-11 |

### Wave 3: later / evaluate
| Gap | Area | Current state | Target state | Risk | Impact | Effort | Score | Recommendation | BR |
|---|---|---|---|---|---|---|---|---|---|
| GAP-05 | Data entry | Metadata is retyped from scans into a spreadsheet. | Metadata captured from barcode/cover sheet and validated against reference data. | Medium | 4 | 4 | 8 | Phase 1 barcode capture; evaluate OCR in phase 2. | BR-03 |

## Recommendations in one paragraph
Close the control gaps first (audit trail, role-based access, documented routing); they are low effort and remove the largest exposure. In parallel, deliver the requisition workflow and automatic intake classification, which remove the most manual work. Add dashboards as soon as there is data to report, then evaluate OCR extraction only once intake quality is measured. Training and an administrator runbook are scheduled before UAT, not after go-live.
