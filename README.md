<p align="center"><img src="assets/banner.svg" alt="Ritik: ML Engineering, Business Analysis, Power BI, Automation" width="100%"></p>

# Internship Portfolio · Machine Learning Engineering, Business Analysis & Automation

This repository documents my internship work and shows **how I work**: from gathering requirements and preparing ground-truth data, to building, testing and serving machine-learning models, to modelling processes, building dashboards and training users. It has two parts.

| Part | What it is | Start here |
|---|---|---|
| **[01 · AI/ML internship, VVDN Technologies](01-ai-ml-internship/README.md)** | Real project and documents: five tuned regression models on a combined cycle power plant dataset (random forest 96.16% R²), with the internship letter and report. Extended with a data-quality gate, leakage-safe tuning (96.97% R²), tests, an API, SQL, labelling QA and LLM-evaluation work | [ML role skills map](01-ai-ml-internship/README.md#beyond-the-internship-ml-engineering-extensions) |
| **[02–07 · Business-analysis portfolio](02-business-analysis/README.md)** | An end-to-end **sample case study** (*Project Meridian*, an HR hiring and document-processing modernisation) that demonstrates each area of my business-analyst internship | [Case study overview](02-business-analysis/README.md) |

> **A note on authenticity.** The internship documents in `01-ai-ml-internship/certificates` and `reports` and the original modelling work are real. The ML-engineering extensions in the same folder were built after the internship, with agentic coding tools, and are labelled as portfolio work with their status (run, tested or not run) stated. The documents are my real internship records. Everything in folders 02–07 is a **sanitised, illustrative sample**: a fictional organisation, synthetic data, and templates built to show the method and quality of my work. It contains no employer-confidential material, and its numbers are sample values, not results I am claiming.

---

## ML internship summary
**Role:** AI/ML Intern · **Organisation:** VVDN Technologies · **Period:** 01 Nov 2023 – 31 Dec 2023

- **Gathered requirements from stakeholders**, worked with global teams, and **labelled data to create ground-truth datasets** for energy projects.
- **Tuned five regression models** to predict power plant output from temperature, pressure, humidity and exhaust vacuum; the **random forest scored R² 96.16%**.

Portfolio extensions on the same project (not internship deliverables): data-quality checks, leakage-safe tuning with a tracked experiment log (tuned gradient boosting, 96.97% R²), 16 automated tests, a FastAPI service with a Dockerfile, SQL analysis, labelling QA, an LLM/RAG evaluation harness and an A/B-testing design. Not covered: recommenders, NLP models or sequential data, and PyTorch/TensorFlow runs. Details and limits are in the [folder README](01-ai-ml-internship/README.md).

## Business Analyst internship
**Role:** Business Analyst Intern · **Organisation:** [Organisation] · **Period:** [Month YYYY – Month YYYY]

Working with the Project Manager, Portfolio Manager and business stakeholders on the rollout of a low-code HR workflow platform and a document-processing automation, I:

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
| **Machine learning and model tuning** | [AI/ML internship](01-ai-ml-internship/README.md) · [`run_models.py`](01-ai-ml-internship/src/run_models.py) · [`train.py`](01-ai-ml-internship/src/ccpp_ml/train.py) · [Model card](01-ai-ml-internship/docs/model-card.md) |
| **Data quality, SQL and experiments** | [Quality gate](01-ai-ml-internship/src/ccpp_ml/data_quality.py) · [SQL queries](01-ai-ml-internship/sql/queries.sql) · [A/B design](01-ai-ml-internship/docs/experiment-design-and-ab-testing.md) · [Significance and power](01-ai-ml-internship/experiments/significance_and_power.py) |
| **Model serving and testing** | [FastAPI service](01-ai-ml-internship/serving/app.py) · [Dockerfile](01-ai-ml-internship/serving/Dockerfile) · [Tests](01-ai-ml-internship/tests) |
| **Data labelling and LLM evaluation** | [Labelling guidelines and QA](01-ai-ml-internship/data-labeling/guidelines.md) · [RAG evaluation harness](01-ai-ml-internship/llm-eval/README.md) |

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
├── 01-ai-ml-internship/        VVDN AI/ML internship: code, tests, API, SQL, docs, results, report, letter
├── 02-business-analysis/       Requirements · process models · gap analysis · procurement · stakeholders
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
python 01-ai-ml-internship/src/run_models.py
python -m pytest 01-ai-ml-internship/tests -q   # needs 01-ai-ml-internship/requirements.txt
```

## Tools and methods
Requirements & modelling: BABOK-style elicitation, user stories, Gherkin, MoSCoW, SIPOC, swimlanes, RACI · Low-code workflow and security design · Power BI (DAX, Power Query, star schema) · PowerShell · Python (pandas, scikit-learn, FastAPI, pytest, matplotlib) · SQL · Docker · Mermaid & Graphviz · Excel (formula-driven scoring).

## Contact
GitHub: [@Ritik7nehra](https://github.com/Ritik7nehra) · LinkedIn: [add link] · Email: [add address]
