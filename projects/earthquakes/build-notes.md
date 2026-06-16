---
layout: default
title: Build Notes — Reading Real Earthquake Data
---

# Build Notes — Reading Real Earthquake Data

*How the USGS data was pulled, cached, and prepared. Reproducible.*

[← Back to lesson](index.html)

## Source
- **USGS Earthquake Hazards Program**, GeoJSON feeds: <https://earthquake.usgs.gov/earthquakes/feed/v1.0/>
- Feed used: **significant earthquakes, past month**
  <https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson>
- **No API key required.**

## What was retrieved (2026-06-15)
The live feed returned **15 features**. The exact records are cached in
[`data/significant_month_2026-06-15.json`](data/significant_month_2026-06-15.json) so the
classroom activity is reproducible and works offline. The feed is a rolling 30-day
window, so the live version will differ from this dated snapshot.

**Provenance caveat (honesty):** this snapshot was extracted from the GeoJSON via an
automated summarizer (top 15 by magnitude). The authoritative source is always the live
URL above; re-pull and diff if exact precision matters.

## Pull & clean (Python)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install requests
```
```python
import requests, datetime as dt

url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/significant_month.geojson"
gj = requests.get(url).json()
print("count:", gj["metadata"]["count"])

rows = []
for f in gj["features"]:
    p = f["properties"]
    rows.append((p["mag"], p["place"], p["time"]))

# 'time' is Unix epoch MILLISECONDS -> convert:
def to_date(ms):
    return dt.datetime.utcfromtimestamp(ms / 1000).strftime("%Y-%m-%d %H:%M UTC")

# Cleaning the two known issues:
clean = [r for r in rows if r[0] is not None]          # drop the null "Sonic Boom"
# then de-duplicate near-identical Hawaii readings by (place, time).
```

## Data-quality note
Three real lessons live in this feed: a **null magnitude** non-earthquake (a sonic boom),
a **duplicate** reading of one Hawaii event (6.0 vs 5.96), and **epoch-millisecond
timestamps** that must be converted before they mean anything. Always clean and document
before analyzing.
