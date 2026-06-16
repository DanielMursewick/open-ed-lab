---
layout: default
title: Help-Desk Onboarding — Competency-Based Design Document
---

# Help-Desk Onboarding — Competency-Based Design Document

*A corporate instructional-design deliverable built from REAL O*NET occupational data.*

[← Back to Industry track](../)

| | |
|---|---|
| **Deliverable type** | 30-60-90 day competency-based onboarding program |
| **Audience** | Newly hired Computer User Support Specialists (help desk) |
| **Design basis** | Real O*NET task list for **15-1232.00** ([cached](data/onet_15-1232.00_2026-06-15.json)) |
| **Frameworks** | Competency-based design · Bloom's · Mager objectives · 70-20-10 · Kirkpatrick |
| **Data source** | [O*NET OnLine 15-1232.00](https://www.onetonline.org/link/summary/15-1232.00) (real, retrieved 2026-06-15) |

**Skills demonstrated (mine):** instructional design · job-task analysis · competency mapping ·
onboarding program design · using authoritative labor data

---

## 1. Business case
New help-desk hires ramp faster and more consistently when onboarding is mapped to the
**actual tasks** of the role rather than ad-hoc shadowing. This program derives its
competencies straight from the O*NET task profile for the occupation, so training targets
real on-the-job work.

## 2. From real tasks → competency clusters
The 12 real O*NET tasks group into four competencies (task numbers reference the
[cached data](data/onet_15-1232.00_2026-06-15.json)):

| Competency | O*NET tasks rolled in |
|---|---|
| **A. Systems & Equipment Setup** | Set up equipment/installs (2); install & minor repairs (5); inspect & prep delivery (12) |
| **B. Troubleshooting & User Support** | Diagnose & resolve (3); answer inquiries (4); run commands & detect errors (7); oversee daily performance (1) |
| **C. Documentation & Escalation** | Maintain transaction/problem records (8); refer major issues to vendors (9) |
| **D. Requirements, Evaluation & Enablement** | Gather requirements (6); evaluate hardware/software & recommend upgrades (10); develop training & train users (11) |

## 3. Learning objectives (measurable)
By end of onboarding, the new hire will be able to:
- **A.** Independently image and set up a standard workstation to spec (Apply).
- **B.** Resolve or correctly escalate 90% of tier-1 tickets within SLA (Apply/Analyze).
- **C.** Log every ticket with accurate, complete records and escalate per policy (Apply).
- **D.** Document a recurring issue and produce a short user-facing how-to (Create).

## 4. 30-60-90 day plan
| Phase | Focus (competencies) | Milestone |
|---|---|---|
| **Days 1–30** | A + start B; tools setup | Sets up a workstation solo; shadows + resolves easy tickets |
| **Days 31–60** | B + C | Owns tier-1 queue with review; clean ticket records |
| **Days 61–90** | C + D | Handles escalations correctly; writes one job aid (task 11) |

**70-20-10:** ~70% real ticket work, ~20% mentoring/shadowing, ~10% formal modules.

## 5. Tools to train on (from O*NET technology skills)
Real examples listed for this occupation: **Microsoft Active Directory, ServiceNow,
Microsoft Outlook/Teams, Microsoft Office, Slack, GitHub, Docker.** Onboarding includes a
hands-on lab for the ticketing system (ServiceNow) and directory tasks (Active Directory).

## 6. Assessment & evaluation (Kirkpatrick)
- **L1:** weekly check-in pulse.
- **L2:** competency checklist signed off per cluster (A–D).
- **L3:** at day 90, ticket resolution rate, escalation accuracy, and record completeness vs. baseline.
- **L4:** team SLA attainment and rework rate.

## 7. Data-provenance & ethics note
The task and tool lists are **real O*NET data** for 15-1232.00, retrieved 2026-06-15 and
cached. O*NET is descriptive of the occupation nationally; a specific employer should
validate against its own ticket data and stack. Source cited; nothing invented.

## Files in this project
- [`index.md`](index.html) — this design document
- [`data/onet_15-1232.00_2026-06-15.json`](data/onet_15-1232.00_2026-06-15.json) — the cached real O*NET tasks & tools
