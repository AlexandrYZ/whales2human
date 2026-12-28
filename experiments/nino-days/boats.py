"""Were beaked whales off Hawaii Island met more in El Nino, by the boats and by the recorder? The same measures for both, and the same with the index of other years. Not planned.

  python3 boats.py HOURS NOAA    HOURS is hawaii-hours.csv.gz (experiments/false-silence, T-4540), NOAA the folder with meiv2.data. Reads two tables of the boats from the authors' repository

The boats: Barrios, Baird and Kratofil 2024 (doi 10.3354/meps14742), sightings and hours of effort in 45 field periods, 2002 to 2022. Their repository has no licence, so nothing of it is kept here.
The recorder: hours with the class off Hawaii Island, 2008 to 2019, in all deployments that have labels of the class. El Nino is an index of 0.5 or more, La Nina -0.5 or less, as in their paper. The range
leaves out one field period or one deployment at a time (approximate 95%, jackknife). The rank test is theirs: Kruskal and Wallis on the rates of the periods in the three phases."""

import pathlib
import sys
import numpy as np
import pandas as pd
from scipy import stats

FOLDER = "https://raw.githubusercontent.com/dannybarrios/enso_beaked/c2a87d44a894bb02ba412af886f1fb594ce81096/CSVs/"
WHALES = {
    "goose-beaked whale": ("goosebeaked", "Cuvier's beaked whale", "Zc"),
    "Blainville's beaked whale": ("Blainville", "Blainville's beaked whale", "Md"),
}
index = {}
for row in (x.split() for x in open(pathlib.Path(sys.argv[2]) / "meiv2.data")):
    if len(row) == 13 and row[0].isdigit():
        index |= {(int(row[0]), m): float(v) if float(v) > -99 else np.nan for m, v in enumerate(row[1:], 1)}


def phase(value):
    return np.select([value >= 0.5, value <= -0.5, value > -0.5], ["nino", "nina", "neutral"], "")


def rates(met, effort, unit, value):
    """how often in each phase, and El Nino over La Nina with its range"""
    d = pd.DataFrame({"met": np.asarray(met, float), "effort": np.asarray(effort, float), "unit": np.asarray(unit), "phase": phase(value)})
    s = d[d.phase != ""].groupby(["unit", "phase"])[["met", "effort"]].sum().unstack(fill_value=0)
    each = {p: (s["met"][p], s["effort"][p]) for p in ("nina", "neutral", "nino")}

    def ratio(keep):
        a, b, c, e = (x[keep].sum() for x in (*each["nino"], *each["nina"]))
        return a * e / (b * c) if b and c else np.nan

    r = ratio(np.ones(len(s), bool))
    j = np.log([ratio(np.arange(len(s)) != i) for i in range(len(s))])
    j = j[np.isfinite(j)]
    half = 1.96 * np.sqrt((len(j) - 1) / len(j) * ((j - j.mean()) ** 2).sum())
    return {p: 100 * m.sum() / e.sum() for p, (m, e) in each.items()}, (r, r * np.exp(-half), r * np.exp(half))


def rank(rate, value):
    p = phase(value)
    return stats.kruskal(*(rate[p == x] for x in ("nina", "neutral", "nino") if (p == x).any()))


def tell(name, met, effort, unit, value, year, month, shifts):
    per, (r, low, high) = rates(met, effort, unit, value)
    print(f"   {name}: La Nina {per['nina']:.2f}, neutral {per['neutral']:.2f}, El Nino {per['nino']:.2f}. El Nino over La Nina {r:.2f} ({low:.2f} to {high:.2f})")
    at = {k: np.array([index.get((y + k, m), np.nan) for y, m in zip(year, month)]) for k in [0, *shifts]}
    if shifts:
        x = {k: rates(met, effort, unit, v)[1][0] for k, v in at.items()}
        print(f"      with NOAA's index of today {x[0]:.2f}. As high in {sum(v >= x[0] for k, v in x.items() if k)} of {len(shifts)} other years")
    return at


boats = pd.read_csv(FOLDER + "hawaii_sighting_rates_by_consecutive_times_justsearching.csv")
seen = pd.read_csv(FOLDER + "Allsightings_biasremoved_perbelow30hradj_oneffort_375m_HI_Island.csv")
lost = seen[~pd.MultiIndex.from_frame(seen[["year", "month"]]).isin(pd.MultiIndex.from_frame(boats[["year", "month"]]))]
count = lost.groupby(["year", "Species"]).size()
print(f"{len(boats)} field periods, {len(seen)} sightings. Without a period of the same year and month:", ", ".join(f"{n} of {s} in {y}" for (y, s), n in count.items()))
print("Those of 2004 lie in the weeks of the period that has the month 11 and 91 hours of effort. Below they are put there")
uncued = seen[seen.Sighting_Cue != "Splash, blow, or fin"]
print("Without a visual cue, by which the paper chose:", ", ".join(f"{s}, {m}/{y}, cue '{c}'" for s, m, y, c in uncued[["Species", "month", "year", "Sighting_Cue"]].itertuples(index=False)), "\n")
hours = pd.read_csv(sys.argv[1], parse_dates=["utc"])
hours = hours[(hours.site == "Hawaii") & (hours.effort == "ok") & (hours.noaa != "unusable")]
for name, (sighted, species, heard) in WHALES.items():
    print(name)
    n = ((lost.year == 2004) & (lost.Species == species)).sum()
    back = boats[sighted] + n * ((boats.year == 2004) & (boats.month == 11))
    cued = back.copy()
    for s in uncued[uncued.Species == species].itertuples():
        cued -= (boats.year == s.year) & (boats.month == s.month)
    ways = [("as in their table", boats[sighted]), (f"with {n} lost sightings back", back)] + [("and without the one that has no visual cue", cued)] * bool((cued != back).any())
    for label, met in ways:
        at = tell(f"boats, sightings in 100 hours, {label}", met, boats.eff_hours, boats.index, boats.MEI.to_numpy(), boats.year, boats.month, [*range(-23, -1), *range(2, 5)])
        rate = (met / boats.eff_hours).to_numpy()
        h = {k: rank(rate, v).statistic for k, v in at.items()}
        print(
            f"      rank test of the three phases p {rank(rate, boats.MEI.to_numpy()).pvalue:.3f}, with NOAA's index of today {rank(rate, at[0]).pvalue:.3f}. As strong in {sum(v >= h[0] for k, v in h.items() if k)} of {len(h) - 1} other years"
        )
    labelled = hours[hours[heard].notna()]
    for label, out, shifts in ((f"in {labelled.deployment.nunique()} deployments", [], [*range(-29, -1), *range(2, 8)]), ("without Hawaii 10", [10], [])):
        h = labelled[~labelled.deployment.isin(out)]
        local = h.utc - pd.Timedelta(hours=10)
        season = local + pd.to_timedelta(np.where(local.dt.day >= 16, 20, 0), unit="D")
        value = np.array([index[y, m] for y, m in zip(season.dt.year, season.dt.month)])
        tell(f"recorder, hours of 100 with a click, {label}", h[heard] > 0, np.ones(len(h)), h.deployment, value, season.dt.year, season.dt.month, shifts)
