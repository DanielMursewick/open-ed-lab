---
layout: default
title: Reading Real Earthquake Data — Open Ed Lab
---

# Reading Real Earthquake Data

*Using a live USGS feed to practice data interpretation — and data cleaning.*

[← Back to gallery](../)

| | |
|---|---|
| **Grade band** | 6–9 |
| **Subjects** | Earth Science, Math, Data Literacy |
| **Duration** | 2 class periods |
| **Dataset** | [USGS — Significant earthquakes, past month](https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson) · **real, retrieved 2026-06-15** ([cached](data/significant_month_2026-06-15.json)) |

**Skills demonstrated (mine):** live-API data retrieval & caching · data cleaning · visualization · instructional design

---

## Driving question
*What can a month of real earthquake reports tell us — and what can fool us?*

## Learning objectives
Students will be able to:
1. Read real earthquake records (magnitude, place, time).
2. Build and interpret a chart of recent significant earthquakes.
3. **Spot data-quality problems** (a non-earthquake entry; duplicate readings) and explain why data must be cleaned before it's trusted.

## Standards alignment *(verify locally)*
- **NGSS:** MS-ESS2-2 / MS-ESS3-2 (Earth processes & natural hazards; mapping patterns)
- **Common Core Math:** 6.SP.B (display & interpret data)
- **ISTE for Students:** 3 Knowledge Constructor; 5 Computational Thinker

---

## The real data (retrieved 2026-06-15)
This is the actual top of the USGS "significant earthquakes, past month" feed —
**15 records, exactly as pulled.** Messy bits left in on purpose:

| Mag | Place |
|---|---|
| 7.8 | 26 km SW of Kablalan, Philippines |
| 6.9 | 26 km ENE of Calama, Chile |
| 6.6 | southern East Pacific Rise |
| 6.5 | 20 km WSW of Balangonan, Philippines |
| 6.2 | 23 km WSW of San Lucido, Italy |
| 6.1 | 102 km WNW of Mantua, Cuba |
| 6.0 | 13 km S of Honaunau-Napoopoo, Hawaii |
| 6.0 | 33 km NW of Valparaiso, Chile |
| 5.96 | 13 km S of Honaunau-Napoopoo, Hawaii ← *near-duplicate of the 6.0 Hawaii row* |
| 5.1 | 23 km NW of Liuzhou, China |
| … | (4.71, 4.57, 3.75, 2.4) |
| **null** | **"Sonic Boom – Eastern Massachusetts"** ← *not an earthquake!* |

## Try it: recent significant earthquakes

<div style="max-width:700px;margin:1em 0">
<canvas id="quakes" height="340"></canvas>
</div>
<p style="font-size:.85em;color:#666"><em><strong>Real USGS data</strong>, retrieved 2026-06-15 (see <a href="build-notes.html">build notes</a> &amp; <a href="data/significant_month_2026-06-15.json">cached JSON</a>). The null "Sonic Boom" entry is excluded from the chart but discussed in class.</em></p>

<script src="https://cdn.jsdelivr.net/npm/chart.js@4"></script>
<script>
(function(){
  const rows=[
    ['Philippines (7.8)',7.8],['Chile/Calama (6.9)',6.9],['E. Pacific Rise (6.6)',6.6],
    ['Philippines (6.5)',6.5],['Italy (6.2)',6.2],['Cuba (6.1)',6.1],
    ['Hawaii (6.0)',6.0],['Chile/Valparaiso (6.0)',6.0],['Hawaii (5.96)',5.96],['China (5.1)',5.1]];
  new Chart(document.getElementById('quakes'),{
    type:'bar',
    data:{labels:rows.map(r=>r[0]),datasets:[{label:'Magnitude',data:rows.map(r=>r[1]),backgroundColor:'#2d5a8c'}]},
    options:{indexAxis:'y',responsive:true,
      scales:{x:{title:{display:true,text:'Magnitude'},min:4}},
      plugins:{legend:{display:false},
        title:{display:true,text:'Top significant earthquakes, past month (USGS, 2026-06-15)'}}}
  });
})();
</script>

## Activity sequence
1. **Hook (10 min):** The biggest was a **7.8 near the Philippines**. Where do the big ones cluster? (Pacific "Ring of Fire.")
2. **Build (1 period):** Chart the magnitudes; rank them.
3. **Clean (key step):** Find the two problems — the **null "Sonic Boom"** (not a quake) and the **duplicate Hawaii reading**. Decide how to handle each and justify it.
4. **Interpret:** Map the locations. Why are so many on Pacific-rim plate boundaries?
5. **Extend:** The `time` field is Unix epoch milliseconds — convert two of them to real dates (see build notes).

## Differentiation
- **Support:** pre-cleaned table + a blank chart template.
- **Stretch:** pull the live feed yourself and compare to this 2026-06-15 snapshot — what changed?

## Assessment
A short "data-cleaning memo": which rows did you keep, drop, or merge, and **why**?
Scored on correct identification of the 2 issues + sound reasoning.

## Data-quality note (the heart of the lesson)
Real feeds contain non-events (the sonic boom), duplicates, and `null`s. Trustworthy
analysis starts with cleaning and documenting what you changed. The same discipline
protects against drawing false conclusions from messy data anywhere.

## Files in this project
- [`index.md`](index.html) — this page
- [`data/significant_month_2026-06-15.json`](data/significant_month_2026-06-15.json) — the cached real data
- [`build-notes.md`](build-notes.html) — how it was pulled, cached, and how to convert the timestamps
- `worksheet.pdf` — student handout + answer key *(generated via fpdf2)*
