"""python3 -I tools/coda-shape/test_lookup.py    Standard library only"""
import contextlib, importlib.util, io, pathlib, unittest

spec = importlib.util.spec_from_file_location("lookup", pathlib.Path(__file__).with_name("lookup.py")); L = importlib.util.module_from_spec(spec); spec.loader.exec_module(L)


def say(*args):
    with contextlib.redirect_stdout(io.StringIO()) as f: code = L.main(list(args))
    return code, f.getvalue()


class Names(unittest.TestCase):
    def test_one_spelling(self):
        for a, b in (("ln(ICI3 / ICI2)", "gap 3 / gap 2"), ("ICI3/ICI2", "gap 3 / gap 2"), ("ICI2", "gap 2"), ("CV", "unevenness"), ("nclicks", "clicks"), ("Gap 2", "gap 2"), ("ICI_last", "last gap"), ("ICI_last / ICI1", "last gap / first gap"), ("last/first", "last gap / first gap"), ("ICI1", "gap 1")): self.assertEqual(L.name(a), b)

    def test_the_same_measure_by_another_name(self):
        self.assertEqual(L.same("ICI6/ICI1", "last gap / first gap", "7 clicks"), 1); self.assertEqual(L.same("ICI5/ICI1", "last gap / first gap", "7 clicks"), 0)
        self.assertEqual(L.same("ICI2/ICI3", "gap 3 / gap 2", "1+1+3"), -1); self.assertEqual(L.same("last gap", "gap 4", "5 clicks"), 1); self.assertEqual(L.same("last gap", "gap 4", "6 clicks"), 0)
        self.assertEqual(L.same("ICI2", "second gap", "all"), 1); self.assertEqual(L.same("share of last gap", "share of last gap", "5 clicks"), 1)


class Answers(unittest.TestCase):
    def test_the_example(self):
        code, t = say("S02", "gap 2", "duration"); self.assertEqual(code, 0); self.assertIn("S02, 5 clicks: duration with gap 2", t); self.assertIn("beyond independent gaps", t); self.assertIn("no pull request asked this", t)

    def test_either_order_is_the_same_cell(self): self.assertEqual(say("S02", "duration", "gap 2", "5"), say("S02", "gap 2", "duration", "5"))

    def test_a_pull_request(self):
        code, t = say("4844"); self.assertEqual(code, 0); self.assertIn("S02, 7 clicks: duration with last gap / first gap", t); self.assertRegex(t, r"#4844 \((open|merged) at .* UTC\): -0.16"); self.assertIn("beyond a common pace", t); self.assertIn("beyond pace and neighbours", t); self.assertIn("other sign", t)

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
            for k in ("as_it_is", "beyond", "in_type", "beyond_tied", "in_type_tied", "distance_only", "in_type_distance_only"):
                if not c[k]: self.assertEqual(c[k + "_word"], ""); continue
                lo, hi = float(c[k + "_low"]), float(c[k + "_high"]); self.assertLessEqual(lo, float(c[k]) + 1e-9); self.assertLessEqual(float(c[k]), hi + 1e-9)
                if c[k + "_word"] != "there" and min(abs(abs(lo) - m), abs(abs(hi) - m)) > 0.0006: self.assertEqual(c[k + "_word"], "little" if -m < lo and hi < m else "open")

    def test_passing_follows_from_the_words(self):
        for c in L.rows("cells.csv"):
            w = c["beyond_word"] or c["as_it_is_word"]; v = float(c["beyond"] or c["as_it_is"])
            if c["passes"] in ("yes", "no"): self.assertEqual(c["passes"] == "yes", w == c["in_type_word"] == "there" and v * float(c["in_type"]) > 0, c)
            if c["passes_with_ties"] == "yes": self.assertEqual((c["passes"], c["beyond_tied_word"], c["in_type_tied_word"]), ("yes", "there", "there"))

    def test_beyond_is_real_minus_made_up(self):
        for c in L.rows("cells.csv"):
            if c["beyond"]: self.assertAlmostEqual(float(c["same_codas"]) - float(c["made_up"]), float(c["beyond"]), delta=.0021)

    def test_main_numbers_are_reproduced(self):
        d = [abs(float(p["difference"])) for p in L.rows("census.csv") if p["difference"]]; self.assertEqual(len(d), 203); self.assertLessEqual(max(d), 0.005)


if __name__ == "__main__": unittest.main()
