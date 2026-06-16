---
layout: default
title: Build Notes — Reading Public Health Data
---

# Build Notes — Reading Public Health Data

*How to pull the openFDA / CDC data behind this lesson. Reproducible.*

[← Back to lesson](index.html)

## Sources
- **openFDA** drug adverse events: <https://open.fda.gov/apis/drug/event/>
- **CDC** open data (Socrata): <https://data.cdc.gov/>

## Pull (no key needed for low volume)
Top reported reactions, aggregated server-side with `count`:
```
https://api.fda.gov/drug/event.json?count=patient.reaction.reactionmeddrapt.exact&limit=10
```
Filter to one drug:
```
https://api.fda.gov/drug/event.json?search=patient.drug.medicinalproduct:"IBUPROFEN"&count=patient.reaction.reactionmeddrapt.exact&limit=10
```

## Fetch (Python)
```python
import requests
url = "https://api.fda.gov/drug/event.json"
params = {"count": "patient.reaction.reactionmeddrapt.exact", "limit": 10}
results = requests.get(url, params=params).json()["results"]
for r in results:
    print(r["term"], r["count"])
```
Cache the JSON into `data/` so the classroom activity works offline and without rate limits.

## Result actually retrieved (2026-06-15)
Live pull of the top-8 terms across **all** drug reports
(`count=patient.reaction.reactionmeddrapt.exact&limit=8`):

| Rank | Term | Reports |
|---|---|---|
| 1 | Drug ineffective | 1,279,723 |
| 2 | Death | 837,458 |
| 3 | Off-label use | 835,573 |
| 4 | Nausea | 763,811 |
| 5 | Fatigue | 753,186 |
| 6 | Diarrhoea | 621,405 |
| 7 | Headache | 607,905 |
| 8 | Pain | 599,259 |

**Teaching gold:** the #1 "reaction" is *Drug ineffective* — not a side effect at all.
That, plus "Off-label use" at #3, shows these are **reports of situations**, not a clean
list of physical reactions — exactly why a raw count needs careful interpretation.
These counts are cumulative across all drugs and all time in FAERS; numbers will drift
as new reports arrive, so always record the retrieval date.

This exact pull is cached in
[`data/top_reactions_2026-06-15.json`](data/top_reactions_2026-06-15.json) so the chart
and worksheet stay reproducible.

## Data-ethics note (the whole point of the lesson)
openFDA adverse-event data is **voluntarily reported and unverified** — it shows what
was *reported*, not what a drug *caused*. There is no exposure denominator, so a raw
count cannot establish risk. Teach students to state these limits explicitly and never
sensationalize. This mirrors responsible handling of sensitive patient/student records.
