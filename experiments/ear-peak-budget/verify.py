"""Independently recount the frozen replay stop from aggregate fit counts."""
import re
from pathlib import Path
import subprocess

PIN = "17a427defdd6b1d084c02b253203027dbef7eb91"
record = Path(__file__).with_name("reconstruction.txt")
observed = {}
for line in record.read_text(encoding="utf-8").splitlines():
    fit, _, n = re.fullmatch(r"fit ([ABCEF]{3}) tracks=(\d+) eligible=(\d+)", line).groups()
    assert fit not in observed
    observed[fit] = int(n)

reference = subprocess.check_output(
    ["git", "show", f"{PIN}:experiments/ear-vote/results.txt"], text=True
)
published = {}
for fit, roles, n in re.findall(r"^([ABCEF]{3})/([ABCEF]{2}) (\d+) ", reference, re.M):
    published[fit, roles] = int(n)
assert len(published) == 20
assert {fit for fit, _ in published} == set(observed)
disagreements = sorted((f"{fit}/{roles}", n, observed[fit])
                       for (fit, roles), n in published.items() if n != observed[fit])
assert disagreements == [("ABE/CF", 40, 39), ("ABE/FC", 40, 39)]
assert sum(published.values()) == 594
assert sum(observed[fit] for fit, _ in published) == 592
for key, expected, actual in disagreements:
    print(f"{key} eligible published={expected} replay={actual}")
print("Frozen stop confirmed: 592/594 eligible assignments; no selection contrast.")
