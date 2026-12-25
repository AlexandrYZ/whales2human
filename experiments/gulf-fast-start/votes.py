#!/usr/bin/env python3
"""Every vote in one line, to be looked up in the sound: recording, second, gaps, echo, way, what the eye said, and the whales that leave the surface around it.

    python3 votes.py > votes.csv
"""
import csv, datetime, pathlib, sys
import whale as w
from score import PLACES, delay, encounters, heard, key, load, votes

HERE = pathlib.Path(__file__).parent
table = lambda name: {r["call"]: r for r in csv.DictReader(open(HERE / name))}
looks, ways, leaving = table("looks.csv"), table("ways.csv"), table("leaving.csv"); names = {}
W = csv.writer(sys.stdout, lineterminator="\n"); W.writerow("encounter kind place depth_m recording second utc gaps_ms first_four_ms clutter_db echo_ms echo_rise_db way ms_per_s echo_by_eye leaves_s leaves_s_by_eye bytes md5".split())
for (e, kind), r in sorted(votes(encounters(load(HERE / "calls.csv")), {k: v["eye"] for k, v in looks.items()}).items()):
    d, k = r["deployment"], key(r); names.setdefault(d, {w.stamp(n): (n, b, m) for n, b, m in w.recordings(d)}); name, size, md5 = names[d][r["file"]]; way = ways.get(k, {}) if heard(r) else {}
    W.writerow([e + 1, kind, PLACES[d]["place"], PLACES[d]["depth_m"], name, f"{r['start']:.2f}", datetime.datetime.fromtimestamp(r["clock"], datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S"), r["gaps"], f"{r['first4']:.0f}", f"{r['clutter']:.1f}", f"{delay(r):.1f}" if heard(r) else "", f"{r['rise']:.1f}" if heard(r) and r["rise"] is not None else "", way.get("way", "no echo"), way.get("speed", ""), looks[k]["echo"], leaving[k]["at"], leaving[k].get("eye", ""), size, md5])
