"""Offline checks for filename and checksum associations in the S06 catalogue audit."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import s06_host_check as check

TAG = "one.mat"
OTHER = "two.mat"
FIRST = "a" * 64
SECOND = "b" * 64


class PinsTest(unittest.TestCase):
    def read(self, text, name="sources.md"):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)
            (path / name).write_text(text, encoding="utf8")
            with patch.object(check, "ROOT", path), patch.object(check.subprocess, "run") as ls:
                ls.return_value.stdout = name + "\n"
                return check.pins([TAG, OTHER])

    def test_source_links_separate_nearby_hashes(self):
        for prefix in ("", "../../SOURCES.md"):
            with self.subTest(prefix=prefix):
                line = (f"[S06]({prefix}#s06-depth-and-posture) `{TAG}` SHA-256 `{FIRST}` "
                        f"and [S19A]({prefix}#s19a-retagged-deployment) SHA-256 `{SECOND}`")
                self.assertEqual(self.read(line)[TAG], {FIRST})

    def test_hash_before_name_and_another_file_on_same_line(self):
        found = self.read(f"{FIRST}  {TAG}, {OTHER} {SECOND}", "pins.sha256")
        self.assertEqual(found, {TAG: {FIRST}, OTHER: {SECOND}})

    def test_keep_conflicts_and_ordinary_links(self):
        line = f"{TAG} [review](notes.md) {FIRST} or {SECOND}"
        self.assertEqual(self.read(line)[TAG], {FIRST, SECOND})
        self.assertEqual(self.read(f"{TAG} {FIRST}\n{SECOND} {TAG}")[TAG], {FIRST, SECOND})

    def test_distance_limit(self):
        self.assertEqual(self.read(TAG + " " * 200 + FIRST)[TAG], {FIRST})
        self.assertEqual(self.read(TAG + " " * 201 + FIRST)[TAG], set())


if __name__ == "__main__":
    unittest.main()
