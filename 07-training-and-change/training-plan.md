# Training Plan

## Objectives
By go-live, each user can complete their own tasks unaided, knows who to ask for help, and understands their data-protection responsibilities.

## Audience analysis
| Audience | Approx. size | Starting point | Risk if untrained |
|---|---|---|---|
| HR Coordinators | small team | Strong manual process knowledge, mixed tool confidence | Work-arounds, emailing documents outside the system |
| HR Specialists | small team | Know content, new to queues | Missed priority items |
| HR Operations Lead | 1–2 | Report consumers | Misreading dashboards |
| Hiring Managers | larger, occasional users | Low frequency, high impatience | Low adoption, requisitions by email |
| Employees / new hires | all hires | No system knowledge | Incomplete onboarding |

## Curriculum
| Module | Audience | Format | Length | Practical outcome |
|---|---|---|---|---|
| M1 Overview: what changes and why | All HR + managers | Briefing | 30 min | Can explain the new flow |
| M2 Raise and track a requisition | Hiring managers | Live demo + hands-on | 30 min | Submits a test requisition, finds status |
| M3 Approving and delegating | Approvers | Hands-on | 20 min | Approves, returns, delegates |
| M4 Scanning standards and cover sheets | Coordinators | Workshop at scanner | 60 min | Scans a batch that passes validation |
| M5 Intake log and exception queue | Coordinators | Hands-on with seeded exceptions | 90 min | Resolves one of each reason code |
| M6 Working a queue and priority items | Specialists | Hands-on | 60 min | Clears a queue; handles priority + restricted |
| M7 Dashboards and SLA management | Ops Lead, queue owners | Walkthrough | 45 min | Answers three operational questions from the report |
| M8 Data protection and access | All HR | Short module + quiz | 20 min | Can state who sees restricted documents |
| M9 Administrator handover | Administrators | Shadowing | See [runbook](../03-low-code-platform/admin-runbook.md) | Completes runbook checklist |

## Delivery method
Train-the-trainer for HR **champions**, who then run sessions and provide first-line support. Sandbox with synthetic data; no real personal data in training. Each session uses a printed one-page guide and a practice scenario.

## Timeline (template, relative to go-live)
| When | Activity |
|---|---|
| T-6 weeks | Training needs analysis; draft guides from workflow specs |
| T-4 weeks | Awareness communication; champions identified |
| T-3 weeks | Champion training |
| T-2 weeks | Guides finalised after UAT feedback; role-based sessions begin |
| T-1 week | Drop-in practice sessions; refresher for hiring managers |
| Go-live | Floor-walkers/support desk; quick-reference guides live in the system (FR-24) |
| T+2 weeks | Check-in survey, top-5 issues review |
| T+6 weeks | Refresher on most common errors (from exception reason data) |

## Measuring effectiveness
| Level | Measure | Source |
|---|---|---|
| Reaction | Session rating, "I know what to do next" | Post-session survey |
| Learning | Practical scenario completed; short quiz pass | Facilitator checklist |
| Behaviour | First-pass yield, rework rate, documents sent outside the system | [Dashboards](../04-power-bi/README.md) |
| Results | Cycle time, SLA compliance | Dashboards |

Training is considered effective when exception reasons caused by user error (LOW_QUALITY, MISSING_METADATA) trend down after sessions.

## Facilitator script: M5 Exception queue (90 min)
1. **Hook (5 min):** show a quarantined item and ask "what would you do today?"
2. **Concepts (10 min):** reason codes, owner, SLA (BRL-11).
3. **Demo (15 min):** resolve MISSING_METADATA; resubmit; watch revalidation.
4. **Practice (45 min):** pairs resolve seeded cases, one per reason code; facilitator circulates.
5. **Debrief (10 min):** which reasons were hardest? what would prevent them at the scanner?
6. **Close (5 min):** where to get help; feedback survey.
