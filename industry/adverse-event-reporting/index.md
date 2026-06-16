---
layout: default
title: Adverse Event Reporting — Microlearning Design Document
---

# Adverse Event Reporting — Microlearning Design Document

*A corporate instructional-design deliverable. Audience: pharmacy technicians & staff.*

[← Back to Industry track](../)

| | |
|---|---|
| **Deliverable type** | Microlearning (≈10 min) + printable job aid |
| **Audience** | Pharmacy technicians, pharmacy support staff |
| **Modality** | Self-paced eLearning (Articulate Storyline/Rise) + PDF job aid |
| **Frameworks used** | ADDIE · Bloom's Taxonomy · Mager's objectives · Kirkpatrick evaluation |
| **Data source** | [openFDA drug adverse-event API](https://open.fda.gov/apis/drug/event/) (real, retrieved 2026-06-15) |

**Skills demonstrated (mine):** instructional design · needs analysis · measurable objectives ·
scenario-based assessment · evaluation planning · pharmacy subject-matter expertise (CPhT)

---

## 1. Business case (the "why")
Pharmacovigilance depends on staff actually **recognizing and reporting** adverse events
to the FDA (MedWatch / FAERS). Under-reporting and low-quality reports are a known,
costly problem. A short, role-specific refresher reduces missed and malformed reports —
protecting patients and reducing compliance risk.

## 2. Audience analysis
- **Who:** busy pharmacy techs; high task-switching; limited time for training.
- **Prior knowledge:** familiar with dispensing workflow; variable on *what* counts as a
  reportable event and *how* to file one.
- **Design implication:** keep it under 10 minutes, mobile-friendly, scenario-first,
  with a job aid they keep at the counter.

## 3. Learning objectives (Mager-style, measurable)
**Terminal objective:** Given a realistic pharmacy scenario, the learner will correctly
decide whether an event is reportable and identify the correct first reporting step,
with 80% accuracy on the knowledge check.

Enabling objectives — the learner will be able to:
1. **Define** an adverse event vs. a non-event (Bloom: Remember/Understand).
2. **Classify** sample situations as reportable / not reportable (Bloom: Apply).
3. **Sequence** the correct reporting steps (Bloom: Apply).
4. **Interpret** what aggregate reporting data can and cannot tell us (Bloom: Analyze).

## 4. The real-data hook (opening screen)
> Across **all** FDA drug reports, the single most-reported term is **"Drug ineffective"**
> (1,279,723 reports — openFDA, retrieved 2026-06-15) — ahead of any physical side effect.

**Why this works instructionally:** it's surprising (a "reaction" that isn't a reaction),
it sparks the core idea that *what gets reported* shapes the data, and it motivates
careful, accurate reporting. Real data > a hypothetical.

## 5. Storyboard (screen by screen)

| # | Screen | On screen | Interaction |
|---|---|---|---|
| 1 | Hook | The openFDA stat above + "What counts as reportable?" | Click to continue |
| 2 | Concept | Adverse event defined; reportable vs. not, with 3 quick examples | Tabs reveal each |
| 3 | Demo | The MedWatch reporting steps, numbered | Animated walkthrough |
| 4 | Practice | Scenario: a patient says a medication "did nothing" | Branching choice (below) |
| 5 | Feedback | Tailored feedback per choice | Auto |
| 6 | Knowledge check | 3 scenario items, 80% to pass | Scored quiz |
| 7 | Summary + job aid | Recap + download the 1-page job aid | Download button |

## 6. Sample scenario (Screen 4) — branching knowledge check
**Prompt:** A patient returns and says their blood-pressure medication "isn't doing
anything." What do you do first?

- **A.** Tell them to take a double dose. → *Incorrect — never advise a dosing change; that's outside scope and unsafe.*
- **B.** Note it and flag a possible **"drug ineffective"** report per protocol, and refer to the pharmacist. → *Correct — lack of effect IS a reportable event (it's literally the #1 reported term), and the pharmacist makes the clinical call.*
- **C.** Ignore it — "ineffective" isn't a side effect. → *Incorrect — ineffectiveness is reportable; this is exactly the gap the data reveals.*

## 7. Assessment & evaluation (Kirkpatrick)
- **L1 Reaction:** 2-question post-module confidence/usefulness survey.
- **L2 Learning:** knowledge-check score (≥80% to pass).
- **L3 Behavior:** 60-day follow-up — are reports being filed correctly? (manager checklist)
- **L4 Results:** trend in report volume/quality vs. baseline.

## 8. Accessibility & build notes
- WCAG 2.1 AA: captions on any audio, keyboard-navigable interactions, color-safe palette.
- Built in Articulate Rise/Storyline; the job aid is a one-page PDF (generatable from this repo's tooling).

## 9. Data-ethics note
The openFDA figure is **real but aggregate and voluntary** — it shows reporting patterns,
not confirmed rates of harm. The training uses it to motivate good reporting, never to
claim a drug "caused" anything. Same integrity standard as the rest of Open Ed Lab.

## Files in this project
- `index.md` — this design document
- [`job-aid.pdf`](job-aid.pdf) — one-page counter quick-reference (the artifact learners keep)
- [`storyboard.pdf`](storyboard.pdf) — print version of the screen-by-screen storyboard
