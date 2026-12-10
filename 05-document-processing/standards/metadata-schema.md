# Metadata Schema

| Field | Type | Required | Format / rule | Source | Validation |
|---|---|---|---|---|---|
| EmployeeID | string | Yes | `E` + 6 digits, e.g. E104233 | Cover sheet / filename | Must exist in employee master (UNKNOWN_EMPLOYEE) |
| DocType | string | Yes | Code from [document-types.csv](document-types.csv) | Barcode / filename | Must be in controlled list (INVALID_DOCTYPE) |
| ReceivedDate | date | Yes | `YYYY-MM-DD`, not in the future | System / cover sheet | Valid calendar date |
| Sequence | integer | Yes | 2 digits, from 01 | Filename | Increments per employee/type/date |
| RequisitionID | string | Pre-hire docs | `REQ-` + digits | Cover sheet | Must exist and be Approved |
| DPI | integer | Yes (scans) | ≥ 300 | Scanner | LOW_QUALITY if below |
| QualityScore | integer | Yes (scans) | 0–100, ≥ 70 | Scanner / reviewer | LOW_QUALITY if below |
| Channel | enum | Yes | Scanner / Email / Web upload | System | n/a |
| RetentionClass | string | Derived | R3 / R7 / R10 | From document type | Assigned at classification |
| Restricted | boolean | Derived | From document type | Reference data | Drives access (BRL-09) |

**Filename convention (BRL-07):** `{EmployeeID}_{DocType}_{YYYYMMDD}_{Seq}.pdf`, e.g. `E104233_OFFERACC_20260312_01.pdf`.

**Duplicate rule (BRL-08):** same EmployeeID + DocType + date, or identical file content, is flagged POSSIBLE_DUPLICATE; the first item is kept.
