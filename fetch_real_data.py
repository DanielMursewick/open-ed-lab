#!/usr/bin/env python3
"""Fetch REAL Census (ACS B01001) and BLS (unemployment) data, cache to data/ files,
and print chart-ready arrays. Keys are read from the environment so they are NEVER
written into the repo. Run:
  CENSUS_KEY=xxx BLS_KEY=yyy /path/to/resume/.venv/bin/python fetch_real_data.py
"""
import os, json, requests

ROOT = "/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab"
CENSUS_KEY = os.environ.get("CENSUS_KEY", "")
BLS_KEY = os.environ.get("BLS_KEY", "")
RETRIEVED = "2026-06-15"

# ---------------- CENSUS: B01001 Sex by Age, South Carolina (state 45) ----------------
def census():
    male = [f"B01001_{i:03d}E" for i in range(3, 26)]    # 003..025
    female = [f"B01001_{i:03d}E" for i in range(27, 50)]  # 027..049
    get = ",".join(["NAME", "B01001_001E"] + male + female)
    url = ("https://api.census.gov/data/2022/acs/acs5"
           f"?get={get}&for=state:45&key={CENSUS_KEY}")
    r = requests.get(url, timeout=60)
    rows = r.json()
    hdr, vals = rows[0], rows[1]
    d = dict(zip(hdr, vals))
    name = d["NAME"]
    total = int(d["B01001_001E"])

    # 23 male bands -> 9 ten-year buckets (female is the same shape, offset +24)
    groups = [("0-9", [3, 4]), ("10-19", [5, 6, 7]), ("20-29", [8, 9, 10, 11]),
              ("30-39", [12, 13]), ("40-49", [14, 15]), ("50-59", [16, 17]),
              ("60-69", [18, 19, 20, 21]), ("70-79", [22, 23]), ("80+", [24, 25])]
    labels, mpct, fpct, mcount, fcount = [], [], [], [], []
    for label, idxs in groups:
        m = sum(int(d[f"B01001_{i:03d}E"]) for i in idxs)
        f = sum(int(d[f"B01001_{i+24:03d}E"]) for i in idxs)
        labels.append(label)
        mcount.append(m); fcount.append(f)
        mpct.append(round(100 * m / total, 2))
        fpct.append(round(100 * f / total, 2))

    cache = {
        "source": "U.S. Census Bureau — ACS 5-Year Estimates, Table B01001 (Sex by Age)",
        "url_template": "https://api.census.gov/data/2022/acs/acs5?get=group(B01001)&for=state:45&key=YOUR_KEY",
        "geography": name, "vintage": "ACS 2022 5-year", "retrieved": RETRIEVED,
        "total_population": total,
        "note": "Counts aggregated into 10-year age buckets by sex. Pyramid charts males as negative %.",
        "buckets": [
            {"age": labels[i], "male": mcount[i], "female": fcount[i],
             "male_pct": mpct[i], "female_pct": fpct[i]} for i in range(len(labels))]
    }
    with open(f"{ROOT}/projects/census-population/data/acs_b01001_sc_2026-06-15.json", "w") as fh:
        json.dump(cache, fh, indent=2)
    print("CENSUS:", name, "total =", total)
    print("  labels =", labels)
    print("  male_neg =", [-x for x in mpct])
    print("  female  =", fpct)

# ---------------- BLS: Unemployment Rate (LNS14000000), annual ----------------
def bls():
    payload = {"seriesid": ["LNS14000000"], "startyear": "2014", "endyear": "2024",
               "annualaverage": True, "registrationkey": BLS_KEY}
    r = requests.post("https://api.bls.gov/publicAPI/v2/timeseries/data/",
                      json=payload, timeout=60)
    j = r.json()
    series = j["Results"]["series"][0]["data"]
    # The API returned monthly rows (M01-M12) with no M13 annual row, so compute the
    # annual average ourselves from the 12 monthly values per year.
    from collections import defaultdict
    by_year = defaultdict(list)
    for x in series:
        if x["period"].startswith("M") and x["period"] != "M13":
            by_year[int(x["year"])].append(float(x["value"]))
    annual = sorted((y, round(sum(v) / len(v), 1)) for y, v in by_year.items())
    cache = {
        "source": "U.S. Bureau of Labor Statistics — LNS14000000 (Unemployment Rate, 16+, seasonally adjusted)",
        "endpoint": "https://api.bls.gov/publicAPI/v2/timeseries/data/ (registrationkey required for volume)",
        "retrieved": RETRIEVED, "measure": "Annual average unemployment rate (%)",
        "note": "Annual values are the mean of the 12 monthly observations (the API returned monthly rows, no M13). BLS public API serves time series; per-occupation projections (OOH) are a separate downloadable program, not this API.",
        "series": [{"year": y, "value": v} for y, v in annual]
    }
    with open(f"{ROOT}/projects/bls-career-explorer/data/bls_unemployment_2026-06-15.json", "w") as fh:
        json.dump(cache, fh, indent=2)
    print("BLS unemployment annual:", annual)

if __name__ == "__main__":
    if not CENSUS_KEY or not BLS_KEY:
        raise SystemExit("Set CENSUS_KEY and BLS_KEY env vars.")
    census()
    bls()
