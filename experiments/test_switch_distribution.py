"""Check both sides of each jump against a literal scan of the pooled cutoffs."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from switch_distribution import extreme


class TestScan(unittest.TestCase):
    def test_every_cutoff(self):
        rows = [[0, 0, 2.5, 4], [0, 1, 1, 4], [1, 1, 2.5, 2.5]]
        pool = sorted(x for row in rows for x in row)
        for row in rows:
            expected = max(abs(len(rows) * sum(x <= t for x in row) - sum(x <= t for x in pool))
                           for t in set(pool))
            self.assertEqual(extreme(row, pool, len(rows))[0], expected)

    def test_identical_ties_do_not_create_a_peak(self):
        self.assertEqual(extreme([1, 1], [1] * 6, 3)[0], 0)


if __name__ == "__main__":
    unittest.main()
