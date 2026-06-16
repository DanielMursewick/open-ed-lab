---
layout: default
title: The Digital Divide — Open Ed Lab
---

# The Digital Divide

*Charting real World Bank data on who has internet access — and whether the gap is closing.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 7–10 |
| **Subjects** | Math, Social Studies, Data Literacy |
| **Duration** | 2 class periods |
| **Dataset** | [World Bank — Individuals using the Internet (% of pop.)](https://data.worldbank.org/indicator/IT.NET.USER.ZS) · **real, retrieved 2026-06-15** ([cached](data/worldbank_internet_use_2026-06-15.json)) |

**Skills demonstrated (mine):** live-API data retrieval & caching · trend analysis · visualization · instructional design

---

## Driving question
*How big is the global "digital divide," and is it shrinking?*

## Learning objectives
Students will be able to:
1. Read percentage data over time for two populations (United States vs. the World).
2. Plot two trend lines and **compute the gap** between them across years.
3. Argue, with the data, whether the divide is widening or closing — and why it matters.

## Standards alignment *(verify locally)*
- **Common Core Math:** 8.SP.A (scatter/association); 7.RP (proportions & percents)
- **C3 Social Studies:** D2.Eco / D2.Civ (global inequality, access)
- **ISTE for Students:** 3 Knowledge Constructor; 5 Computational Thinker

---

## The real data (retrieved 2026-06-15)
Individuals using the Internet, **% of population**:

| Year | United States | World | Gap (US − World) |
|---|---|---|---|
| 2010 | 71.69 | 28.40 | 43.3 |
| 2015 | 74.55 | 39.90 | 34.7 |
| 2020 | 90.34 | 60.10 | 30.2 |
| 2022 | 92.73 | 67.00 | **25.7** |

*(Full 13-year series in the [cached JSON](data/worldbank_internet_use_2026-06-15.json).)*
**Data-literacy aside:** U.S. 2012 (74.70%) is *higher* than 2013 (71.40%) — a real
survey/methodology artifact. Discuss it; don't silently "fix" it.

## Try it: US vs. World internet access

<div style="max-width:720px;margin:1em 0">
<canvas id="divide" height="320"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real World Bank data</strong>, retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/worldbank_internet_use_2026-06-15.json">cached JSON</a>).</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  const years=[2010,2011,2012,2013,2014,2015,2016,2017,2018,2019,2020,2021,2022];
  const us=[71.69,69.73,74.70,71.40,73.00,74.55,85.54,87.27,88.50,89.43,90.34,91.27,92.73];
  const world=[28.40,30.90,33.30,35.30,37.40,39.90,43.60,46.30,49.40,53.90,60.10,63.80,67.00];
  new Chart(document.getElementById('divide'),{
    type:'line',
    data:{labels:years,datasets:[
      {label:'United States',data:us,borderColor:'#2d5a8c',backgroundColor:'#2d5a8c',tension:.2},
      {label:'World',data:world,borderColor:'#c0504d',backgroundColor:'#c0504d',tension:.2}]},
    options:{responsive:true,
      scales:{y:{title:{display:true,text:'% using the Internet'},min:0,max:100}},
      plugins:{title:{display:true,text:'Internet use: US vs. World, 2010-2022 (World Bank)'}}}
  });
})();
</script>

## Activity sequence
1. **Hook (10 min):** In 2010, ~72% of Americans were online vs. ~28% of the world. "Is that gap fair? Is it changing?"
2. **Build (1 period):** Plot both lines; fill in the gap column for each year.
3. **Analyze:** Which grew **more** from 2010–2022 — the US (+21 pts) or the World (+38.6 pts)? What does that tell us?
4. **Argue:** Is the divide closing? Write a claim backed by two numbers.
5. **Extend:** Add a third country from the World Bank site and compare.

## Differentiation
- **Support:** pre-filled gap column; sentence starters for the argument.
- **Stretch:** compute the *rate* of change per year and predict when the World reaches 80%.

## Assessment
A one-paragraph, data-cited claim about the digital divide, scored on: correct figures ·
a computed gap or rate · a sound conclusion.

## Responsible data use
World Bank figures are **modeled estimates** compiled from many national surveys; methods
differ by country and year (hence the 2012–2013 wobble). Cite the indicator and year, and
treat estimates as estimates.

## Files in this project
- [`index.md`](index.html) — this page
- [`data/worldbank_internet_use_2026-06-15.json`](data/worldbank_internet_use_2026-06-15.json) — cached real data
- [`build-notes.md`](build-notes.html) — how it was pulled and cached
- `worksheet.pdf` — student handout + answer key *(generated via fpdf2)*
