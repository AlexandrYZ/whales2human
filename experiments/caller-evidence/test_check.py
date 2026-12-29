"""Synthetic checks for the screen. No external files needed."""

import contextlib
import io
from pathlib import Path
import runpy
import unittest

audit = runpy.run_path(str(Path(__file__).with_name("check.py")))


class Screen(unittest.TestCase):
    def test_dive_limits(self):
        # Enumerate all positive two-dive splits, including 47 + 1.
        for total in range(2, 151):
            best = max(n // 48 + (total - n) // 48 for n in range(1, total))
            self.assertEqual(audit["ceiling"](total, 2), best)
        self.assertEqual(audit["ceiling"](48, 1), 1)
        with self.assertRaises(ValueError):
            audit["ceiling"](2, 3)

    def test_cuts_stay_separate(self):
        cuts = {i: audit["Cut"](t, 1, True, True, False, False, 81920, "41D")
                for i, t in enumerate([None, 11.749, 0.5, 11.75])}
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(audit["summarize"](cuts), [3])

    def test_channel_and_duration(self):
        for channels in (1, 4):
            fields = (48000 << 44) | ((channels - 1) << 41) | (15 << 36) | 564000
            header = b'fLaC\x80\x00\x00\x22' + bytes(10) + fields.to_bytes(8, "big") + bytes(16)
            rate, count, samples, _ = audit["streaminfo"](header)
            self.assertEqual((count, samples / rate), (channels, 11.75))
            with self.assertRaises(ValueError):
                audit["streaminfo"](header[:-1])


if __name__ == "__main__":
    unittest.main()
