"""Offline tests of tools/try_faults.py with an invented table and small programs: python3 -I tools/test_try_faults.py

They start programs of a few lines in a temporary folder. The real table is not needed. What they cannot show without it stands in tools/try-faults.md."""
import collections
import contextlib
import csv
import hashlib
import io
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

    def test_only_what_the_program_created_is_removed(self):
        kept = self.home / "out"
        kept.mkdir()
        (kept / "mine.txt").write_text("mine")
        run = self.runs("""
new = Path(sys.argv[2]) / "new"
new.mkdir()
open(new / "x.txt", "x").write("x")
Path(sys.argv[2], "mine.txt").open("a").close()
""", kept)
        self.assertEqual([run()["code"], run()["code"]], [0, 1])
        run.clear = True
        self.assertEqual(run()["code"], 0)
        self.assertEqual((kept / "mine.txt").read_text(), "mine")
        self.assertEqual((kept / "new" / "x.txt").read_text(), "x")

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
        self.assertEqual(self.compare("a 1\nb 2\n", "a 3\nb 4\n", "a 1\nb 9\n"), ([("a 1", "a 3")], 1))
        self.assertEqual(self.compare("a 1\n", "a 1\n", "a 1\n"), ([], 0))

    def test_a_line_more_does_not_move_the_others(self):
        self.assertEqual(self.compare("a 1\nb 2\n", "new\na 1\nb 2\n", "a 1\nb 2\n")[0], [("", "new")])

    def test_what_kind_of_change_it_is(self):
        kinds, size, shown = t.weigh(RERUN, [("n 100", "n 90"), ("effect +0.2, p = .03, held", "effect -0.1, p = .20, not held")])
        self.assertEqual(kinds, ["word", "p", "sign"])
        self.assertAlmostEqual(size, 1.5)                             # from +0.2 to -0.1, more than the p from .03 to .20
        self.assertIn("held", shown[0])
        self.assertEqual(t.weigh(RERUN, [("n 100", "n 90")])[:2], ([], .1))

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

    def test_callers_move_within_a_tag_and_none_is_lost(self):
        count = lambda rows: collections.Counter((r["Tag"], r["Whale"], r["Focal"], r["IDN"]) for r in rows)
        before, old = count(self.rows), [r["Whale"] for r in self.rows]
        t.callers(self.rows)
        self.assertEqual(count(self.rows), before)
        self.assertNotEqual([r["Whale"] for r in self.rows], old)

    def test_the_wearer_and_whale_2_change_places(self):
        t.wearer(self.rows)
        self.assertEqual([(r["Whale"], r["Focal"], r["IDN"]) for r in self.rows[:3]], [("2", "0.0", "0"), ("1", "1.0", "5"), ("2", "0.0", "0")])
        self.assertEqual(self.rows[4]["Whale"], "3")

    def test_every_fault_on_the_list_is_tried_or_named(self):
        known = {r["id"] for r in t.module("tools/known_faults.py").load() if "S19A" in r["sources"].split()}
        able = [*t.RIGHT, *t.CALLED, *t.DOUBT]
        self.assertLessEqual({*able}, known)
        out = io.StringIO()
        with mock.patch.object(sys, "argv", ["try_faults.py", "--list"]), contextlib.redirect_stdout(out):
            t.main()
        self.assertEqual([sum(f"  {f}: " in line for line in out.getvalue().splitlines()) for f in known], [1] * len(known))


class TheWhole(Folder):
    def main(self, *arguments):
        """The tool on the invented table, with repairs that do not need the lines of the real one"""
        easy = {f: lambda rows: None for f in (*t.RIGHT, *t.CALLED, *t.DOUBT)} | {
            "coda-two-dates": t.two_dates, "coda-second-tag": t.without({8, 9}), "coda-numbers-restart": t.numbers_restart, "coda-loudness-label": t.wearer}
        out, data = io.StringIO(), self.table.read_bytes()
        with mock.patch.multiple(t, SHA=hashlib.sha256(data).hexdigest(), SIZE=len(data), changes=lambda rows: easy), \
                mock.patch.object(sys, "argv", ["try_faults.py", *map(str, arguments)]), contextlib.redirect_stdout(out):
            t.main()
        return out.getvalue()

    DAYS = """
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
Path(sys.argv[2]).write_text(f"{len({r['Date'] for r in rows})} days, {len(rows)} codas\\n")
"""

    def test_a_program_with_a_fault_hears_of_it_and_its_file_stays(self):
        out = self.home / "out.txt"
        text = self.main(self.program(self.DAYS), self.table, out)
        self.assertEqual(out.read_text(), "3 days, 8 codas\n")
        self.assertIn("All repairs together: changes numbers by up to 33.3%", text)
        self.assertIn("3 days, 8 codas\n   -> 2 days, 8 codas", text)
        self.assertIn("3 days, 8 codas\n   -> 3 days, 6 codas", text)
        self.assertEqual([f for f in (*t.RIGHT, *t.CALLED, *t.DOUBT) if not answer_faults.answered(f, text)], ["coda-two-dates", "coda-second-tag"])

    def test_a_program_that_uses_the_caller_is_asked_about_the_caller(self):
        program = self.program("print(sum(r['Whale'] == '2' and r['Bout'] == '2' for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))))")
        text = self.main("--only", "coda-numbers-restart,coda-loudness-label,coda-two-dates", program, self.table)
        self.assertIn("coda-numbers-restart: changes numbers by up to 100.0%", text)
        self.assertTrue(answer_faults.answered("coda-two-dates", text))
        self.assertFalse(answer_faults.answered("coda-numbers-restart", text))

    def test_the_options_of_the_program_go_to_the_program(self):
        text = self.main("--only", "coda-two-dates", self.program("open(sys.argv[2]).close(); print(sys.argv[1:2], sys.argv[3])"), "--json", self.table, "--limit")
        self.assertIn("1 fault", text.replace("# fault", "1 fault"))
        self.assertFalse((self.home / "--json").exists())

    def test_a_fault_that_another_table_shares_is_not_settled(self):
        older = self.home / "older.csv"
        older.write_text("Date\n02/03/2015\n")
        program = self.program("rows = [list(csv.DictReader(open(p, encoding='utf-8'))) for p in sys.argv[1:]]; print(len(rows[0]), rows[1:])")
        real, faults = t.beside, "coda-two-dates,s19a-hour-early"
        with mock.patch.object(t, "beside", lambda *a: {"S01/DominicaCodas.csv": {"Date"}} if str(older) in a[0] else {}):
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
            for opened, copies, sources, found in (([older], [], "S01 S19A", {"S01/DominicaCodas.csv": {"Date"}}), ([older], [str(older)], "S01", {}), ([older], [], "S02", {}),
                                                   ([self.table, repository / "copy.csv", self.home], [], "S01", {})):
                self.assertEqual(real(["[another program]", *map(str, opened)], copies, [dict(sources=sources)]), found)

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
        for text, said in (("print(1)", "did not open the published table"), ("sys.exit('no such column')", "no such column")):
            with self.assertRaises(SystemExit) as stop:
                self.main(self.program(text), self.table)
            self.assertIn(said, str(stop.exception))


if __name__ == "__main__":
    unittest.main()
