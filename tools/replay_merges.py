"""Do past merges over again with `ledger_pilot.py resolve --pages` and compare each file in conflict with what was committed.

    python3 -I tools/replay_merges.py [--branches] [--tool COMMIT] [--since 2026-12-26] [--refused] [--jobs 1]

It takes the merges of PRs into main. With --branches it takes the merges of main into PR branches instead, and only the
Markdown pages that are not shared ledgers. For every Markdown file on which git stops, it counts whether the tool gives
the same lines as the person who merged, refuses, or gives other lines, and lists the last kind. Blank lines are left out
of the comparison. The same lines in another order are counted by themselves. --tool takes the rules of an older
ledger_pilot.py, to compare two versions. It reads the git history of the current folder only and changes nothing.

One process holds up to half a gigabyte and does about 50 merges a minute. Python 3.11+, standard library only.
"""
from __future__ import annotations

import argparse
import functools
import os
import subprocess
import sys
import types
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ledger_pilot import SHARED_LEDGERS, combine_changes, split_conflicts  # noqa: E402


def git(*args: str) -> str:
    res = subprocess.run(["git", *args], capture_output=True, check=True)
    return res.stdout.decode("utf-8", "replace")


def show(ref: str, rel: str) -> str:
    """Return the file at that commit, or nothing if it is not there."""
    return git("show", f"{ref}:{rel}") if git("ls-tree", "--full-tree", "--name-only", ref, "--", rel) else ""


@functools.cache
def rules(tool: str | None):
    """Return the function that combines the three versions of a file, from this checkout or an older commit."""
    if not tool:
        return combine_changes
    module = types.ModuleType("older_ledger_pilot")
    exec(compile(git("show", f"{tool}:tools/ledger_pilot.py"), f"{tool}:ledger_pilot.py", "exec"), module.__dict__)
    if hasattr(module, "combine_changes"):
        return module.combine_changes

    def additions_only(rel: str, *texts: str) -> str:
        if rel not in SHARED_LEDGERS:
            raise ValueError("not a shared ledger")
        return module.combine_additions(rel, *texts)
    return additions_only


def replay(merge: str, main: str, branch: str, ledgers: bool, tool: str | None) -> list[tuple[str, str, str, list[str]]]:
    """Return (merge, file, outcome, reason or some differing lines) for each Markdown file on which this merge stopped."""
    base = git("merge-base", main, branch).strip()
    changed = [set(git("diff", "--name-only", "--no-renames", base, side).splitlines()) for side in (main, branch)]
    found = []
    for rel in sorted(changed[0] & changed[1]):
        if not rel.endswith(".md") or (rel in SHARED_LEDGERS and not ledgers):
            continue
        texts = [show(ref, rel) for ref in (base, main, branch)]
        if not all(texts) or all(isinstance(part, str) for part in split_conflicts(*(t.rstrip("\n") + "\n" for t in texts))):
            continue
        try:
            combined = [ln for ln in rules(tool)(rel, *texts).split("\n") if ln.strip()]
        except ValueError as exc:
            found.append((merge, rel, "refused", [str(exc)]))
            continue
        committed = [ln for ln in show(merge, rel).split("\n") if ln.strip()]
        more, less = Counter(combined) - Counter(committed), Counter(committed) - Counter(combined)
        outcome = "same lines, same order" if combined == committed else "other lines" if more or less else "same lines"
        found.append((merge, rel, outcome, [f"+ {ln}" for ln in more] + [f"- {ln}" for ln in less]))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--branches", action="store_true", help="Take the merges of main into PR branches, and only pages.")
    parser.add_argument("--tool", metavar="COMMIT", help="Take the rules of ledger_pilot.py at this commit. It runs that file.")
    parser.add_argument("--since", default="2026-12-26", help="First day, UTC.")
    parser.add_argument("--ref", default="origin/main", help="Newest commit of main.")
    parser.add_argument("--refused", action="store_true", help="List the refusals too.")
    parser.add_argument("--jobs", type=int, default=1, help="Processes.")
    args = parser.parse_args()

    trunk = set(git("rev-list", "--first-parent", args.ref).split())
    merges = []
    for line in git("log", "--merges", f"--since={args.since}T00:00:00Z", "--format=%H %P", args.ref).splitlines():
        merge, *parents = line.split()
        if len(parents) == 2 and merge in trunk and not args.branches:
            merges.append((merge, *parents, True, args.tool))
        elif len(parents) == 2 and merge not in trunk and args.branches and parents[1] in trunk:
            merges.append((merge, parents[1], parents[0], False, args.tool))
    os.environ["MallocLargeCache"] = "0"  # Without it macOS keeps up to half a gigabyte of freed memory for each process.
    with ProcessPoolExecutor(args.jobs) as pool:
        found = [x for part in pool.map(replay, *zip(*merges), chunksize=4) for x in part] if merges else []

    outcomes = defaultdict(set)
    for merge, _, outcome, _ in found:
        outcomes[merge].add(outcome)
    whole = sum(not kinds & {"refused", "other lines"} for kinds in outcomes.values())
    print(f"{len(merges)} merges, {len(outcomes)} with a conflict in these files, {whole} of them with the committed lines in every file")
    for kind, member in (("shared ledgers", True), ("other pages", False)):
        some = Counter(x[2] for x in found if (x[1] in SHARED_LEDGERS) is member)
        print(f"{kind}: {sum(some.values())} files in conflict" + "".join(f", {n} {outcome}" for outcome, n in sorted(some.items())))
    for merge, rel, outcome, lines in found:
        if outcome == "other lines" or (outcome == "refused" and args.refused):
            print(f"\n{merge[:10]} {rel}: {outcome}")
            print("\n".join(f"    {ln[:150]}" for ln in lines[:6]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
