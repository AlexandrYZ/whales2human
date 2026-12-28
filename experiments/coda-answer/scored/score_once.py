#!/usr/bin/env python3
"""T-3198: the one score, so that nothing is lost whatever happens.

  score_once.py check       are all programs and data there, with the right hashes? Changes nothing
  score_once.py rehearse    the whole way with moved moments, in a folder of its own. May be run as often as one likes
  score_once.py score       ONCE, not before 28 December 2026, 00:00 UTC

Everything runs in a copy, one worker at a time. What each program prints goes to files at once, with its exit code and the hash of every file. If something fails, nothing is started again:
the folder stays as it is, and people decide. Start it as a unit of its own, without a time limit and without a restart:

  systemd-run --user --unit=score --working-directory=$HOME/whales2human-inputs/answer ~/whales2human-inputs/heard/venv/bin/python -W ignore score_once.py score"""

import csv
import datetime
import hashlib
import json
import os
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path.home() / "whales2human-inputs"
TREE = ROOT / "trees/coda-answer"
PLAN, NEAR = TREE / "experiments/coda-answer", ROOT / "trees/caller-place/experiments/caller-place/near.csv"
DATA, SECOND = ROOT / "answer/again", ROOT / "answer/second"
PYTHON = ROOT / "heard/venv/bin/python"
OPENS = datetime.datetime(2026, 12, 28, tzinfo=datetime.timezone.utc)
HEAD = "b3a80b1bfc1e6068bc7c396237aed197f96121d3"  # the frozen plan, public since 26 December, 09:15 UTC
FROZEN = {
    PLAN / "answer.py": "b8b68e446d4afed438b606af8eac06d5c7a563c3fbd44ad981c533100636eaec",
    PLAN / "rows.csv": "73699435c8c9e41d2d7f9330e4709eb124294129b98022800c95f878b8f7a15b",
    SECOND / "second.py": "425b5a7fa6494c2901e686a8d86c7ca5f1c0ee6253fd2da8ddc368715abc5c0b",  # promised in #3198
    SECOND / "split.py": "090411362f1e6d9731b4539044458a58cdcedd89863a4eb48e5187aa910eada7",  # promised in #3312
    NEAR: "c5b566b26d98694cba1ca53f6ce2ac5270f0e76a405c1b3828884b6f50887d44",  # as merged with #3312
    # Made anew from the four published click tables on 27 December 2026 by "answer.py fetch": the same content
    DATA / "BLE2018-384.npz": "8b2f291da69d0d265df7559416500388e7773669b78005c394bdfd9b0265f2a2",
    DATA / "BLE2018-508.npz": "2688871f60e8b091362ed8e99e7b756fec586955123117f40fc0ba6ccfc1c863",
    DATA / "BLE2019-705.npz": "6ddfe113d31807339fb36b7ab5986799fa6de6471b8dfa4ce490422ab29deb5e",
}
RECORDINGS, ASKED, ENCOUNTERS = 129, 445, 27
ALONE = "import runpy, sys; sys.path.insert(0, '.'); import answer; answer.JOBS = 1; sys.argv = ['answer.py', *sys.argv[1:]]; answer.main()"  # the same program with one worker in place of six


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check():
    """Nothing here looks at a true moment"""
    import numpy as np

    wrong = [f"{p}: another file" for p, h in FROZEN.items() if not p.exists() or sha(p) != h]
    git = lambda *a: subprocess.run(["git", "-C", TREE, *a], capture_output=True, text=True, check=True).stdout.strip()
    if git("rev-parse", "HEAD") != HEAD or git("status", "--porcelain", "--untracked-files=no"):
        wrong.append("the worktree is not the frozen plan")
    for r in csv.DictReader((PLAN / "inputs.csv").open()):
        if r["file"].endswith(".parquet") and (DATA / r["file"]).exists() and sha(DATA / r["file"]) != r["sha256"]:
            wrong.append(f"{r['file']}: not the file in inputs.csv")
    rows = [r for r in csv.DictReader((PLAN / "rows.csv").open()) if not r["out"]]
    asked = {(r["recorder"], r["recording"]) for r in rows}
    have = {(p.stem, k[2:]) for p in DATA.glob("*.npz") for k in np.load(p).files if k.startswith("t/")}
    days = sorted(datetime.datetime.strptime(k[1][:8], "%Y%m%d").toordinal() for k in asked)
    encounters = 1 + sum(b - a > 2 for a, b in zip(days, days[1:]))
    print(f"{len(rows)} calls asked in {len(asked)} recordings and {encounters} encounters, {len(asked & have)} of the recordings are in {DATA}")
    if (len(asked), len(rows), encounters) != (RECORDINGS, ASKED, ENCOUNTERS) or not asked <= have:
        wrong.append(f"expected {ASKED} calls, {RECORDINGS} recordings, {ENCOUNTERS} encounters, all with their clicks")
    if shutil.disk_usage(ROOT).free < 5e9:
        wrong.append("less than 5 GB free")
    print("\n".join(f"WRONG {w}" for w in wrong) or "all right")
    return not wrong


def go(kind):
    if kind == "score" and datetime.datetime.now(datetime.timezone.utc) < OPENS:
        sys.exit(f"Not before {OPENS:%d %B %Y, %H:%M} UTC")
    if not check():
        sys.exit("nothing was started")
    out = ROOT / "answer" / ("scored" if kind == "score" else f"rehearsed-{time.strftime('%d-%H%M%S', time.gmtime())}")
    out.mkdir()  # fails if it was scored before
    (out / "begun").write_text(f"{datetime.datetime.now(datetime.timezone.utc):%FT%TZ} {kind}\n")
    os.sync()  # a sudden restart loses what was written in the last seconds, and a lost folder would let it run twice
    shutil.copytree(PLAN, out / "trees/coda-answer/experiments/coda-answer", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(NEAR.parent, out / "trees/caller-place/experiments/caller-place", ignore=shutil.ignore_patterns("__pycache__"))
    (out / "second").mkdir()
    for name in ("second.py", "split.py"):
        shutil.copy(SECOND / name, out / "second")
    plan = out / "trees/coda-answer/experiments/coda-answer"
    env = os.environ | dict(PLAN=str(plan), DATA=str(DATA), PYTHONDONTWRITEBYTECODE="1", PYTHONUNBUFFERED="1", PYTHONHASHSEED="0", NUMBA_NUM_THREADS="1")
    second, log = ("real" if kind == "score" else "rehearse"), []
    steps = (
        ("answer", plan, ["-c", ALONE, kind, str(DATA)]),
        ("second", out / "second", ["second.py", second]),
        ("split", out / "second", ["split.py", second]),
    )
    for name, folder, command in steps:
        begun = datetime.datetime.now(datetime.timezone.utc)
        with (out / f"{name}.txt").open("xb") as text, (out / f"{name}.err").open("xb") as errors:
            code = subprocess.run(["nice", "-n", "10", PYTHON, *command], cwd=folder, env=env, stdout=text, stderr=errors, stdin=subprocess.DEVNULL).returncode
            os.fsync(text.fileno())
        log.append(dict(step=name, begun=f"{begun:%FT%TZ}", seconds=round((datetime.datetime.now(datetime.timezone.utc) - begun).total_seconds()), exit=code))
        (out / "run.json").write_text(json.dumps(log, indent=1))
        os.sync()
        print(log[-1], flush=True)
        if code:
            print(f"{name} FAILED. Do not start it again. See {out / name}.err")
            break
    files = sorted(p for p in out.rglob("*") if p.is_file() and p.name != "SHA256")
    (out / "SHA256").write_text("".join(f"{sha(p)}  {p.relative_to(out)}\n" for p in files))
    os.sync()
    print(f"{out}: {len(files)} files, hashes in SHA256")
    return all(not s["exit"] for s in log) and len(log) == len(steps)


if __name__ == "__main__":
    if sys.argv[1:] == ["check"]:
        sys.exit(not check())
    if sys.argv[1:] not in (["rehearse"], ["score"]):
        sys.exit(__doc__)
    sys.exit(not go(sys.argv[1]))
