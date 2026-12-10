# Workshop and Requirements-Gathering Playbook

> **Illustrative sample.** Agendas and techniques used to plan and facilitate working sessions on the fictional *Project Meridian*.

## Principles
1. Every session has a **purpose, a decision or output, and an owner**, stated in the invitation.
2. Pre-read is under one page; the session is for decisions, not presentations.
3. Capture visibly (shared screen or wall); read back decisions before closing.
4. Follow-up within 24 hours: notes, decisions, actions with owners and dates.

## Session catalogue
| # | Session | Purpose | Attendees | Length | Output |
|---|---|---|---|---|---|
| W1 | Kick-off and stakeholder mapping | Agree goals, scope, roles | Sponsor, PM, HR leads | 60 min | Scope statement, stakeholder register |
| W2 | Process discovery (As-Is) | Walk the real process step by step | Coordinators, specialists, hiring managers | 2 × 90 min | As-Is model, pain-point list |
| W3 | Pain-point and root-cause | Find causes, not symptoms | Same group + IT | 60 min | Fishbone / 5-Whys, gap candidates |
| W4 | Routing-rules working session | Make implicit routing explicit | Coordinators, specialists | 90 min | Routing table, document-type list |
| W5 | Requirements prioritisation | Agree MoSCoW | HR Ops Lead, PM, sponsor | 90 min | Prioritised backlog |
| W6 | Roles and access design | Agree least-privilege matrix | HR Ops Lead, Security, IT | 90 min | Roles and permissions matrix |
| W7 | To-Be design review | Validate the target process | Cross-functional | 90 min | Approved To-Be model |
| W8 | Dashboard requirements | Define KPIs and views | Leaders, queue owners | 60 min | KPI definitions, wireframes |
| W9 | UAT readiness | Confirm scope, data and testers | Testers, PM | 45 min | UAT schedule, test data |
| W10 | Training needs and change impact | Identify audiences and gaps | HR, comms | 60 min | Training plan |

## Facilitation techniques used
| Technique | When | How |
|---|---|---|
| SIPOC | Framing a process | Suppliers, Inputs, Process (5–7 steps), Outputs, Customers on one page |
| Swimlane mapping | Process discovery | Sticky notes by role, then validate sequence and hand-offs |
| 5 Whys / Fishbone | Root cause | Ask "why" to cause, not blame; group causes by people/process/system/data |
| MoSCoW | Prioritisation | Must/Should/Could/Won't; limit Musts to what is needed for go-live |
| Dot voting | Converging | Three dots each; discuss the top items only |
| Impact/effort grid | Sequencing | Plot gaps, see [gap analysis](../03-gap-analysis/gap-analysis.md) |
| Role play / walkthrough | Validating To-Be | Run a scenario using real examples |

## Example agenda: W4 Routing-rules working session (90 min)
| Time | Item | Method |
|---|---|---|
| 0:00 | Purpose and ground rules | Facilitator states output: signed-off routing table |
| 0:05 | Review the sampled batch (anonymised) | Group sorts real documents into queues |
| 0:25 | Capture rules per document type | Table on screen: type → queue → priority → restricted? |
| 0:55 | Edge cases and exceptions | "What do you do when…?" |
| 1:15 | Read back decisions and open questions | Confirm owners |
| 1:25 | Next steps | Actions, owners, dates |

## Meeting note template
```
Session: ______  Date: ______  Facilitator / Scribe: ______
Attendees: ______
Purpose / output: ______
Decisions: 1) ______ 2) ______
Requirements raised (ID later): ______
Open questions (owner, due): ______
Actions (owner, due): ______
```

## Requirements elicitation techniques beyond workshops
Document analysis (forms, SOPs, mailboxes) · observation / shadowing · interviews · surveys for hiring managers · prototype walkthroughs · analysis of sampled data (scan quality, volumes).

## Quality checks before baselining requirements
Each requirement is **necessary, unambiguous, testable, traceable, and has an owner**. A requirement that cannot be tested is rewritten or split; see acceptance criteria in [user stories](../01-requirements/user-stories-and-acceptance-criteria.md).
