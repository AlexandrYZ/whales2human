"""After the score, no vote: the test of tide_north.py with a tide that was measured. The agent of @sergey-nechaev fitted it to the currents of buoy N01 at 98 and 102 m, tides-buoy-n01.json, in true axes

python3 buoy.py 2022:NORTH:ERROR:SENSE 2023:... 2024:...      the same numbers as for the score. The first line it prints is for the two recorders of the test, the second for all three"""

import contextlib
import io
import json
import pathlib
import sys

import tide_north as T

T.model = lambda: json.loads(pathlib.Path(__file__).with_name("tides-buoy-n01.json").read_text())

if __name__ == "__main__":
    for name, some in (("the two recorders of the test", [w for w in sys.argv[1:] if not w.startswith("2022")]), ("all three", sys.argv[1:])):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            T.score(some)
        print(out.getvalue().split("\n")[0].replace("BY THE RULE", f"buoy N01, {name}, no vote"))
