---
layout: default
title: How Close Did the Asteroids Come? — Open Ed Lab
---

# How Close Did the Asteroids Come?

*Using NASA's live asteroid feed to reason about size, distance, and scale.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 6–9 |
| **Subjects** | Science (Space), Math, Data Literacy |
| **Duration** | 2 class periods |
| **Dataset** | [NASA NeoWs (Near-Earth Object Web Service)](https://api.nasa.gov/) · **real, week of 2026-06-15, retrieved 2026-06-15** ([cached](data/nasa_neows_2026-06-15.json)) |

**Skills demonstrated (mine):** live-API data retrieval & caching · large-number & scale reasoning · unit conversion · instructional design

---

## Driving question
*How many asteroids pass near Earth, how close is "close," and what makes one "potentially hazardous"?*

## Learning objectives
Students will be able to:
1. Read near-Earth-object data (estimated size, miss distance, velocity).
2. Convert miss distances into **lunar distances** (÷ 384,400 km) to make huge numbers meaningful.
3. Explain that **"potentially hazardous" is a classification of an orbit, not a prediction of impact**.

## Standards alignment *(verify locally)*
- **NGSS:** MS-ESS1 (Earth's place in the universe; scale)
- **Common Core Math:** 6.RP / 7.RP (ratios, unit conversion, large numbers)
- **ISTE for Students:** 5 Computational Thinker

---

## The real data (week of 2026-06-15)
NASA's feed listed **37 near-Earth objects** for 2026-06-15 → 06-22. A sample of 10:

| Asteroid | Est. max size (m) | Miss distance (km) | Speed (km/h) | Hazardous? |
|---|---|---|---|---|
| 470310 (2007 LB15) | 711 | 31,218,106 | 77,279 | **Yes** |
| (2015 GF27) | 1,208 | 45,191,105 | 18,966 | No |
| (2017 FL91) | 360 | 73,685,455 | 10,633 | No |
| (2015 LM24) | 119 | 6,951,974 | 49,509 | No |
| (2008 JL24) | 7 | 13,918,263 | 7,164 | No |

*(All 10 in the [cached JSON](data/nasa_neows_2026-06-15.json).)*
**Scale anchor:** the Moon is about **384,400 km** away. So the closest one here,
(2015 LM24), passed at roughly **18 times the Moon's distance**.

## Try it: how close did they come?

<div style="max-width:720px;margin:1em 0">
<canvas id="neo" height="340"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real NASA data</strong>, retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/nasa_neows_2026-06-15.json">cached JSON</a>). Bars show miss distance in <strong>lunar distances</strong> (computed from km ÷ 384,400). The hazardous-classified object is highlighted.</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  const LD=384400;
  const rows=[
    ['470310 (2007 LB15)',31218106,true],['(2015 GF27)',45191105,false],
    ['(2017 FL91)',73685455,false],['(2019 LX1)',69771592,false],
    ['(2019 VB3)',65153083,false],['(2006 MB14)',28737293,false],
    ['(2017 WO16)',21658553,false],['(2008 JL24)',13918263,false],
    ['(2016 LC9)',9447842,false],['(2015 LM24)',6951974,false]];
  new Chart(document.getElementById('neo'),{
    type:'bar',
    data:{labels:rows.map(r=>r[0]),datasets:[{label:'Miss distance (lunar distances)',
      data:rows.map(r=>+(r[1]/LD).toFixed(1)),
      backgroundColor:rows.map(r=>r[2]?'#c0504d':'#2d5a8c')}]},
    options:{indexAxis:'y',responsive:true,
      scales:{x:{title:{display:true,text:'Lunar distances (1 = the Moon)'}}},
      plugins:{legend:{display:false},title:{display:true,text:'Near-Earth asteroid miss distances, week of 2026-06-15 (NASA)'}}}
  });
})();
</script>

## Activity sequence
1. **Hook (10 min):** 37 asteroids in one week, and one was "potentially hazardous." Should we worry?
2. **Convert (1 period):** Divide each miss distance by 384,400 km to get lunar distances. Which came closest?
3. **Classify:** A "Potentially Hazardous Asteroid" is roughly one **≥140 m** whose orbit can come within **~0.05 AU (~7.5 million km)** of Earth's. Note: the flagged object still missed by ~31 million km this week — the label is about its **orbit**, not this pass.
4. **Compare size:** smallest (~7 m) vs. largest (~1,208 m) — how many times bigger?
5. **Extend:** pull a different week and compare counts.

## Differentiation
- **Support:** lunar-distance conversion done for half the rows.
- **Stretch:** rank by *size*, then by *speed*; do the biggest, closest, and fastest match up?

## Assessment
A short "should we worry?" paragraph using at least two real numbers and a correct
explanation of what "potentially hazardous" does and doesn't mean.

## Responsible data use
Sizes are **estimate ranges** and positions are **computed predictions**. "Potentially
hazardous" is a precise technical classification — **not** "about to hit Earth." Cite the
date window; the feed changes daily.

## Files in this project
- [`index.md`](index.html) — this page
- [`data/nasa_neows_2026-06-15.json`](data/nasa_neows_2026-06-15.json) — cached real data
- [`build-notes.md`](build-notes.html) — how it was pulled, cached, and converted
- `worksheet.pdf` — student handout + answer key *(generated via fpdf2)*
