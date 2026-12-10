<p align="center"><img src="assets/banner.svg" alt="Ritik: Machine Learning and Deep Learning Intern, VVDN Technologies" width="100%"></p>

# Internship Portfolio · Machine Learning & Deep Learning Intern, VVDN Technologies

**Role:** Machine Learning and Deep Learning Intern · **Organisation:** VVDN Technologies · **Period:** 01 Nov 2023 – 31 Dec 2023

This is **one internship** with two workstreams. The core of the role was a machine-learning project on energy data. Around it, I carried out the analysis, requirements, reporting, testing and training work that takes a model or a system from idea to something people can use. This repository shows both, and how I work.

| Workstream | What it covers | Start here |
|---|---|---|
| **A · Machine learning and data** | Requirements from stakeholders, work with global teams, ground-truth data labelling, and five tuned regression models that predict power plant output (random forest R² 96.16%). Extended after the internship with data-quality checks, tuned models (96.97% R²), tests, an API, SQL and evaluation work | [Folder 01 and the ML skills map](01-ml-engineering/README.md#beyond-the-internship-ml-engineering-extensions) |
| **B · Business analysis, reporting and delivery** | Gap analysis, requirements and user stories, RFP/RFQ/RFI inputs, workshops, low-code configuration, roles and permissions, Power BI, scanned-document evaluation, PowerShell automation, UAT and training | [Case study overview](02-business-analysis/README.md) |

> **A note on authenticity.** The internship letter and report in `01-ml-engineering/certificates` and `reports`, and the original modelling work, are my real internship records. Workstream B is shown through a **sanitised, illustrative case study** (*Project Meridian*: a fictional organisation, synthetic data and templates). It shows the method and quality of that work and contains no employer-confidential material; its numbers are sample values, not results I am claiming. The ML-engineering extensions in folder 01 were built after the internship with agentic coding tools, and each is labelled with whether it was run.

---

## What I did in the internship

**Workstream A · Machine learning and data**
- **Gathered requirements from stakeholders**, worked with **global teams**, and **labelled data to create ground-truth datasets** for energy projects.
- **Tuned five regression models** to predict power plant output from temperature, pressure, humidity and exhaust vacuum; the **random forest scored R² 96.16%**.
- Documented the method and findings in a formal report.

**Workstream B · Business analysis, reporting and delivery** (working with the Project Manager, Portfolio Manager and business stakeholders)
- Performed **gap analysis** to identify process inefficiencies, risks and improvement opportunities, and recommended solutions to improve operational effectiveness and user experience.
- **Elicited, analysed, validated and documented** business, functional and system requirements, including user stories, acceptance criteria and business rules.
- Documented business requirements for **procurement solicitation documents** (RFPs, RFQs, RFIs).
- **Planned, facilitated and led** stakeholder workshops, requirements-gathering sessions, process-discovery meetings and working sessions.
- Built working knowledge of the **low-code platform** and identified workflow-optimisation and automation opportunities; **analysed and documented system roles and permissions**.
- Designed, developed and maintained **Power BI** reports and dashboards for project reporting and operational metrics.
- **Evaluated scanned documents and digital outputs** for formatting accuracy, metadata capture, data quality and readiness for automated routing.
- Learned and supported **PowerShell** automation scripts to replace manual processes.
- Created **test cases** and supported **UAT** for SaaS releases and document-processing workflows.
- Created **training guides and communications**, and trained HR staff, hiring managers and employees as the system and workflows were deployed.
- Supported hands-on **configuration** and **solution administration** as the solution moved into operational support.

**Not covered here:** recommender, NLP or sequential-data models, and PyTorch/TensorFlow results. A scikit-learn neural network was run; a PyTorch script is included but was not executed. See the [skills map](01-ml-engineering/README.md#beyond-the-internship-ml-engineering-extensions) for the status of each extension.

## Where to see each skill

| Skill | Evidence in this repo |
|---|---|
| **Business requirements gathering and analysis** | [BRD](02-business-analysis/01-requirements/business-requirements-document.md) · [Functional + non-functional requirements](02-business-analysis/01-requirements/functional-requirements.md) · [Business rules](02-business-analysis/01-requirements/business-rules-catalog.md) |
| **Business process modelling (As-Is / To-Be)** | [As-Is](02-business-analysis/02-process-modeling/as-is-process.md) · [To-Be](02-business-analysis/02-process-modeling/to-be-process.md) |
| **Gap analysis and process improvement** | [Gap analysis](02-business-analysis/03-gap-analysis/gap-analysis.md) · [Gap register](02-business-analysis/03-gap-analysis/gap-register.csv) · [Automation opportunities](03-low-code-platform/automation-opportunities.md) |
| **Stakeholder management and workshop facilitation** | [Stakeholder register + RACI](02-business-analysis/05-stakeholder-engagement/stakeholder-register-and-raci.md) · [Workshop playbook](02-business-analysis/05-stakeholder-engagement/workshop-playbook.md) · [Communication plan](02-business-analysis/05-stakeholder-engagement/communication-plan.md) |
| **User stories and acceptance criteria** | [18 stories, Given/When/Then](02-business-analysis/01-requirements/user-stories-and-acceptance-criteria.md) · [Traceability matrix](02-business-analysis/01-requirements/requirements-traceability-matrix.md) |
| **Procurement documents (RFP / RFQ / RFI)** | [RFP requirements](02-business-analysis/04-procurement/rfp-business-requirements.md) · [RFQ](02-business-analysis/04-procurement/rfq-template.md) · [RFI](02-business-analysis/04-procurement/rfi-question-set.md) · [Scoring workbook](02-business-analysis/04-procurement/vendor-evaluation-scorecard.xlsx) |
| **Power BI and data visualisation** | [Power BI package](04-power-bi/README.md) · [DAX](04-power-bi/dax/measures.dax) · [Power Query](04-power-bi/powerquery/load-and-shape.m) · [Data model](04-power-bi/model/data-model.md) |
| **UAT and test-case development** | [UAT plan](06-uat-testing/uat-plan.md) · [41 test cases](06-uat-testing/test-cases.md) · [Sign-off](06-uat-testing/uat-signoff-template.md) |
| **Low-code configuration and administration** | [Workflow specs](03-low-code-platform/workflow-design-specs.md) · [Roles and permissions](03-low-code-platform/roles-and-permissions-matrix.md) · [Admin runbook](03-low-code-platform/admin-runbook.md) |
| **PowerShell automation and technical analysis** | [Document-processing module](05-document-processing/README.md) · [4 PowerShell scripts](05-document-processing/powershell) · [Scan quality standards](05-document-processing/standards/scan-quality-criteria.md) |
| **Training and change enablement** | [Training plan](07-training-and-change/training-plan.md) · [HR staff guide](07-training-and-change/hr-staff-guide.md) · [Hiring manager guide](07-training-and-change/hiring-manager-quick-reference.md) · [Employee FAQ](07-training-and-change/employee-faq.md) |
| **Machine learning and model tuning** | [ML workstream](01-ml-engineering/README.md) · [`run_models.py`](01-ml-engineering/src/run_models.py) · [`train.py`](01-ml-engineering/src/ccpp_ml/train.py) · [Model card](01-ml-engineering/docs/model-card.md) |
| **Data quality, SQL and experiments** | [Quality gate](01-ml-engineering/src/ccpp_ml/data_quality.py) · [SQL queries](01-ml-engineering/sql/queries.sql) · [A/B design](01-ml-engineering/docs/experiment-design-and-ab-testing.md) · [Significance and power](01-ml-engineering/experiments/significance_and_power.py) |
| **Model serving and testing** | [FastAPI service](01-ml-engineering/serving/app.py) · [Dockerfile](01-ml-engineering/serving/Dockerfile) · [Tests](01-ml-engineering/tests) |
| **Data labelling and LLM evaluation** | [Labelling guidelines and QA](01-ml-engineering/data-labeling/guidelines.md) · [RAG evaluation harness](01-ml-engineering/llm-eval/README.md) |

## The case study at a glance

**From problem to process.** The As-Is flow is manual, slow to find defects and has no audit trail; the To-Be flow validates at intake and routes by rule.

| As-Is | To-Be |
|---|---|
| ![As-Is](02-business-analysis/02-process-modeling/as-is-process.png) | ![To-Be](02-business-analysis/02-process-modeling/to-be-process.png) |

**Gaps scored and sequenced** (impact × effort):

![Gap prioritisation](02-business-analysis/03-gap-analysis/gap-prioritisation.png)

**Reporting design** (synthetic data):

![Power BI executive overview](04-power-bi/dashboard/page1-executive-overview.png)

### The golden thread
```
Gap → Business requirement → Functional requirement → User story + acceptance criteria → Test case → KPI
```
**12** business requirements · **24** functional · **8** non-functional · **14** business rules · **18** user stories · **41** test cases · **14** gaps · **7** KPIs. [`tools/build_artifacts.py`](tools/build_artifacts.py) fails if a requirement has no story or test, so traceability is checked by code.

## Repository map
```
├── 01-ml-engineering/          Workstream A (ML and data): code, tests, API, SQL, docs, results, report, letter
├── 02-business-analysis/       Workstream B: requirements · process models · gap analysis · procurement · stakeholders
├── 03-low-code-platform/       Workflow specs · roles & permissions · admin runbook · automation backlog
├── 04-power-bi/                Data model · DAX · Power Query · dashboard design · synthetic data
├── 05-document-processing/     Scan standards · PowerShell automation · sample batch
├── 06-uat-testing/             UAT plan · 41 test cases · defect log · sign-off · regression checklist
├── 07-training-and-change/     Training plan · guides · FAQ · communication templates
├── tools/                      Generators and checkers (Python)
├── .github/workflows/          CI: ML tests, traceability check, link check
├── docs/                       Optional GitHub Pages landing page
└── assets/                     Banner
```

## Reproduce everything
```bash
pip install -r requirements.txt
python tools/build_artifacts.py            # requirements, RTM, tests, gaps, roles (fails on coverage gaps)
python tools/generate_synthetic_data.py    # Power BI sample data
python tools/build_dashboard_preview.py    # KPI values + dashboard images
python tools/check_sample_batch.py         # expected results for the PowerShell batch check
python tools/check_repo.py                 # verifies every relative link in the Markdown files
python 01-ml-engineering/src/run_models.py
python -m pytest 01-ml-engineering/tests -q   # needs 01-ml-engineering/requirements.txt
```

## Tools and methods
Requirements & modelling: BABOK-style elicitation, user stories, Gherkin, MoSCoW, SIPOC, swimlanes, RACI · Low-code workflow and security design · Power BI (DAX, Power Query, star schema) · PowerShell · Python (pandas, scikit-learn, FastAPI, pytest, matplotlib) · SQL · Docker · Mermaid & Graphviz · Excel (formula-driven scoring).

## Contact
GitHub: [@Ritik7nehra](https://github.com/Ritik7nehra) · LinkedIn: [add link] · Email: [add address]
