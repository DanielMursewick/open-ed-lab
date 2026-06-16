---
layout: default
title: Workplace Safety Training — Design Document
---

# Workplace Safety Training — Design Document

*A corporate instructional-design deliverable built from REAL OSHA data.*

[← Back to Industry track](../)

| | |
|---|---|
| **Deliverable type** | A year of "toolbox talk" microlearnings + a launch module |
| **Audience** | Frontline workers and supervisors (construction & general industry) |
| **Design basis** | OSHA's real **Top 10 Most-Cited Standards (FY2024)** + fatality data ([cached](data/osha_commonstats_2026-06-15.json)) |
| **Frameworks** | ADDIE · adult learning · Kirkpatrick · OSHA training-requirement alignment |
| **Data source** | [OSHA Commonly Used Statistics](https://www.osha.gov/data/commonstats) (real, retrieved 2026-06-15, **no API key**) |

**Skills demonstrated (mine):** instructional design · regulatory alignment · safety training · data-driven curriculum sequencing

---

## 1. Business case (the "why")
In **2023 there were 5,283 fatal work injuries — about 15 worker deaths a day** (down from
~38/day in 1970). Most citations cluster in a predictable handful of standards. A safety
program that **targets the actual top-cited hazards** prevents injuries, reduces citations,
and meets OSHA training requirements — instead of generic, check-the-box training.

## 2. The real-data hook
Sequence the whole year of training around OSHA's **real FY2024 Top 10 Most-Cited
Standards** — because these are precisely where violations (and risk) concentrate:

| Rank | Standard | CFR |
|---|---|---|
| 1 | **Fall Protection**, general requirements | 29 CFR 1926.501 |
| 2 | Hazard Communication | 29 CFR 1910.1200 |
| 3 | Control of Hazardous Energy (lockout/tagout) | 29 CFR 1910.147 |
| 4 | Ladders (construction) | 29 CFR 1926.1053 |
| 5 | Respiratory Protection | 29 CFR 1910.134 |
| 6 | Powered Industrial Trucks | 29 CFR 1910.178 |
| 7 | Fall Protection Training | 29 CFR 1926.503 |
| 8 | Scaffolding | 29 CFR 1926.451 |
| 9 | Eye & Face Protection | 29 CFR 1926.102 |
| 10 | Machine Guarding | 29 CFR 1910.212 |

*Fall-related standards appear at #1, #4, #7, and #8 — so falls get the most airtime.*

## 3. Program design — a "Top 10" toolbox-talk calendar
Twelve short, frontline-friendly sessions across the year:
- **Months 1–10:** one 10-minute **toolbox talk** per standard, in citation-rank order (most-cited first).
- **Month 11:** scenario-based refresher pulling the highest-risk items together.
- **Month 12:** competency check + next-year planning.

**70-20-10:** ~70% on-the-job hazard spotting, ~20% peer/supervisor coaching, ~10% formal microlearning.

## 4. Learning objectives (measurable)
By program end, each worker will be able to:
1. **Identify** the hazard each top-10 standard addresses (Remember/Understand).
2. **Apply** the correct control or PPE for that hazard on the job (Apply).
3. **Stop and report** an unsafe condition using the site procedure (Apply).
4. **Pass** a scenario-based check at ≥80% (Analyze).

## 5. Sample toolbox talk (Standard #1 — Fall Protection)
- **Why it matters:** fall protection is OSHA's #1 most-cited standard, year after year, and
  falls are a leading cause of the ~15 daily worker deaths.
- **Key rules:** guardrails / personal fall-arrest above the trigger height; inspect harnesses; cover or guard holes.
- **Practice:** spot three fall hazards in a job-site photo; state the control for each.
- **Stop-work:** name the one condition that means "stop and tag out the area now."
- *(A printable one-pager is in this folder: `toolbox-talk-fall-protection.pdf`.)*

## 6. Assessment & evaluation (Kirkpatrick)
- **L1:** quick "was this useful?" pulse per talk.
- **L2:** scenario quiz per standard (≥80%).
- **L3:** supervisor observation — are controls/PPE used correctly on site?
- **L4:** trend in recordable incidents and OSHA citations vs. baseline.

## 7. Data-provenance & ethics note
The top-10 list and fatality figures are **real OSHA data (FY2024 / 2023)**, retrieved
2026-06-15 and cached. OSHA's page ranks the standards **without per-standard citation
counts**, so this program uses **rank**, not invented numbers. Always confirm current-year
rankings and your site's specific applicable standards. Source cited; nothing fabricated.

## Files in this project
- [`index.md`](index.html) — this design document
- [`data/osha_commonstats_2026-06-15.json`](data/osha_commonstats_2026-06-15.json) — the cached real OSHA data
- [`toolbox-talk-fall-protection.pdf`](toolbox-talk-fall-protection.pdf) — printable frontline one-pager
