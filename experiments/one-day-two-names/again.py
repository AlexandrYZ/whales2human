"""Run every published command that can read a date in S19A again, on copies of the table with the dates written in other ways.

  python3 -I experiments/one-day-two-names/again.py list                                the commands
  python3 -I experiments/one-day-two-names/again.py run WORK INPUTS NAME=FOLDER ...     run them (tools/rerun.py does the work)

Start it in the root of a checkout. The only thing added to tools/rerun.py (T-2643) is the rule that picks the programs:
a program is picked if it, or a program that it imports, names or is given, holds BOTH a name of the table (NAMES) and the word Date.
A program outside this list can touch the field only without naming it. sample() draws some of those as a check.
"""
import hashlib
import random
import subprocess
import sys
import threading
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import rerun  # noqa: E402

NAMES, DATE = r"S19A|s19a|[Rr]etag|RETAG|dswp-2014|DominicaCodas", r"\bDate\b"
picked = rerun.chosen
ALL = "--all" in sys.argv                                          # every copy on every command


def chosen(reads, only):
    """The programs to run. `reads` is 'dates' (the list) or 'sample' (60 programs that name the table but never the field)."""
    programs, table, a = picked(NAMES, only)
    _, date, b = picked(DATE, only)
    if reads == "sample":
        rest = sorted({k[0] for k in rerun.blocks(table - date, programs)[1]})
        return programs, set(random.Random(8).sample(rest, 60)), []
    return programs, table & date, sorted(set(a) & set(b))


def guard(limit=1000):
    """End a program of ours that takes over `limit` MB: the computer is shared. Such a command counts as not tested."""
    while True:
        time.sleep(1)
        for line in subprocess.run(["ps", "-Ao", "pid=,rss=,command="], capture_output=True, text=True).stdout.splitlines():
            pid, size, command = line.split(None, 2)
            if "--child" in command and WORK in command and "sandbox-exec" not in command and int(size) > limit * 1024:
                print("over", limit, "MB:", command[-200:], flush=True)
                subprocess.run(["kill", "-9", pid])


def fewer(home, work, names, all_steps, changed, limit, passes, first=rerun.run_block):
    """The computer is shared. `nothing` and `split` run on a fifth of the blocks, drawn by the names of their programs. `other` and `swap` run
    where `one` prints something else than the published table."""
    fifth = int(hashlib.sha256(" ".join(s["program"] for s in all_steps).encode()).hexdigest(), 16) % 5 == 0 or ALL
    now = first(home, work, names, all_steps, {k: v for k, v in changed.items() if k not in ("other", "swap") and (k not in ("nothing", "split") or fifth)}, limit, passes)
    a, b = passes["plain"], passes.get("one", passes["plain"])
    if any((x["out"], x["files"], x["code"]) != (y["out"], y["files"], y["code"]) for x, y in zip(a, b)):
        now = first(home, work, names, all_steps, {k: v for k, v in changed.items() if k in ("other", "swap")}, limit, passes)
    return now


class OneCore(subprocess.Popen):
    """Programs that start one worker for each core get one here (Python 3.13 or later)."""
    def __init__(self, command, env=None, **k):
        super().__init__(command, env=env and {**env, "PYTHON_CPU_COUNT": "1"}, **k)


def child():
    """rerun.child on Python 3.14, where os.stat_result refuses a name that its first ten values already hold. rerun.py was tested on 3.12."""
    import os
    real, held = os.stat_result, ("st_mode", "st_ino", "st_dev", "st_nlink", "st_uid", "st_gid", "st_size")
    os.stat_result = lambda ten, names: real(ten, {k: v for k, v in names.items() if k not in held})
    rerun.child(*sys.argv[2:])


if __name__ == "__main__":
    if sys.argv[1:2] == ["--child"]:
        sys.exit(child())
    rerun.HERE = Path(__file__).resolve()
    sys.argv = [a for a in sys.argv if a != "--all"]
    rerun.subprocess.Popen = OneCore
    if "run" in sys.argv:
        WORK = str(Path(sys.argv[2]).resolve()) + "/"
        threading.Thread(target=guard, daemon=True).start()
    rerun.chosen, rerun.run_block = chosen, fewer
    if "--reads" not in sys.argv:
        sys.argv += ["--reads", "dates"]
    rerun.main()
