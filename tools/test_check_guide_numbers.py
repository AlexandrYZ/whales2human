"""Offline tests for tools/check_guide_numbers.py on a made-up guide.

Usage:
    python3 -I tools/test_check_guide_numbers.py
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_guide_numbers as cgn  # noqa: E402

TOOL = Path(__file__).resolve().with_name("check_guide_numbers.py")

STUDY = """# T-1 · A study

## The result

The wearer joined in 87 of 254 pairs, against 66.7 expected (p = .002).
The ratio was 2.546 (2.06\u20133.13) on 1,944 turns, a gain of \u22120.0158 clicks, or 34.25%.
It was scored on 6.58 hours. See [#77](https://example.org/pull/4321).

## The result

A second heading of the same name.

<a id="by-hand"></a>
"""

OTHER = """# T-2 · Another study

Here 12 of 40 cases, and 0.5 s.
"""

LEDGER = "# Ledger\n\n" + " ".join(str(n) for n in range(5000, 5000 + cgn.MAX_NUMBERS + 1)) + "\n"

GUIDE = """# A guide

Written 24 December 2026 on the tags of 2014\u20132016, see [the study](pages/study.md).

| Prediction | Result |
| --- | --- |
| Joins | [T-1](pages/study.md#the-result) found 87 of 254 pairs, 66.7 expected, p = 0.002 |
| Ratio | [2.55 (2.06\u20133.13)](pages/study.md#the-result-1) on 1,944 turns and \u22120.016 clicks, 34% of [#12](pages/study.md) |
| Wrong | [T-1](pages/study.md) found 88 of 254 pairs and 7 hours |
| Other | [T-1](pages/study.md) and [T-2](pages/other.md#no-such-heading) had 12 of 40 |
| Dead | [T-3](pages/missing.md) had 5 of 9 |
| Ledger | [credit](pages/ledger.md) names 5001 whales |

1. A list item with `99 in code` and 3 whales but no linked file.

```
123456 in a fenced block
```

Tag sw14_119a, track T-1402, version 3.11.1 and [a run](https://example.org/runs/555) gave 41%, [by hand](pages/study.md#by-hand).
Outside: [far](../../outside.md) says 8.
"""


def build(root: Path) -> Path:
    (root / "guides" / "pages").mkdir(parents=True)
    (root / "guides" / "pages" / "study.md").write_text(STUDY, encoding="utf-8")
    (root / "guides" / "pages" / "other.md").write_text(OTHER, encoding="utf-8")
    (root / "guides" / "pages" / "ledger.md").write_text(LEDGER, encoding="utf-8")
    guide = root / "guides" / "guide.md"
    guide.write_text(GUIDE, encoding="utf-8")
    return guide


def main() -> None:
    # 1. Reading numbers: signs, commas, percent, dates, IDs.
    texts = [n["text"] for n in cgn.numbers("In 2014\u20132016, 1,944 turns, \u22120.0158, .002, 34%, T-1402, sw14_119a, #2704, 3.11.1, 2nd, 091a, 14:36:04 UTC.")]
    assert texts == ["2014", "2016", "1,944", "-0.0158", ".002", "34%"], texts
    ranged = [n["text"] for n in cgn.numbers("40-54 km, 5.32-22.79 km and \u22120.7\u2013+16.9 on 2026-12-24, tag sw16-134 and T-401.")]
    assert ranged == ["40", "54", "5.32", "22.79", "-0.7", "+16.9"], ranged
    dated = [(n["text"], n["date"]) for n in cgn.numbers("On 24 December 2026 and December 25: 24 files, 2,026 calls, 1850 clicks.")]
    assert dated == [("24", "day"), ("2026", "year"), ("25", "day"), ("24", ""), ("2,026", ""), ("1850", "")], dated

    # 2. Matching: exact, rounded for decimals only, sign and percent ignored.
    values = {Decimal("2.546"), Decimal("6.58"), Decimal("34.25"), Decimal("0.0158"), Decimal("87")}
    one = lambda text: cgn.numbers(text)[0]
    assert cgn.match(one("87"), values) == "exact"
    assert cgn.match(one("+87%"), values) == "exact"
    assert cgn.match(one("2.55"), values) == "rounded"
    assert cgn.match(one("\u22120.016"), values) == "rounded"
    assert cgn.match(one("34.3%"), values) == "rounded"
    assert cgn.match(one("34.2%"), values) == "rounded"  # half to even
    assert cgn.match(one("2.54"), values) == ""  # cut off, not rounded
    assert cgn.match(one("7"), values) == ""  # a whole number is never a rounded one
    assert cgn.match(one("34%"), values) == ""

    # 3. Headings as GitHub names them.
    heads = cgn.anchors("# T-1 · A study\n## The result\n## The result\n### What it *could* [see](x.md)?\n<a id=\"by-hand\"></a>\n```\n# not a heading\n```\n")
    assert heads == {"t-1--a-study", "the-result", "the-result-1", "what-it-could-see", "by-hand"}, heads

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve() / "repo"
        guide = build(root)
        (root.parent / "outside.md").write_text("8\n", encoding="utf-8")
        sources = cgn.Sources(root)
        result = cgn.check_page(guide, sources)
        c = result["counts"]
        by_kind: dict[str, list] = {}
        for f in result["findings"]:
            by_kind.setdefault(f["kind"], []).append((f["line"], f["text"]))

        # 4. The made-up guide.
        assert by_kind["missing"] == [(8, "34%"), (9, "88"), (9, "7"), (20, "41%")], by_kind["missing"]
        assert by_kind["rounded"] == [(8, "2.55"), (8, "-0.016")], by_kind["rounded"]
        assert by_kind["link"] == [(10, "pages/other.md#no-such-heading"), (11, "pages/missing.md"), (21, "../../outside.md")], by_kind["link"]
        whys = {f["text"]: f["why"] for f in result["findings"] if f["kind"] == "link"}
        assert whys == {"pages/other.md#no-such-heading": "no heading #no-such-heading",
                        "pages/missing.md": "no such file", "../../outside.md": "outside the repository"}, whys
        # A missing file, a ledger and a file outside the repository are not read,
        # so the numbers beside them have no linked file.
        assert by_kind["unlinked"] == [(11, "5"), (11, "9"), (12, "5001"), (14, "3"), (21, "8")], by_kind["unlinked"]
        assert c["ledgers"] == 1 and c["bad_links"] == 3 and c["dates"] == 4 and c["lines"] == 5, c
        assert c["looked_up"] == c["exact"] + c["rounded"] + c["missing"] == 16, c
        assert (c["exact"], c["rounded"], c["missing"]) == (10, 2, 4), c
        # The 12 and 40 of line 10 are found on other.md although its heading is wrong.
        assert not any(line == 10 for line, _ in by_kind["missing"])
        hint = [f for f in result["findings"] if f["kind"] == "missing" and f["text"] == "88"][0]
        assert hint["why"] == "not on guides/pages/study.md" and hint["hint"] == "", hint

        # 5. What a found number is worth: every looked-up number is tried once with a changed digit.
        worth = cgn.chance(result, sources)
        assert worth["short"]["slip"][1] + worth["long"]["slip"][1] == c["looked_up"], worth
        assert cgn.nudged(one("2.59"))["value"] == Decimal("2.50") and cgn.nudged(one("87"))["value"] == 88
        assert cgn.short(one("0.05")) and cgn.short(one("36%")) and not cgn.short(one("2.54")) and not cgn.short(one("254"))

        # 6. Command line: a report by default, exit 1 only with --strict, 2 for a page that is no file.
        run = lambda *a: subprocess.run([sys.executable, "-I", str(TOOL), "--root", str(root), *a], capture_output=True, text=True, check=False)
        plain = run(str(guide))
        assert plain.returncode == 0 and "10 found, 2 found rounded, 4 not found" in plain.stdout, plain.stdout + plain.stderr
        assert "7 numbers or links to look at by hand" in plain.stdout, plain.stdout
        assert "line 9: 88 not on guides/pages/study.md" in plain.stdout, plain.stdout
        assert "rounds to it" not in plain.stdout and "rounds to it" in run(str(guide), "--all").stdout
        assert "What a found number is worth" in run(str(guide), "--chance").stdout
        assert run(str(guide), "--strict").returncode == 1
        assert run(str(root / "nothing.md")).returncode == 2
        clean = root / "guides" / "clean.md"
        clean.write_text("[T-1](pages/study.md#the-result) found 87 of 254.\n", encoding="utf-8")
        assert run(str(clean), "--strict").returncode == 0

        # 7. The default pages come from the table under the index heading.
        index = root / cgn.INDEX
        index.parent.mkdir(parents=True)
        index.write_text(f"# Index\n\n{cgn.INDEX_HEADING}\n\n| Question | Read first |\n| --- | --- |\n"
                         "| One | [a](one-summary.md), then [b](two-map.md#x) |\n| Two | [a](one-summary.md) and [web](https://example.org/x.md) |\n\n"
                         "## Open tracks\n\n| [c](not-a-guide.md) |\n", encoding="utf-8")
        assert [p.name for p in cgn.default_pages(root)] == ["one-summary.md", "two-map.md"]

        # 8. Nothing was written.
        assert sorted(p.name for p in (root / "guides").rglob("*") if p.is_file()) == ["clean.md", "guide.md", "ledger.md", "other.md", "study.md"]

    print("All check_guide_numbers tests passed.")


if __name__ == "__main__":
    main()
