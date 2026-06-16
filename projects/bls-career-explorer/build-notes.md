---
layout: default
title: Build Notes — Where the Jobs Are
---

# Build Notes — Where the Jobs Are

*How to pull BLS employment & wage data behind this lesson. Reproducible.*

[← Back to lesson](index.html)

## Sources
- **Occupational Outlook Handbook** (median pay + projected growth): <https://www.bls.gov/ooh/>
- **BLS Public Data API v2** (time series): <https://www.bls.gov/developers/>
- **O*NET** (skills/education per career): <https://www.onetonline.org/>

## Pull (API)
Register for a free key (raises the daily limit): <https://data.bls.gov/registrationEngine/>

```python
import requests
# Unemployment rate, 16+, seasonally adjusted (the series used in this lesson):
payload = {"seriesid": ["LNS14000000"], "startyear": "2014", "endyear": "2024",
           "annualaverage": True, "registrationkey": "YOUR_KEY"}
r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/", json=payload).json()
series = r["Results"]["series"][0]["data"]
# NOTE: this series returned monthly rows (M01-M12) with no M13 annual row, so we
# compute each year's annual average as the mean of its 12 monthly values.
```

## What was retrieved (2026-06-15)
Real annual-average unemployment rate, cached to
[`data/bls_unemployment_2026-06-15.json`](data/bls_unemployment_2026-06-15.json):
2014: 6.2 · 2015: 5.3 · 2016: 4.9 · 2017: 4.4 · 2018: 3.9 · 2019: 3.7 ·
**2020: 8.1 (COVID-19)** · 2021: 5.4 · 2022: 3.6 · 2023: 3.6 · 2024: 4.0.

> Note: per-occupation 10-year *projections* live in the OOH (downloadable tables),
> while the API is best for historical employment/wage **time series**. The lesson's
> career research uses live OOH; this trend chart uses the real API series.

## Data-ethics note
Projections are **model estimates, not guarantees** — assumptions can be wrong
(automation, policy, shocks). Cite the data year and treat any forecast as one input,
not destiny.
