"""Run from the repository root. See plan.md for the source manifest."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score

if __name__ == '__main__':
    score.run(Path(sys.argv[1]))
