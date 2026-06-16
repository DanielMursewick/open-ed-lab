---
layout: default
title: Build Notes — Population Pyramids
---

# Build Notes — Population Pyramids

*How the data behind this lesson was pulled and reshaped. Reproducible.*

[← Back to lesson](index.html)

## Source
- **Table B01001 — Sex by Age**, American Community Survey 5-Year Estimates.
- Browse: <https://data.census.gov/> · API docs: <https://www.census.gov/data/developers/data-sets/acs-5year.html>

## Pull (API)
Get a free key at <https://api.census.gov/data/key_signup.html> (you must click the
activation link in the email), then:

```
https://api.census.gov/data/2022/acs/acs5?get=group(B01001)&for=state:45&key=YOUR_KEY
```
(`state:45` = South Carolina — used for this chart. Swap the geography for any state or place FIPS.)

## Reshape (Python)
```python
import requests

male = [f"B01001_{i:03d}E" for i in range(3, 26)]    # 003..025 male age bands
female = [f"B01001_{i:03d}E" for i in range(27, 50)]  # 027..049 female age bands
get = ",".join(["NAME", "B01001_001E"] + male + female)
url = f"https://api.census.gov/data/2022/acs/acs5?get={get}&for=state:45&key=YOUR_KEY"
hdr, vals = requests.get(url).json()
d = dict(zip(hdr, vals))
# Sum each band group into 10-year buckets, divide by B01001_001E (total) for %.
# Males are charted as negative values to form the back-to-back pyramid.
```

## What was retrieved (2026-06-15)
South Carolina, ACS 2022 5-year, total population **5,142,750**. The exact bucketed
counts/percentages are cached in
[`data/acs_b01001_sc_2026-06-15.json`](data/acs_b01001_sc_2026-06-15.json). Pulled with a
deterministic Python `requests` call (not a summarizer), so the numbers are exact.

## Data-ethics note
ACS publishes **aggregated estimates with margins of error**, never individuals.
Always report the MOE and avoid implying false precision — the same minimum-necessary,
de-identified principle behind FERPA/SOPPA.
