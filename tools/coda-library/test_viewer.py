import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

import serve


class Library(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.args = Namespace(csv=root/'input.csv', audio=root, tags=None, example=None)

    def read(self, rows):
        self.args.csv.write_text('id,place,recording,click_times_s,sound,sound_hold,copy_of\n'+rows)
        return serve.load(self.args)

    def test_marks_only(self):
        rows, files = self.read('coda-a,Site,run,0.1 0.2 0.4,missing.wav,,\n')
        self.assertEqual(files, {})
        self.assertEqual(rows['coda-a']['reason'], 'Timing marks only')
        self.assertEqual(rows['coda-a']['trust'], 'weak')

    def test_exclusions(self):
        self.assertEqual(self.read('coda-a,Site,run,0 1,,hold,\ncoda-b,Site,run,0 1,,,coda-a\n'), ({},{}))

    def test_paths_and_times(self):
        for cells in ('0 1,../escape.wav','1 0,','1 nan,','1 1,','0 500,'):
            with self.assertRaises(ValueError):
                self.read(f'coda-a,Site,run,{cells},,\n')

    def test_unique_id(self):
        with self.assertRaises(ValueError):
            self.read('coda-a,Site,run,0 1,,,\n'*2)
