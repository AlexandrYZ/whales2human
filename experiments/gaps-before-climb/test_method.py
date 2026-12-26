"""Small constructed checks. No external files or field outcomes."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import records as rec
from records import US, Tag


def fake(name, seed, gap=False):
    rng = np.random.default_rng(seed)
    marks = np.cumsum(rng.integers(410000, 900000, 1000))
    if gap:
        marks = marks[(marks < 315*US) | (marks >= 325*US)]
    z = np.full(481, 350.)
    z[0] = np.nan
    return Tag(name, 1, 1, 0, z, marks)


class Method(unittest.TestCase):
    def test_exact_cutoff_and_future(self):
        a, b = fake("a", 9, True), fake("b", 56)
        r = rec.issue(a, b, 360)
        self.assertIsInstance(r, rec.Issue)
        self.assertEqual(r.sign, 1)
        self.assertEqual(r, rec.issue(a.prefix(350), b.prefix(360), 360))
        a.z[351:] = b.z[361:] = 0
        self.assertEqual(r, rec.issue(a, b, 360))
        b.z[360] -= 40
        self.assertEqual(rec.issue(a, b, 360), "B_rising")

    def test_tie_and_missing_outcome(self):
        a, b, c = fake("a", 9, True), fake("b", 56), fake("c", 47, True)
        data, stats = rec.scan([[c, b, a]])
        self.assertIn(("b", 360, "a"), [r.key for r, _ in data])
        self.assertGreater(stats["other_donor"], 0)
        b.z[377] = np.nan
        data, stats = rec.scan([[c, b, a]])
        self.assertGreater(stats["missing+"], 0)
        self.assertFalse(any(r.b == "b" and r.t == 360 for r, _ in data))

    def test_split_gap_and_strict_threshold(self):
        tag = fake("b", 9)
        x = np.arange(240*US, 360*US, US//2)
        # 297..305 spans 3 early and 5 late seconds. 330..332.5 is ordinary.
        tag.marks = x[~(((x > 297*US) & (x < 305*US)) | ((x > 330*US) & (x < 332500000)))]
        _, f, d = rec.sound(tag, 360)
        self.assertEqual((f[2], f[3], d), (1, 8, 2))

    def test_common_path(self):
        x = fake("a", 82).marks
        x = x[(x > 230*US) & (x < 350*US)]
        self.assertEqual(rec.copy_screen(x, x+6*US, 350*US, False), "lag")
        y = fake("b", 34).marks
        y = y[(y > 224*US) & (y < 356*US)]
        y[30:35] = x[30:35] + 12345
        y = np.sort(y[(y < x[30]) | (y > x[34]+12345)])
        self.assertEqual(rec.copy_screen(x, np.sort(np.r_[y, x[30:35]+12345]), 350*US, False), "run")

    def test_sensor_jump_and_masks(self):
        raw = np.arange(66000, dtype=float)
        with patch.object(rec, "loadmat", return_value={"fs": np.array([10]), "p": raw}):
            z = rec.pressure(None, "sw15_091a", 0, 6600, [(4500, 4500)])
        self.assertTrue(np.isnan(z[30]) and np.isnan(z[450]) and np.isnan(z[452]))
        self.assertEqual(z[6432], 64314.5)
        self.assertTrue(np.isnan(z[6433:6445]).all())
        self.assertEqual(z[6445], 64332.5)
        self.assertTrue(np.isnan(z[-1]))


if __name__ == "__main__":
    unittest.main()
