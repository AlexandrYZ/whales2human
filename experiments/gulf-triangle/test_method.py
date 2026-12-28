"""Boundary and rotation checks with no third-party files."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run import Fit, Score, US, ceiling, eligible, hits, predict, summarize, thin, winner


class TriangleTests(unittest.TestCase):
    def test_thin_from_last_kept(self):
        kept = thin([400001, 0, 199999, 200000, 200000])
        np.testing.assert_array_equal(kept, [0, 200000, 400001])

    def test_same_windows_for_all_centres(self):
        x = np.arange(101) * US
        y = np.array([17, 83]) * US
        marks, counts = eligible(x, y, (0, 100), [-20, 20])
        self.assertEqual(counts, (4, 0, 1))
        np.testing.assert_array_equal(marks, np.arange(40, 60) * US)

    def test_closed_width_and_delay_sign(self):
        x = np.arange(10) * US
        y = x + 5*US
        y[0] += 10000
        self.assertEqual(hits(x, y, -5, 10000), [(0, -5.)])
        self.assertEqual(hits(x, y, -5, 9999), [])
        self.assertEqual(hits(x, y, 5, 10000), [])

    def test_never_combine_adjacent_blocks(self):
        x = np.arange(15, 25) * US
        self.assertEqual(hits(x, x, 0, 10000), [])

    def test_earlier_peak_wins_on_tie(self):
        x = np.arange(10) * US
        y = np.sort(np.r_[x, x + 250000])
        self.assertEqual(hits(x, y, 0, 10000), [(0, -.25)])

    def test_ceiling_uses_the_translated_half_open_window(self):
        x = (100 + np.arange(10)) * US
        # X block [100,120) at centre +15 needs Y in [82,108).
        y = np.r_[np.arange(82, 91), 108] * US
        self.assertEqual(ceiling(x, y, 15), 0)
        y[-1] -= 1
        self.assertEqual(ceiling(x, y, 15), 1)

    def test_bins_and_abstention(self):
        a = summarize([(1, 1.), (29, 1.), (30, 3.), (60, 4.)])
        self.assertEqual(a, Score(3, 4, 3., 1))
        self.assertIsNone(winner({1: a, 2: a}))
        self.assertEqual(winner({1: a, 2: summarize([])}), 1)
        self.assertIsNone(winner({1: summarize([(1, 1.), (30, 1.)]), 2: summarize([])}))

    def test_each_target_is_omitted(self):
        early = [Fit({"depth"}, t, True) for t in (-2433., -2109., 324.)]
        for i, name in enumerate(("AB", "AC", "BC")):
            withheld = early.copy()
            withheld[i] = Fit(set(), None, True)
            with self.subTest(target=name):
                self.assertEqual(list(predict(withheld))[i], ("depth", early[i].lag))


if __name__ == "__main__":
    unittest.main()
