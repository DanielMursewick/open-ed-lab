---
layout: default
title: Build Notes — The Digital Divide
---

# Build Notes — The Digital Divide

*How the World Bank data was pulled and cached. Reproducible.*

[← Back to lesson](index.html)

## Source
- **World Bank Open Data**, indicator **IT.NET.USER.ZS** (Individuals using the Internet, % of population).
- Indicator page: <https://data.worldbank.org/indicator/IT.NET.USER.ZS>
- **No API key required.**

## Pull (API)
```
https://api.worldbank.org/v2/country/USA;WLD/indicator/IT.NET.USER.ZS?format=json&date=2010:2022
```
The response is `[metadata, data]`; the data array holds one object per country-year with
`country.value`, `date`, and `value`.

```python
import requests
url = ("https://api.worldbank.org/v2/country/USA;WLD/indicator/"
       "IT.NET.USER.ZS?format=json&date=2010:2022&per_page=100")
meta, rows = requests.get(url).json()
for r in rows:
    print(r["country"]["value"], r["date"], r["value"])
```

## What was retrieved (2026-06-15)
13 years x 2 entities, cached to
[`data/worldbank_internet_use_2026-06-15.json`](data/worldbank_internet_use_2026-06-15.json).
**Provenance caveat:** extracted via WebFetch's summarizer; re-pull from the API for
authoritative precision.

## Data-quality note
World Bank values are **modeled estimates** assembled from differing national surveys, so
a series can wobble (U.S. 2012 > 2013). Document such artifacts rather than silently
smoothing them.
