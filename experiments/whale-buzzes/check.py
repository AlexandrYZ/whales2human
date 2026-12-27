"""Counts the table, the readers and the two neighbours of ../../tools/whale-buzzes.md again: python3 check.py

From buzzes.csv and readers.csv, and for the hours of the neighbours from ../whale-minutes. What a buzz loses when it is fainter is counted elsewhere, the page has the link"""

import collections
import csv
import datetime as dt
import gzip
import math
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
LOTS = {"gulf": "Gulf of Maine", "south": "South, with a neighbour", "rest": "All others", "faint": "Blake Escarpment, faint whales"}


def table(name):
    with open(HERE / name) as f:
        return list(csv.DictReader(f))


def sounds(rows):
    """Which sound each row is: one can stand in the beams of two whales or more"""
    up = {r["buzz"]: r["buzz"] for r in buzzes}

    def root(x):
        while up[x] != x:
            x = up[x]
        return x
    for r in buzzes:
        for q in r["same_sound"].split():
            up[root(q)] = root(r["buzz"])
    return {root(r["buzz"]) for r in rows}


buzzes, answers = table("buzzes.csv"), table("readers.csv")
both = lambda r: r["reader_one"] + r["reader_two"] == "BB"
yes = [r for r in buzzes if r["both_say_buzz"] == "yes"]
assert all(both(r) == (r["both_say_buzz"] == "yes") for r in buzzes)
assert all((r["firm"] == "yes") == (both(r) and bool(r["whale"]) and r["usual_clicks_stop"] == "yes") for r in buzzes)
day = lambda r: (r["recorder"], r["start_utc"][:10])
print(f"{len(buzzes)} rows in {len({r['recording'] for r in buzzes})} recordings of {len({r['recorder'] for r in buzzes})} recorders, {min(r['start_utc'] for r in buzzes)[:10]} to {max(r['start_utc'] for r in buzzes)[:10]}")
print(f"A buzz for both readers: {len(yes)} rows, {len(sounds(yes))} sounds, {len({r['start_utc'][:10] for r in yes})} dates, {len({r['recorder'] for r in yes})} recorders. Firm: {sum(r['firm'] == 'yes' for r in yes)}. "
      f"With a whale {sum(bool(r['whale']) for r in yes)}, with its distance and depth {sum(bool(r['whale_distance_m']) for r in yes)}")
rest = [r for r in buzzes if not both(r)]
said = collections.Counter("".join(sorted(r["reader_one"] + r["reader_two"])) for r in rest)
print(f"The other {len(rest)} rows: none for both {said['NN']}, perhaps for one or both {said['PP'] + said['BP'] + said['NP']}, a buzz for one and none for the other {said['BN']}. "
      f"The same sound as one of the {len(sounds(yes))}, in the beam of another whale: {sum(bool(sounds([r]) & sounds(yes)) for r in rest)}")
print("Place: rows, a buzz for both, firm, dates with one for both")
places = collections.defaultdict(list)
for r in buzzes:
    places[r["place"]].append(r)
for name, k in sorted(places.items(), key=lambda p: -sum(map(both, p[1]))):
    print(f"   {name}: {len(k)}, {sum(map(both, k))}, {sum(r['firm'] == 'yes' for r in k)}, {len({r['start_utc'][:10] for r in k if both(r)})}")
EXAMPLE = [r for r in yes if "20190208T062618Z" in r["buzz"]]
(m, a), (n, b) = {(float(r["whale_distance_m"]), float(r["whale"])) for r in EXAMPLE}
print(f"The recording to hear: buzzes at {', '.join(r['second_in_recording'] for r in EXAMPLE)} s, of two whales {math.sqrt(m * m + n * n - 2 * m * n * math.cos(math.radians(a - b))):.0f} m apart")
FIRST, SECOND = "BLE2018-384", "BLE2019-705"  # side by side at Blake Escarpment in autumn 2019. The clock of the first is 51 s ahead
CLOCK, NEAR, EDGE = {FIRST: -51, SECOND: 0}, 3, 5  # s
seconds = lambda stamp: (dt.datetime.strptime(stamp, "%Y%m%dT%H%M%SZ") - dt.datetime(2018, 1, 1)).total_seconds()


def spans(recorder):
    """The recordings in which whales are followed, all of them were read. From ../whale-minutes"""
    with gzip.open(HERE.parent / "whale-minutes" / "recordings" / f"{recorder}.csv.gz", "rt") as f:
        return [(t, t + float(r["seconds"])) for r in csv.DictReader(f) if int(r["whales"]) for t in [seconds(r["recording"]) + CLOCK[recorder]]]


joint = [(max(a, c), min(b, d)) for a, b in spans(FIRST) for c, d in spans(SECOND) if min(b, d) > max(a, c)]
heard, taken = {FIRST: [], SECOND: []}, set()
for r in yes:
    if r["recorder"] in heard and not set(r["same_sound"].split()) & taken:
        taken.add(r["buzz"])
        t = seconds(r["buzz"].split("_")[1]) + float(r["buzz"].split("_")[2]) + CLOCK[r["recorder"]]
        if any(a + EDGE <= t <= b - EDGE for a, b in joint):
            heard[r["recorder"]].append(t)
one, two = heard.values()
same = lambda k, other, off=0: sum(any(abs(t - q - off) < NEAR for q in other) for t in k)
print(f"Side by side at Blake Escarpment: {sum(b - a for a, b in joint) / 3600:.1f} hours in which both recorded and whales are followed at both. The first has {len(one)} buzzes for both readers, the second {len(two)}. "
      f"{same(one, two)} of the first are in the list of the second, {same(two, one)} of the second in that of the first. With the clocks shifted by 10 to 60 s more, on average {sum(same(one, two, s * o) for o in range(10, 61, 10) for s in (-1, 1)) / 12:.1f}")
print("What the readers call a buzz, both of them")
found = collections.Counter()
for lot, name in LOTS.items():
    k = [r for r in answers if r["lot"] == lot]
    assert sorted(int(r["picture"]) for r in k) == list(range(1, len(k) + 1))
    part = lambda f: (lambda v: f"{sum(map(both, v))} of {len(v)}")([r for r in k if f(r)])
    print(f"   {name}: rows of the rule {part(lambda r: r['kind'] == 'found')}, beams beside the whales {part(lambda r: r['kind'] == 'aside')}, empty moments of loud whales {part(lambda r: r['kind'] == 'none')}, of faint whales "
          f"{part(lambda r: r['kind'] == 'faint')}, read before and a buzz then {part(lambda r: r['both_said_buzz_before'] == 'yes')}, read before and none then {part(lambda r: r['both_said_buzz_before'] == 'no')}")
    found[lot] = sum(r["kind"] == "found" for r in k)
in_table = collections.Counter(r["lot"] for r in buzzes)
assert in_table == found, (in_table, found)
key = lambda r, second: (r["lot"], r["recorder"], r["recording"] if "/" not in r["recording"] else r["buzz"].split("_")[1], round(float(second), 1))
said = collections.defaultdict(list)
for r in answers:
    if r["kind"] == "found":
        said[key(r, r["second"])].append(r["reader_one"] + r["reader_two"])
missing = 0
for r in buzzes:
    near = [w for d in (0, -.1, .1) for w in said.get((*key(r, 0)[:3], round(float(r["second_in_recording"]) + d, 1)), [])]
    missing += r["reader_one"] + r["reader_two"] not in near
print(f"Rows whose two answers are not those in readers.csv: {missing}")
assert not missing
