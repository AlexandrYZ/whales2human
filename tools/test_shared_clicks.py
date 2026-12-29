"""python3 -I tools/test_shared_clicks.py: made-up rows, and the counts of the list"""
import pathlib
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "experiments/shared-click")]
import shared_click  # noqa: E402
import shared_clicks as sc  # noqa: E402

HEAD = ["Tag", "Whale", "Focal", "TsTo", "Duration", "nClicks", "ICI1", "ICI2", "ICI3", "IPI1", "IPI2", "IPI3", "IPI4"]


def row(whale, start, *gaps, tag="t1"):
    gaps = [str(g) for g in gaps]
    return [tag, str(whale), "1.0" if whale == 1 else "0.0", str(start), str(round(sum(map(float, gaps)), 7)), str(len(gaps) + 1), *gaps, *["0.0"] * (3 - len(gaps)),
            *[f"3.{k}" for k in range(4)]]


class Test(unittest.TestCase):
    def test_find(self):
        rows = [row(1, 10.0, .2, .2, .2), row(2, 10.4, .3, .3), row(2, 30.0, .2, .2, .2), row(3, 30.05, .2, .2, .2), row(1, 10.4, .3, .3, tag="t2")]
        found, pairs = sc.shared(HEAD, rows)
        self.assertEqual([x[:4] for x in found], [(0, 2, 1, 0)])                # not across tags, not at 50 ms
        self.assertEqual(pairs, [(0, 1), (2, 3)])

    def test_touch(self):
        found, pairs = sc.shared(HEAD, [row(1, 10.0, .2, .2, .2), row(2, 10.60003, .3, .3)])
        self.assertEqual(([x[:4] for x in found], pairs), ([(0, 3, 1, 0)], []))

    def test_take_out(self):
        first, last, inner = (shared_click.without(HEAD, row(1, 10.0, .2, .3, .4), {k}) for k in (0, 3, 2))
        self.assertEqual(first[3:9] + first[9:], ["10.2", "0.7", "3", "0.3", "0.4", "0.0", "3.1", "3.2", "3.3", "0.0"])
        self.assertEqual(last[3:9], ["10.0", "0.5", "3", "0.2", "0.3", "0.0"])
        self.assertEqual(inner[3:9] + inner[9:], ["10.0", "0.9", "3", "0.2", "0.7", "0.0", "3.0", "3.1", "3.3", "0.0"])

    def test_other_version(self):
        rows = [row(1, 10.0, .2, .2, .2), row(2, 10.4, .3, .3), row(2, 30.0, .2, .2, .2)]
        with tempfile.TemporaryDirectory() as d:
            got = []
            for n, version in enumerate((rows, rows[1:] + rows[:1])):  # the repaired row stands at the end: the total stays, the lines move
                f = pathlib.Path(d, f"{n}.csv")
                f.write_text("\n".join(",".join(r) for r in [HEAD, *version]) + "\n")
                got.append(sc.rows_of(f))
        self.assertEqual(got, [{2, 3}, {2, 4}])

    def test_list(self):
        self.assertEqual((len(sc.rows("S19A")), len(sc.rows("dialogues"))), (446, 440))
        with self.assertRaises(ValueError):
            sc.rows("S99")


if __name__ == "__main__":
    unittest.main()
