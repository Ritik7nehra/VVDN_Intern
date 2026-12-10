# 05 · Document Processing Quality and PowerShell Automation

> Part of the fictional *Project Meridian* case study. Sample data is synthetic.

This module covers two skills: **evaluating scanned documents and digital outputs** for formatting accuracy, metadata capture, data quality and readiness for automated routing, and **using PowerShell to automate the manual checks**.

## Standards
| Document | Purpose |
|---|---|
| [Scan quality criteria](standards/scan-quality-criteria.md) | What "good" means: resolution, legibility, format, size, orientation |
| [Metadata schema](standards/metadata-schema.md) | Required fields, formats and validation rules |
| [Routing readiness checklist](standards/routing-readiness-checklist.md) | Reviewer checklist used when sampling batches and digital outputs |
| [Document types](standards/document-types.csv) | Controlled list with restricted flag, retention class, target queue, priority |

## PowerShell scripts
| Script | What it does | Rules |
|---|---|---|
| [`Test-ScanBatch.ps1`](powershell/Test-ScanBatch.ps1) | Pre-checks a batch: filename, extension, size, metadata, employee, type, DPI/quality, duplicates; CSV report; optional `-QuarantinePath` with `-WhatIf` | BRL-04…08 |
| [`Invoke-ScanFileRename.ps1`](powershell/Invoke-ScanFileRename.ps1) | Renames raw scanner output to the standard convention from a mapping CSV; never overwrites; `-WhatIf`; audit log | BRL-07 |
| [`Export-RolePermissionReport.ps1`](powershell/Export-RolePermissionReport.ps1) | Colour-coded HTML access review from the roles matrix; flags design-rule breaches | BRL-02, BRL-09, BRL-14 |
| [`Get-QueueAgeingReport.ps1`](powershell/Get-QueueAgeingReport.ps1) | Open items by queue and age band for KPI-03 | KPI-03 |

All scripts use parameter validation, comment-based help (`Get-Help .\Test-ScanBatch.ps1 -Full`), `ShouldProcess` for anything that changes files, and exit codes suitable for scheduled runs.

### Try it on the sample batch
```powershell
cd 05-document-processing\powershell
.\Test-ScanBatch.ps1 -BatchPath ..\sample-batch\incoming -MetadataCsv ..\sample-batch\metadata.csv `
    -EmployeeMasterCsv ..\sample-batch\employee-master.csv -DocTypeCsv ..\standards\document-types.csv
```
The [sample batch](sample-batch) has 13 files with deliberately seeded defects. Expected result: **5 PASS, 8 FAIL (38.5% first-pass yield)**.

| File | Expected result |
|---|---|
| `E104233_OFFERACC_20260312_01.pdf`, `E104233_W4TAX_20260312_01.pdf`, `E100872_BENENR_20260313_01.pdf`, `E100311_IDVERIFY_20260314_01.pdf`, `E100455_DIRDEP_20260314_01.pdf` | PASS |
| `E100872_BENENR_20260313_02.pdf` | FAIL: POSSIBLE_DUPLICATE (same employee/type/date) |
| `E100455_DIRDEP_20260314_02.pdf` | FAIL: POSSIBLE_DUPLICATE (identical content as `_01`) |
| `scan_0007.pdf` | FAIL: INVALID_FILENAME; MISSING_METADATA |
| `E999999_W4TAX_20260315_01.pdf` | FAIL: UNKNOWN_EMPLOYEE |
| `E100644_PAYSLIP_20260315_01.pdf` | FAIL: INVALID_DOCTYPE |
| `E100790_EMERCON_20260316_01.jpg` | FAIL: INVALID_EXTENSION |
| `E100790_POLICYACK_20260316_01.pdf` | FAIL: LOW_QUALITY (150 DPI) |
| `E100901_EDUCERT_20260316_01.pdf` | FAIL: MISSING_METADATA |

`python tools/check_sample_batch.py` reproduces this table independently, so the PowerShell output can be compared against it.

Other scripts:
```powershell
.\Export-RolePermissionReport.ps1 -MatrixCsv ..\..\03-low-code-platform\roles-permissions.csv   # expect 0 findings
.\Get-QueueAgeingReport.ps1 -DocumentCsv ..\..\04-power-bi\data\FactDocument.csv -AsOfDate 2026-11-30  # expect 44 open items; Compliance 11, Payroll 11, Onboarding 10, Benefits 5, Recruitment 4, Offers 3
```

> **Status:** I could not execute PowerShell in the environment where these files were authored. The expected outputs above come from an independent Python implementation of the same rules (`tools/check_sample_batch.py`) and pandas. Run the scripts once on PowerShell 5.1 or 7 and compare before relying on them.

## Why automate these checks
Manual inspection finds bad scans after they have travelled to a specialist's queue. Running these checks at the scanner, before upload, moves the failure to the cheapest place to fix it and produces the reason codes the dashboards report on.
