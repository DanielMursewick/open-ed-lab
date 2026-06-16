---
layout: default
title: Reading Public Health Data — Open Ed Lab
---

# Reading Public Health Data

*Using openFDA and CDC data to build health-data literacy.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 8–12 |
| **Subjects** | Health, Data Literacy, Science |
| **Duration** | 2–4 class periods |
| **Dataset** | [openFDA](https://open.fda.gov/apis/) · [CDC Open Data](https://data.cdc.gov/) |

**Skills demonstrated (mine):** health-domain expertise (former CPhT) · API data wrangling · data ethics · instructional design

> This is my signature project — it connects my pharmacy-technician background to
> education. Few educators can teach students to read real medication and public-health
> data with first-hand domain credibility.

---

## Driving question
*How do scientists and the public tell a real health signal from noise — and how can data be misread?*

## Learning objectives
Students will be able to:
1. Query and interpret real public-health datasets (adverse events, vaccination rates, etc.).
2. Distinguish **correlation from causation** and **counts from rates**.
3. Evaluate a health claim against primary data and communicate it responsibly.

## Standards alignment *(verify locally)*
- **National Health Education Standards (NHES):** Standard 3 (access valid health info); Standard 8 (advocacy)
- **ISTE for Students:** 3 Knowledge Constructor; 7 Global Collaborator
- **NGSS practices:** Analyzing & interpreting data; Engaging in argument from evidence

---

## The data
- **openFDA drug adverse-event endpoint** (aggregated, public):
  ```
  https://api.fda.gov/drug/event.json?count=patient.reaction.reactionmeddrapt.exact&limit=10
  ```
  Returns the most-reported reactions — great for a "counts vs. rates" discussion.
- **CDC datasets** (e.g., vaccination coverage, chronic-disease indicators) via
  [data.cdc.gov](https://data.cdc.gov/) — downloadable CSV or Socrata API.

## Activity sequence
1. **Hook (15 min):** "This drug had 10,000 reported side effects — is it dangerous?" Surface why a raw count alone can't answer that (we need exposure/denominator).
2. **Explore (1 period):** Students query openFDA for the top reactions of a common medication and chart them.
3. **Critique (1 period):** Give students a misleading health headline; they fact-check it against the primary data.
4. **Communicate (1 period):** Students produce a one-page "responsible data brief."

## Suggested visualization
Bar chart of top reported reactions (Chart.js), plus a side panel explaining what the
data **cannot** tell us (no denominator, voluntary reporting bias).

## Differentiation
- **Support:** pre-fetched JSON and a guided reading organizer.
- **Stretch:** compare two medications, or layer in a CDC rate dataset to introduce denominators.

## Assessment
The "responsible data brief" scored on: accurate reading of the data · explicit
statement of limitations · evidence-based conclusion.

## Responsible data use
openFDA adverse-event data is **voluntarily reported and unverified** — it shows what
was *reported*, not confirmed causation. The core lesson is humility with data: state
limitations, never sensationalize, and protect against misuse. This is the same ethic
behind handling sensitive student and patient records.

## Try it: top reported reactions

<div style="max-width:680px;margin:1em 0">
<canvas id="reactions" height="300"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real openFDA data</strong> — top adverse-event terms across all drug reports, retrieved 2026-06-15 via the <code>count</code> endpoint (see <a href="build-notes.html">build notes</a>). These are <strong>voluntary reports</strong>, not confirmed causation.</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  // Real openFDA data, retrieved 2026-06-15:
  // api.fda.gov/drug/event.json?count=patient.reaction.reactionmeddrapt.exact&limit=8
  const labels=['Drug ineffective','Death','Off-label use','Nausea','Fatigue','Diarrhoea','Headache','Pain'];
  const data=[1279723,837458,835573,763811,753186,621405,607905,599259];
  new Chart(document.getElementById('reactions'),{
    type:'bar',
    data:{labels:labels,datasets:[{label:'Reported events',data:data,backgroundColor:'#2d5a8c'}]},
    options:{responsive:true,
      scales:{y:{title:{display:true,text:'# of voluntary reports'}}},
      plugins:{title:{display:true,text:'Top reported adverse-event terms — all drugs (openFDA, 2026-06-15)'},legend:{display:false},
        subtitle:{display:true,text:'Note: #1 is "Drug ineffective" — not a bodily reaction. Why might that be?'}}}
  });
})();
</script>

## Files in this project
- [`lesson.md`](index.html) — this page
- [`worksheet.pdf`](worksheet.pdf) — student handout + answer key
- [`build-notes.md`](build-notes.html) — API queries and cleaning steps (with Python)
