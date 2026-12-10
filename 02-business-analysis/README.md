# 02 · Workstream B: Business Analysis, Reporting and Delivery (Project Meridian)

*Part of the same VVDN Technologies internship as [workstream A](../01-ml-engineering/README.md): the analysis, requirements, reporting, testing and training work I did alongside the machine-learning project.*

> **A sanitised, end-to-end case study** that recreates the method of that work with a fictional organisation: *HR Hiring Workflow and Document Processing Modernisation* at Northfield Regional Authority. It demonstrates how I elicit, analyse, document and validate requirements, and carry them through design, testing, reporting and training. Everything is illustrative and contains no confidential or real organisation data.

![To-Be process](02-process-modeling/to-be-process.png)

## The golden thread
Every artifact links to the next, and the generator in [`tools/`](../tools) fails if a requirement has no story or no test.

```
Gap  →  Business requirement  →  Functional requirement  →  User story + acceptance criteria  →  Test case  →  KPI / dashboard
```

| Stage | Artifact | Key numbers |
|---|---|---|
| Discover | [As-Is process](02-process-modeling/as-is-process.md), [Stakeholder register + RACI](05-stakeholder-engagement/stakeholder-register-and-raci.md), [Workshop playbook](05-stakeholder-engagement/workshop-playbook.md) | 10 session types |
| Analyse | [Gap analysis](03-gap-analysis/gap-analysis.md), [gap register](03-gap-analysis/gap-register.csv) | 14 scored gaps |
| Specify | [BRD](01-requirements/business-requirements-document.md), [Functional + NFR](01-requirements/functional-requirements.md), [Business rules](01-requirements/business-rules-catalog.md), [User stories](01-requirements/user-stories-and-acceptance-criteria.md) | 12 BR · 24 FR · 8 NFR · 14 rules · 18 stories |
| Trace | [Traceability matrix](01-requirements/requirements-traceability-matrix.md) | BR → FR → story → test → KPI |
| Design | [To-Be process](02-process-modeling/to-be-process.md), [Roles and permissions](../03-low-code-platform/roles-and-permissions-matrix.md), [Workflow specs](../03-low-code-platform/workflow-design-specs.md) | 10 roles × 10 objects |
| Procure | [RFP requirements](04-procurement/rfp-business-requirements.md), [RFQ](04-procurement/rfq-template.md), [RFI](04-procurement/rfi-question-set.md), [Scorecard](04-procurement/vendor-evaluation-scorecard.xlsx) | Weighted evaluation |
| Verify | [UAT plan](../06-uat-testing/uat-plan.md), [41 test cases](../06-uat-testing/test-cases.md) | 100% requirement coverage |
| Report | [Power BI package](../04-power-bi/README.md) | 7 KPIs |
| Enable | [Training and change](../07-training-and-change/README.md), [Admin runbook](../03-low-code-platform/admin-runbook.md) | 3 audiences |

## How I work
1. **Start from the problem, not the tool.** Observe the real process before proposing anything.
2. **Make rules explicit.** Business rules are catalogued separately and parameterised.
3. **Write testable requirements.** Acceptance criteria are Given/When/Then so UAT scripts fall out of them.
4. **Trace everything.** Coverage is enforced by code, not asserted.
5. **Plan adoption early.** Training and handover are scheduled before UAT, not after go-live.
