#!/usr/bin/env python3
"""Summarize the public LADC-GEMM ASV manifests and visual tables.

Reads files kept outside the repository. Prints derived counts only.
Does not download audio and does not print positions.
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

NS = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}

ZIPS = {
    "asv2015": (
        "R4.x261.233.0001.zip",
        "a7d521302c818f3fd8ddbb8161e76fbfc7681b545f09408506210670797011b5",
    ),
    "asv2017": (
        "R4.x261.233.0002.zip",
        "e88a7b29f069b47d82272c648e3b04d9977b91c0c175ae5fc9c74ef70a6616a5",
    ),
    "vis2015": (
        "R4.x261.231.0001.zip",
        "9f6dd7584a96a6b673f194a8f0d42023787fc43a8dcd76d3112bb93dd2304453",
    ),
    "vis2017": (
        "R4.x261.231.0002.zip",
        "b2a5d733140699f1195c7c5feab3c06435aa3c04cb28527e3daac14ece325cad",
    ),
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def colrow(cell_ref: str) -> tuple[int, int]:
    match = re.match(r"([A-Z]+)(\d+)", cell_ref)
    if not match:
        raise ValueError(cell_ref)
    col = 0
    for char in match.group(1):
        col = col * 26 + ord(char) - 64
    return col, int(match.group(2))


def read_xlsx(path: Path) -> list[dict[int, str | None]]:
    with zipfile.ZipFile(path) as archive:
        shared: list[str] = []
        if "xl/sharedStrings.xml" in archive.namelist():
            root = ET.fromstring(archive.read("xl/sharedStrings.xml"))
            for item in root.findall("m:si", NS):
                shared.append("".join(node.text or "" for node in item.findall(".//m:t", NS)))
        sheet = ET.fromstring(archive.read("xl/worksheets/sheet1.xml"))
        rows: dict[int, dict[int, str | None]] = defaultdict(dict)
        for cell in sheet.findall(".//m:c", NS):
            ref = cell.get("r")
            if not ref:
                continue
            col, row = colrow(ref)
            value_node = cell.find("m:v", NS)
            value = None
            if cell.get("t") == "s" and value_node is not None and value_node.text is not None:
                value = shared[int(value_node.text)]
            elif value_node is not None:
                value = value_node.text
            rows[row][col] = value
    return [rows[index] for index in sorted(rows)]


def excel_date(value: str | None) -> str:
    if value is None:
        raise ValueError("missing date")
    return (datetime(1899, 12, 30) + timedelta(days=float(value))).date().isoformat()


def find_member(root: Path, suffix: str) -> Path:
    matches = sorted(path for path in root.rglob("*") if path.name.endswith(suffix))
    if len(matches) != 1:
        raise SystemExit(f"expected one *{suffix} under the input folder, found {len(matches)}")
    return matches[0]


def wav_rows(hash_path: Path) -> list[tuple[int, str]]:
    rows = []
    for line in hash_path.read_text(encoding="utf-8", errors="replace").splitlines():
        if not line or line[0] in "%#":
            continue
        parts = line.split(",", 3)
        if len(parts) == 4 and parts[3].lower().endswith(".wav"):
            rows.append((int(parts[0]), parts[3].replace("\\", "/").split("/")[-1]))
    return rows


def platform_of(name: str) -> str:
    if name.startswith("CE"):
        return "CE"
    if name.startswith("CW"):
        return "CW"
    return "other"


def date_of(name: str) -> str:
    match = re.search(r"(20\d{6})", name)
    if not match:
        raise ValueError(name)
    raw = match.group(1)
    return f"{raw[:4]}-{raw[4:6]}-{raw[6:]}"


def hours(byte_count: int, channels: int) -> float:
    return byte_count / (500_000 * 2 * channels) / 3600


def summarize_asv(label: str, hash_path: Path) -> list[str]:
    rows = wav_rows(hash_path)
    lines = [f"{label} wav files {len(rows)}"]
    by_platform: dict[str, list[tuple[int, str]]] = defaultdict(list)
    for size, name in rows:
        by_platform[platform_of(name)].append((size, name))
    for platform in sorted(by_platform):
        items = by_platform[platform]
        dates = Counter(date_of(name) for _, name in items)
        total = sum(size for size, _ in items)
        tiny = sum(1 for size, _ in items if size < 100_000)
        lines.append(
            f"{label} {platform} files {len(items)} bytes {total} "
            f"hours_if_stereo {hours(total, 2):.2f} hours_if_mono {hours(total, 1):.2f} "
            f"tiny_under_100000 {tiny}"
        )
        for day in sorted(dates):
            lines.append(f"{label} {platform} {day} {dates[day]}")
    return lines


def summarize_visual(label: str, path: Path, species_col: int, date_col: int, behavior_start: int) -> list[str]:
    rows = read_xlsx(path)
    header = rows[0]
    if header.get(species_col) != "Species":
        raise SystemExit(f"{label}: species column is not Species")
    records = [row for row in rows[1:] if row.get(1)]
    species = Counter(row.get(species_col) or "" for row in records)
    sperm = [row for row in records if (row.get(species_col) or "") == "SP"]
    by_date = Counter(excel_date(row.get(date_col)) for row in sperm)
    fluke = 0
    vocal = 0
    cue_col = species_col + 1
    for row in sperm:
        behaviors = " ".join(str(row.get(col) or "") for col in range(behavior_start, behavior_start + 8))
        if "FOD" in behaviors.split() or "FOD" in behaviors.replace(",", " ").split():
            fluke += 1
        cue = str(row.get(cue_col) or "")
        if re.search(r"\bV\b", cue) or "hydrophone" in cue.lower():
            vocal += 1
    lines = [
        f"{label} encounters {len(records)} sperm_whale {len(sperm)} "
        f"sperm_with_fluke_out_dive {fluke} sperm_cue_vocal_or_hydrophone {vocal}"
    ]
    for code, count in sorted(species.items()):
        lines.append(f"{label} species {code} {count}")
    for day in sorted(by_date):
        lines.append(f"{label} sperm_whale {day} {by_date[day]}")
    return lines


def check_zips(folder: Path) -> list[str]:
    lines = []
    for key, (name, expected) in ZIPS.items():
        path = folder / name
        if not path.is_file():
            # Also accept the numeric download name used by the archive.
            numeric = {
                "asv2015": "2263.zip",
                "asv2017": "2337.zip",
                "vis2015": "2261.zip",
                "vis2017": "2262.zip",
            }[key]
            path = folder / numeric
        if not path.is_file():
            raise SystemExit(f"missing {name}")
        got = sha256(path)
        if got != expected:
            raise SystemExit(f"{path.name} sha256 {got} != {expected}")
        lines.append(f"zip {key} {got}")
    return lines


def unpack(folder: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    for key, (name, _) in ZIPS.items():
        path = folder / name
        if not path.is_file():
            path = folder / {
                "asv2015": "2263.zip",
                "asv2017": "2337.zip",
                "vis2015": "2261.zip",
                "vis2017": "2262.zip",
            }[key]
        with zipfile.ZipFile(path) as archive:
            archive.extractall(dest / key)


def run(folder: Path) -> str:
    lines = check_zips(folder)
    work = folder / "_unpacked_ladc_asv"
    unpack(folder, work)
    lines.extend(summarize_asv("asv2015", find_member(work / "asv2015", ".hashes.txt")))
    lines.extend(summarize_asv("asv2017", find_member(work / "asv2017", ".hashes.txt")))
    vis2015 = find_member(work / "vis2015", ".xlsx")
    vis2017 = find_member(work / "vis2017", ".xlsx")
    lines.extend(summarize_visual("vis2015", vis2015, 17, 2, 25))
    lines.extend(summarize_visual("vis2017", vis2017, 15, 2, 24))
    return "\n".join(lines) + "\n"


def self_test() -> None:
    assert excel_date("42179") == "2015-06-24"
    assert excel_date("42895") == "2017-06-09"
    assert platform_of("CE__20150624_180818_138.wav") == "CE"
    assert platform_of("CW_20170614_122641_208.wav") == "CW"
    assert date_of("CW_20150701_141711_989.wav") == "2015-07-01"
    # 1.07 GB-class C-Worker file is the published ~157 h stereo total's unit, not a mono hour count.
    assert abs(hours(1_137_531_901_892, 2) - 157.99) < 0.01
    print("SELF_TEST_PASS")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", help="folder holding the four zip files, outside the repository")
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.folder:
        parser.error("folder is required unless --self-test is set")
    sys.stdout.write(run(Path(args.folder)))


if __name__ == "__main__":
    main()
