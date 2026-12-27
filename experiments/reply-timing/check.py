"""Check fourth-click cutoffs and exclusion of the test date from fitting."""

import argparse
from dataclasses import replace
from math import isclose
from pathlib import Path
from runpy import run_path

run = run_path(str(Path(__file__).with_name("run.py")))
issue, source = run["issue"], run["source"]


def boundaries():
    def call(line, start, gap=.25):
        return source["Call"](line, "", "", "", line in (1, 2, 6),
                              start, start + 3 * gap, 4, (gap,) * 3, True)

    i, p = call(1, 0), call(2, 30)
    slow, fast = call(3, 31, .5), call(4, 31.5)
    group = [i, p, slow, fast]
    assert issue(i, p, group)[0] == fast
    assert issue(i, p, group + [call(5, 31.5)])[0] == fast
    assert issue(i, p, group + [call(6, 32.25)]) == "B_already_started"
    assert issue(i, p, [i, p, call(3, 30.75)]) == "no_A"
    assert issue(i, p, [i, p, call(3, 59.25)])[1] == 60
    assert issue(i, p, [i, p, call(3, 59.26)]) == "no_A"
    assert run["span"](call(3, 31, .01499)) is None
    assert isclose(run["span"](call(3, 31, .015)), .045)


def mask(x, t):
    gaps = x.gaps[:3]
    while gaps and x.start + sum(gaps) > t:
        gaps = gaps[:-1]
    return replace(x, gaps=gaps, n=None, end=None, complete=None)


def check(root):
    cases = run["collect"](root)
    groups = run["sections"](source["read"](root)[0])
    for x in cases:
        tag = run["DATES"][x.day][1]
        visible = [mask(c, x.t) for c in groups[tag, x.section] if c.start <= x.t]
        own = sorted((c for c in visible if c.focal), key=lambda c: (c.start, c.row))
        i, p = own[-2:]
        a, t, base, costs = issue(i, p, visible)
        assert (i.row, p.row, a.row) == x.lines[:3]
        assert (t, base, costs) == (x.t, x.base, x.costs), x.lines

    scored = [x for x in cases if x.wait is not None]
    predictions, slopes = run["predict"](scored)
    assert (len(cases), len(predictions), len(slopes)) == (209, 182, 7)
    for day in slopes:
        changed = [replace(x, wait=30 - x.wait) if x.day == day else x for x in scored]
        rerun, _ = run["predict"](changed)
        for x in scored:
            if x.day == day:
                assert predictions[x] == rerun[replace(x, wait=30 - x.wait)]
    print(len(cases), "unchanged decisions after masking,", len(predictions),
          "unchanged forecasts after altering their held-out date's waits")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path)
    boundaries()
    check(cli.parse_args().root)
