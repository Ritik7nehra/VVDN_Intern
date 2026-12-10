# tools

| Script | Purpose |
|---|---|
| `case_data.py` | Single source of truth for the case study (requirements, rules, stories, tests, gaps, roles) |
| `build_artifacts.py` | Generates the Markdown/CSV artifacts and gap chart; **asserts** every FR has a story and test, and every story has a test |
| `generate_synthetic_data.py` | Seeded synthetic data for the Power BI sample |
| `build_dashboard_preview.py` | Computes the 7 KPIs and renders the two-page dashboard preview |
| `check_sample_batch.py` | Python cross-check of the PowerShell batch-validation rules on the sample batch |
| `check_repo.py` | Checks that every relative Markdown link resolves |
