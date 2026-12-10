# 06 · UAT and Test Case Development

| Artifact | Description |
|---|---|
| [UAT plan](uat-plan.md) | Scope, approach, entry/exit criteria, severity matrix, roles, SaaS release approach |
| [Test cases (readable)](test-cases.md) | 41 cases: functional, negative, security, performance, usability |
| [Test cases (CSV)](test-cases.csv) | Same cases with columns for status, actual result, defect, tester, date |
| [Defect log template](defect-log-template.csv) | Severity-based log |
| [UAT summary and sign-off](uat-signoff-template.md) | Results, open items, go/no-go |
| [SaaS release regression checklist](saas-release-regression-checklist.md) | Repeatable check for each vendor release |

**Design principles**
- Every test case traces to a requirement and a user story; every requirement has a test (enforced by [`tools/build_artifacts.py`](../tools/build_artifacts.py)).
- Negative and security cases are first-class (16 of the 41), because the main risks are bad documents and exposed data.
- Cases are written so a business user can execute them without help: preconditions, steps, expected result.
- Status is **Not Run**: this is a prepared test set, not a record of executed results.
