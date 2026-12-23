"""elsewhere.py with pairs that are two whales for certain, unless one turned back.    python3 elsewhere_certain.py whales-elsewhere.csv SET

One whale heard in two recordings an hour apart also swims the same way and clicks at the same pace. It cannot be so in two cases: both are in one recording,
or the later one is behind the first, on the side that the first one came from. The same choice is made for whales on opposite ways.
There it is not safe: a whale that turned back is behind, on the opposite way. Seen after the scores. It makes opposite ways too much alike."""
import sys

import numpy as np

import elsewhere as E

D = E.read(*sys.argv[1:3])
T = E.kinds(D)
later = np.where(D["hour"][T["i"]] >= D["hour"][T["j"]], T["i"], T["j"])
first = T["i"] + T["j"] - later
behind = ((D["bearing"][later] - D["bearing"][first] + 180) % 360 - 180) * D["rate"][first] < 0
near = T["clear"] & (T["gap"] <= E.HOURS)
E.show("two whales for certain", D, T, near & (T["one"] | behind))
E.show("  one recording", D, T, near & T["one"])
E.show("  later whale behind", D, T, near & ~T["one"] & behind)
E.show("may be one whale, later one ahead", D, T, near & ~T["one"] & ~behind)
