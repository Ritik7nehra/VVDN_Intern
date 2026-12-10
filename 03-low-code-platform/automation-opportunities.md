# Workflow Optimisation and Automation Opportunities

> **Illustrative sample.** A backlog of improvement ideas identified while learning the low-code platform, scored like the gap register.

| # | Opportunity | Type | Benefit | Effort | Approach |
|---|---|---|---|---|---|
| A1 | Auto-assign exception items by reason code and workload | Workflow | Faster ownership (BRL-11) | Low | Assignment rules in workflow |
| A2 | Pre-fill onboarding checklist from offer data | Workflow | Fewer manual steps | Low | Use requisition/offer fields |
| A3 | Weekly digest of ageing items to queue owners | Notification | Proactive SLA management | Low | Scheduled summary |
| A4 | Scan-batch pre-check before upload | Automation | Catch bad files at the scanner | Low | [PowerShell batch check](../05-document-processing/powershell/Test-ScanBatch.ps1) |
| A5 | Scheduled role-permission report for access reviews | Automation | Audit evidence | Low | [PowerShell report](../05-document-processing/powershell/Export-RolePermissionReport.ps1) |
| A6 | Standard file renaming of scanner output | Automation | Consistent names (BRL-07) | Low | [PowerShell rename](../05-document-processing/powershell/Invoke-ScanFileRename.ps1) |
| A7 | OCR extraction of metadata with confidence thresholds | Automation | Removes re-keying (GAP-05) | High | Evaluate after intake quality baseline |
| A8 | Self-service status for candidates | Experience | Fewer status enquiries | Medium | Later release |
