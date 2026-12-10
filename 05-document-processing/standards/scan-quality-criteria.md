# Scan Quality Criteria

| Criterion | Standard | How to check | Failure reason code |
|---|---|---|---|
| Resolution | 300 DPI minimum (400–600 for small print or IDs) | Scanner profile; file properties | LOW_QUALITY |
| Format | PDF (preferably PDF/A) or TIFF; no JPEG/HEIC for document scans | Extension and file signature | INVALID_EXTENSION |
| File size | 25 MB maximum per document | File properties | FILE_TOO_LARGE |
| Legibility | Quality score ≥ 70; all text readable at 100% zoom | Visual spot-check + scanner quality score | LOW_QUALITY |
| Completeness | All pages present, in order; no cropped edges or signatures | Page count vs cover sheet | MISSING_PAGES (manual) |
| Orientation | Upright, deskewed | Visual | LOW_QUALITY |
| Colour mode | Greyscale or black-and-white for text; colour only if the content needs it | Scanner profile | n/a (guidance) |
| Barcode | Cover-sheet barcode readable | Ingestion log | UNCLASSIFIED |
| Separation | One logical document per file; no mixed document types | Visual | INVALID_DOCTYPE |

## Sampling approach when assessing a new scanning process
1. Take a random sample of at least 5% of the batch, minimum 30 documents, across scanners and operators.
2. Score each against the table; record defects by reason code.
3. Report **first-pass yield** and the top two reasons (Pareto). Fix the largest cause first (usually scanner profile or operator guidance).
4. Re-sample after the fix to confirm improvement.
