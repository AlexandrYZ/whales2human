"""Small checks without the original recordings."""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import run


class RhythmTest(unittest.TestCase):
    def test_native_clocks(self):
        b = np.array([16000., 30000.])
        a = run.transfer(b, 1, "line")
        np.testing.assert_allclose(a-b, [1449.739148304, 1449.663865670], atol=1e-9, rtol=0)
        for name in run.MAPS:
            there = run.transfer(b, 1, name)
            np.testing.assert_allclose(run.transfer(there, 0, name), b, rtol=0, atol=1e-10)

    def test_match_uses_each_block_once(self):
        rows = np.arange(48.) + np.array([0, 82, 83, 200, 300])[:, None]
        # Block 2 begins only 35 s after block 1 ends. Block 3 clears 36 s.
        np.testing.assert_array_equal(run.match(rows), [[0, 2], [1, 3]])

    def test_exchange_both_ways(self):
        late = np.arange(48.) + np.array([20000., 20500.])[:, None]
        late[1, 4] += .125
        actual, other = run.schedules(late, np.array([[0, 1]]), 1).transpose(1, 0, 2)
        np.testing.assert_array_equal(actual, late - 1449.72)
        np.testing.assert_array_equal(actual[:, run.ANCHORS], other[:, run.ANCHORS])
        np.testing.assert_array_equal((other - actual)[:, 4], [.125, -.125])

    def test_padded_training_boundary(self):
        train = [np.array([[17000.]])]
        times = np.full((1, 2, 48), 17036.)
        with self.assertRaises(AssertionError):
            run.choices(None, None, times, 0, train)

    def test_identical_candidates_split_credit(self):
        d = np.zeros((180500, 3))
        times = np.broadcast_to(18000 + np.arange(48)*.5, (1, 2, 48))
        votes = run.choices(d, np.ones(15), times, 0, [np.array([[15000.]])])
        np.testing.assert_array_equal(votes, [[.5, .5, .5]])


if __name__ == "__main__":
    unittest.main()
