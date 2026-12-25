#!/usr/bin/env python3
"""Wind and waves over the recorders at the hours of the encounters, from ERA5.

    python3 weather.py waves.csv weather.csv      needs numcodecs; reads one hour of the whole world at a time, about 2.5 MB, and keeps one point

ERA5: Hersbach et al. 2020, doi:10.1002/qj.3803, as served by Google (https://github.com/google-research/arco-era5). Mean of the hour of the call, the one before and the one after.
"""
import csv
import datetime as dt
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from numcodecs import Blosc

STORE = "https://storage.googleapis.com/gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3"
NAMES = {"u": "10m_u_component_of_wind", "v": "10m_v_component_of_wind",
         "height": "significant_height_of_combined_wind_waves_and_swell", "period": "mean_wave_period"}


def world(name, hour):
    """One hour of one quantity, 721 by 1,440 points, from the north pole and from Greenwich."""
    for again in range(6):
        try:
            with urllib.request.urlopen(f"{STORE}/{NAMES[name]}/{hour}.0.0", timeout=90) as f:
                return np.frombuffer(Blosc().decode(f.read()), "<f4").reshape(721, 1440)
        except Exception as error:
            if again == 5 or getattr(error, "code", 0) == 404:
                raise


def point(a, lat, lon):
    """The nearest point, or the mean of the nearest ones at sea if that one is on land."""
    i, j = int(round((90 - lat) * 4)), int(round((lon % 360) * 4)) % 1440
    if np.isfinite(a[i, j]):
        return float(a[i, j])
    near = a[i - 2:i + 3, j - 2:j + 3]
    return float(np.nanmean(near)) if np.isfinite(near).any() else float("nan")


def one(row):
    middle = int(round((dt.datetime.fromisoformat(row["time"]) - dt.datetime(1900, 1, 1)).total_seconds() / 3600))
    H = [{n: point(world(n, h), float(row["lat"]), float(row["lon"])) for n in NAMES} for h in (middle - 1, middle, middle + 1)]
    return dict(call=row["call"], time=row["time"], wind=round(float(np.mean([np.hypot(h["u"], h["v"]) for h in H])), 2),
                height=round(float(np.mean([h["height"] for h in H])), 2), period=round(float(np.mean([h["period"] for h in H])), 2))


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as pool:
        out = list(pool.map(one, csv.DictReader(open(sys.argv[1]))))
    with open(sys.argv[2], "w", newline="") as f:
        w = csv.DictWriter(f, list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(len(out), "encounters")
