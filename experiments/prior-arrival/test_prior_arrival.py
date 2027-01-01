"""Check the paired score without the source audio or earlier PR."""

from fractions import Fraction
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prior_arrival as p


class Paired(unittest.TestCase):
    def test_event_specific(self):
        self.assertEqual(p.counts([([-1] * 4, [1] * 4)]),
                         (3, 3, 0, 3, 0, 3, 0, 0, 0))

    def test_persistent_order(self):
        self.assertEqual(p.counts([([1] * 4, [1] * 4)]),
                         (3, 3, 3, 3, 3, 0, 0, 3, 0))

    def test_reverse_and_forward_differ(self):
        self.assertEqual(p.counts([([1, -1], [1, 1])], (1,)),
                         (1, 1, 0, 0, 1, 1, 0, 0, 0))

    def test_ties_never_earn_credit(self):
        self.assertEqual(p.counts([([0] * 4, [0] * 4)]),
                         (3, 0, 0, 0, 0, 0, 0, 0, 3))

    def test_opposite_changes_cancel(self):
        row = ([0, -1, 1, 1], [1, 1, -1, 1])
        self.assertEqual(p.counts([row]), (3, 2, 2, 0, 0, 1, 1, 1, 0))
        self.assertEqual(p.counts([row], (2,)), (1, 0, 1, 0, 0, 0, 1, 0, 0))

    def test_fixed_threshold_and_guards(self):
        self.assertEqual(p.decision(0, [1]), "failed")
        self.assertEqual(p.decision(Fraction(29, 297), [1]), "unresolved")
        self.assertEqual(p.decision(Fraction(30, 297), [1]), "supported here")
        for check in (0, -1, None):
            self.assertEqual(p.decision(Fraction(1, 10), [1, check]), "unresolved")


if __name__ == "__main__":
    unittest.main()
