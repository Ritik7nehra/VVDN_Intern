// Power Query (M): load and shape the synthetic CSVs.
// Create a parameter named DataFolder (Text) e.g. "C:\\meridian\\data\\" and paste each query.

// ---- FactDocument ----
let
    Source   = Csv.Document(File.Contents(DataFolder & "FactDocument.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed    = Table.TransformColumnTypes(Promoted, {
                  {"DocumentID", type text}, {"ReceivedDate", type date}, {"DocTypeCode", type text},
                  {"Channel", type text}, {"DPI", Int64.Type}, {"QualityScore", Int64.Type},
                  {"FileSizeMB", type number}, {"ExceptionReason", type text},
                  {"RoutedDateTime", type datetime}, {"ResolvedDate", type date},
                  {"Queue", type text}, {"Status", type text}}),
    // Blank strings become null so ISBLANK / COUNT behave predictably
    CleanReason = Table.ReplaceValue(Typed, "", null, Replacer.ReplaceValue, {"ExceptionReason"}),
    // Defensive data-quality rules mirroring BRL-04..BRL-06
    FlagBadDPI  = Table.AddColumn(CleanReason, "DPI Below Standard", each [DPI] < 300, type logical),
    Distinct    = Table.Distinct(FlagBadDPI, {"DocumentID"})
in
    Distinct

// ---- FactRequisition ----
let
    Source   = Csv.Document(File.Contents(DataFolder & "FactRequisition.csv"), [Delimiter = ",", Encoding = 65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed    = Table.TransformColumnTypes(Promoted, {
                  {"RequisitionID", type text}, {"DeptID", Int64.Type}, {"CreatedDate", type date},
                  {"ApprovedDate", type date}, {"Status", type text}, {"BudgetAmount", Currency.Type},
                  {"ApprovalLevels", Int64.Type}}),
    Valid    = Table.SelectRows(Typed, each [ApprovedDate] = null or [ApprovedDate] >= [CreatedDate])
in
    Valid

// ---- Dimensions (DimDate, DimDepartment, DimDocType): same pattern ----
let
    Source   = Csv.Document(File.Contents(DataFolder & "DimDocType.csv"), [Delimiter = ",", Encoding = 65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true])
in
    Promoted
