"""Which findings rest on one recording day? Reads the runs of run.py with the rules of rules.py.

  python3 -I score.py WORK           the tables and the verdict
  python3 -I score.py --test         made-up findings only (numpy)

For one page and one day:
  untouched   the program prints the same without the day: the page does not use it
  holds       the page still says yes without the day
  rests       it says no without the day, and yes in at least 5 of 6 even draws of as many codas
  thin        it says no without the day, and no in two or more of the even draws too: it cannot lose that many codas, whichever they are
  not read    the program stops or prints something the reader does not know. Counted apart
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
DAYS, DRAWS, OTHERS = ("061", "090", "085"), 6, 3
NEED = 5                                                            # draws of six that must still say yes


def state(day, draws):
    """day: yes or no without the day. draws: the same for the even draws."""
    return "holds" if day else "rests" if sum(draws) >= NEED * len(draws) / DRAWS - 1e-9 else "thin"


def wilson(k, n, z=1.96):
    if not n:
        return 0.0, 1.0
    m, w = (k / n + z * z / 2 / n) / (1 + z * z / n), z / (1 + z * z / n) * (k / n * (1 - k / n) / n + z * z / 4 / n / n) ** .5
    return m - w, m + w


def verdict(k, n):
    low, high = wilson(k, n)
    return "the record leans on this day" if low > .2 else "the record does not lean on this day" if high < 1 / 3 else "undecided"


def main(work):
    import rules
    pages, rows = list(rules.PAGES), {}
    yes = lambda r: all(r[0].values())
    text = lambda p, n: [r["out"] for r in json.loads((Path(work) / "out" / p.replace("/", "_") / f"{n}.json").read_text())]
    failed = lambda r: ", ".join(k for k, v in r[0].items() if not v)
    print("page | plain effect | day: state, share of the effect left (lowest and highest of the even draws), what fails | whole other days")
    alarms, tries = 0, 0
    for p in pages:
        plain = rules.got(work, p, "plain")
        if not isinstance(plain, tuple) or not yes(plain):
            print(p, "| LEFT OUT on the full tables:", plain)
            continue
        line = []
        for d in DAYS:
            day, draws = rules.got(work, p, f"day-{d}"), [rules.got(work, p, f"even-{d}-{k}") for k in range(1, DRAWS + 1)]
            if day is None or None in draws:
                line.append(f"{d}: not run")
                continue
            good = [r for r in draws if isinstance(r, tuple)]
            if text(p, f"day-{d}") == text(p, "plain"):
                rows[p, d] = "untouched"
                line.append(f"{d}: untouched")
                continue
            if not isinstance(day, tuple) or len(good) < DRAWS:
                rows[p, d] = "not read"
                line.append(f"{d}: not read ({day if not isinstance(day, tuple) else [r for r in draws if not isinstance(r, tuple)][0]})")
                continue
            told = [yes(r) for r in good]
            rows[p, d] = s = state(yes(day), told)
            for k in range(DRAWS):                                  # each even draw plays the day once
                tries += 1
                alarms += state(told[k], told[:k] + told[k + 1:]) == "rests"
            left = [r[1] / plain[1] for r in good]
            note = f"{d}: {s} {day[1] / plain[1]:.2f} ({min(left):.2f} to {max(left):.2f}), yes in {sum(told)}/{DRAWS}"
            if s != "holds":
                note += f", fails: {failed(day)}"
                other = [rules.got(work, p, f"other-{d}-{k}") for k in range(1, OTHERS + 1)]
                if None not in other:
                    note += " | other whole days: " + " ".join("yes" if isinstance(r, tuple) and yes(r) else "no" if isinstance(r, tuple) else "stops" for r in other)
            line.append(note)
        print(p, "|", f"{plain[1]:.4g}", "|", " | ".join(line))
    print()
    for d in DAYS:
        c = Counter(s for (p, e), s in rows.items() if e == d)
        n = c["holds"] + c["rests"] + c["thin"]
        low, high = wilson(c["rests"], n)
        print(f"day {d}: {dict(c)} | rests {c['rests']} of {n} = {c['rests'] / max(n, 1):.0%} ({low:.0%} to {high:.0%}) | {verdict(c['rests'], n)}")
    print(f"an even draw played as the day is called 'rests' in {alarms} of {tries} = {alarms / max(tries, 1):.1%}")
    kinds = Counter(d for (p, d), s in rows.items() if s == "rests")
    print("rests by day:", dict(kinds))


def test(worlds=400):
    """Made-up findings on days as large as the real ones. A finding is a mean over codas, noisy by conversation, with the rule
    'z over conversations above 2' and, where told, a smallest number of cases of one kind."""
    import numpy as np
    sizes = {"061": 1270, "090": 628, "085": 427, "078": 254, "091": 247, "100": 220, "133": 209, "119": 189, "106": 173, "103": 134, "114": 51, "115": 45, "097": 44, "134": 42}
    rng = np.random.default_rng(7)

    def talks():
        out = []
        for d, n in sizes.items():
            while n > 0:
                k = min(n, 1 + int(rng.exponential(24)))
                out.append((d, k))
                n -= k
        return out

    def says(values, floor):
        x, w = np.array([v for v, _, _ in values]), np.array([k for _, k, _ in values], float)
        m = (x * w).sum() / w.sum()
        se = np.sqrt((w ** 2 * (x - m) ** 2).sum()) / w.sum()
        return m / se > 2 and sum(c for _, _, c in values) >= floor

    def drop(days, values, day):
        """An even draw: the same share of codas off each day, whole conversations in random order, the last one cut."""
        keep = []
        for d in sizes:
            mine = [v for e, v in zip(days, values) if e == d]
            want = round(sizes[d] * sizes[day] / 3933)
            for i in rng.permutation(len(mine)):
                x, k, c = mine[i]
                cut = min(k, want)
                want -= cut
                if k > cut:
                    keep.append((x, k - cut, c * (k - cut) / k))
        return keep

    makers = {"spread over all days, strong": (lambda d: .5, .05, 0), "spread over all days, just enough": (lambda d: .17, .05, 0),
              "only on 2 March 2015": (lambda d: .9 if d == "061" else 0, .05, 0), "only on 31 March 2015": (lambda d: 1.6 if d == "090" else 0, .05, 0),
              "needs 60 cases, 70% of them on 2 March": (lambda d: .5, .05, 60)}
    print("made-up finding | without 061: holds rests thin | without 090 | without 085 | an even draw played as the day")
    for name, (effect, _, floor) in makers.items():
        c, done, alarm, n = Counter(), 0, 0, 0
        while done < worlds:
            t = talks()
            days = [d for d, _ in t]
            case = lambda d, k: (.07 if d == "061" else .0145) * k if floor else 1
            values = [(effect(d) + rng.normal(0, .8) + rng.normal(0, 1.5 / k ** .5), k, case(d, k)) for d, k in t]
            if not says(values, floor):
                continue
            done += 1
            for day in DAYS:
                draws = [says(drop(days, values, day), floor) for _ in range(DRAWS)]
                c[day, state(says([v for d, v in zip(days, values) if d != day], floor), draws)] += 1
                for k in range(DRAWS):
                    n += 1
                    alarm += state(draws[k], draws[:k] + draws[k + 1:]) == "rests"
        print(name, "|", " | ".join(" ".join(f"{c[d, s] / worlds:.0%}" for s in ("holds", "rests", "thin")) for d in DAYS), "|", f"{alarm / n:.1%}")
    print("verdict by number of findings that rest on a day, of 25, 30 and 33:")
    for n in (25, 30, 33):
        words = [verdict(k, n) for k in range(n + 1)]
        print(f"  of {n}: does not lean up to {max(k for k, w in enumerate(words) if 'not' in w)}, leans from {min(k for k, w in enumerate(words) if w.startswith('the record leans'))}")


if __name__ == "__main__":
    test() if sys.argv[1:] == ["--test"] else main(sys.argv[1])
