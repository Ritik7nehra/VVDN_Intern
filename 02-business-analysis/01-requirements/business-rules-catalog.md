# Business Rules Catalogue
> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study built to demonstrate business-analysis practice. It contains no real organisation data.

Business rules are kept separate from requirements so that they can change without rewriting the requirement. Rule parameters (thresholds, SLAs) are **configurable** in the administrator console (FR-23).

| ID | Category | Rule | Implemented by |
|---|---|---|---|
| BRL-01 | Approval | Requisitions up to $50,000 annual budget need Hiring Manager + HR approval; above $50,000 and up to $150,000 add Department Head; above $150,000 add Finance Approver. | FR-02 |
| BRL-02 | Approval | A user cannot approve a requisition they created (segregation of duties). | FR-02, FR-03 |
| BRL-03 | Approval | An approval request unanswered for 2 business days escalates to the approver's delegate or manager. | FR-19 |
| BRL-04 | Metadata | Every document requires employee ID, document type and received date; pre-hire documents also require requisition ID. | FR-07 |
| BRL-05 | Metadata | Document type must come from the controlled document-type list. | FR-07 |
| BRL-06 | Scan quality | Scans must be at least 300 DPI, PDF or TIFF, no larger than 25 MB, and legible (quality score of 70 or above). | FR-07, FR-08 |
| BRL-07 | Naming | Filename convention: {EmployeeID}_{DocType}_{YYYYMMDD}_{Seq}.pdf  e.g. E104233_OFFERACC_20260312_01.pdf | FR-06 |
| BRL-08 | Duplicates | A document with the same employee, type and received date as an existing item is flagged as a possible duplicate, never overwritten. | FR-07, FR-08 |
| BRL-09 | Access | Restricted document types (identity verification, background check, medical) are visible only to HR Specialists and HR Operations Leads. | FR-11, FR-12 |
| BRL-10 | Access | Hiring Managers see only requisitions from their own department and the non-restricted documents of their candidates. | FR-11 |
| BRL-11 | Exceptions | Exception items are assigned within 1 business day and resolved within 3 business days. | FR-17, FR-19 |
| BRL-12 | Priority | Offer-acceptance and identity-verification documents are priority items with a 1 business day routing SLA. | FR-10 |
| BRL-13 | Retention | Retention class is set per document type; disposition requires HR Operations Lead approval. | FR-20 |
| BRL-14 | Administration | Production configuration changes are logged and require approval from a second administrator. | FR-23 |
