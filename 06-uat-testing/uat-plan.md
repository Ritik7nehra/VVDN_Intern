# User Acceptance Test (UAT) Plan

> **Illustrative sample** for the fictional *Project Meridian*. Covers UAT for the low-code HR workflows and the document-processing automation, and the approach for subsequent SaaS releases.

## 1. Objectives
Confirm that the solution meets the business requirements in real working conditions, that each user group can complete its tasks, and that the business is ready to accept the release.

## 2. Scope
| In scope | Out of scope |
|---|---|
| Requisition workflow (FR-01…FR-04) | Platform vendor's internal infrastructure testing |
| Intake, validation, routing, exceptions (FR-05…FR-10, FR-17, FR-18) | Payroll integration (not in release) |
| Roles, masking, audit (FR-11…FR-14) | Load beyond NFR-02/NFR-03 targets |
| Dashboards (FR-15, FR-16) | |
| SLA reminders, retention, onboarding, admin console, help (FR-19…FR-24) | |

Test basis: [user stories and acceptance criteria](../02-business-analysis/01-requirements/user-stories-and-acceptance-criteria.md); cases in [test-cases.md](test-cases.md) ([CSV](test-cases.csv)). Coverage is demonstrated in the [traceability matrix](../02-business-analysis/01-requirements/requirements-traceability-matrix.md).

## 3. Approach
| Activity | Detail |
|---|---|
| Test case design | Derived from acceptance criteria; positive, negative, security, usability and performance cases; priorities High/Medium/Low |
| Test data | Synthetic employees, documents and requisitions covering each reason code; a known-answer dataset for dashboards; the [sample batch](../05-document-processing/sample-batch) pattern for intake |
| Environments | UAT environment mirrors production configuration; refreshed reference data; no real personal data |
| Testers | HR Coordinators, HR Specialists, Hiring Managers, an Approver, Auditor representative, Platform Administrator |
| Execution | Scripted sessions per role (half-day), plus one exploratory session; results logged against case IDs |
| Defects | Logged in the [defect log](defect-log-template.csv), triaged daily by BA + PM |
| Reporting | Daily pass/fail/blocked count; end-of-UAT summary |

## 4. Entry criteria
- [ ] Build deployed to UAT; configuration matches design
- [ ] Reference data (document types, routing table, employee test master) loaded
- [ ] Test cases reviewed by HR Operations Lead
- [ ] Testers identified, trained on the test process, accounts and roles provisioned
- [ ] No open Critical defects from system testing

## 5. Exit criteria
- [ ] 100% of High-priority cases executed; ≥ 95% overall executed
- [ ] 100% of High-priority cases passed or accepted with workaround by HR Operations Lead
- [ ] No open Critical or High defects without an approved workaround
- [ ] Security cases (TC-009, 024-026, 028, 029, 038) all passed
- [ ] Dashboard figures reconcile to the known-answer data (TC-030, TC-031)
- [ ] Sign-off obtained ([sign-off form](uat-signoff-template.md))

## 6. Defect severity and response
| Severity | Definition | Example | Target |
|---|---|---|---|
| Critical | Blocks a core process or exposes restricted data | Hiring Manager can see identity documents | Fix before continuing |
| High | Core function wrong, workaround exists | Wrong approval chain for $120k | Fix before go-live |
| Medium | Function partly wrong or confusing | Reason code text unclear | Fix or schedule |
| Low | Cosmetic | Misaligned label | Backlog |

## 7. Roles
| Role | Responsibility |
|---|---|
| Business Analyst | Writes test cases, prepares data, coordinates UAT, triages defects, reports |
| Testers (business) | Execute cases, record results honestly, raise defects with evidence |
| HR Operations Lead | Accepts results and signs off |
| Project Manager | Schedule, resources, go/no-go |
| Platform Administrator | Environment, fixes, deployments |

## 8. Schedule (template)
Prep (1 week) → Tester briefing (0.5 day) → Round 1 execution (3–4 days) → Fix cycle (2–3 days) → Round 2 / regression (2 days) → Summary and sign-off (1 day).

## 9. SaaS release testing (ongoing)
For each vendor release: read release notes → list impacted functions → run the **High-priority regression set** plus cases for changed areas in the vendor sandbox → run [`Test-ScanBatch.ps1`](../05-document-processing/powershell/Test-ScanBatch.ps1) on the sample batch → check roles with [`Export-RolePermissionReport.ps1`](../05-document-processing/powershell/Export-RolePermissionReport.ps1) → confirm dashboards still refresh → record go/no-go. See the [release regression checklist](saas-release-regression-checklist.md).

## 10. Risks
| Risk | Mitigation |
|---|---|
| Testers lack time | Role-based half-day sessions booked early; backfill agreed |
| Test data does not cover edge cases | Seed every reason code; review with HR |
| Late requirement changes | Change control; re-baseline affected cases |
