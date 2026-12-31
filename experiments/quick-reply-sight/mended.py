"""The programs of T-5104 on S19A with the row faults of T-4592 put right. Nothing else changes.

    python3 -I experiments/s19a-rows/mend.py S19A.csv M/S19A/dswp-2014-2016-retagged-maor-2025.csv [--clicks]
    python3 -IB experiments/quick-reply-sight/mended.py check M
    python3 -IB experiments/quick-reply-sight/mended.py run M [--jobs 8] [--share 0 0.5]
    python3 -IB experiments/quick-reply-sight/mended.py after M [--jobs 8]

M is a folder of its own outside the repository. The table in it holds source data.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import after  # noqa: E402
import sight  # noqa: E402

TABLES = {
    "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856": "as published",
    "58f7b080d641f9a0a306d9b752661a390af46ddd032c0a27537c158d257a0071": "every click once",
    "8351d107d0d365ebe27d778b8a428c37c540effe7d870628b4e52e71407d9de4": "every click once, joined codas cut apart",
}
sight.SIZES.add((297, 1068))
strict = sight.parent.verified


def verified(path, digest):
    """The check of shared_pause.py, which knows the published table only, for all three."""
    if digest == sight.parent.S19A[1]:
        found = sha256(path.read_bytes()).hexdigest()
        digest = found if found in TABLES else digest
    return strict(path, digest)


# At the top level, so that every worker process does it too.
sight.parent.verified = verified

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("what", choices=("check", "run", "after"))
    parser.add_argument("root", type=Path)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--share", type=float, nargs="+", help="only these rows of run, with the seeds of the full run")
    args = parser.parse_args()
    root = args.root.resolve()
    if root.is_relative_to(sight.EXP.parent):
        parser.error("keep inputs outside the repository")
    print("table:", TABLES.get(sha256((root / sight.parent.S19A[0]).read_bytes()).hexdigest(), "unknown"), file=sys.stderr)
    if args.what == "check":
        sight.check(str(root))
    elif args.what == "run":
        sight.simulate(str(root), args.jobs, args.share)
    else:
        after.main(str(root), args.jobs)
