# Administrator Runbook and Operational Handover

> **Illustrative sample.** Written as the solution transitions to operational support (BR-12).

## 1. Ownership
| Area | Owner | Backup |
|---|---|---|
| Platform configuration | Platform Administrator | Second administrator |
| Routing rules and document types | HR Operations Lead (business) / Platform Administrator (technical) | HR Specialist lead |
| Roles and access reviews | HR Operations Lead + Security | Platform Administrator |
| Dashboards and datasets | BI analyst | Business Analyst |
| Training content | HR Operations Lead | Business Analyst |

## 2. Daily, weekly and monthly checks
| Frequency | Check | Where | Action if abnormal |
|---|---|---|---|
| Daily | Intake job ran; ingest count within expected range | Processing log | Re-run job; escalate if repeated |
| Daily | Exception queue: unowned items, items older than 3 days | Exception queue | Assign; chase owner |
| Weekly | SLA compliance and open items > 2 days | Operations dashboard | Rebalance work; investigate reasons |
| Weekly | Failed notifications | Platform log | Fix address/config |
| Monthly | Access review: leavers, role changes | Roles report ([PowerShell](../05-document-processing/powershell/Export-RolePermissionReport.ps1)) | Remove or adjust access |
| Monthly | Reference data review (document types, routing) | Admin console | Update via change request |
| Each release | Regression test, role review | [UAT plan](../06-uat-testing/uat-plan.md) | Hold release if High defects open |

## 3. Change management
1. Raise a change request with business reason and linked requirement/rule.
2. Configure in the **test** environment; run the affected test cases.
3. Second administrator approves (BRL-14); schedule production change outside peak windows.
4. Log the change; update documentation and, if user-visible, the quick-reference guides.

## 4. Troubleshooting guide
| Symptom | Likely cause | Check | Fix |
|---|---|---|---|
| Documents not appearing | Intake job stopped or file in wrong folder | Processing log, folder | Restart job; move file |
| Many LOW_QUALITY exceptions | Scanner settings changed | Sample the scans, DPI | Reset scanner profile to 300 DPI |
| UNKNOWN_EMPLOYEE spike | Master data not refreshed | Reference data timestamp | Refresh; reprocess |
| User cannot see a queue | Role/group mismatch | Matrix, user's groups | Correct group; log change |
| Approver not notified | Delegation or mail config | Delegation list, mail log | Correct delegation |
| Dashboard stale | Refresh failed | Refresh history | Re-run; check credentials |

## 5. Knowledge transfer plan
Week 1 shadow · Week 2 administrator leads with BA beside · Week 3 administrator solo with BA on call · Sign-off by HR Operations Lead when the checklist below is complete.

- [ ] Administrator completed all runbook tasks once unaided
- [ ] Second administrator trained and able to approve changes
- [ ] Access review run once
- [ ] Release regression run once
- [ ] Contact list and escalation path confirmed

## 6. Support model
Tier 1: HR champions (how-to). Tier 2: Platform administrators (configuration, access). Tier 3: Vendor (platform defects). Target response times are set in the support agreement.
