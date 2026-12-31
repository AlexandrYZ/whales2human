"""Independent date/clip recount and planted role decisions."""

import csv
import importlib.util
import re
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree
from zipfile import ZipFile


def xml_rows(path):
    with ZipFile(path) as archive:
        strings = ["".join(x.itertext()) for x in ElementTree.XML(archive.read("xl/sharedStrings.xml"))]
        root = ElementTree.XML(archive.read("xl/worksheets/sheet1.xml"))
        for row in root.findall("./{*}sheetData/{*}row"):
            cells = {}
            for cell in row.findall("./{*}c"):
                value = cell.findtext("./{*}v")
                if value is not None:
                    column = re.match(r"[A-Z]+", cell.attrib["r"]).group()
                    cells[column] = strings[int(value)] if cell.get("t") == "s" else value
            yield int(row.get("r")), cells


def visual_rows(root):
    rows = {}
    with (root / "Case1/Vis_audit_case1.csv").open(encoding="utf-8-sig", newline="") as source:
        for i, row in enumerate(csv.reader(source), 1):
            if i > 1:
                rows[1, i] = ("Case1", int(Fraction(row[3])), row[2])
    missing = []
    for case in (2, 3):
        for i, cells in xml_rows(root / f"Case{case}/Vis_audit_case{case}.xlsx"):
            if i == 1 or not cells.get("C"):
                continue
            if not cells.get("D"):
                missing.append((case, i))
                continue
            recorded = round(Fraction(cells["D"]))
            timestamp = cells["A"]
            if ":" in timestamp:
                total = sum(int(value) * 60**power for power, value in enumerate(reversed(timestamp.split(":"))))
            else:
                total = round(Fraction(timestamp) * 86400)
            assert recorded == total
            rows[case, i] = cells["F"], recorded, cells["C"]
    return rows, missing


def read_primary():
    spec = importlib.util.spec_from_file_location("audit_score", Path(__file__).with_name("score.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def verify_coding_and_support(root, primary):
    rows, missing = visual_rows(root)
    assert not missing
    assert rows[3, 19][1] == rows[3, 38][1] == 0
    with Path(__file__).with_name("visual-coding.tsv").open(encoding="utf-8", newline="") as file:
        coding = list(csv.DictReader(file, delimiter="\t"))
    by_kind = defaultdict(list)
    for code in coding:
        case, row = int(code["case"]), int(code["row"])
        clip, sec, note = rows[case, row]
        by_kind[code["kind"]].append((case, row, clip, sec, code["actor"], code["target"]))
    assert set(rows) == {(int(code["case"]), int(code["row"])) for code in coding}

    strike_locators = []
    for (case, row), (_, _, note) in rows.items():
        if re.search(r"\bhits whale|strikes whale|impacts whale", note, flags=re.I) and not note.lower().startswith("tail"):
            strike_locators.append((case, row))
    assert strike_locators == [(1, 27), (2, 45), (2, 59), (2, 71)]
    assert strike_locators == [(case, row) for case, row, *_ in by_kind["strike"]]

    candidates = []
    for case, row, clip, second, striker, recipient in by_kind["strike"]:
        earlier = [
            r for c, r, v, s, a, b in by_kind["new"]
            if c == case and v == clip and (striker, recipient) == (a, b) and 61 <= second - s <= 180
        ]
        candidates.extend((case, row, r) for r in earlier)
    assert candidates == [(1, 27, 16)], candidates
    # The source records the target first entering already moving at 548 s.
    # There is no known eligible B state before the 547 s control. The latest
    # positive target-directed movement is outside the strike's 60 s history.
    assert rows[1, 16][1] == 547 and rows[1, 17][1] == 548
    assert rows[1, 27][1] - rows[1, 17][1] > 60
    assert [rows[key][1] for key in [(2, 67), (2, 71), (2, 72)]] == [441, 459, 463]
    assert "turns back" in rows[2, 67][2] and "join whales 1 and 3" in rows[2, 72][2]
    assert rows[1, 17][1] == 548 and "swimming towards whale 1" in rows[1, 17][2]
    assert rows[1, 19][1] == 557 and rows[1, 27][1] == 640 and rows[1, 30][1] == 659
    assert "approaching whale 1" in rows[1, 30][2]

    marks, skipped = primary.read_coding(root)
    assert skipped == missing
    anchors, excluded = primary.trial_anchors(marks)
    assert [(mark.case, mark.row) for mark in anchors] == strike_locators and not excluded
    assert not primary.mates(marks, anchors)
    # Recount the first positive candidate for the involved dyad after each
    # impact directly from the source, including the other whales' actions.
    expected = {(1, 27): ("continued", 30), (2, 45): ("unresolved", None),
                (2, 59): ("unresolved", None), (2, 71): ("unresolved", 73)}
    for anchor in anchors:
        decision, event = primary.assess(marks, anchor)
        assert (decision, event.row if event else None) == expected[anchor.case, anchor.row]
    print("Independent visual recount: 4 directed strikes, 1 time-matched approach, 0 known-state matches")
    print("Case 2 return/impact/third-whale join: 441 / 459 / 463 s")
    print("Matched contrasts and fresh Case 1 recipient onsets: 0 / 0")


def planted(primary):
    def point(second, kind, actor="", target=""):
        return primary.Mark(1, "test", second, second, kind, actor, target)

    struck = point(200, "strike", "1", "2")
    base = [point(95, "break", "2"), point(100, "new", "1", "2"), point(195, "break", "2"), struck]
    assert primary.mates(base, [struck])[struck].second == 100
    after = point(204, "new", "2", "1")
    assert primary.assess(base + [after], struck)[0] == "B-first"
    assert primary.assess(base + [point(204, "new", "1", "2"), after], struck)[0] == "unresolved"
    assert primary.assess(base + [point(202, "barrier"), after], struck)[0] == "unresolved"
    ongoing = [point(195, "new", "2", "1"), struck, point(204, "ongoing", "2", "1")]
    assert primary.assess(ongoing, struck)[0] == "continued"
    assert primary.continuing_recipient(ongoing, struck).second == 204
    assert primary.mates(base + [after], [struck]) == primary.mates(base, [struck])
    print("Planted decisions: fresh, continuing, tied, barrier, and future-edit checks passed")


if __name__ == "__main__":
    scorer = read_primary()
    verify_coding_and_support(Path(sys.argv[1]), scorer)
    planted(scorer)
