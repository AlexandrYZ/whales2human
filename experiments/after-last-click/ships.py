"""Of the sperm whales that observers on seismic ships saw, how many did the hydrophones hear too? plan-ships.md says what is counted

    python3 ships.py read FOLDER [REPORT ...]     the lists of eight monitoring reports (PDF, turned into text by pdftotext -layout) -> ships.csv, checked against each report's own totals
    python3 ships.py score                        from ships.csv
    python3 ships.py ideal FILES                  what perfect ears would hear of a whale that is up, from tags. FILES as for rules.py
    python3 ships.py after FOLDER                 not planned: how near the whales were, and the silent hours as far as the tables of measures tell

The reports: https://www.fisheries.noaa.gov/marine-mammal-protection/issued-letters-authorization-oil-and-gas-industry-geophysical-survey . Needs numpy and pandas"""

import pathlib
import re
import subprocess
import sys

import numpy as np
import pandas as pd

import silence as S

HERE = S.HERE
REPORTS = {"WGE5-2024": "2025-04_WGE5-2024LOA-MonRep-OPR1", "TGSA4-2025": "2025-08_TGSA4-2025LOA-MonRep-OPR1", "WGE7-2024": "2025-08_WGE7-2024LOA-MonRep-OPR1", "ViridienLIII-2025": "2025-12_ViridienLIII-2025LOA-MonRep-OPR1",
           "WGE8-2025": "2026-05_westerngecoe8-2025loa-monrep-opr1", "TGSAW1-2026": "2026-09_tgsaw1-2026loa-monrep-opr1", "WGE9-2026": "2026-10_westerngecoe9-2026loa-monrep-opr1", "bpMadDog-2026": "2026-11_bpmaddog-2026loa-monrep-opr1"}
SEEN = ("WGE5-2024", "WGE8-2025")  # we had looked into these before the plan
ROW = re.compile(r"^\s*(?:(\d{1,2}/\d{1,2}/\d{4})\s+)?(\d{1,3})(?:\s*[,&/]\s*(\d{1,3}))?\s+(?:(\d{1,2}/\d{1,2}/\d{4})\s+)?(\S.*)$")


def text(path):
    return path.read_text(errors="replace") if path.suffix == ".txt" else subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, errors="replace", check=True).stdout


def lists(t):
    """The rows of every table that name a date and the number of a record. `what` is set in the two lists of what was noticed while the airguns were working"""
    out, what, ship = [], None, None
    for line in t.split("\n"):
        cap = re.match(r"^\s*Table \d+\s*[.:]\s*(.*)", line)
        if cap and "...." not in line:
            c = cap[1].lower()
            what = ("seen" if c.startswith("visual") else "heard") if "overview" in c and "active source" in c else None
            ship = None
            continue
        m = ROW.match(line)
        if m and (m[1] or m[4]):
            out.append([what, ship, m[1] or m[4], int(m[2]), int(m[3]) if m[3] else None, m[5]])
        elif re.match(r"^\s{20,}[A-Z][A-Za-z.]+( [A-Z][A-Za-z.]+){1,2}\s*$", line) and not re.search(r"Common|Name|Number|Behavio|Source|Action|Mitigation|Detection|Sighting|Travel|Diving|Whale|Dolphin|Turtle|Survey|Rights|Volume|Power", line, re.I):
            ship = line.strip()
    return pd.DataFrame(out, columns=["what", "ship", "date", "number", "partner", "rest"])


def told(t):
    """Pairs (record of the observers, record of the hydrophones) that the text tells of"""
    head = re.compile(r"(Visual|Acoustic) (?:sighting|detection|observation)s? ?(?:VD|AD)? ?#? ?(\d{1,3}) ?[.:]\s", re.I)
    marks = list(head.finditer(t))
    out = set()
    for m, n in zip(marks, [*marks[1:], None]):
        body = re.sub(r"\s+", " ", t[m.end() : n.start() if n else m.end() + 3000])
        for s in re.split(r"(?<=[a-z)]\.) ", body):
            if not re.search("correlat", s, re.I):
                continue
            if m[1].lower() == "visual":
                out |= {(int(m[2]), int(a)) for a in re.findall(r"(?:AD|PAM|acoustic|detection)[^.\d]{0,40}?(\d{3})\b", s, re.I)}
            else:
                out |= {(int(v), int(m[2])) for v in re.findall(r"visual[^.\d]{0,40}?(\d{1,2}|1\d\d)\b", s, re.I)}
    return {(v, a) for v, a in out if v < 500 <= a}


def days(s):
    """A date of a report, read as month/day and as day/month: both happen, inside one report too"""
    a, b, y = map(int, s.split("/"))
    return {(y, m, d) for m, d in ((a, b), (b, a)) if m <= 12}


def pairs(k, t):
    """Which rows of the two lists have a partner? Told by the row itself, by any other table with the same ship, date and number, or by the text. Records of the hydrophones count from 501, one list leaves the 5 out"""
    k = k.copy()
    k["days"] = k.date.map(days)
    known = [(r.ship, r.days, *sorted((r.number, int(r.partner)))) for r in k.itertuples() if pd.notna(r.partner) and min(r.number, r.partner) < 500 <= max(r.number, r.partner)]
    k = k[k.what.notna()].copy()
    k["number"] = np.where((k.what == "heard") & (k.number < 500), k.number + 500, k.number)
    seen, heard = k[k.what == "seen"], k[k.what == "heard"]
    for v, a in told(t):
        for x in seen[seen.number == v].itertuples():
            known += [(x.ship, x.days, v, a) for y in heard[(heard.ship == x.ship) & (heard.number == a)].itertuples() if x.days & y.days]
    k["paired"] = [any(r.ship == s and r.number == (v if r.what == "seen" else a) and r.days & d for s, d, v, a in known) for r in k.itertuples()]
    return k


def totals(t):
    """Whales noticed at each state of the source, ship by ship, from the report's own summary tables: (seen, heard) while the source worked"""
    out = {}
    for what, start in (("seen", r"Table \d+\s*[.:]\s*Visual (?:protected species )?(?:sightings|detections) by source activity"), ("heard", r"Table \d+\s*[.:]\s*Acoustic (?:protected species )?(?:sightings|detections) by source activity")):
        i = next((m.end() for m in re.finditer(start, t) if "...." not in t[m.start() : m.end() + 120].split("\n")[0]), None)
        if i is None:
            continue
        part = t[i : i + 6000]
        j = re.search(r"\n\s*(?:Project )?Total[^\n]*\n(?:(?!\n\s*Table).)*?(?=\n\s*Table \d+)", part, re.S)
        part = part[: j.end()] if j else part
        rows = [(m[1].lower(), int(m[2])) for m in re.finditer(r"^\s*(Silent|Ramp[- ]?up\*?|Soft start\*?|Full volume|Full power|Reduced volume\*?|Total|Project Total)\s+(\d+)\s+\d+", part, re.M | re.I)]
        out[what] = rows
    return out


def read(folder, *only):
    rows = []
    for name, stem in REPORTS.items():
        if only and name not in only:
            continue
        path = next(p for p in (pathlib.Path(folder) / f"{stem}.txt", pathlib.Path(folder) / f"{stem}.pdf") if p.exists())
        t = text(path)
        k = pairs(lists(t), t)
        whale = k[k.rest.str.match(r"sperm whale", case=False)].copy()
        print(f"{name}: {len(k)} rows, {(k.what == 'seen').sum()} seen and {(k.what == 'heard').sum()} heard, on {', '.join(sorted(k.ship.dropna().unique()))}. Lines with a sperm whale in the lists {len(whale)}")
        for what, r in totals(t).items():
            print("   the report's own number of whales", what, r)
        whale["report"] = name
        whale["ship"] = whale.ship.fillna("the one ship")
        rows.append(whale[["report", "ship", "what", "date", "number", "paired"]])
    k = pd.concat(rows)
    print(k.groupby(["report", "ship", "what"], dropna=False).size().to_string())
    print("numbers used twice in one list:", int(k.duplicated(["report", "ship", "what", "number"]).sum()), "rows without a ship:", int(k.ship.isna().sum()))
    return k


def share(k, col):
    return k[col].sum() / len(k) if len(k) else np.nan


def show(name, k, col):
    """Share of the rows, whole ships drawn anew"""
    rng, by = np.random.default_rng(1), [x for _, x in k.groupby(["report", "ship"])]
    b = [share(pd.concat([by[i] for i in rng.integers(len(by), size=len(by))]), col) for _ in range(5000)]
    low, high = np.nanpercentile(b, [2.5, 97.5])
    print(f"   {name:<78}{k[col].sum():4.0f} of {len(k):4d} = {100 * share(k, col):3.0f}% ({100 * low:.0f} to {100 * high:.0f}), {len(by)} ships")
    return low, high


def score():
    k = pd.read_csv(HERE / "ships.csv")
    seen, heard = k[k.what == "seen"].copy(), k[k.what == "heard"].copy()
    days = set(zip(heard.report, heard.ship, heard.date))
    seen["day"] = [x in days for x in zip(seen.report, seen.ship, seen.date)]
    seen["day"] |= seen.paired
    print("SPERM WHALES NOTICED FROM SEISMIC SHIPS IN THE GULF OF MEXICO WHILE THE AIRGUNS WORKED. Ranges of 95%, whole ships drawn anew")
    new = ~seen.report.isin(SEEN)
    low, high = show("SEEN, and the same whales heard: six reports not looked into before", seen[new], "paired")
    print("ANSWER to the forecast that the hydrophones miss more than half of the sperm whales that are seen:", "yes" if high < 0.5 else "no" if low >= 0.5 else "cannot tell")
    show("SEEN, and the same whales heard: all eight reports", seen, "paired")
    show("SEEN, and any sperm whale heard from that ship on that day: all eight", seen, "day")
    show("HEARD, by day or night, and the same whales seen: all eight", heard, "paired")
    print("ship by ship: seen, of these heard, heard in all")
    for (report, ship), x in k.groupby(["report", "ship"]):
        print(f"   {report:<18}{ship:<18}{(x.what == 'seen').sum():4d}{((x.what == 'seen') & x.paired).sum():4d}{(x.what == 'heard').sum():4d}")


def after(folder):
    """Not planned. The nearest distance to the airguns stands in the list of what was seen. The tables of measures say of each delay or shutdown whether observers, hydrophones or both gave the alarm, in silent hours too"""
    near, alarm, sums, other = [], [], {}, []
    for name, stem in REPORTS.items():
        t = text(next(p for p in (pathlib.Path(folder) / f"{stem}.txt", pathlib.Path(folder) / f"{stem}.pdf") if p.exists()))
        k = lists(t)
        p = pairs(k, t)
        for r in p[(p.what == "seen") & p.rest.str.match("sperm whale", case=False)].itertuples():
            m = re.search(r"(?:volume|power|ramp[- ]?up|soft start)\*?\s+(\d[\d,]*)", r.rest, re.I)
            near.append((name, r.ship, r.paired, float(m[1].replace(",", "")) if m else np.nan))
        other += [(name, r.ship, r.paired) for r in p[(p.what == "seen") & p.rest.str.contains("dolphin|pilot whale|killer whale|melon", case=False)].itertuples()]
        for r in k[k.what.isna()].itertuples():
            m = re.match(r"(Both|Visual|Acoustic)\s+Sperm whale", r.rest, re.I)
            if m:
                alarm.append((name, r.ship, m[1].lower(), "silent" if re.search(r"\b(None|Silent)\b", r.rest) else "working"))
        for what, rows in totals(t).items():
            last = [i for i, (state, _) in enumerate(rows) if state == "silent"][-1]
            sums[name, what] = [sum(n for state, n in rows[last:] if state == "silent"), sum(n for state, n in rows[last:] if state not in ("silent", "total", "project total"))]
    k = pd.DataFrame(near, columns=["report", "ship", "paired", "m"])
    print("NOT PLANNED. How near did the seen whales come to the airguns?", k.m.notna().sum(), "of", len(k), "rows give it")
    for name, x in (("heard too", k[k.paired]), ("not heard", k[~k.paired])):
        print(f"   {name}: middle {x.m.median():.0f} m, one in four nearer than {x.m.quantile(.25):.0f}, one in four farther than {x.m.quantile(.75):.0f}")
    for low, high in ((0, 500), (500, 1000), (1000, 1500), (1500, 2500), (2500, 1e9)):
        x = k[(k.m >= low) & (k.m < high)]
        print(f"   {low:.0f} to {high:.0f} m: {x.paired.sum()} of {len(x)} heard")
    show("nearer than 1,500 m, the zone of the rule: seen, and heard", k[k.m < 1500].fillna({"ship": "one"}), "paired")
    show("for comparison, groups of dolphins and small toothed whales: seen, and heard", pd.DataFrame(other, columns=["report", "ship", "paired"]).fillna({"ship": "one"}), "paired")
    a = pd.DataFrame(alarm, columns=["report", "ship", "who", "airguns"])
    print("Delays and shutdowns for sperm whales, by who noticed them (tables of measures)")
    print(a.groupby(["airguns", "who"]).size().unstack(fill_value=0).to_string())
    s = pd.DataFrame(sums, index=["silent", "working"]).T.groupby(level=1).sum()
    print("Whale groups of any kind noticed, by the reports' own sums")
    print(s.to_string())


def ideal(*files):
    """At the moments when a whale with a tag is above 2 m, so that it can be seen: did it click in the half hour before, or in the half hour before or after?"""
    import rules as R

    listed, off = R.load(*files)
    print("WHAT PERFECT EARS WOULD HEAR OF A WHALE THAT CAN BE SEEN. Share of the time above 2 m")
    for name, tags in (("Dominica", R.pressure(files[5])), ("Norway", off)):
        rows, b = [], R.blocks({tag: name for tag in tags})
        for tag, x in tags.items():
            if name == "Dominica":
                t, holes, now, up = listed[tag]["t"], listed[tag]["holes"], np.arange(len(x), dtype=float), np.nan_to_num(x, nan=1e9) < 2
            else:
                t, holes, now, up = x["t"], x["holes"], x["u"], x["depth"] < 2
            now = now[up & (now >= t[0] + 3600) & (now < t[-1])]
            a, ok = R.ago(now, t, holes)
            after = (t[np.searchsorted(t, now, "right")] - now) / 60
            rows.append((b[tag], ok.sum(), (a[ok] < 30).sum(), ((a[ok] < 30) | (after[ok] < 30)).sum()))
        R.line(f"{name}, {len(rows)} tags: a click in the 30 min before, and before or after", pd.DataFrame(rows, columns=["block", "m", "a", "b"]), R.ratio("m", ["a", "b"]))


def main():
    step, *rest = sys.argv[1:] or [""]
    if step == "read" and rest:
        k = read(*rest)
        if len(rest) == 1:
            k.to_csv(HERE / "ships.csv", index=False)
    elif step == "score" and not rest:
        score()
    elif step == "after" and len(rest) == 1:
        after(*rest)
    elif step == "ideal" and len(rest) == 7:
        ideal(*rest)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
