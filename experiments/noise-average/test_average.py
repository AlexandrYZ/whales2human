"""Geometry, projection and eight-track forecast checks."""

from pathlib import Path
import sys
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import average as study


class GeometryTests(unittest.TestCase):
    def test_opposite_sides_and_fixed_nearest_sample(self):
        at = np.array([96.16, 99.96, 103.86, 196.14, 200.04, 203.84])
        target, shift, d = study.phases(at/12.5, np.array([1, 4]), np.array([-1, 1]))
        study.close(d, [.05, .05])
        study.close(target, [[99.95, 200.05], [100.05, 199.95]])
        study.close(at[[1, 4]] + 12.5*shift, target)
        np.testing.assert_array_equal(study.rates.readout.nearest(target), [[100, 200]]*2)

    def test_four_sample_gap_prevents_switch(self):
        with self.assertRaises(ValueError):
            study.phases(np.array([0., .32, .63]), np.array([1]), np.array([1]))

    def test_same_block_partner_stays_fixed(self):
        grid = np.array([[96.16, 99.96, 103.86, 107.67, 111.52, 115.40]])
        ids, offset, read, d = study.layout(grid/12.5, np.array([[1, 4]]), np.array([-1]))
        np.testing.assert_array_equal(ids.ravel(), [1, 1, 1, 1, 4])
        study.close(read.ravel(), [99.95, 100.05, 99.95, 100.05, 111.52])
        study.close(offset.ravel()*12.5, [-.01, -.01, .09, .09, 0.])

    def test_local_pulses_against_full_train(self):
        # The second row puts a different ordinal near the listed read.
        train = np.array([10+np.arange(49)*.305, 10.68+np.arange(49)*.319])
        ids = np.array([[13, 49+13]])
        side = np.array([-1, 1])
        shift = np.array([[-.008, .013]])
        ix, _ = study.rates.spans(np.array([174.99, 175.01]), 512)
        render = study.local_pulses(train, ids, shift, side, ix)
        keep = np.arange(98).reshape(2, 49) % 3 == 0
        expected = []
        for delta in (-.040, .040):
            for sign in (1, -1):
                block = train+shift.T
                block[np.arange(2), 13+sign*side] += delta
                rows = []
                for times, mask, span in zip(block, keep, ix, strict=True):
                    signal = np.zeros(512)
                    for t0, original in zip(times, mask, strict=True):
                        pos = 12.5*t0
                        k = int(pos)
                        u = pos-k
                        taps = np.array([1-u, u])*.5
                        signal[k:k+2] += taps if original else taps[::-1]
                    rows.append(signal[span])
                expected.append(rows)
        study.close(render(keep), expected)

    def test_two_read_phases_exclude_the_partner(self):
        scores = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        np.testing.assert_array_equal(study.read_phases(scores, 2),
                                      [[[1, 2], [5, 6]], [[3, 4], [7, 8]]])


class PredictionTests(unittest.TestCase):
    def test_common_indices_against_unit_inputs(self):
        at = np.array([[32.91, 50.02], [33.09, 49.98]])
        grid = study.operators(at)
        ix, u = study.rates.spans(at, 80)
        q = np.array([33, 50])
        for k in range(9):
            signal = np.zeros((80, 3))
            signal[q-4+k, 0] = 1
            reads = study.rates.reads(signal[ix], u)[:, 0, ..., ::3]
            study.close(grid[..., k], reads.swapaxes(0, 1))

    def test_sum_over_basis_matches_full(self):
        # Sum quadratic scores on the common raw grid.
        rng = np.random.default_rng(3)
        pulse = np.zeros((2, 2, 1, 1, 1, 15))
        pulse[..., ::3] = rng.standard_normal(pulse[..., ::3].shape)
        y = rng.standard_normal(pulse.shape)
        weights = rng.standard_normal((2, 15))
        a = study.operators(np.array([[29.95], [30.05]]))
        k = study.divisor(pulse, y)
        full = study.numerator(pulse, a, weights)/k
        joint = np.zeros_like(full)
        for i in range(9):
            z = np.zeros_like(pulse)
            z[..., ::3] = a[..., i][:, :, None, None]
            joint += study.observed(pulse, z, np.zeros_like(z), weights, k)
        study.close(full, joint)
        self.assertGreater(np.max(abs(full)), 1e-5)

    def test_replay_cannot_score_a_fresh_record(self):
        with self.assertRaises(ValueError):
            study.record(study.FIRST, "replay")
        with self.assertRaises(ValueError):
            study.record(study.FIRST, "typo")

    def test_prediction_draws_only_prefix_and_nine_divisors(self):
        with patch.object(study, "raw_noise", wraps=study.raw_noise) as noise:
            study.record(study.REPLAY, "predict")
        prefix, y, v, *extra = noise.call_args_list
        self.assertEqual(prefix.args[0], [28122026, study.REPLAY, 25])
        self.assertLess(prefix.args[1], study.LENGTH)
        self.assertEqual(y.args, ([5111, study.REPLAY, 25], study.LENGTH))
        self.assertEqual(v.args, ([5124, study.REPLAY, 25], study.LENGTH))
        self.assertEqual([call.args for call in extra],
                         [([5125, study.REPLAY, 25, i], study.LENGTH) for i in range(2, 9)])

    def test_swapping_first_and_last_keeps_average_and_matched(self):
        original = study.raw_noise
        first, last = [5124, study.REPLAY, 25], [5125, study.REPLAY, 25, 8]

        def swap(seed, length):
            other = last if seed == first else first if seed == last else seed
            return original(other, length)

        x = study.averages(study.record(study.REPLAY, "predict"))
        with patch.object(study, "raw_noise", side_effect=swap):
            changed = study.averages(study.record(study.REPLAY, "predict"))
        study.close(x[[0, 8, 2, 3, 4, 5, 6, 7, 1]], changed)
        study.close(study.predict(x)[0], study.predict(changed)[0])
        self.assertGreater(np.max(abs(x[1]-changed[1])), 1e-6)

    def test_replay_uses_the_original_first_track_only(self):
        with patch.object(study, "raw_noise", wraps=study.raw_noise) as noise:
            row = study.record(study.REPLAY, "replay")
        self.assertEqual([call.args[0][0] for call in noise.call_args_list],
                         [28122026, 5111, 5124, 5109])
        self.assertEqual(study.averages(row).shape, (3, 3))

    def test_observation_never_uses_the_substitute(self):
        with patch.object(study, "raw_noise", wraps=study.raw_noise) as noise:
            study.record(study.REPLAY, "observe")
        self.assertEqual([call.args[0][0] for call in noise.call_args_list],
                         [28122026, 5111, 5109])

    def test_padding_overlap_and_zero_divisor_rejected(self):
        self.assertEqual(study.prefix_limit(np.array([3]), np.array([4])), 4)
        with self.assertRaises(ValueError):
            study.prefix_limit(np.array([3]), np.array([3]))
        with self.assertRaises(ValueError):
            study.divisor(np.ones((2, 15)), -np.ones((2, 15)))


class RecordTests(unittest.TestCase):
    def test_forecast_lock_and_incomplete_batch(self):
        with self.assertRaises(ValueError):
            study.forecasts([])
        record = (np.array([1, 1, 0]), np.array([[1, 2]]), np.array([0]),
                  np.ones((9, 2, 1, 9)))
        with patch.object(study, "SIZE", 1):
            table = study.forecasts([record])
            with patch.object(Path, "read_text", return_value=table+"\n"):
                study.locked([record], Path("forecast.txt"))
            with patch.object(Path, "read_text", return_value=table.replace("1.", "2.")+"\n"):
                with self.assertRaises(ValueError):
                    study.locked([record], Path("forecast.txt"))

    def test_prediction_uses_mean_of_reduced_substitutes(self):
        scores = np.zeros((9, 2, 2, 9))
        scores[0, 0, 0, 0] = 8
        scores[0, 1, 1, 1:] = 4
        scores[1, :, :, 0] = 3
        scores[8, :, :, 0] = 5
        row = (None, np.array([[1, 2], [3, 4]]), None, scores)
        x = study.averages(row)
        study.close(x[:2], [[2, 1, 1], [3, 0, 3]])
        e, d, h = study.predict(x)
        study.close(e, [1, 0, 1])
        study.close(d, [0, 0, 4])
        study.close(h, [1, 1, 0])
        with patch.object(study, "SIZE", 1):
            table = study.forecasts([row])
        self.assertTrue(table.endswith(study.fmt([d, h], 12)))

    def test_missing_draw_and_nonfinite_prediction_rejected(self):
        x = np.ones((9, 3))
        with self.assertRaises(ValueError):
            study.predict(x[:8])
        x[-1, 1] = np.nan
        with self.assertRaises(ValueError):
            study.predict(x)


if __name__ == "__main__":
    unittest.main()
