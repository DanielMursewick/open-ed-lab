---
layout: default
title: Population Pyramids & Our Community — Open Ed Lab
---

# Population Pyramids & Our Community

*Building and interpreting a population pyramid from U.S. Census data.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 6–9 |
| **Subjects** | Math (statistics), Social Studies |
| **Duration** | 2–3 class periods |
| **Dataset** | [U.S. Census Bureau — American Community Survey (ACS)](https://data.census.gov/) · [ACS API](https://www.census.gov/data/developers/data-sets/acs-5year.html) |

**Skills demonstrated (mine):** instructional design · API/CSV data wrangling · data visualization · standards alignment

---

## Driving question
*What does the shape of our community's population tell us about its past, present, and future needs?*

## Learning objectives
Students will be able to:
1. Read population data broken out by age group and sex.
2. Construct a population pyramid (back-to-back bar chart) by hand and/or with a tool.
3. Interpret pyramid shape to reason about growth, aging, and demand for services (schools, healthcare, jobs).

## Standards alignment *(verify against your local scope & sequence)*
- **Common Core Math:** 6.SP.B.4–5 (display & summarize data); 6.RP.A.3 (ratios & percents)
- **ISTE for Students:** 3 Knowledge Constructor; 5 Computational Thinker
- **C3 Social Studies:** D2.Geo / D2.His (human populations and change over time)

---

## The data
Pull age-by-sex counts from ACS table **B01001** (Sex by Age). The chart below uses
**South Carolina statewide** (real data, retrieved 2026-06-15).

- **No-code path:** search a place at [data.census.gov](https://data.census.gov/), open table B01001, download CSV.
- **API path (shows technical skill):**
  ```
  https://api.census.gov/data/2022/acs/acs5?get=group(B01001)&for=state:45&key=YOUR_KEY
  ```
  (`state:45` = South Carolina; swap for any state or place. Free API key from the Census site.)

## Activity sequence
1. **Hook (10 min):** Show two mystery pyramids (a fast-growing vs. an aging community). "Which town will need more schools next year? More nursing care?"
2. **Build (1 period):** Students bin ACS counts into age groups, compute each group's share of the total, and chart males left / females right.
3. **Interpret (1 period):** Compare your town to a contrasting one. What services does each shape imply?
4. **Extend:** Predict the pyramid 20 years out and justify with the data.

## Suggested visualization
A back-to-back horizontal bar chart (Chart.js or [Datawrapper](https://www.datawrapper.de/)).
*Build note: I render it client-side from the ACS CSV so the page stays static and GitHub-Pages-friendly.*

## Differentiation
- **Support:** provide pre-binned age groups and a chart template.
- **Stretch:** add a second decade of ACS data and animate the change over time.

## Assessment
Short written claim ("Our community is ___ , and the data shows ___ ") scored with a
3-point evidence rubric (claim · data citation · reasoning).

## Responsible data use
ACS releases **aggregated, anonymized** estimates with margins of error — never
individual records. Teach students to (a) report the margin of error and (b) avoid
over-claiming precision. This mirrors the FERPA/SOPPA principle of using only the
minimum, de-identified data needed.

## Try it: interactive population pyramid

<div style="max-width:680px;margin:1em 0">
<canvas id="pyramid" height="300"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real ACS data</strong> — South Carolina, sex by age (Table B01001, ACS 2022 5-year), retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/acs_b01001_sc_2026-06-15.json">cached JSON</a>). Total population 5,142,750.</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  // Real ACS 2022 5-year data, South Carolina (Table B01001), retrieved 2026-06-15:
  const ages=['0-9','10-19','20-29','30-39','40-49','50-59','60-69','70-79','80+'];
  const male=[5.81,6.66,6.59,6.20,5.96,6.24,5.98,3.85,1.51].map(v=>-v);
  const female=[5.61,6.27,6.41,6.49,6.11,6.62,6.83,4.57,2.26];
  new Chart(document.getElementById('pyramid'),{
    type:'bar',
    data:{labels:ages,datasets:[
      {label:'Male',data:male,backgroundColor:'#2d5a8c'},
      {label:'Female',data:female,backgroundColor:'#c0504d'}]},
    options:{indexAxis:'y',responsive:true,
      scales:{x:{ticks:{callback:v=>Math.abs(v)+'%'},title:{display:true,text:'% of population'}},
              y:{stacked:true}},
      plugins:{title:{display:true,text:'Population by age & sex - South Carolina (ACS 2022 5-yr)'},
        tooltip:{callbacks:{label:c=>c.dataset.label+': '+Math.abs(c.raw)+'%'}}}}
  });
})();
</script>

## Files in this project
- [`lesson.md`](index.html) — this page
- [`data/acs_b01001_sc_2026-06-15.json`](data/acs_b01001_sc_2026-06-15.json) — cached real ACS data (South Carolina)
- [`worksheet.pdf`](worksheet.pdf) — student handout + answer key
- [`build-notes.md`](build-notes.html) — how the data was pulled and cached (with Python)
