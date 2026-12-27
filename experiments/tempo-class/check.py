"""Second program for plan.md: own reading of both tables, own weights, own shuffles.

Imports none of the three score.py files. Needs NumPy.
    python3 experiments/tempo-class/check.py S01.csv S19A.csv
"""
import csv
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

T975 = {12: 2.1788, 13: 2.1604}  # t quantiles for 13 and 14 days
CLASSES = ["mean_middle", "lower_middle", "upper_middle", "click_count", "listed_type", "listed_5R_as_one"]


def number(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if np.isfinite(v) else None


def read(path, s01):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            n, t, who = number(r["nClicks"]), number(r["TsTo"]), r["Whale"].strip()
            tag = re.match(r"sw\d+[a-z]?", (r["REC"] if s01 else r["Tag"]).strip().lower())
            if not n or n < 3 or t is None or not tag or who.lower() in ("", "na", "#n/a"):
                continue
            gaps = [number(r.get(f"ICI{k}")) for k in range(1, int(n))]
            if any(g is None or g < 0.015 for g in gaps):
                continue
            tag = tag.group()
            rows.append(dict(tag=tag, day=re.match(r"sw\d+", tag).group(), t=t, who=who, gaps=np.array(gaps),
                             ep=r["REC"].strip() if s01 else (tag, r["Bout"].strip()), rec=r["REC"].strip(),
                             type=r.get("guy_coda_type", "").strip()))
    return rows


def alike(a, b):
    return len(a["gaps"]) == len(b["gaps"]) and np.abs(a["gaps"] - b["gaps"]).max() <= 0.002


def keep_first(rows, key, other_tag=False):
    """Drop a row alike to an earlier kept row with the same `key`, if asked only one on another tag."""
    kept, seen = [], defaultdict(list)
    for r in rows:
        k = (r[key], len(r["gaps"]))
        if not any(alike(r, q) and (not other_tag or q["tag"] != r["tag"]) for q in seen[k]):
            seen[k].append(r)
            kept.append(r)
    return kept


def drop_both(rows):
    by = defaultdict(list)
    for r in rows:
        by[r["day"], len(r["gaps"])].append(r)
    return [r for r in rows if not any(q["tag"] != r["tag"] and alike(r, q) for q in by[r["day"], len(r["gaps"])])]


def classes(rows, name):
    out = []
    for r in rows:
        s, n = np.sort(r["gaps"]), len(r["gaps"])
        mid = {"mean_middle": (s[(n - 1) // 2] + s[n // 2]) / 2, "lower_middle": s[(n - 1) // 2],
               "upper_middle": s[n // 2]}.get(name)
        if mid is not None:
            out.append((n, *(r["gaps"] / mid > 1.5)))
        elif name == "click_count":
            out.append(n)
        else:
            out.append("5R" if name != "listed_type" and re.fullmatch("5R[123]", r["type"]) else r["type"] or f"none {n}")
    return out


def pairs(rows, near, far, all_scales=False):
    """i, j and weight, so that the step is the weighted sum of |z_i - z_j|. Also the day of each i."""
    by, eps = defaultdict(list), defaultdict(set)
    for i, r in enumerate(rows):
        by[r["ep"]].append(i)
        eps[r["day"]].add(r["ep"])
    I, J, Q, calls = [], [], [], Counter()
    for idx in by.values():
        idx = np.array(idx)
        t, who = np.array([rows[i]["t"] for i in idx]), np.array([rows[i]["who"] for i in idx])
        day = rows[idx[0]]["day"]
        if all_scales and len(eps[day]) < 2:
            continue
        for a, i in enumerate(idx):
            dt, other = t[a] - t, who != who[a]
            A, B = idx[other & near(dt)], idx[other & far(dt)]
            if len(A) and len(B):
                calls[day] += 1
                I += [i] * (len(A) + len(B))
                J += [*A, *B]
                Q += [-1 / len(A)] * len(A) + [1 / len(B)] * len(B)
    return np.array(I), np.array(J), np.array(Q), calls


def day_steps(z, rows, P):
    I, J, Q, calls = P
    days = sorted(calls)
    code = {d: k for k, d in enumerate(days)}
    s = np.bincount([code[rows[i]["day"]] for i in I], Q * abs(z[I] - z[J]), len(days))
    return s / [calls[d] for d in days]


def shuffled(z, rows, P, rng, draws=999):
    I, J, Q, calls = P
    w = Q / np.array([calls[rows[i]["day"]] for i in I]) / len(calls)
    ids = {k: n for n, k in enumerate(dict.fromkeys((r["ep"], r["who"]) for r in rows))}
    g = np.array([ids[r["ep"], r["who"]] for r in rows])
    home, out = np.argsort(g, kind="stable"), []
    for _ in range(draws):
        y = np.empty_like(z)
        y[home] = z[np.lexsort((rng.random(len(z)), g))]
        out.append(w @ abs(y[I] - y[J]))
    return np.array(out)


def saved(path):
    out, name, part = {}, None, 0
    for line in path.read_text().splitlines():
        if re.match(r"[123]\. ", line):
            part = int(line[0])
        elif re.match(r"\w+: ", line):
            name = line.split(":")[0]
        elif part > 1 and (m := re.match(r"  (.+?) +([+-]\d\.\d+) \[.*? (\d+)/(\d+) .*calls (\d+)", line)):
            key = " ".join(m[1].split())
            out[name, part, key] = (float(m[2]), int(m[3]), int(m[4]), int(m[5]))
    return out


def main():
    s01_path, s19a_path = map(Path, sys.argv[1:3])
    old = saved(Path(__file__).with_name("output.txt"))
    raw19, raw01 = read(s19a_path, False), read(s01_path, True)
    look = defaultdict(list)
    for r in raw19:
        look[r["tag"], len(r["gaps"])].append(r)
    for r in raw01:
        near = [(np.abs(q["gaps"] - r["gaps"]).max(), k) for k, q in enumerate(look[r["tag"], len(r["gaps"])])]
        best = min(near, default=(1, 0))
        r["type"] = look[r["tag"], len(r["gaps"])][best[1]]["type"] if best[0] <= 0.002 else ""

    far = lambda d: abs(d) > 15
    five, wide = (lambda d: (d > 0) & (d <= 5)), (lambda d: (d > 5) & (d <= 15))
    windows = {"W_0_5": (five, far), "W_5_15": (wide, far), "step_imm": None}
    s01, s19a = keep_first(raw01, "rec"), keep_first(raw19, "tag")
    once = keep_first(s01, "day", other_tag=True)
    sets = [(2, "S01", once), (2, "S19A", keep_first(s19a, "day", other_tag=True)),
            (3, "S01", s01), (3, "S01 no tag copies", once), (3, "S19A", drop_both(raw19))]
    rng, bad = np.random.default_rng(1), 0
    print("class            study  table and contrast        step   t interval over days    own p  days  calls")
    for part, table, rows in sets:
        for key in (windows if part == 2 else ["5 s"]):
            P = pairs(rows, *(windows.get(key) or (five, wide if key == "step_imm" else far)), all_scales=part == 3)
            if key == "step_imm":  # calls that also have a voice over 15 s away
                has = set(pairs(rows, five, far)[0])
                keep = np.array([i in has for i in P[0]])
                days = Counter(rows[i]["day"] for i in set(P[0][keep]))
                P = (P[0][keep], P[1][keep], P[2][keep], days)
            for name in CLASSES:
                c = classes(rows, name)
                x = np.log([r["gaps"].mean() for r in rows])
                sums, n = defaultdict(float), Counter(c)
                for k, v in zip(c, x):
                    sums[k] += v
                z = x - [sums[k] / n[k] for k in c]
                d = day_steps(z, rows, P)
                s, half = d.mean(), T975[len(d) - 1] * d.std(ddof=1) / len(d) ** 0.5
                null = shuffled(z, rows, P, rng)
                mid = null.mean() if part == 2 else 0
                p = (1 + (abs(null - mid) >= abs(s - mid) - 1e-12).sum()) / 1000
                label = f"{table} {key}" if part == 2 else table
                o = old[name, part, label]
                calls = sum(P[3].values())
                ok = abs(s - o[0]) <= 2e-5 and (int((d > 0).sum()), len(d), calls) == o[1:]
                bad += not ok
                print(f"{name:16s} {'T-2068' if part == 2 else 'T-1866'} {label:20s} {s:+.5f} [{s - half:+.5f}, {s + half:+.5f}]  "
                      f"{p:.3f}  {(d > 0).sum()}/{len(d)}  {calls}  {'agrees' if ok else 'DIFFERS ' + str(o)}")
    print("\n1+1+3 and 5R rows in the class with most 5R rows")
    for part, table, rows in sets[:2]:
        for name in CLASSES:
            by = defaultdict(Counter)
            for r, k in zip(rows, classes(rows, name)):
                by[k]["5R" if re.fullmatch("5R[123]", r["type"]) else r["type"]] += 1
            top = max(by.values(), key=lambda q: q["5R"])
            print(f"{name:16s} {table:5s} {top['1+1+3']} and {top['5R']}")
    print("\nALL AGREE" if not bad else f"\n{bad} DIFFER")
    return bad > 0


if __name__ == "__main__":
    sys.exit(main())
