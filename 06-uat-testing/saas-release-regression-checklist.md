# SaaS Release Regression Checklist

Use for every vendor-driven release. Record the release number, date and outcome in the release log.

**Before testing**
- [ ] Release notes read; changed and deprecated features listed
- [ ] Impacted requirements and test cases identified via the [traceability matrix](../02-business-analysis/01-requirements/requirements-traceability-matrix.md)
- [ ] Sandbox refreshed with test data; test accounts for each role available

**Regression set (always run)**
- [ ] TC-001, 006, 009: submit, approve, no self-approval
- [ ] TC-011, 015, 017, 019: ingest, quarantine unknown employee, low quality, duplicate
- [ ] TC-021, 023: routing and priority
- [ ] TC-024, 025, 028, 029: restricted access, masking, audit
- [ ] TC-030, 031: dashboards reconcile
- [ ] Sample batch result unchanged (5 PASS / 8 FAIL), role report shows no findings

**Targeted tests**
- [ ] Cases for every changed feature (list): ______

**Decision**
☐ Go ☐ Go with conditions ☐ Hold. Notify HR Operations Lead and update quick-reference guides if the UI changed.
