"""Offline tests of tools/try_faults.py with an invented table and small programs: python3 -I tools/test_try_faults.py

They start programs of a few lines in a temporary folder. The real table is not needed. What they cannot show without it stands in tools/try-faults.md."""
import collections
import contextlib
import csv
import hashlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import answer_faults  # noqa: E402
import try_faults as t  # noqa: E402

RERUN, LINKS = t.module("tools/rerun.py"), t.module("experiments/s19a-rows/links.py")
FIELDS = ["Tag", "TsTo", "Date", "TagOnTime", "Bout", "Whale", "Focal", "IDN", "nClicks", "Duration", "guy_coda_type", "codaNUM2018", "past_codas", "codas_history",
          "CI", "CB", *LINKS.KINDS, "pair_category", *(f"ICI{k}" for k in range(1, 41)), *(f"IPI{k}" for k in range(1, 41))]


def invented():
    """Eight codas on two tags, with the columns that point from one to the next"""
    rows = [dict.fromkeys(FIELDS, "0") | dict(Tag=tag, TsTo=f"{start:.7f}", Date=day, TagOnTime="10:00:00", Bout=bout, Whale=whale, Focal="1.0" if whale == "1" else "0.0",
                                             IDN="5" if whale == "1" else "0", nClicks="3", Duration="0.5", ICI1="0.2", ICI2="0.3", IPI1=f"{k}.5")
            for k, (tag, start, day, bout, whale) in enumerate((("sw078a", 10, "19-מרץ-2015", "1", "1"), ("sw078a", 12, "19-מרץ-2015", "1", "2"),
                                                               ("sw078a", 15, "19-מרץ-2015", "1", "1"), ("sw078a", 90, "19-03-2015", "2", "2"),
                                                               ("sw078a", 93, "19-03-2015", "2", "3"), ("sw061b", 5, "02-03-2015", "1", "1"),
                                                               ("sw061b", 8, "02-03-2015", "1", "2"), ("sw061b", 9, "02-03-2015", "1", "3")))]
    for r, new in zip(rows, LINKS.links(rows)):
        r.update({k: str(v) for k, v in new.items()})
    f = io.StringIO()
    w = csv.DictWriter(f, FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return f.getvalue().encode("utf-8")


def numbered(rows):
    return [dict(r) | {"#": n, "from": n} for n, r in enumerate(rows, 2)]


class Folder(unittest.TestCase):
    def setUp(self):
        hold = tempfile.TemporaryDirectory()
        self.addCleanup(hold.cleanup)
        self.home = Path(hold.name).resolve()
        self.table, self.work = self.home / "S19A.csv", self.home / "work"
        self.table.write_bytes(invented())
        self.work.mkdir()

    def program(self, text):
        path = self.home / "program.py"
        path.write_text("import csv, hashlib, os, sys\nfrom pathlib import Path\n" + text, encoding="utf-8")
        return str(path)

    def runs(self, text, *arguments, limit=30):
        return t.Runs([self.program(text), str(self.table), *map(str, arguments)], self.work, limit)


class TheCopy(Folder):
    def test_without_a_change_it_is_the_table(self):
        swap, hashes = t.Table([str(self.table)]).write([], self.work)
        self.assertEqual(Path(swap[str(self.table)]).read_bytes(), self.table.read_bytes())
        self.assertEqual(list(swap), [str(self.table)])
        self.assertTrue(all(a == b for a, b in hashes.items()))

    def test_only_the_changed_rows_have_another_text(self):
        swap, _ = t.Table([str(self.table)]).write([t.two_dates], self.work)
        old, new = (Path(p).read_text(encoding="utf-8").splitlines() for p in (self.table, swap[str(self.table)]))
        self.assertEqual([n for n, (a, b) in enumerate(zip(old, new), 1) if a != b], [2, 3, 4])
        self.assertEqual({r["Date"] for r in csv.DictReader(new)}, {"19-03-2015", "02-03-2015"})

    def test_the_links_follow_when_a_row_goes(self):
        table = t.Table([str(self.table)])
        swap, _ = table.write([t.without({3})], self.work)
        rows = list(csv.DictReader(Path(swap[str(self.table)]).read_text(encoding="utf-8").splitlines()))
        self.assertEqual(len(rows), 7)
        self.assertEqual([(r["codas_history"], r["past_codas"]) for r in rows[:2]], [("[]", "[]"), ("[0]", "[0]")])
        self.assertEqual(rows[5]["codas_history"], "[4]")             # the second coda of the other tag, one line higher than before

    def test_the_lists_of_lines_follow_too(self):
        place = {n: n - 1 for n in range(3, 3935)}                    # line 2 is gone
        for name, columns in t.LISTS.items():
            with self.subTest(name):
                with open(ROOT / name, encoding="utf-8", newline="") as f:
                    old = list(csv.DictReader(f))
                with open(t.Table([str(self.table)]).follow(name, columns, place, self.work), encoding="utf-8", newline="") as f:
                    new = list(csv.DictReader(f))
                ours = [r for r in old if r.get("table", "S19A") == "S19A" and "2" not in [r[c] for c in columns]]
                others = [r for r in old if r.get("table", "S19A") != "S19A"]
                self.assertEqual([int(r[columns[0]]) for r in new if r.get("table", "S19A") == "S19A"], [int(r[columns[0]]) - 1 for r in ours])
                self.assertEqual([r for r in new if r.get("table", "S19A") != "S19A"], others)


class TheRun(Folder):
    READS = """
path = sys.argv[1]
ways = [open(path, encoding="utf-8").read(), Path(path).read_text(encoding="utf-8"), Path(path).read_bytes().decode("utf-8")]
number = os.open(os.path.relpath(path), os.O_RDONLY)
ways.append(os.read(number, 10**6).decode("utf-8"))
print(len(set(ways)), sorted({r["Date"] for r in csv.DictReader(ways[0].splitlines())}))
print(hashlib.sha256(Path(path).read_bytes()).hexdigest() == sys.argv[2], hashlib.file_digest(open(path, "rb"), "sha256").hexdigest() == sys.argv[2])
"""

    def test_every_way_of_opening_gives_the_copy_and_its_hash_passes(self):
        run = self.runs(self.READS, hashlib.sha256(self.table.read_bytes()).hexdigest())
        plain, new = run(), run(*t.Table([str(self.table)]).write([t.two_dates], self.work))
        self.assertEqual((plain["code"], new["code"]), (0, 0), new["err"])
        self.assertEqual(plain["out"].splitlines(), ["1 ['02-03-2015', '19-03-2015', '19-מרץ-2015']", "True True"])
        self.assertEqual(new["out"].splitlines(), ["1 ['02-03-2015', '19-03-2015']", "True True"])
        self.assertEqual(self.table.read_bytes(), invented())

    def test_a_list_that_follows_the_rows_passes_a_check_of_its_hash_too(self):
        swap, hashes = t.Table([str(self.table)]).write([t.without({3})], self.work)
        for name in t.LISTS:
            with self.subTest(name):
                was = (ROOT / name).read_bytes()
                r = self.runs("data = Path(sys.argv[2]).read_bytes()\nprint(hashlib.sha256(data).hexdigest() == sys.argv[3], len(data) == int(sys.argv[4]))",
                              ROOT / name, hashlib.sha256(was).hexdigest(), len(was))(swap, hashes)
                self.assertEqual((r["code"], r["out"].split()), (0, ["True", "False"]))

    def test_worker_processes_get_the_copy_as_well(self):
        run = self.runs("""
import multiprocessing
def days(path): return len({r["Date"] for r in csv.DictReader(open(path, encoding="utf-8"))})
if __name__ == "__main__":
    multiprocessing.set_start_method("spawn")
    with multiprocessing.Pool(2) as pool: print(pool.map(days, [sys.argv[1]] * 2))
""")
        self.assertEqual(run()["out"], "[3, 3]\n")
        self.assertEqual(run(*t.Table([str(self.table)]).write([t.two_dates], self.work))["out"], "[2, 2]\n")

    def test_what_the_program_writes_is_read_even_if_it_gets_its_name_at_the_end(self):
        run = self.runs("""
Path(sys.argv[2]).write_text("one")
Path(sys.argv[2] + ".part").write_text("two")
os.replace(sys.argv[2] + ".part", sys.argv[2] + ".2")
Path(sys.argv[2] + ".png").write_bytes(b"\\xff\\xd8")
""", self.home / "out")
        files = run()["files"]
        self.assertEqual([files[str(self.home / n)] for n in ("out", "out.2")], ["one", "two"])
        self.assertFalse(any(c.isdigit() for c in files[str(self.home / "out.png")]))

    def test_the_folder_of_the_tool_is_empty_in_every_run_and_nothing_else_is_removed(self):
        text = """
to = Path(sys.argv[2])
to.mkdir()
open(to / "x.txt", "x").write("x")
print(to)
"""
        run, there = self.runs(text, "{out}/new"), self.runs(text, self.home / "new")
        first, second = run(), run()
        self.assertEqual((first["code"], second["code"]), (0, 0), second["err"])
        self.assertEqual([*first["files"].values()], ["x"])
        self.assertEqual((first["out"], first["files"], run.written), (second["out"], second["files"], set()))
        self.assertTrue(Path(first["out"].strip()).is_relative_to(self.work))
        self.assertEqual([there()["code"], there()["code"], there()["code"]], [0, 1, 1])
        self.assertEqual((self.home / "new" / "x.txt").read_text(), "x")
        self.assertEqual(there.written, {str(self.home / "new" / "x.txt")})

    def test_a_set_has_one_order_in_all_runs(self):
        run = self.runs("print({str(n) for n in range(50)})")
        with mock.patch.object(sys, "flags", mock.Mock(isolated=0)):  # python -I ignores the variable that fixes the order
            self.assertEqual(len({run()["out"] for _ in range(4)}), 1)

    def test_a_slow_program_is_stopped(self):
        r = self.runs("import time; time.sleep(60)", limit=1)()
        self.assertNotEqual(r["code"], 0)
        self.assertEqual(t.last(r), "no end after 1 s")


class TheComparison(unittest.TestCase):
    def compare(self, *texts):
        return t.differ(RERUN, *(dict(out=x, files={}) for x in texts))

    def test_lines_that_differ_by_chance_are_left_out(self):
        self.assertEqual(self.compare("a 1\nb 2\n", "a 3\nb 4\n", "a 1\nb 9\n"), [("a 1", "a 3")])
        self.assertEqual(self.compare("a 1\nb 2\n", "a 3\n", "a 1\nb 9\n"), [("a 1", "a 3")])
        self.assertEqual(self.compare("a 1\n", "a 1\n", "a 1\n"), [])

    def test_a_running_time_is_ten_times_as_long_with_the_fast_clock(self):
        for p, q, yes in (("took 0.35 s", "took 3.42 s", True), ("elapsed_s: 0.0", "elapsed_s: 0.3", True), ("8 tags in 1.2 seconds", "8 tags in 13 seconds", True),
                          ("p = 0.03", "p = 0.3", False), ("gap 1.2 s", "gap 1.3 s", False), ("p = 0.03 in 2 s", "p = 0.04 in 20 s", False), ("took 2 s", "took 2 s, slow", False)):
            with self.subTest(p):
                self.assertEqual(t.timed(RERUN, p, q), yes)

    def test_a_line_more_does_not_move_the_others(self):
        self.assertEqual(self.compare("a 1\nb 2\n", "new\na 1\nb 2\n", "a 1\nb 2\n"), [("", "new")])

    def test_lines_that_say_the_same_stand_side_by_side(self):
        self.assertEqual(self.compare("dates 1\nclicks 2\ngaps 3\n", "clicks 5\ngaps 6\n", "dates 1\nclicks 2\ngaps 3\n"),
                         [("dates 1", ""), ("clicks 2", "clicks 5"), ("gaps 3", "gaps 6")])

    def test_what_kind_of_change_it_is(self):
        kinds, size, order, whole = t.weigh(RERUN, [("n 100", "n 90"), ("effect +0.2, p = .03, held", "effect -0.1, p = .20, not held"), ("n 9", "n 1")])
        self.assertEqual(kinds, ["word", "p", "sign"])
        self.assertAlmostEqual(size, 8 / 9)                           # the number that turned round is named as a sign
        self.assertEqual([p for p, _ in order], ["effect +0.2, p = .03, held", "n 9", "n 100"])
        self.assertFalse(whole)
        for now in ("SUPPORTED", "NOT_SHOWN"):
            self.assertEqual(t.weigh(RERUN, [("VERDICT: NOT_SUPPORTED", f"VERDICT: {now}")])[0], ["word"])
        self.assertEqual(self.compare("dates 1\nVERDICT: NOT_SUPPORTED\n", "VERDICT: SUPPORTED\n", "dates 1\nVERDICT: NOT_SUPPORTED\n"),
                         [("dates 1", ""), ("VERDICT: NOT_SUPPORTED", "VERDICT: SUPPORTED")])

    def test_whether_only_whole_numbers_change(self):
        for pairs, whole in (([("n 100", "n 90")], True), ([("n 100, mean 0.5", "n 90, mean 0.5")], True), ([("n 100", "n 90"), ("mean 0.5", "mean 0.4")], False),
                             ([("dates 3", "")], False), ([("3 dates", "3 days")], False)):
            with self.subTest(pairs):
                self.assertEqual(t.weigh(RERUN, pairs)[3], whole)
        counts = dict(result="changes", kinds=[], size=.1, whole=True, lines=1)
        self.assertEqual(t.said(counts), "changes only whole numbers by up to 10.0%, in 1 line")
        self.assertEqual(t.said(counts | dict(whole=False)), "changes numbers by up to 10.0%, in 1 line")

    def test_a_verdict_comes_before_a_large_number_and_different_lines_are_not_compared(self):
        kinds, size, order, _ = t.weigh(RERUN, [("a 1", "a 100"), ("slope 3", "slope -3"), ("gate: true", "gate: false"), ("clicks: 66", "gaps: 2")])
        self.assertEqual((kinds, size), (["word", "sign"], .99))
        self.assertEqual([p for p, _ in order], ["gate: true", "slope 3", "a 1", "clicks: 66"])

    def test_a_json_text_is_compared_value_by_value(self):
        was = json.dumps({"dates": {"2015-03-02": {"n": 4}, "2015-03-19": {"n": 5}}, "test": {"p_value": .04, "sizes": [1, 2]}, "all": [{"held": True}]}, indent=2)
        now = json.dumps({"dates": {"2015-03-19": {"n": 5}}, "test": {"p_value": .2, "sizes": [1, 3]}, "all": [{"held": False}]}, indent=1)
        pairs = self.compare(was, now, was)
        self.assertEqual(sorted(pairs), [("all[0].held: true", "all[0].held: false"), ("dates.2015-03-02.n: 4", ""), ("test.p_value: 0.04", "test.p_value: 0.2"),
                                         ("test.sizes: [1, 2]", "test.sizes: [1, 3]")])
        self.assertEqual(t.weigh(RERUN, pairs)[0], ["word", "p"])
        self.assertEqual(self.compare(json.dumps({"n": 1}), json.dumps({"n": 1}, indent=4), json.dumps({"n": 1})), [])
        self.assertEqual([t.flat(x) for x in ("[1", "no {json}", "3", "")], ["[1", "no {json}", "3", ""])

    def test_the_name_of_a_p_in_a_json_text(self):
        for line, n in (("a.p: 0.03", 1), ("a.p_value: 0.03", 1), ("a.pval: 0.03", 1), ("test.sign_flip_p: 1.0", 1), ("perm_p_pooled: 1e-05", 1), ("a.share: 0.03", 0),
                        ("a.p1: 0.03", 0), ("a.step: 0.03", 0), ("a.p: 12", 0), ("excess=-0.07, ge=36, p_shift=0.184080", 1), ("top = 0.03", 0), ("p-value = 0.03", 1)):
            with self.subTest(line):
                self.assertEqual(len(t.chances(RERUN, line)), n)

    def test_a_long_line_is_cut_before_the_place_where_it_parts(self):
        was, now = t.cut("x" * 300 + " 1", "x" * 300 + " 2")
        self.assertTrue(was.startswith("… xxx") and was.endswith("x 1") and now.endswith("x 2"))


class TheRepairs(unittest.TestCase):
    def setUp(self):
        self.rows = numbered(csv.DictReader(invented().decode("utf-8").splitlines()))

    def test_an_hour_later_only_where_the_tag_is_early(self):
        t.hour_early(self.rows)
        self.assertEqual([r["TagOnTime"] == "10:00:00" for r in self.rows], [False] * 5 + [True] * 3)

    def test_a_number_of_its_own_for_each_whale_of_each_conversation(self):
        t.numbers_restart(self.rows)
        self.assertEqual([r["Whale"] for r in self.rows], ["1", "102", "1", "202", "203", "1", "102", "103"])

    def test_the_pulse_intervals_of_others_change_in_order_and_size(self):
        t.pulses(self.rows)
        self.assertEqual([r["IPI1"] for r in self.rows[:3]], ["0.5", repr(3.5 * 1.1), "2.5"])
        self.assertEqual({r["IPI2"] for r in self.rows}, {"0"})

    def test_the_wearer_and_whale_2_change_places(self):
        t.wearer(self.rows)
        self.assertEqual([(r["Whale"], r["Focal"], r["IDN"]) for r in self.rows[:3]], [("2", "0.0", "0"), ("1", "1.0", "5"), ("2", "0.0", "0")])
        self.assertEqual(self.rows[4]["Whale"], "3")

    def test_another_caller_for_some_codas(self):
        t.another_caller({2, 4, 6})(self.rows)
        self.assertEqual([(r["Whale"], r["Focal"], r["IDN"]) for r in self.rows], [("2", "0.0", "0")] * 4 + [("1", "1.0", "5"), ("1", "1.0", "5"), ("2", "0.0", "0"), ("3", "0.0", "0")])

    def test_of_two_rows_the_one_from_the_tag_with_fewer_rows(self):
        self.assertEqual(collections.Counter(r["Tag"] for r in self.rows), {"sw078a": 5, "sw061b": 3})
        self.assertEqual(t.fewer(self.rows, [(4, 7), (8, 2)]), {7, 8})
        self.assertEqual(t.fewer(self.rows, [(2, 3), (3, 4), (2, 4)]), {3, 4})   # three rows of one coda: one stays

    def test_a_wearer_only_where_the_field_is_empty(self):
        before = [dict(r) for r in self.rows]
        self.assertIsNone(t.a_wearer(self.rows))
        self.assertEqual(self.rows, before)
        for r in self.rows[5:]:
            r.update(Focal="", Whale=str(int(r["Whale"]) + 1), IDN="0")
        t.a_wearer(self.rows)
        self.assertEqual(self.rows[:5], before[:5])
        self.assertEqual([(r["Whale"], r["Focal"], r["IDN"]) for r in self.rows[5:]], [("1", "1.0", "5"), ("3", "0.0", "0"), ("4", "0.0", "0")])

    def test_every_fault_on_the_list_is_tried_or_named(self):
        known = {r["id"] for r in t.module("tools/known_faults.py").load() if "S19A" in r["sources"].split()}
        able = [*t.RIGHT, *t.CALLED, *t.DOUBT]
        self.assertLessEqual({*able}, known)
        self.assertLessEqual({*t.OTHERWISE}, {*able})
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["try_faults.py", "--list"]), contextlib.redirect_stdout(out):
            t.main()
        self.assertEqual([sum(f"  {f}: " in line for line in out.getvalue().splitlines()) for f in known], [1] * len(known))


class TheWhole(Folder):
    def main(self, *arguments, **more):
        """The tool on the invented table, with repairs that do not need the lines of the real one"""
        easy = {f: [lambda rows: None] for f in (*t.RIGHT, *t.CALLED, *t.DOUBT)} | {
            "coda-two-dates": [t.two_dates], "coda-second-tag": [t.without({8, 9}), t.without({4, 5})], "coda-numbers-restart": [t.numbers_restart],
            "coda-loudness-label": [t.wearer]} | more
        self.out, self.err, data = io.StringIO(), io.StringIO(), self.table.read_bytes()
        with mock.patch.multiple(t, SHA=hashlib.sha256(data).hexdigest(), SIZE=len(data), changes=lambda rows: easy), \
                mock.patch.object(sys, "argv", ["try_faults.py", *map(str, arguments)]), contextlib.redirect_stdout(self.out), contextlib.redirect_stderr(self.err):
            t.main()
        return self.out.getvalue()

    def not_restored(self, *arguments, **more):
        """The same where the tool ends with status 1 and says that the files are not restored: what it printed, and the reasons"""
        with self.assertRaises(SystemExit) as stop:
            self.main(*arguments, **more)
        self.assertEqual(stop.exception.code, 1)
        head, reasons = self.out.getvalue().split(t.NOT_BACK)
        self.assertEqual(self.err.getvalue().strip(), (t.NOT_BACK + reasons).strip())
        return head, reasons.strip().split("\n  ")

    DAYS = """
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
Path(sys.argv[2]).write_text(f"{len({r['Date'] for r in rows})} days, {len(rows)} codas\\n")
"""

    def test_a_program_with_a_fault_hears_of_it_and_its_file_stays(self):
        out = self.home / "out.txt"
        text = self.main(self.program(self.DAYS), self.table, out)
        self.assertEqual(out.read_text(), "3 days, 8 codas\n")
        self.assertIn("The last run was on the published table again, and what your program wrote is as after its first run: 1 file.", text)
        self.assertIn("All repairs together: changes only whole numbers by up to 33.3%", text)
        self.assertIn("If of the two rows the one from the tag with fewer rows is left out: changes only whole numbers by up to 25.0%, in 1 line", text)
        self.assertIn("3 days, 8 codas\n   -> 2 days, 8 codas", text)
        self.assertIn("3 days, 8 codas\n   -> 3 days, 6 codas", text)
        self.assertEqual([f for f in (*t.RIGHT, *t.CALLED, *t.DOUBT) if not answer_faults.answered(f, text)], ["coda-two-dates", "coda-second-tag"])

    def test_a_program_that_refuses_one_repair_still_hears_of_the_others(self):
        text = self.main(self.program("""
days = [r["Date"] for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"))]
assert len(set(days)) == 3, "expected 3 days"
print(len(days), "codas")
"""), self.table)
        self.assertIn("coda-two-dates: cannot tell, the program stops: AssertionError: expected 3 days", text)
        self.assertIn("All repairs together, without those that stop the program: changes only whole numbers by up to 25.0%", text)
        self.assertEqual([f for f in (*t.RIGHT, *t.CALLED, *t.DOUBT) if not answer_faults.answered(f, text)], ["coda-two-dates", "coda-second-tag"])

    def test_a_program_that_counts_each_coda_once_in_its_own_way_is_settled(self):
        for left_out, settled in (("('15.0000000', '90.0000000')", True), ("('5.0000000', '10.0000000')", False)):    # lines 4 and 5, or 7 and 2
            program = self.program(f"print(sum(r['TsTo'] not in {left_out} for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))))")
            with self.subTest(settled):
                self.assertEqual(answer_faults.answered("coda-second-tag", self.main("--only", "coda-second-tag", program, self.table)), settled)

    def test_a_fault_about_the_caller_is_settled_for_a_program_that_does_not_use_the_caller(self):
        """The first way leaves the rows out, so every program that counts rows changes. The second leaves them and changes only their caller"""
        ways = {f: [t.without({2, 4, 6}), t.another_caller({2, 4, 6})] for f in ("coda-two-wearers", "coda-after-tag-off")}
        for what, settled in (("r['nClicks'] == '3'", True), ("r['Whale'] == '1'", False), ("r['Focal'] == '1.0'", False), ("r['IDN'] == '5'", False),
                              ("r['Whale'] == '3'", False)):
            program = self.program(f"print(sum({what} for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))), 'codas')")
            with self.subTest(what):
                text = self.main("--only", ",".join(ways), program, self.table, **ways)
                self.assertEqual([answer_faults.answered(f, text) for f in ways], [settled] * 2)
                self.assertEqual("if the rows stay and only their caller changes, nothing changes" in text, settled)

    def test_a_second_way_that_is_not_as_good_is_shown_and_settles_nothing(self):
        program = self.program("print(len(open(sys.argv[1], encoding='utf-8').readlines()) - 1, 'codas')")
        text = self.main("--only", "s19a-joined-codas", program, self.table, **{"s19a-joined-codas": [t.without({6}), lambda rows: None]})
        self.assertIn("s19a-joined-codas: changes only whole numbers by up to 12.5%, in 1 line", text)
        self.assertIn("If the rows are left out: nothing changes", text)
        self.assertFalse(answer_faults.answered("s19a-joined-codas", text))

    def test_a_fault_in_doubt_is_not_called_put_right(self):
        program = self.program("print(len(open(sys.argv[1], encoding='utf-8').readlines()) - 1, 'codas')")
        text = self.main("--only", "coda-ipi-of-others,coda-two-dates", program, self.table, **{"coda-ipi-of-others": [t.pulses]})
        self.assertIn("# fault coda-ipi-of-others: with other values there nothing changes", text)
        self.assertIn("# fault coda-two-dates: put right, it changes nothing here", text)

    def test_the_json_file_gives_an_answer_only_where_nothing_changes(self):
        program = self.program("print(len(open(sys.argv[1], encoding='utf-8').readlines()) - 1, 'codas')")
        to = self.home / "result.json"
        self.main("--json", to, "--only", "s19a-joined-codas,coda-ipi-of-others,coda-two-dates", program, self.table,
                  **{"s19a-joined-codas": [t.without({6}), lambda rows: None], "coda-ipi-of-others": [t.pulses]})
        faults = json.loads(to.read_text(encoding="utf-8"))["faults"]
        self.assertEqual({f: (r["result"], r.get("why")) for f, r in faults.items()}, {
            "s19a-joined-codas": ("changes", None), "coda-ipi-of-others": ("same", "with other values there nothing changes"),
            "coda-two-dates": ("same", "put right, it changes nothing here")})
        self.assertEqual(faults["s19a-joined-codas"]["otherwise"], {"result": "same", "why": "if the rows are left out, nothing changes"})

    def test_each_fault_is_settled_by_a_run_of_its_own_repair(self):
        every, tried = (*t.RIGHT, *t.CALLED, *t.DOUBT), []
        program = self.program("print(sum(r['nClicks'] == '3' for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))), 'codas of three clicks')")
        text = self.main(program, self.table, **{f: [lambda rows, f=f: tried.append(f)] for f in every})
        self.assertEqual(tried, [*every, *t.RIGHT, *t.CALLED])        # one at a time, then together those that are not in doubt
        self.assertEqual([f for f in every if not answer_faults.answered(f, text)], [])
        self.assertIn(f": {2 + 1 + len(every) + 1} runs of about", text)       # the control with one row, and all together

    def test_a_count_of_the_empty_fields_is_not_settled(self):
        """As on sw133b, where the field is empty in all rows and no caller is whale 1. To move the other callers changes nothing there"""
        rows = [*csv.DictReader(io.StringIO(invented().decode("utf-8")))]
        for r in rows[5:]:
            r.update(Focal="", Whale=str(int(r["Whale"]) + 1), IDN="0")
        with open(self.table, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, FIELDS, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        program = self.program("print(sum(not r['Focal'] for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))), 'empty fields')")
        text = self.main("--only", "s19a-133b-focal,coda-loudness-label", program, self.table, **{"s19a-133b-focal": [t.a_wearer, lambda rows: [r for r in rows if r["Focal"]]]})
        self.assertIn("s19a-133b-focal: changes only whole numbers by up to 100.0%, in 1 line", text)
        self.assertIn("If the tag is left out: changes only whole numbers by up to 100.0%, in 1 line", text)
        self.assertEqual([answer_faults.answered(f, text) for f in ("s19a-133b-focal", "coda-loudness-label")], [False, True])

    def test_a_program_that_refuses_to_write_over_its_file_ends_the_trial_and_the_file_stays(self):
        out, real = self.home / "out.txt", t.Runs.__call__
        program = self.program("rows = open(sys.argv[1]).readlines(); open(sys.argv[2], 'x').write('of the first run'); print(len(rows))")

        def replaced(run, *a, **k):
            r = real(run, *a, **k)
            if run.n == 1:                                            # another process puts a file of its own at the same place
                out.unlink()
                out.write_text("of another process")
            return r
        for call, stays in ((real, "of the first run"), (replaced, "of another process")):
            with self.subTest(stays), mock.patch.object(t.Runs, "__call__", call):
                out.unlink(missing_ok=True)
                with self.assertRaises(SystemExit) as stop:
                    self.main(program, self.table, out)
                self.assertIn("FileExistsError", str(stop.exception))
                self.assertIn("give it {out} as the folder to write to", str(stop.exception))
                self.assertEqual(out.read_text(), stays)
        text = self.main("--only", "coda-two-dates", program, self.table, "{out}/out.txt")
        self.assertTrue(answer_faults.answered("coda-two-dates", text))
        self.assertIn(": 4 runs of about", text)                      # nothing to put back
        self.assertNotIn("The last run", text)
        self.assertEqual(out.read_text(), "of another process")

    def test_it_says_so_if_the_last_run_fails(self):
        out, count, to = self.home / "out.txt", self.home / "count", self.home / "result.json"
        count.write_text("0")
        text, reasons = self.not_restored("--json", to, "--only", "coda-two-dates", self.program("""
n = int(Path(sys.argv[3]).read_text()) + 1
Path(sys.argv[3]).write_text(str(n))
if n == 5: sys.exit("no space left")
""" + self.DAYS), self.table, out, count)
        self.assertIn("coda-two-dates: changes only whole numbers by up to 33.3%", text)
        self.assertEqual(reasons, ["the last run on the published table stopped: no space left", f"{out}: not as after the first run"])
        self.assertEqual(out.read_text(), "2 days, 8 codas\n")
        self.assertEqual(json.loads(to.read_text(encoding="utf-8"))["files"], {"written": 2, "wrong": reasons})

    def test_a_file_that_the_last_run_does_not_put_back_is_named_and_stays(self):
        days = "n = len({r['Date'] for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))}); print(n)\n"
        for text, name, reason, now in (("Path(sys.argv[2], f'{max(n, 2)}.txt').write_text('x')", "2.txt", "the first run did not write it", "x"),
                                        ("print(n, file=Path(sys.argv[2], 'all.txt').open('a'))", "all.txt", "not as after the first run", "3\n3\n1\n2\n3\n"),
                                        ("to = Path(sys.argv[2], 'turn.txt')\nto.unlink() if n == 3 and to.exists() else to.write_text('x')", "turn.txt", "gone", None)):
            with self.subTest(name):
                _, reasons = self.not_restored("--only", "coda-two-dates", self.program(days + text), self.table, self.home)
                self.assertEqual(reasons, [f"{self.home / name}: {reason}"])
                self.assertEqual((self.home / name).read_text() if (self.home / name).exists() else None, now)

    def test_a_temporary_file_with_another_name_in_every_run_is_passed_over(self):
        text = self.main("--only", "coda-two-dates", self.program("import tempfile\nprint(len(open(sys.argv[1]).readlines())); Path(tempfile.mkdtemp(dir=sys.argv[2]), 'x').write_text('x')"),
                         self.table, self.home)
        self.assertIn("is as after its first run: 1 file.", text)

    def test_the_file_is_put_back_also_if_the_tool_breaks_off(self):
        out, seen = self.home / "out.txt", []

        def breaks(rows):
            seen.append(out.read_text())
            raise ZeroDivisionError
        with self.assertRaises(ZeroDivisionError):
            self.main("--only", "coda-two-dates,coda-second-tag", self.program(self.DAYS), self.table, out, **{"coda-second-tag": [breaks]})
        self.assertEqual((seen, out.read_text()), (["2 days, 8 codas\n"], "3 days, 8 codas\n"))

    def test_together_with_the_others_goes_the_way_that_changes_less(self):
        for tag, before, one_way, after in (("sw061b", 3, 1, 3), ("sw078a", 5, 5, 5)):                      # the first way leaves out two rows of sw061b, the second two of sw078a
            program = self.program(f"""
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
print(len({{r["Date"] for r in rows}}), "days,", sum(r["Tag"] == "{tag}" for r in rows), "codas on this tag of", len(rows))
""")
            with self.subTest(tag):
                text = self.main("--only", "coda-two-dates,coda-second-tag", program, self.table)
                self.assertIn(f"3 days, {before} codas on this tag of 8\n   -> 3 days, {one_way} codas on this tag of 6", text)
                self.assertIn(f"3 days, {before} codas on this tag of 8\n -> 2 days, {after} codas on this tag of 6", text)

    def test_a_program_that_uses_the_caller_is_asked_about_the_caller(self):
        program = self.program("print(sum(r['Whale'] == '2' and r['Bout'] == '2' for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))))")
        text = self.main("--only", "coda-numbers-restart,coda-loudness-label,coda-two-dates", program, self.table)
        self.assertIn("coda-numbers-restart: changes only whole numbers by up to 100.0%", text)
        self.assertTrue(answer_faults.answered("coda-two-dates", text))
        self.assertFalse(answer_faults.answered("coda-numbers-restart", text))

    def test_a_line_that_is_printed_and_written_is_named_once(self):
        out = self.home / "out.txt"
        text = self.main("--only", "coda-two-dates,coda-second-tag", self.program(self.DAYS + "print(Path(sys.argv[2]).read_text())"), self.table, out)
        self.assertEqual(text.count("in 1 line\n"), 4)
        self.assertEqual(text.count("3 days, 8 codas"), 3)

    def test_a_running_time_is_not_a_change_even_if_two_runs_take_equally_long(self):
        text = self.main("--only", "coda-two-dates", self.program("""
import time
from time import perf_counter
start, began, rows = time.time(), perf_counter(), list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
time.sleep(.1 if len({r["Date"] for r in rows}) == 3 else .3)
print(len(rows), "codas")
print(f"took {perf_counter() - began:.1f} s, {(time.time() - start) / 60:.3f} min")
"""), self.table)
        self.assertIn("NOTE: Running times are left out, here 1 line.", text)
        self.assertTrue(answer_faults.answered("coda-two-dates", text))

    def test_what_changes_by_itself_settles_nothing(self):
        """Where a line differs from run to run the tool cannot see a repair in it. Before, the fault was called settled all the same"""
        reads = """
rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))
days = str(len({r['Date'] for r in rows}))
print(len(rows), 'codas', flush=True)
"""
        keeps = reads + "keep = Path(sys.argv[2])\nif not keep.exists(): keep.write_text(days)\nprint(keep.read_text(), 'days')"
        (self.home / "duckdb.py").write_text("")
        for text, why in ((reads + "import random\nprint('p =', random.random() / int(days))", "1 of its lines differ between two runs on the published table"),
                          (reads + "import subprocess\nsubprocess.run([sys.executable, '-c', 'pass'])", "it starts another program"),
                          (reads + "os.system('true')", "it starts another program"),
                          (reads + "import duckdb", "it loads duckdb, which can open files past this tool"),
                          (keeps, "its second run did not write this again, or read it before that")):
            with self.subTest(why):
                said = self.main("--only", "coda-two-dates", self.program(text), self.table, self.home / "kept.txt")
                self.assertIn("Nothing changes that the tool can compare, and that does not settle these:\n  coda-two-dates\n  Because " + why, said)
                self.assertFalse(answer_faults.answered("coda-two-dates", said))
        said = self.main("--only", "coda-two-dates", self.program(keeps), self.table, "{out}/kept.txt")
        self.assertIn("3 days\n   -> 2 days", said)

    def test_a_file_that_may_have_been_made_from_the_table_settles_nothing(self):
        """The first step of a study writes a file, the second reads it beside the table. A repair of the table does not reach that file"""
        made, sums = self.home / "made.csv", self.home / "inputs.sha256"
        made.write_text("days\n3\n")
        sums.write_text("0  made.csv\n")
        program = self.program("print(len(open(sys.argv[1]).readlines()), [len(open(p).read()) for p in sys.argv[2:]])")
        text = self.main("--only", "coda-two-dates", program, self.table, sums, made)
        self.assertIn(f"\n  coda-two-dates\n  Because it also reads what is no published table. If that was made from S19A, the repairs do not reach it:\n      {os.path.realpath(made)}\n", text)
        self.assertFalse(answer_faults.answered("coda-two-dates", text))
        for harmless in (sums, t.ROOT / "tools/shared-clicks.csv", Path(os.__file__)):        # a list of checksums, a list that goes with the copy, a part of Python
            with self.subTest(harmless):
                self.assertTrue(answer_faults.answered("coda-two-dates", self.main("--only", "coda-two-dates", program, self.table, harmless)))

    def test_a_program_that_says_the_same_with_one_row_hears_that_nothing_can_be_tried(self):
        out = self.home / "out.txt"
        for text in ("import subprocess\nPath(sys.argv[2]).write_bytes(subprocess.check_output(['cat', sys.argv[1]]))",        # another program reads the published table
                     "rows = list(csv.DictReader(open(sys.argv[1], encoding='utf-8')))\nPath(sys.argv[2]).write_text('held' if rows else 'failed')"):
            with self.subTest(text), self.assertRaises(SystemExit) as stop:
                self.main(self.program("open(sys.argv[1]).close()\n" + text), self.table, out)
            self.assertIn("With a table of one row your program still says the same.", str(stop.exception))

    def test_a_program_that_reads_what_the_same_run_wrote_is_settled(self):
        for write in ("Path(sys.argv[2]).write_text(n)", "Path(sys.argv[2] + '.part').write_text(n); os.replace(sys.argv[2] + '.part', sys.argv[2])"):
            with self.subTest(write):
                program = self.program(f"n = str(len(open(sys.argv[1]).readlines()))\n{write}\nprint(Path(sys.argv[2]).read_text())")
                self.assertTrue(answer_faults.answered("coda-two-dates", self.main("--only", "coda-two-dates", program, self.table, self.home / "out.txt")))

    def test_the_options_of_the_program_go_to_the_program(self):
        text = self.main("--only", "coda-two-dates", self.program("print(len(open(sys.argv[2]).readlines()), sys.argv[1:2], sys.argv[3])"), "--json", self.table, "--limit")
        self.assertIn("1 fault", text.replace("# fault", "1 fault"))
        self.assertFalse((self.home / "--json").exists())

    def test_a_fault_that_another_table_shares_is_not_settled(self):
        older = self.home / "older.csv"
        older.write_text("Date\n02/03/2015\n")
        program = self.program("rows = [list(csv.DictReader(open(p, encoding='utf-8'))) for p in sys.argv[1:]]; print(len(rows[0]), rows[1:])")
        real, faults = t.beside, "coda-two-dates,s19a-hour-early"
        with mock.patch.object(t, "beside", lambda r, *a: ({"S01/DominicaCodas.csv": {"Date"}} if str(older) in r["opened"] else {}, [])):
            alone, both = (self.main("--only", faults, program, self.table, *more) for more in ((), (older,)))
        self.assertEqual([answer_faults.answered(f, x) for x in (alone, both) for f in faults.split(",")], [True, True, False, True])
        self.assertIn("coda-two-dates: S01/DominicaCodas.csv", both)
        self.assertIn("your program also opens S01/DominicaCodas.csv", both)
        self.assertNotIn("also opens", alone)
        repository = self.home / "repository"
        for name in ("experiments/inputs.sha256", "tools/sources.sha256"):
            (repository / name).parent.mkdir(parents=True)
            (repository / name).write_text(f"{hashlib.sha256(older.read_bytes()).hexdigest()}  S01/DominicaCodas.csv\n")
        (repository / "copy.csv").write_bytes(older.read_bytes())
        with mock.patch.object(t, "ROOT", repository):
            for opened, copies, sources, found, unknown in (([older], [], "S01 S19A", {"S01/DominicaCodas.csv": {"Date"}}, []), ([older], [str(older)], "S01", {}, []),
                                                            ([older], [], "S02", {}, []), ([repository / "copy.csv", self.home], [], "S01", {"S01/DominicaCodas.csv": {"Date"}}, []),
                                                            ([self.table], [], "S01", {}, [str(self.table)])):
                r = dict(opened={"[another program]", *map(str, opened)}, files={})
                self.assertEqual(real(r, copies, [dict(sources=sources)], self.work), (found, unknown))

    def test_a_table_without_the_field_does_not_share_the_fault(self):
        known = {r["id"]: r for r in t.module("tools/known_faults.py").load()}
        asked = lambda fault, name, columns: t.shares(known[fault], name, columns, FIELDS)
        dominica, dialogues = ("S01/DominicaCodas.csv", {"Date", "nClicks", "IDN"}), ("S01/sperm-whale-dialogues.csv", {"REC", "nClicks", "Whale"})
        self.assertEqual([asked("coda-two-dates", *x) for x in (dominica, dialogues, ("S02/pacific_coda_data.csv", {"Date"}))], [True, False, False])
        self.assertEqual([asked("coda-numbers-restart", *x) for x in (dominica, dialogues)], [False, True])
        self.assertEqual([asked("coda-second-tag", *x) for x in (dominica, dialogues)], [True, True])
        self.assertEqual([asked("s06-skipped-seconds", f"S06/{tag}prh10.mat", None) for tag in ("sw15_091a", "sw14_106a")], [True, False])
        self.assertEqual(t.short(["S01/a.csv", "S01/b.csv", "S06/1", "S06/2", "S06/3"]), "S01/a.csv, S01/b.csv, S06 (3 files)")

    def test_it_says_so_when_it_can_try_nothing(self):
        for text, said in (("print(1)", "did not open the published table"), ("sys.exit('no such column')", "no such column"),
                           ("open(sys.argv[1]).close()", "there is nothing to compare"), ("import random; open(sys.argv[1]).close(); print(random.random())", "there is nothing to compare")):
            with self.assertRaises(SystemExit) as stop:
                self.main(self.program(text), self.table)
            self.assertIn(said, str(stop.exception))


if __name__ == "__main__":
    unittest.main()
