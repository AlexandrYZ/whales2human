"""Check the T-2648 text pins without the external click file or OSF archive."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAKER = ROOT.parent / "click-maker" / "click_maker.py"
TABLES = (ROOT / "stretch_intervals.csv", ROOT / "transmission_slots.csv")


class TextPins(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / ROOT.name
        self.root.mkdir()
        (self.root.parent / MAKER.parent.name).mkdir()
        for name in ("review.py", "intervals.py", "paths.py", "pings.py"):
            shutil.copyfile(ROOT / name, self.root / name)

    def check_files(self, crlf=(), changed=None, flags=()):
        # Each run imports the pinned module afresh, without editing the checkout.
        for src in (MAKER, *TABLES):
            data = src.read_bytes().replace(b"\r\n", b"\n")
            if src in crlf:
                data = data.replace(b"\n", b"\r\n")
            if src == changed:
                data = data.replace(b"1", b"2", 1)
            (self.root.parent / src.parent.name / src.name).write_bytes(data)
        probe = (
            "import sys; sys.path.insert(0, sys.argv[1]); import review as r; "
            "print(len(r.read(r.ROOT / r.RC)), len(r.read(r.ROOT / r.SHIP)))"
        )
        return subprocess.run(
            [sys.executable, "-I", "-B", *flags, "-c", probe, self.root],
            capture_output=True, text=True,
        )

    def test_checkout(self):
        for files in ((), (MAKER,), (TABLES[0],), (TABLES[1],), (MAKER, *TABLES)):
            with self.subTest(crlf=[f.name for f in files]):
                result = self.check_files(crlf=files)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stdout.strip(), "100 363")

    def test_edits_rejected(self):
        for src in (MAKER, *TABLES):
            with self.subTest(changed=src.name):
                result = self.check_files(crlf=(MAKER, *TABLES), changed=src)
                self.assertNotEqual(result.returncode, 0)
                message = "Need the pinned #1338 code" if src == MAKER else f"Check {src.name}"
                self.assertIn(message, result.stderr)

    def test_assertions_required(self):
        result = self.check_files(flags=("-O",))
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("assertions enabled", result.stderr)


if __name__ == "__main__":
    unittest.main()
