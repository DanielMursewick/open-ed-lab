---
layout: default
title: Build Notes — How Close Did the Asteroids Come?
---

# Build Notes — How Close Did the Asteroids Come?

*How the NASA NeoWs data was pulled, cached, and converted. Reproducible.*

[← Back to lesson](index.html)

## Source
- **NASA Near-Earth Object Web Service (NeoWs)** — <https://api.nasa.gov/> (see "Asteroids - NeoWs").
- Works with the shared **`DEMO_KEY`** for low volume; get your own free key at
  <https://api.nasa.gov/> (instant, ~2 min) for higher rate limits.

## Pull (API)
```
https://api.nasa.gov/neo/rest/v1/feed?start_date=2026-06-15&end_date=2026-06-22&api_key=DEMO_KEY
```
(Feed range is max 7 days. Omit dates to default to the next 7 days.)

```python
import requests
url = "https://api.nasa.gov/neo/rest/v1/feed"
params = {"start_date": "2026-06-15", "end_date": "2026-06-22", "api_key": "DEMO_KEY"}
data = requests.get(url, params=params).json()
print("count:", data["element_count"])
for day, objs in data["near_earth_objects"].items():
    for o in objs:
        ca = o["close_approach_data"][0]
        print(o["name"],
              o["estimated_diameter"]["meters"]["estimated_diameter_max"],
              ca["miss_distance"]["kilometers"],
              ca["relative_velocity"]["kilometers_per_hour"],
              o["is_potentially_hazardous_asteroid"])
```

## Conversion used in the lesson
Miss distance in **lunar distances** = `miss_distance_km / 384400` (mean Earth–Moon distance).

## Data-quality note
Diameters are **estimate ranges** (we charted the max); approaches are **computed
predictions**; "potentially hazardous" is a classification based on size + orbit
proximity (MOID), not a single pass. Extracted via WebFetch; re-pull for precision.
