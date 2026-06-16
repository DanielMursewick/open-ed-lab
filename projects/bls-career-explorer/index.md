---
layout: default
title: Where the Jobs Are — Open Ed Lab
---

# Where the Jobs Are

*Exploring employment and wage trends with Bureau of Labor Statistics data.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 7–12 |
| **Subjects** | Economics, Career Readiness, Math |
| **Duration** | 2–3 class periods |
| **Dataset** | [U.S. Bureau of Labor Statistics](https://www.bls.gov/data/) · [BLS Public API](https://www.bls.gov/developers/) · [O*NET](https://www.onetonline.org/) |

**Skills demonstrated (mine):** instructional design · trend analysis · career education · API/CSV data wrangling

---

## Driving question
*Which careers are growing, what do they pay, and how should that shape my plans?*

## Learning objectives
Students will be able to:
1. Read BLS employment-projection and median-wage data for an occupation.
2. Compare growth rates and wages across careers and represent them visually.
3. Build a data-backed argument for a personal career pathway.

## Standards alignment *(verify locally)*
- **Common Core Math:** 7.RP / 8.SP (rates, scatter, trends)
- **C3 Social Studies (Economics):** D2.Eco.1–3 (labor markets, incentives)
- **ISTE for Students:** 1 Empowered Learner; 6 Creative Communicator

---

## The data
- **Occupational Outlook Handbook** — median pay & projected growth per occupation
  ([bls.gov/ooh](https://www.bls.gov/ooh/)).
- **BLS Public Data API** for time series (employment, wages):
  ```
  https://api.bls.gov/publicAPI/v2/timeseries/data/SERIESID
  ```
  (Free registration raises the daily query limit.)
- **O*NET** for the skills/education each career requires.

## Activity sequence
1. **Hook (10 min):** Two job cards — one high-growth/mid-pay, one declining/high-pay. "Which would you choose, and what would you want to know first?"
2. **Research (1 period):** Each student picks 3 careers and pulls growth + median wage from BLS.
3. **Visualize (1 period):** Plot growth vs. wage on a scatter; label the "sweet spot."
4. **Argue:** Write a one-paragraph, data-cited case for a target pathway.

## Suggested visualization
A growth-rate vs. median-wage scatter plot (Chart.js), each point a career, sized by
total employment. Immediately surfaces trade-offs.

## Differentiation
- **Support:** curated shortlist of careers with data pre-pulled.
- **Stretch:** add a 10-year BLS time series and discuss what could change the trend (automation, policy).

## Assessment
The career argument scored on: correct use of BLS figures · a clear trade-off discussion ·
a realistic next step (course, certificate, or experience).

## Responsible data use
Projections are **estimates, not guarantees** — model assumptions can be wrong. Teach
students to cite the data year and treat forecasts as one input, not destiny. Good
practice in not over-trusting a single source.

## Try it: real U.S. unemployment, 2014–2024

<div style="max-width:720px;margin:1em 0">
<canvas id="unemp" height="320"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real BLS data</strong> — U.S. unemployment rate (series LNS14000000), annual averages 2014–2024, retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/bls_unemployment_2026-06-15.json">cached JSON</a>). Note the COVID-19 spike in 2020.</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  // Real BLS data (LNS14000000), annual averages computed from monthly, retrieved 2026-06-15:
  const years=[2014,2015,2016,2017,2018,2019,2020,2021,2022,2023,2024];
  const rate=[6.2,5.3,4.9,4.4,3.9,3.7,8.1,5.4,3.6,3.6,4.0];
  new Chart(document.getElementById('unemp'),{
    type:'line',
    data:{labels:years,datasets:[{label:'Unemployment rate (%)',data:rate,borderColor:'#2d5a8c',backgroundColor:'#2d5a8c',tension:.2,fill:false}]},
    options:{responsive:true,
      scales:{y:{title:{display:true,text:'Unemployment rate (%)'},min:0}},
      plugins:{legend:{display:false},title:{display:true,text:'U.S. unemployment rate, 2014-2024 (BLS LNS14000000)'}}}
  });
})();
</script>

> **About the career data:** per-occupation pay and 10-year growth come from the BLS
> **Occupational Outlook Handbook** — a separate downloadable program, *not* the
> time-series API. So students pull those live from [bls.gov/ooh](https://www.bls.gov/ooh/)
> in the activity above, keeping those figures real and current rather than hard-coded here.

## Files in this project
- [`lesson.md`](index.html) — this page
- [`data/bls_unemployment_2026-06-15.json`](data/bls_unemployment_2026-06-15.json) — cached real BLS unemployment series
- [`worksheet.pdf`](worksheet.pdf) — student handout + answer key
- [`build-notes.md`](build-notes.html) — BLS series IDs and pull steps (with Python)
