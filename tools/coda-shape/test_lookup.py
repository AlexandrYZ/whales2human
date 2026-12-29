"""python3 -I tools/coda-shape/test_lookup.py    Standard library only"""
import contextlib, importlib.util, io, pathlib, unittest

spec = importlib.util.spec_from_file_location("lookup", pathlib.Path(__file__).with_name("lookup.py")); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)


def say(*args):
    with contextlib.redirect_stdout(io.StringIO()) as f: code = L.main(list(args))
    return code, f.getvalue()


class Names(unittest.TestCase):
    def test_one_spelling(self):
        for a, b in (("ln(ICI3 / ICI2)", "gap 3 / gap 2"), ("ICI3/ICI2", "gap 3 / gap 2"), ("ICI2", "gap 2"), ("CV", "unevenness"), ("nclicks", "clicks"), ("Gap 2", "gap 2"), ("last/first", "last gap / first gap"), ("ICI1", "gap 1")): self.assertEqual(L.name(a), b)

    def test_the_same_measure_by_another_name(self):
        self.assertEqual(L.same("ICI6/ICI1", "last gap / first gap", "7 clicks"), 1); self.assertEqual(L.same("ICI5/ICI1", "last gap / first gap", "7 clicks"), 0)
        self.assertEqual(L.same("ICI2/ICI3", "gap 3 / gap 2", "1+1+3"), -1); self.assertEqual(L.same("last gap", "gap 4", "5 clicks"), 1); self.assertEqual(L.same("last gap", "gap 4", "6 clicks"), 0)
        self.assertEqual(L.same("ICI2", "second gap", "all"), 1); self.assertEqual(L.same("share of last gap", "share of last gap", "5 clicks"), 1)


class Answers(unittest.TestCase):
    def test_the_example(self):
        code, t = say("S02", "gap 2", "duration"); self.assertEqual(code, 0); self.assertIn("S02, 5 clicks: duration with gap 2", t); self.assertIn("beyond arithmetic", t); self.assertIn("no pull request asked this", t)

    def test_either_order_is_the_same_cell(self): self.assertEqual(say("S02", "duration", "gap 2", "5"), say("S02", "gap 2", "duration", "5"))

    def test_a_pull_request(self):
        code, t = say("4844"); self.assertEqual(code, 0); self.assertIn("S02, 7 clicks: duration with last gap / first gap", t); self.assertIn("#4844 (open): -0.16", t); self.assertIn("other sign", t)

    def test_turned_ratio(self): self.assertIn("other way round", say("S01", "ICI2/ICI3", "duration", "5")[1])

    def test_what_is_not_there(self):
        self.assertEqual(say("S02", "gap 11", "duration")[0], 1); self.assertEqual(say("4843")[0], 1); self.assertEqual(say("S99", "duration")[0], 2); self.assertEqual(say("--help")[0], 0)


class Files(unittest.TestCase):
    def test_every_named_cell_is_one_row(self):
        k = [" | ".join(x for x in (c["table"], c["codas"], c["measure_a"], c["measure_b"]) if x) for c in L.rows("cells.csv")]; self.assertEqual(len(k), len(set(k)))
        census = L.rows("census.csv"); few = {p["cell"] for p in census if p["cell"]} - set(k); self.assertEqual(few, {"S19A | 4 clicks | duration | unevenness"})

    def test_words_follow_from_the_numbers(self):
        for c in L.rows("cells.csv"):
            m = 0.1 if c["kind"] == "relation" else 0.05
            for k in ("as_it_is", "beyond", "in_type"):
                if not c[k]: self.assertEqual(c[k + "_word"], ""); continue
                lo, hi = float(c[k + "_low"]), float(c[k + "_high"]); self.assertLessEqual(lo, float(c[k]) + 1e-9); self.assertLessEqual(float(c[k]), hi + 1e-9)
                if c[k + "_word"] != "there" and min(abs(abs(lo) - m), abs(abs(hi) - m)) > 0.0006: self.assertEqual(c[k + "_word"], "little" if -m < lo and hi < m else "open")

    def test_main_numbers_are_reproduced(self):
        d = [abs(float(p["difference"])) for p in L.rows("census.csv") if p["difference"]]; self.assertEqual(len(d), 203); self.assertLessEqual(max(d), 0.005)


if __name__ == "__main__": unittest.main()
