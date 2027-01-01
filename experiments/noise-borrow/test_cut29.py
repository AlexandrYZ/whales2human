"""Fit checks on constructed costs and an old random stream."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import sys
import unittest

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cut29 as r
from near import check


def fixture():
    data = np.ones((5, 62))
    data[:, 0] = [4, 2, 3, 1, 5]
    data[:, 1] = [1.01, .97, 1, .97, 1.02]
    return data


def output(data):
    stream = io.StringIO()
    with redirect_stdout(stream):
        r.fit(data)
    return stream.getvalue().splitlines()


class CutTests(unittest.TestCase):
    def test_design(self):
        self.assertEqual((r.FIRST, r.TRAIN, r.BLOCK), (12666243136, 640, 327680))
        self.assertEqual((r.TEST, r.TEST+r.BLOCKS*r.BLOCK), (12875958336, 13295388736))
        self.assertEqual((r.LOWER, r.UPPER, r.REPEATS), (.60133, .63386, 64))
        check(r.SHIFT[1], [np.sqrt(3)*.5, 0, 0])
        check(r.other_means()[10, [2, 1]], np.array([428380, 649748])/2900000)

    def test_all_realizable_choices(self):
        data = fixture()
        data[:, 2:] = np.random.default_rng(5473).uniform(.003, .01, (5, 60))
        x, cuts, scores = r.candidates(data)
        np.testing.assert_array_equal(x[:, 0], [1, 2, 3, 4, 5])
        np.testing.assert_array_equal(cuts, [5, 0, 2, 3, 4])
        for i, value in zip(cuts, scores):
            selected = np.vstack((x[:i, 2:32], x[i:, 32:]))
            check(np.sqrt(selected.mean(0)).mean(), value)

    def test_fixed_and_ties(self):
        data = fixture()
        self.assertEqual(output(data)[-1], "stop fixed L")
        data[:, 2:32] = 2.
        self.assertEqual(output(data)[-1], "stop fixed B")
        data[:, 1] = 1.
        self.assertEqual(output(data)[0], "choices 2")

    def test_boundary_goes_to_B(self):
        data = fixture()
        data[data[:, 1] < 1, 32:] = 2
        data[data[:, 1] >= 1, 2:32] = 2
        lines = output(data)
        self.assertEqual(lines[3].split()[:4], ["winner", "switch", "2", "3"])
        self.assertEqual(float.fromhex(lines[-1].split()[1]), 1.)
        data[data[:, 1] == 1, 2:32] = 1
        self.assertEqual(float.fromhex(output(data)[-1].split()[1]), 1.)

    def test_old_seed_invariant_to_batching(self):
        a = r.block(7, r.other_means(), size=65536)
        b = r.block(7, r.other_means(), size=65536, batch=401)
        np.testing.assert_array_equal(a[0], b[0])
        check(a[1], b[1])
        self.assertEqual(a[0][1], sum(a[0][2:]))
        self.assertGreater(a[0][4], 0)
        self.assertEqual(a[1].shape, (a[0][4], 62))
        self.assertTrue((np.diff(a[1][:, 0]) > 0).all())


if __name__ == "__main__":
    unittest.main()
