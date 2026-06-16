---
layout: default
title: Reading the Leading Causes of Death — Open Ed Lab
---

# Reading the Leading Causes of Death

*Using real CDC mortality data to practice percentages, rates, and responsible interpretation.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 9–12 |
| **Subjects** | Health, Math, Data Literacy |
| **Duration** | 2 class periods |
| **Dataset** | [CDC NCHS — Leading Causes of Death](https://data.cdc.gov/) · **real, 2017, retrieved 2026-06-15** ([cached](data/cdc_leading_causes_2017_retrieved_2026-06-15.json)) |

**Skills demonstrated (mine):** live-API data retrieval & caching · percentages · count-vs-rate literacy · sensitive-topic handling · instructional design

> **Teacher note:** this dataset includes **suicide**. Handle with care, frame with dignity,
> and have support resources ready (in the U.S., the **988 Suicide & Crisis Lifeline**).

---

## Driving question
*What do mortality statistics tell us about a population — and what do they NOT tell us about any one person?*

## Learning objectives
Students will be able to:
1. Read death-count data by cause (United States, 2017).
2. Compute each cause as a percentage of all deaths.
3. Distinguish a **count** from an **age-adjusted rate**, and explain why a "leading cause" is not the same as personal risk.

## Standards alignment *(verify locally)*
- **National Health Education Standards:** Std 1 (concepts); Std 3 (valid info)
- **Common Core Math:** 7.RP.A.3 (percents); 6.SP (summarize data)
- **ISTE for Students:** 5 Computational Thinker

---

## The real data (United States, 2017)
| Cause | Deaths |
|---|---|
| Heart disease | 647,457 |
| Cancer | 599,108 |
| Unintentional injuries | 169,936 |
| Chronic lower respiratory diseases | 160,201 |
| Stroke | 146,383 |
| Alzheimer's disease | 121,404 |
| Diabetes | 83,564 |
| Influenza & pneumonia | 55,672 |
| Kidney disease | 50,633 |
| Suicide | 47,173 |
| **All causes (total)** | **2,813,503** |

**Hook:** heart disease + cancer ≈ **1.25 million** deaths — about **44%** of all U.S. deaths that year.

## Try it: leading causes, 2017

<div style="max-width:720px;margin:1em 0">
<canvas id="causes" height="340"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real CDC data</strong> (2017), retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/cdc_leading_causes_2017_retrieved_2026-06-15.json">cached JSON</a>).</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  const rows=[
    ['Heart disease',647457],['Cancer',599108],['Unintentional injuries',169936],
    ['Chronic lower respiratory',160201],['Stroke',146383],["Alzheimer's",121404],
    ['Diabetes',83564],['Influenza & pneumonia',55672],['Kidney disease',50633],['Suicide',47173]];
  new Chart(document.getElementById('causes'),{
    type:'bar',
    data:{labels:rows.map(r=>r[0]),datasets:[{label:'Deaths (2017)',data:rows.map(r=>r[1]),backgroundColor:'#2d5a8c'}]},
    options:{indexAxis:'y',responsive:true,
      scales:{x:{title:{display:true,text:'Deaths'}}},
      plugins:{legend:{display:false},title:{display:true,text:'U.S. leading causes of death, 2017 (CDC NCHS)'}}}
  });
})();
</script>

## Activity sequence
1. **Hook (10 min):** Two causes make up nearly half of all deaths. Predict which, then reveal.
2. **Compute (1 period):** Each cause ÷ 2,813,503 = its share of all deaths. Rank and graph.
3. **Count vs. rate:** Introduce the **age-adjusted death rate** (in the dataset as `aadr`). Why do we use rates — not raw counts — to compare across years or states? (Different population sizes and age structures.)
4. **Interpret responsibly:** "Leading causes" describe the whole population. Why are a teenager's actual risks different from this list?
5. **Extend:** Pull another year and compare what moved.

## Differentiation
- **Support:** percentages pre-computed for half the causes; students finish the rest.
- **Stretch:** compare 2017 counts to an earlier year and discuss what changed and why.

## Assessment
A short written interpretation: one correct percentage, one count-vs-rate explanation, and
one sentence on what the data does *not* tell us about an individual.

## Responsible data use
These are **counts**, not personal risk. Comparisons across groups need **age-adjusted
rates** (population age structures differ). And because the data includes sensitive causes
(e.g., suicide), treat it with care and dignity — never sensationalize.

## Files in this project
- [`index.md`](index.html) — this page
- [`data/cdc_leading_causes_2017_retrieved_2026-06-15.json`](data/cdc_leading_causes_2017_retrieved_2026-06-15.json) — cached real data
- [`build-notes.md`](build-notes.html) — how it was pulled and cached
- `worksheet.pdf` — student handout + answer key *(generated via fpdf2)*
