# HR Staff Guide: Document Intake, Exceptions and Queues

> Illustrative training material. Screen names are generic; align labels with the configured platform.

## Your daily routine
1. **Scan** with the standard profile (300 DPI, PDF) and a barcode cover sheet for each document set.
2. **Check the intake log** at the start and end of the day: did every batch ingest?
3. **Work the exception queue** first (oldest first), then your own queue (priority items first).
4. **Review the dashboard** weekly: open items over 2 days, first-pass yield, top exception reasons.

## Scanning checklist
- [ ] 300 DPI or higher, PDF or TIFF
- [ ] Barcode cover sheet on top of each document set
- [ ] One document type per file
- [ ] Pages upright and complete; signatures not cropped
- [ ] File name `EmployeeID_DocType_YYYYMMDD_Seq.pdf` if you name files yourself

## Exceptions: what they mean and what to do
| Reason code | Meaning | What to do |
|---|---|---|
| LOW_QUALITY | Resolution or legibility too low | Rescan at 300 DPI+; resubmit against the item |
| MISSING_METADATA | Employee ID, type or date missing | Add from the source document; resubmit |
| UNKNOWN_EMPLOYEE | Employee ID not in master | Check the ID; if correct, ask HR data owner to add |
| INVALID_DOCTYPE | Type not in controlled list | Select correct type; request new type via change request |
| POSSIBLE_DUPLICATE | Same employee/type/date exists | Compare; keep the correct one, close the other with a note |
| FILE_TOO_LARGE | Over 25 MB | Rescan in greyscale/black-and-white; split if needed |
| NO_ROUTING_RULE | No queue defined for this type | Tell the HR Operations Lead; item routed manually meanwhile |
| UNCLASSIFIED | No barcode and no valid file name | Add cover sheet or rename; resubmit |

Rules: assign yourself within **1 business day**; resolve within **3 business days** (BRL-11).

## Priority items
Offer acceptance and identity verification show a **Priority** badge and have a **1 business day** routing target. Work them first.

## Restricted documents
Identity verification, background-check consent and medical declarations are restricted. Only HR Specialists and the HR Operations Lead can open them. **Never** forward them by email or save copies locally. Every view is logged.

## Getting help
Tier 1: your HR champion · Tier 2: platform administrator · Use the Help link on each screen.
