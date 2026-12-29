"""python3 experiments/coda-shape-table/test_shape.py    needs NumPy, no data"""
import itertools, math, unittest
import numpy as np
import cells as C, engine as E, tables as T


class Engine(unittest.TestCase):
    def test_ranks_share_the_mean(self): self.assertEqual(E.ranks([3, 1, 3, 2]).tolist(), [1.0, -1.5, 1.0, -0.5])

    def test_rho_by_hand(self): self.assertAlmostEqual(float(E.rho([1, 2, 3, 4, 5], [2, 1, 4, 3, 5])), 0.8); self.assertTrue(np.isnan(E.rho([1, 1, 1], [1, 2, 3])))

    def test_measures(self):
        G = np.array([[.1], [.2], [.4]]); v = lambda k: float(E.measure(k, G)[0])
        self.assertAlmostEqual(v("gap 3 / gap 2"), math.log(2)); self.assertAlmostEqual(v("last gap / first gap"), math.log(4)); self.assertAlmostEqual(v("edge gaps / inner gaps"), math.log(1.25)); self.assertAlmostEqual(v("share of last gap"), 12 / 7); self.assertAlmostEqual(v("mean step"), math.log(4) / 2)
        self.assertAlmostEqual(v("unevenness"), np.std([.1, .2, .4]) / np.mean([.1, .2, .4])); self.assertAlmostEqual(v("middle spread / median gap"), .75); self.assertAlmostEqual(v("last minus first share"), 3 / 7)

    def test_sign_flip_is_exact(self):
        rng = np.random.default_rng(3)
        for n in (8, 15, 17):
            v = rng.normal(.4, 1, n); s = np.array(list(itertools.product((1, -1), repeat=n))) @ v; self.assertAlmostEqual(E.signflip(v), (abs(s) >= abs(v.sum()) - 1e-12).mean(), delta=2e-4)

    def test_beyond_needs_more_than_the_slack(self): self.assertEqual(E.beyond([.04] * 30), 1.0); self.assertLess(E.beyond([.3] * 30), 1e-6)

    def test_student(self): self.assertAlmostEqual(E.tq(9), 2.262, 2); self.assertAlmostEqual(E.tq(100), 1.984, 2)

    def test_holm(self): self.assertTrue(np.allclose(E.holm([.01, .04, .03]), [.03, .06, .06]))

    def test_a_deal_keeps_the_gaps_of_each_position_but_no_link(self):
        rng = np.random.default_rng(1); G = np.exp(rng.normal(size=(1, 30)) * .3 + rng.normal(size=(4, 30)) * .1); Y = E.deal(G, 50, rng, False); self.assertTrue(np.allclose(np.sort(Y, -1), np.sort(G, -1)[None])); r = np.mean([np.corrcoef(np.log(y))[0, 1] for y in Y]); self.assertLess(abs(r), .1)
        r = np.mean([np.corrcoef(np.log(y))[0, 1] for y in E.deal(G, 50, rng)]); self.assertGreater(r, .7)


class Rows(unittest.TestCase):
    def test_dates(self):
        self.assertEqual({T.day(x) for x in ("31/03/2015", "31-03-2015", "2015-03-31", "20150331", "31-\u05de\u05e8\u05e5-2015")}, {"2015-03-31"}); self.assertIsNone(T.day("1992"))

    def test_gaps_stop_at_the_first_zero(self): self.assertEqual(T.gaps({"ICI1": ".1", "ICI2": ".2", "ICI3": "0", "ICI4": ".3"}, 5), (.1, .2))

    def test_one_table_from_start_to_end(self):
        """A made-up table: pace only. Every gap goes with duration beyond the plain deal, no ratio does beyond the pace deal"""
        rng = np.random.default_rng(5); U = np.log([.1, .12, .2, .3]); C.B = 60; rows = [T.Coda(0, f"2001-01-{d:02d}", "A" if d % 2 else "B", "5R", tuple(np.exp(U + .3 * rng.normal() + .08 * rng.normal(size=4))), {}) for d in range(1, 25) for _ in range(20)]
        R = C.run("S02", rows, rng); mean = lambda k: np.mean([x[0] - x[1] for x in R[("S02", "5 clicks", "rho", "duration", k)]["d"].values()]); self.assertGreater(mean("gap 2"), .2)
        for k in ("gap 3 / gap 2", "last gap / first gap", "share of last gap", "unevenness"): self.assertLess(abs(mean(k)), .1)
        self.assertEqual(set(R[("S02", "5 clicks", "level", "last gap / first gap", "")]["g"]), {"A", "B"})


if __name__ == "__main__": unittest.main()
