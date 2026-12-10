"""
Generate the requirement, test, gap-analysis and role artifacts from case_data.py.

Run from the repository root:
    python tools/build_artifacts.py
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from case_data import (BR, BRL, DEPARTMENTS, DOCTYPES, FR, GAPS, KPIS, NFR, OBJECTS,
                       PERMS, ROLES, TC, US)

ROOT = Path(__file__).resolve().parents[1]
REQ = ROOT / "02-business-analysis" / "01-requirements"
GAP = ROOT / "02-business-analysis" / "03-gap-analysis"
LOWCODE = ROOT / "03-low-code-platform"
UAT = ROOT / "06-uat-testing"
STD = ROOT / "05-document-processing" / "standards"
for p in (REQ, GAP, LOWCODE, UAT, STD):
    p.mkdir(parents=True, exist_ok=True)

NOTE = ("> **Illustrative sample.** This artifact belongs to *Project Meridian*, a fictional case study "
        "built to demonstrate business-analysis practice. It contains no real organisation data.\n")


def write(path, text):
    Path(path).write_text(text, encoding="utf-8")


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def md_table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c).replace("|", "\\|").replace("\n", "<br>") for c in r) + " |")
    return "\n".join(out)


# ------------------------------------------------------------------ #
# Traceability
# ------------------------------------------------------------------ #
fr_to_br = {f[0]: f[1] for f in FR}
us_by_fr, tc_by_fr, tc_by_us = {}, {}, {}
for u in US:
    for f in u["frs"]:
        us_by_fr.setdefault(f, []).append(u["id"])
for t in TC:
    for f in [x.strip() for x in t[3].split(",")]:
        tc_by_fr.setdefault(f, []).append(t[0])

kpi_by_br = {}
for k in KPIS:
    for b in [x.strip() for x in k[4].split(",")]:
        kpi_by_br.setdefault(b, []).append(k[0])

rtm_rows = []
for b in BR:
    frs = [f[0] for f in FR if f[1] == b[0]]
    uss = sorted({u for f in frs for u in us_by_fr.get(f, [])})
    tcs = sorted({t for f in frs for t in tc_by_fr.get(f, [])})
    rtm_rows.append([b[0], b[1], b[3], "; ".join(frs), "; ".join(uss), "; ".join(tcs), "; ".join(kpi_by_br.get(b[0], []))])
write_csv(REQ / "requirements-traceability-matrix.csv",
          ["BR", "Business requirement", "Priority", "Functional requirements", "User stories", "Test cases", "KPIs"], rtm_rows)

# Coverage sanity: every FR must have a story and a test; every story a test
missing = [f[0] for f in FR if f[0] not in us_by_fr or f[0] not in tc_by_fr]
assert not missing, f"FRs without story/test coverage: {missing}"
tc_us = {t[4] for t in TC}
assert all(u["id"] in tc_us for u in US), "A user story has no test case"

# ------------------------------------------------------------------ #
# Business Requirements Document
# ------------------------------------------------------------------ #
brd = f"""# Business Requirements Document (BRD)
**Project Meridian: HR Hiring Workflow and Document Processing Modernisation**
Version 1.0 · Status: Approved for design · Owner: Business Analyst

{NOTE}
## 1. Purpose
This document states *what* the business needs from Project Meridian and *why*. It is written for sponsors, HR leadership and the delivery team, and is the parent of the [functional requirements](functional-requirements.md), [business rules](business-rules-catalog.md) and [user stories](user-stories-and-acceptance-criteria.md).

## 2. Background and problem statement
Northfield Regional Authority (fictional) hires through a paper-based process. Hiring managers raise requisitions on forms and chase approvals by email. New-hire documents arrive as scanned PDFs in a shared mailbox and network folder; coordinators open, classify, rename and re-key every file before a specialist can act on it. Discovery workshops and shadowing sessions found five recurring problems:

1. **Slow and opaque approvals**: no one can see where a requisition is, and nothing is escalated.
2. **Manual document handling**: classification, renaming and data entry consume coordinator time and introduce errors.
3. **Quality found late**: unreadable scans are discovered by specialists, not at intake.
4. **Weak control**: broad access to restricted documents and no audit trail.
5. **No management information**: reporting is a monthly spreadsheet exercise.

See the [gap analysis](../03-gap-analysis/gap-analysis.md) for the scored detail and the [As-Is process](../02-process-modeling/as-is-process.md).

## 3. Business objectives and success measures
| # | Objective | Measure (see KPIs) | Target |
|---|---|---|---|
| O1 | Shorten and make visible the requisition approval cycle | KPI-01 Approval cycle time | Baseline in discovery; target agreed with sponsor |
| O2 | Stop bad documents at the door | KPI-02 First-pass yield, KPI-07 Scan quality pass rate | First-pass yield of 90% or higher within 3 months of go-live |
| O3 | Remove manual triage | KPI-06 Time to route | Routed within 1 business day (priority) / 2 business days (standard) |
| O4 | Control access and prove it | BR-05, BR-06 | 100% of restricted documents behind role-based access; audit trail complete |
| O5 | Manage by facts | KPI-03 Queue ageing, KPI-05 SLA compliance | Dashboards live at go-live |

## 4. Scope
**In scope:** job requisition and approval; document intake (scanner, mailbox, web); classification, validation, routing; exception handling; role-based access; audit; dashboards; onboarding checklist; training and handover.
**Out of scope (this release):** payroll integration; applicant tracking and candidate sourcing; full OCR data extraction (evaluated for phase 2); employee self-service for non-onboarding HR requests.

## 5. Stakeholders
See the [stakeholder register and RACI](../05-stakeholder-engagement/stakeholder-register-and-raci.md).

## 6. Business requirements
{md_table(["ID", "Requirement", "Statement", "Priority", "Primary stakeholder"], [[b[0], b[1], b[2], b[3], b[4]] for b in BR])}

## 7. Assumptions, constraints and dependencies
**Assumptions**
- A low-code platform with workflow, forms, role-based security and audit logging is available to the programme.
- Scanners can write PDFs to a monitored folder and print barcode cover sheets.
- HR will confirm the controlled document-type list and routing table during design.

**Constraints**
- Go-live must avoid the annual budget-approval and peak-hiring windows.
- Restricted documents must never be exposed to users outside the roles in BRL-09.

**Dependencies**
- Identity provider for single sign-on (NFR-06).
- HR employee master data as the reference for employee-ID validation.
- Records/Legal confirmation of retention classes (BR-10).

## 8. Risks
{md_table(["Risk", "Likelihood", "Impact", "Mitigation"], [
    ["Routing rules are undocumented and differ between coordinators", "High", "High", "Run a routing-rules workshop; HR signs off the table (BRL-05, FR-09)"],
    ["Scan quality is worse than assumed; exception volume overwhelms coordinators", "Medium", "High", "Measure a sample batch in discovery; size the exception queue; add scanner settings guidance"],
    ["Users keep emailing documents outside the system", "Medium", "Medium", "Close the shared mailbox for HR documents at go-live; targeted training"],
    ["Role design too permissive", "Medium", "High", "Least-privilege matrix, reviewed by Security and Audit before UAT"],
    ["Low adoption by hiring managers", "Medium", "High", "Quick-reference guide, short briefing sessions, sponsor messaging"],
])}

## 9. Glossary
{md_table(["Term", "Meaning"], [
    ["Requisition", "A request to fill a position, with budget and justification"],
    ["Quarantine / exception", "A document that failed validation and is held with a reason code"],
    ["First-pass yield", "Share of documents that pass validation with no exception"],
    ["Restricted document", "A document type visible only to authorised HR roles (BRL-09)"],
    ["Approver", "Task role held by whichever user the approval chain assigns (Hiring Manager, Department Head, Finance Approver, HR Specialist)"],
    ["Queue owner", "Task role of the person responsible for a work queue"],
])}

## 10. Approval
| Role | Name | Decision | Date |
|---|---|---|---|
| Executive Sponsor | *(name)* | | |
| HR Operations Lead | *(name)* | | |
| Portfolio Manager | *(name)* | | |
| Business Analyst | *(name)* | | |
"""
write(REQ / "business-requirements-document.md", brd)

# ------------------------------------------------------------------ #
# Functional + non-functional requirements
# ------------------------------------------------------------------ #
frd = f"""# Functional and Non-Functional Requirements
{NOTE}
Each functional requirement traces to a business requirement and is covered by at least one user story and one test case. The full chain is in the [traceability matrix](requirements-traceability-matrix.csv).

## Functional requirements
{md_table(["ID", "BR", "Title", "Requirement", "MoSCoW", "User stories", "Test cases"],
          [[f[0], f[1], f[2], f[3], f[4], ", ".join(us_by_fr.get(f[0], [])), ", ".join(tc_by_fr.get(f[0], []))] for f in FR])}

## Non-functional requirements
{md_table(["ID", "Category", "Requirement"], NFR)}

## System roles
Roles are defined in the [roles-and-permissions matrix](../../03-low-code-platform/roles-and-permissions-matrix.md). Requirements FR-11 and FR-12 are verified by test cases TC-024 to TC-026.
"""
write(REQ / "functional-requirements.md", frd)

# ------------------------------------------------------------------ #
# Business rules catalogue
# ------------------------------------------------------------------ #
brl_md = f"""# Business Rules Catalogue
{NOTE}
Business rules are kept separate from requirements so that they can change without rewriting the requirement. Rule parameters (thresholds, SLAs) are **configurable** in the administrator console (FR-23).

{md_table(["ID", "Category", "Rule", "Implemented by"], BRL)}
"""
write(REQ / "business-rules-catalog.md", brl_md)

# ------------------------------------------------------------------ #
# User stories
# ------------------------------------------------------------------ #
parts = [f"# User Stories and Acceptance Criteria\n\n{NOTE}\n",
         "Stories follow *As a / I want / so that*. Acceptance criteria use Given/When/Then so they translate directly into UAT scripts. "
         "Estimates are relative story points. Definition of ready: story has acceptance criteria, linked requirement and an agreed priority. "
         "Definition of done: criteria demonstrated in UAT, no open high-severity defects.\n",
         md_table(["Story", "Role", "Priority", "Points", "Requirements", "Test cases"],
                  [[u["id"], u["role"], u["priority"], u["points"], ", ".join(u["frs"]),
                    ", ".join(t[0] for t in TC if t[4] == u["id"])] for u in US]) + "\n"]
for u in US:
    parts.append(f"## {u['id']}: {u['want'][0].upper() + u['want'][1:]}\n")
    parts.append(f"**As a** {u['role']}  \n**I want** {u['want']}  \n**So that** {u['so']}\n")
    parts.append(f"*Priority: {u['priority']} · Points: {u['points']} · Requirements: {', '.join(u['frs'])}*\n")
    for i, (name, body) in enumerate(u["ac"], 1):
        parts.append(f"**AC{i}: {name}**\n```gherkin\n{body}\n```\n")
total_pts = sum(u["points"] for u in US)
parts.append(f"---\n*Backlog total: {len(US)} stories, {total_pts} points.*\n")
write(REQ / "user-stories-and-acceptance-criteria.md", "\n".join(parts))

# ------------------------------------------------------------------ #
# Traceability markdown view
# ------------------------------------------------------------------ #
write(REQ / "requirements-traceability-matrix.md",
      f"# Requirements Traceability Matrix\n\n{NOTE}\n"
      "Forward traceability: business requirement → functional requirement → user story → test case → KPI. "
      "The generator fails if any functional requirement lacks a story or test, or any story lacks a test, so coverage is enforced rather than asserted.\n\n"
      + md_table(["BR", "Business requirement", "Priority", "FRs", "Stories", "Test cases", "KPIs"], rtm_rows)
      + f"\n\n**Coverage:** {len(BR)} business requirements · {len(FR)} functional requirements · {len(US)} user stories · {len(TC)} test cases · {len(KPIS)} KPIs.\n"
      "\n## KPI definitions\n" + md_table(["KPI", "Name", "Definition", "Driven by", "Serves"], KPIS) + "\n")

# ------------------------------------------------------------------ #
# Test cases
# ------------------------------------------------------------------ #
write_csv(UAT / "test-cases.csv",
          ["Test ID", "Title", "Type", "Requirement(s)", "User story", "Priority", "Preconditions", "Steps", "Expected result", "Status", "Actual result", "Defect ID", "Tester", "Date"],
          [list(t) + ["Not Run", "", "", "", ""] for t in TC])
by_type = {}
for t in TC:
    by_type[t[2]] = by_type.get(t[2], 0) + 1
write(UAT / "test-cases.md",
      f"# UAT Test Cases\n\n{NOTE}\n"
      "The same cases are in [`test-cases.csv`](test-cases.csv) for execution tracking. Status is **Not Run** because this is a prepared test set, not a record of executed results.\n\n"
      f"**Mix:** " + ", ".join(f"{k}: {v}" for k, v in sorted(by_type.items())) + f" · **Total:** {len(TC)}\n\n"
      + md_table(["ID", "Title", "Type", "Req.", "Story", "Priority", "Preconditions", "Steps", "Expected result"],
                 [list(t) for t in TC]) + "\n")

# ------------------------------------------------------------------ #
# Gap analysis
# ------------------------------------------------------------------ #
gap_rows = []
for g in GAPS:
    score = g[5] * (6 - g[6])
    wave = 1 if score >= 15 else (2 if score >= 9 else 3)
    gap_rows.append(list(g) + [score, wave])
gap_rows.sort(key=lambda r: (-r[10], r[0]))
write_csv(GAP / "gap-register.csv",
          ["Gap", "Category", "Area", "Current state", "Target state", "Impact (1-5)", "Effort (1-5)", "Risk", "Recommendation", "Business requirement", "Priority score", "Wave"],
          gap_rows)

fig, ax = plt.subplots(figsize=(8.6, 6.2))
colors = {1: "#13A89E", 2: "#F2A541", 3: "#8D99AE"}
from collections import defaultdict
cells = defaultdict(list)
for r in gap_rows:
    cells[(r[6], r[5])].append(r)
for (ex, im), grp in cells.items():
    n = len(grp)
    cols = min(n, 3)
    for k, r in enumerate(sorted(grp, key=lambda g: g[0])):
        row_i, col_i = divmod(k, cols)
        x = ex + (col_i - (cols - 1) / 2) * 0.26
        y = im - row_i * 0.26 + ((n - 1) // cols) * 0.13
        ax.scatter(x, y, s=330, color=colors[r[11]], alpha=.95, edgecolor="white", linewidth=1.5, zorder=3)
        ax.text(x, y, r[0].split("-")[1], ha="center", va="center", fontsize=8, color="white", fontweight="bold", zorder=4)
ax.axvline(3.5, color="#cbd2dc", lw=1, zorder=1); ax.axhline(3.5, color="#cbd2dc", lw=1, zorder=1)
ax.text(1.05, 5.45, "QUICK WINS", fontsize=9, color="#0B2545", fontweight="bold")
ax.text(3.6, 5.45, "MAJOR PROJECTS", fontsize=9, color="#0B2545", fontweight="bold")
ax.text(1.05, 2.15, "FILL-INS", fontsize=9, color="#0B2545", fontweight="bold")
ax.text(3.6, 2.15, "RECONSIDER", fontsize=9, color="#0B2545", fontweight="bold")
ax.set_xlim(0.9, 5.1); ax.set_ylim(2, 5.6)
ax.set_xlabel("Effort (1 = low, 5 = high)"); ax.set_ylabel("Business impact (1 = low, 5 = high)")
ax.set_title("Gap prioritisation: impact vs effort", loc="left", fontweight="bold", color="#0B2545")
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([0], [0], marker="o", color="w", markerfacecolor=colors[w], markersize=11, label=l)
                   for w, l in [(1, "Wave 1 (score ≥ 15)"), (2, "Wave 2 (9–14)"), (3, "Wave 3 (< 9)")]],
          loc="lower right", frameon=False)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(GAP / "gap-prioritisation.png", dpi=160)
plt.close(fig)

waves = {1: [], 2: [], 3: []}
for r in gap_rows:
    waves[r[11]].append(r)
gap_md = f"""# Gap Analysis: Current State vs Target State
{NOTE}
## Method
1. **Observe**: shadowed coordinators, specialists and hiring managers; sampled scanned batches; collected the forms and mailboxes in use.
2. **Model**: documented the [As-Is process](../02-process-modeling/as-is-process.md) and agreed the [To-Be process](../02-process-modeling/to-be-process.md) in workshops.
3. **Compare**: for each process step, recorded current state vs target state, the risk of leaving it, and a recommendation linked to a business requirement.
4. **Score**: *Impact* (1–5, judged with HR leadership) and *Effort* (1–5, judged with the delivery team). **Priority score = Impact × (6 − Effort)**, so high-impact, low-effort gaps rank first.
5. **Sequence** into delivery waves: Wave 1 ≥ 15, Wave 2 = 9–14, Wave 3 < 9.

Scores are analyst and stakeholder judgments, not measurements; they are recorded so the reasoning can be challenged and re-scored as facts emerge.

![Impact vs effort](gap-prioritisation.png)

## Summary
- **{len(GAPS)} gaps** across efficiency, risk, quality, visibility, compliance, user experience and change readiness.
- **{sum(1 for r in gap_rows if r[7] == 'High')} gaps carry high risk** (audit, routing knowledge held by one person, open access, support readiness). These are sequenced into Wave 1 because they are cheap to close relative to their exposure.
- The full register, with current/target state for each gap, is in [`gap-register.csv`](gap-register.csv).

## Gaps by wave
"""
for w, label in [(1, "Wave 1: do first"), (2, "Wave 2: next"), (3, "Wave 3: later / evaluate")]:
    gap_md += f"\n### {label}\n" + md_table(
        ["Gap", "Area", "Current state", "Target state", "Risk", "Impact", "Effort", "Score", "Recommendation", "BR"],
        [[r[0], r[2], r[3], r[4], r[7], r[5], r[6], r[10], r[8], r[9]] for r in waves[w]]) + "\n"
gap_md += """
## Recommendations in one paragraph
Close the control gaps first (audit trail, role-based access, documented routing); they are low effort and remove the largest exposure. In parallel, deliver the requisition workflow and automatic intake classification, which remove the most manual work. Add dashboards as soon as there is data to report, then evaluate OCR extraction only once intake quality is measured. Training and an administrator runbook are scheduled before UAT, not after go-live.
"""
write(GAP / "gap-analysis.md", gap_md)

# ------------------------------------------------------------------ #
# Roles and permissions
# ------------------------------------------------------------------ #
header = ["Object"] + [r[0] for r in ROLES]
rows = [[o] + [PERMS[o][r[0]] for r in ROLES] for o in OBJECTS]
write_csv(LOWCODE / "roles-permissions.csv", header, rows)

role_names = md_table(["Code", "Role"], ROLES)
perm_md = f"""# Roles and Permissions Matrix
{NOTE}
Least-privilege design for the low-code HR solution. Verified by test cases TC-024 to TC-026, TC-028, TC-029 and TC-038, and reviewed with Security and Audit before UAT.

## Legend
| Code | Meaning |
|---|---|
| **C** | Create |
| **R** | Read |
| **U** | Update |
| **D** | Delete |
| **A** | Approve (as assigned by the approval chain) |
| **X** | Configure |
| **\\*** | Within own scope only (own department, own record, own candidates) |
| **-** | No access |

## Roles
{role_names}

## Matrix
{md_table(header, rows)}

## Design decisions
- **Restricted documents** (identity verification, background-check consent, medical declaration) are readable only by HR Specialists and the HR Operations Lead (BRL-09). Auditors can read them for audit purposes; every view is logged (FR-14).
- **Hiring Managers** see their own department's requisitions and non-restricted candidate documents (BRL-10).
- **Segregation of duties**: nobody approves what they created (BRL-02); the Platform Administrator can configure but not approve, and cannot read HR documents at all.
- **Business Analyst** has read-only access to configuration and exception data to support testing and analysis, with no access to HR documents.
- **Audit log** is read-only for everyone; there is no delete permission on any role (TC-029).
- **User and role management** is Platform Administrator only; production changes need a second administrator (BRL-14).

## Review checklist (used before each release)
- [ ] No role other than HRS/HRL/AUD can read restricted documents
- [ ] No role has both create and approve on the same requisition
- [ ] No non-administrator role has X (configure)
- [ ] Every role has an owner who confirms the assignments quarterly
- [ ] New roles trace to a requirement or business rule
"""
write(LOWCODE / "roles-and-permissions-matrix.md", perm_md)

# ------------------------------------------------------------------ #
# Document type reference
# ------------------------------------------------------------------ #
write_csv(STD / "document-types.csv",
          ["DocTypeCode", "DocTypeName", "Restricted", "RetentionClass", "TargetQueue", "Priority"],
          [[d[0], d[1], "Y" if d[2] else "N", d[3], d[4], "Y" if d[5] else "N"] for d in DOCTYPES])
write_csv(STD / "departments.csv", ["Department"], [[d] for d in DEPARTMENTS])

print(f"Built artifacts: {len(BR)} BR, {len(FR)} FR, {len(US)} US, {len(TC)} TC, {len(GAPS)} gaps")
