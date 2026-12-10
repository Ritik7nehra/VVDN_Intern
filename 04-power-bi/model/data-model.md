# Data Model

> Synthetic sample data. Star schema optimised for the KPIs in the [traceability matrix](../../02-business-analysis/01-requirements/requirements-traceability-matrix.md).

```mermaid
erDiagram
  DimDate ||--o{ FactRequisition : "CreatedDate (active)"
  DimDate ||--o{ FactRequisition : "ApprovedDate (inactive)"
  DimDate ||--o{ FactDocument : "ReceivedDate"
  DimDepartment ||--o{ FactRequisition : "DeptID"
  DimDocType ||--o{ FactDocument : "DocTypeCode"
  FactRequisition {
    string RequisitionID PK
    int DeptID FK
    date CreatedDate
    date ApprovedDate
    string Status
    decimal BudgetAmount
    int ApprovalLevels
  }
  FactDocument {
    string DocumentID PK
    date ReceivedDate
    string DocTypeCode FK
    string Channel
    int DPI
    int QualityScore
    string ExceptionReason
    datetime RoutedDateTime
    string Queue
    string Status
  }
  DimDocType {
    string DocTypeCode PK
    string DocTypeName
    string Restricted
    string RetentionClass
    string TargetQueue
    string Priority
  }
  DimDepartment {
    int DeptID PK
    string Department
  }
  DimDate {
    date Date PK
    string YearMonth
    int IsBusinessDay
  }
```

## Design notes
- **Star schema**: two fact tables (requisitions, documents) sharing a date dimension; single-direction one-to-many relationships.
- **Role-playing date**: `ApprovedDate` uses an inactive relationship activated in DAX with `USERELATIONSHIP` when needed.
- **Restricted types** appear only as counts and reason codes; the dashboard holds no document content or personal data (BR-05).
- **Row-level security** (production): hiring managers see their own department via a role filter on `DimDepartment[Department]`, mirroring BRL-10.
- **Refresh**: daily incremental refresh on `FactDocument` by `ReceivedDate`.
