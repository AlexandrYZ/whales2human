"""census.csv: every pull request of @kviz781 on the coda tables, with its numbers and the cell of our table that answers the same question.
python3 census.py PAGES MERGED OPEN.json MERGED.json reproduced.csv older.csv census.csv
PAGES and MERGED hold the page, plan and scorer of each pull request as PR__path files, taken with git from refs/pull/N/head and from main. They are read as text and never run."""
import collections, csv, json, pathlib, re, sys
from pulls import SPEC

pages, merged, op, me, rep, old, out = sys.argv[1:]
NAME = {"second minus first peak": "second minus first peak", "gap 2": "second gap", "type 1+1+3 against 5R1": "type 1+1+3 against 5R1"}
OLD = {4081: ("", "level"), 3635: ("all | duration | mean IPI", ""), 4077: ("all | duration | SD / mean of IPI", ""), 2466: ("all | mean gap | first peak", "")}
OUT = [(r"lag-1|persist|sequence|Tempo Drift|carryover|contagion|Consecutive|Fixed-type lag", "order of codas"), (r"[Pp]artner|recipient|exchange|turn|unpaired|response latency|Does another whale's coda", "two whales"), (r"variab|skewness|kurtosis|Tail heaviness", "spread over codas, no number for a single coda"),
       (r"T-(2471|2462|2578|2673|2631|2955|2957|2983|3507|3627|2931|2953)\b", "older design inside date and type: slopes, spreads or another null, no single number for a coda or the number of T-2459 again")]


def cell(table, f, a, b):
    f = {"any": "all"}.get(f, f + " clicks" if f.isdigit() else "4+ clicks" if f.endswith("+") else f); two = {NAME.get(a, a): 0}; x, y = NAME.get(a, a), NAME.get(b, b)
    if x.startswith("gap ") and b and "peak" in b: x = "second gap" if x == "gap 2" else x
    if x.startswith("type"): f = "all"
    return " | ".join((table, f, x, y)).strip(" |")


R = collections.defaultdict(list)
for r in csv.DictReader(open(rep)): R[int(r["pr"])].append(r)
for r in csv.DictReader(open(old)): R[int(r["pr"])].append(r)
state = {x["number"]: ("open", x["sha"], "") for x in json.load(open(op))} | {x["number"]: ("merged", x["merge"], "") for x in json.load(open(me))}
w = csv.writer(open(out, "w", newline=""), lineterminator="\n"); w.writerow("pr state commit page title table rows codas score measure_a measure_b published_dates published recounted difference verdict why cell".split()); n = collections.Counter()
for pr in sorted(state):
    st, sha, _ = state[pr]; q = list(pathlib.Path(pages if st == "open" else merged).glob(f"{pr}__theories__*.md"))[0]; t = q.read_text(errors="replace").replace("\u2212", "-"); title = t.split("\n")[0].lstrip("# ").split(" · ", 1)[-1]; page = q.name.split("__", 1)[1].replace("__", "/")
    if re.search(r"S429C|S299R|S744A|echolocation|hunting|foraging|[Bb]uzz|search[- ]click|Companion|Transit", title) and pr not in SPEC and pr not in {int(k) for k in R}: n["click trains"] += 1; continue
    if pr not in R: why = next((b for a, b in OUT if re.search(a, "T-%d " % pr + title)), "?"); w.writerow([pr, st, sha[:10], page, title, "", "", "", "", "", "", "", "", "", "", "", "not in the table: " + why, ""]); n["out: " + why] += 1; continue
    G = {}
    for l in t.split("\n"):
        m = re.match(r"^\|\s*[`*]*(P1|G\d)\b", l)
        if m: G[m[1]] = [x.strip().replace("*", "").replace("`", "") for x in l.strip().strip("|").split("|")][1:]
    if pr in SPEC and len(G) == 5:
        num = {}
        for k, x in G.items(): dec = [float(y.replace("+", "").replace(",", "").replace("<", "")) for y in x if re.fullmatch(r"[<+-]?\s*\d*\.\d+", y)]; num[k] = (int(x[0].replace(",", "")), dec[0] if dec else None, dec[1] if len(dec) > 1 else None)
        p1 = num["P1"]; bad = []
        for g in ("G1", "G2", "G3", "G4"):
            u, m_, p = num[g]
            if m_ is None or u < 8: bad.append(f"{g} could not pass ({u} units)" if m_ is None or p >= .01 else "")
            elif p >= .01 or m_ * p1[1] < 0: bad.append(f"{g} {'other sign' if m_ * p1[1] < 0 else 'same sign'} p {p:g}")
        bad = [b for b in bad if b]; why = "; ".join(([f"main p {p1[2]:g}"] if p1[2] >= .01 else []) + bad); verdict = "supported" if p1[2] < .01 and not bad else "not supported"
        said = "not supported" if re.search(r"NOT[_ ]SUPPORTED", t[:900]) else "supported" if re.search(r"SUPPORTED|Exploratory|EXPLORATORY_SIGNAL", t[:900]) else "?"
        if said != verdict: n["verdict on the page differs from its numbers"] += 1; print("verdict", pr, said, verdict, why)
    else: why = ""; said = "not supported" if re.search(r"NOT[_ ]SUPPORTED", t[:900]) else "other words"
    n[st] += 1
    for r in R[pr]:
        c = cell(r["table"], r["filter"], r["measure_a"], r["measure_b"]) if pr in SPEC else ("S03" if pr == 2466 else "S19A") + " | " + OLD[pr][0] if pr in OLD and OLD[pr][0] else ""
        w.writerow([pr, st, sha[:10], page, title, r["table"], r["rows"], r["filter"], r["score"], r["measure_a"], r["measure_b"], r["published_dates"] or "", r["published"], r["ours"], r["difference"], said, why, c]); n["numbers"] += 1; n["within .005"] += abs(float(r["difference"])) <= .005
print(dict(n))
