"""Constructed examples, not evidence."""

import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    file = ROOT / (name + ".py")
    return runpy.run_path(str(file)) if file.exists() else {}


class Test(unittest.TestCase):
    def test_magnitudes(self):
        f = load("scatter")["flank"]
        for sign in (1, -1):
            got = f(sign * 0.06, [0.0, 0.0, 0.0])
            for a, b in zip(got, (6.0, 0.0, 5.0, 10.0), strict=True):
                self.assertAlmostEqual(a, b)
        # omit -20, 0 or +20 log points; remaining medians 10, 0, -10.
        got = f(0, [0.2, 0.0, -0.2])
        for a, b in zip(got, (20 / 3, 20.0, 5 / 3, 10 / 3), strict=True):
            self.assertAlmostEqual(a, b)

    def test_differencing(self):
        f = load("scatter")["metrics"]
        q = [(0.0, 0.0)] * 5
        self.assertAlmostEqual(f((0.1, -0.1), q)[4], 0.0)
        self.assertAlmostEqual(f((0.1, 0.0), q)[4], -10.0)
        self.assertAlmostEqual(f((0.0, -0.1), q)[4], 10.0)

    def test_decision(self):
        f = load("scatter")["candidate"]
        self.assertTrue(f([2, 3], [1, 1], 0.05, 7, [1, 1], [1, 1]))
        self.assertFalse(f([2, 3], [1, 1], 0.05, 7, [1, 0], [1, 1]))
        self.assertFalse(f([2, 3], [1, 1], 0.05, 6, [1, 1], [1, 1]))
        self.assertFalse(f([2, 3], [-1, 1], 0.05, 7, [1, 1], [1, 1]))
        self.assertFalse(f([2, 3], [1, 1], 0.05, 7, [1, 1], [0, 1]))

    def test_countercheck(self):
        f = load("recount")["exchange_count"]
        self.assertEqual(f([[True, True], [True, False]]), 2)
        self.assertEqual(f([[True, False], [True, False]]), 1)
        self.assertEqual(f([]), 0)
        self.assertEqual(f([[]]), 0)


if __name__ == "__main__":
    unittest.main()
