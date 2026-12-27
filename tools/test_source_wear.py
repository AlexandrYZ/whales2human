"""Offline checks for source_wear.py: python3 -I tools/test_source_wear.py"""
import contextlib, importlib.util, io, sys, tempfile, unittest
from pathlib import Path
spec = importlib.util.spec_from_file_location('source_wear', Path(__file__).with_name('source_wear.py'))
W = importlib.util.module_from_spec(spec); spec.loader.exec_module(W)
row = '| 2026-12-21 | @a · [#{n}](https://github.com/x/y/pull/{n}) | [T](t.md) | Reuse {s} |\n'
LOG = '# S\n\n## S01 Old tables\n\n## S9N New sea\n\n## Use log\n\n| Date | Owner | R | Use |\n| --- | --- | --- | --- |\n' + ''.join(row.format(n=n, s='[S01](#s01-old-tables)') for n in range(1, 26)) + row.format(n=30, s='[S9N](#s9n-new-sea)') + '\n## Which recordings overlap\n\n' + row.format(n=31, s='[S9N](#s9n-new-sea)')

class Wear(unittest.TestCase):
    def run_on(self, *a):
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'SOURCES.md').write_text(LOG); (Path(d) / 'plan.md').write_text('Data: [S01](x) and S9N.')
            root, argv = W.ROOT, sys.argv; W.ROOT = Path(d); sys.argv = ['x', *(str(Path(d) / x) if x == 'plan.md' else x for x in a)]
            out = io.StringIO()
            try:
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out): return W.main(), out.getvalue()
            finally: W.ROOT, sys.argv = root, argv
    def test_only_the_use_log_counts(self): self.assertEqual((len(W.use_log(LOG)), W.use_log(LOG)[30]), (26, {'S9N'}))
    def test_all_worn(self): self.assertEqual(self.run_on('S01')[0], 1)
    def test_one_fresh_source_is_enough(self): self.assertEqual(self.run_on('S01', 'S9N')[0], 0)
    def test_plan_file(self): c, o = self.run_on('plan.md'); self.assertEqual(c, 0); self.assertIn('S9N', o); self.assertIn('S01', o)
    def test_unknown(self): self.assertEqual(self.run_on('S77')[0], 2)
    def test_fisher(self): self.assertAlmostEqual(W.fisher(3, 4, 1, 4), 0.4857142857)

if __name__ == '__main__': unittest.main()
