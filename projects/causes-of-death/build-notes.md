---
layout: default
title: Build Notes — Leading Causes of Death
---

# Build Notes — Leading Causes of Death

*How the CDC data was pulled and cached. Reproducible.*

[← Back to lesson](index.html)

## Source
- **CDC NCHS — NVSS, Leading Causes of Death (United States)**, on the CDC open-data (Socrata) portal.
- Dataset id: **bi63-dtpu** · Portal: <https://data.cdc.gov/>
- **No API key required** for normal reads (an optional free Socrata "app token" only raises rate limits).

## Pull (Socrata API)
```
https://data.cdc.gov/resource/bi63-dtpu.json?state=United%20States&year=2017
```
```python
import requests
url = "https://data.cdc.gov/resource/bi63-dtpu.json"
params = {"state": "United States", "year": "2017"}
rows = requests.get(url, params=params).json()
for r in rows:
    print(r["cause_name"], r["deaths"], r.get("aadr"))   # aadr = age-adjusted rate
```

## Fields
`year`, `_113_cause_name`, `cause_name`, `state`, `deaths` (count), `aadr` (age-adjusted
death rate per 100,000). The cached file keeps `deaths`; `aadr` is the right field when
comparing across years or states.

## Data-quality & ethics note
A **count** is not a **rate** — to compare populations you need the age-adjusted rate.
The dataset includes sensitive causes (e.g., suicide); present with care and provide
support resources (U.S.: 988). Extracted via WebFetch; re-pull from data.cdc.gov for
authoritative precision.
