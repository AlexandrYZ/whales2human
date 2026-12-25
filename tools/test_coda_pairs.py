"""python3 tools/test_coda_pairs.py      made-up tables of two tags, no recordings"""

import contextlib
import csv
import hashlib
import io
import pathlib
import random
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import coda_pairs

HEAD = ["Tag", "TsTo", "nClicks", "Duration", "Focal", *(f"ICI{k}" for k in range(1, 41)), "IPI1", "codaNUM2018"]


def row(tag, start, gaps, number):
    return [tag, f"{start:.4f}", len(gaps) + 1, f"{sum(gaps):.4f}", "1.0", *(f"{g:.4f}" for g in gaps), *["0.0"] * (40 - len(gaps)), "3.5", number]


def made_up():
    """30 codas on both tags, 10 on the first alone, 10 on the second alone with a rhythm of the first at another time. The second clock is 700 s behind and runs 10 in a million fast.
    Every third coda has one click marked 8 ms off, every tenth lacks its last click"""
    g, first, second, same = random.Random(1), [], [], set()
    for k in range(40):
        start, gaps = 1000 + 97.0 * k, [g.uniform(0.05, 0.4) for _ in range(5 + k % 4)]
        first.append(row("sw001a", start, gaps, k))
        if k < 30:
            late, other = start - 700 + 1e-5 * start + g.uniform(-0.03, 0.03), list(gaps)
            if k % 3 == 0:
                other[1], other[2] = other[1] + 0.008, other[2] - 0.008
            if k % 10 == 9:
                other = other[:-1]
            second.append(row("sw001b", late, other, 100 + k))
            same.add((k, len(second) - 1))
    for k in range(10):
        second.append(row("sw001b", 1000 + 97.0 * k + 48.5 - 700, [float(x) for x in first[k][5 : 5 + first[k][2] - 1]], 200 + k))
    rows = first + second
    return rows, {(a + 2, b + 2 + len(first)) for a, b in same}


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows([HEAD, *rows])
    return out.getvalue()


class Pairs(unittest.TestCase):
    def test_every_coda_on_both_tags_and_no_other(self):
        rows, same = made_up()
        self.assertEqual({(a["line"], b["line"]) for a, b, *_ in coda_pairs.pairs(coda_pairs.read(text(rows)))}, same)

    def test_old_rule_finds_all_after_alike(self):
        rows, same = made_up()
        with tempfile.TemporaryDirectory() as tmp:
            table, out = pathlib.Path(tmp) / "in.csv", pathlib.Path(tmp) / "out.csv"
            table.write_text(text(rows))
            usual = {(a["line"], b["line"]): coda_pairs.usual(a, b) for a, b, *_ in coda_pairs.pairs(coda_pairs.read(text(rows)))}
            self.assertLess(sum(usual.values()), len(same))
            files, listed = coda_pairs.FILES, coda_pairs.listed
            coda_pairs.FILES, coda_pairs.listed = (
                {hashlib.sha256(table.read_bytes()).hexdigest(): "S19A"},
                lambda _: [{"line": a, "other_line": b, "usual_rule": str(int(v)), "part": "0"} for (a, b), v in usual.items()],
            )
            try:
                with contextlib.redirect_stderr(io.StringIO()):
                    coda_pairs.alike(table, out)
            finally:
                coda_pairs.FILES, coda_pairs.listed = files, listed
            before, after = list(coda_pairs.read(text(rows))), list(coda_pairs.read(out.read_text()))
            line = {r["line"]: r for r in after}
            self.assertTrue(all(coda_pairs.usual(line[a], line[b]) for a, b in same))
            for x, y in zip(before, after, strict=True):
                self.assertEqual([x["row"][k] for k in ("Tag", "TsTo", "Focal", "codaNUM2018")], [y["row"][k] for k in ("Tag", "TsTo", "Focal", "codaNUM2018")])
                if not any(x["line"] in pair and not found for pair, found in usual.items()):
                    self.assertEqual(x["row"], y["row"])

    def test_a_row_that_holds_two_codas(self):
        rows, _ = made_up()
        one, two = [0.2, 0.21, 0.19, 0.2], [0.1, 0.3, 0.1, 0.25, 0.12]
        rows += [row("sw001a", 9000, one, 300), row("sw001a", 9001.5, two, 301), row("sw001b", 8300.09, [*one, 1.5 - sum(one), *two], 302)]
        a, b, both = len(rows) - 1, len(rows), len(rows) + 1
        found = {(x["line"], y["line"]) for x, y, *_, part in coda_pairs.pairs(coda_pairs.read(text(rows))) if part}
        self.assertEqual(found, {(a, both), (b, both)})

    def test_published_list(self):
        for table in "S19A", "dialogues", "DominicaCodas":
            views, left_out = coda_pairs.other(table), coda_pairs.second(table)
            two = {line for r in coda_pairs.listed(table) if r["part"] == "1" for line in (r["line"], r["other_line"])}
            for a in views:
                self.assertTrue(all(a in views[b] for b in views[a]))
                stay = len({a, *views[a]} - left_out)
                self.assertTrue(stay == 1 or a in two and stay, "of each coda one row stays")


if __name__ == "__main__":
    unittest.main()
