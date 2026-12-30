"""Run the individual forecast test from the repository root."""

from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from record_scores import batch, forecasts, replay


if __name__ == "__main__":
    if sys.argv[1:] != ["--predict"]:
        raise SystemExit("Use --predict to prepare the numerical forecasts")
    with ProcessPoolExecutor(max_workers=5) as pool:
        replay(batch(pool, "replay"))
        print(forecasts(batch(pool, "predict")))
