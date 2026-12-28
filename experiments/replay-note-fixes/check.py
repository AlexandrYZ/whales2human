"""Read pinned Git objects and apply each patch in an empty directory."""
from pathlib import Path
import re
import subprocess
import tempfile

folder = Path(__file__).resolve().parent
notes = (folder / "README.md").read_text(encoding="utf-8")
rows = re.findall(r"^.*?\[#(\d+)\].*?`([a-f0-9]{40})`.*$", notes, re.M)
assert len(rows) == len(set(rows)) == 43
crossings = []
checked = 0


def read(sha, path):
    return subprocess.check_output(["git", "show", sha + ":" + path]).decode()


for number, sha in rows:
    patch = (folder / (number + ".patch")).read_bytes()
    paths = re.findall(r"^--- a/(.+)$", patch.decode(), re.M)
    with tempfile.TemporaryDirectory() as work:
        for path in paths:
            assert path.endswith(".md") and ".." not in path and not path.startswith("/")
            f = Path(work) / path
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(read(sha, path), encoding="utf-8")
        for options in (["--check"], []):
            subprocess.run(["git", "apply", *options, "-"], cwd=work, input=patch, check=True)
        if number in {"741", "4219", "4130"}:
            for path in paths:
                lines = [l for l in patch.decode().splitlines() if l.startswith("+") and not l.startswith("+++")]
                assert lines
                for new in lines:
                    for oid, dest in re.findall(r"/blob/([a-f0-9]{40})/(theories/[^)]+)", new):
                        assert read(oid, dest)
                    if number == "4130":
                        assert read(sha, "theories/failed/cross-ocean-coda-edge-vs-interior-ratio.md")
            continue
        doc = (Path(work) / "experiments/README.md").read_text(encoding="utf-8")
        line = next(l for l in notes.splitlines() if l.startswith("[#"+number+"]"))
        page, start = re.search(r"/(theories/[^#]+)#L(\d+)", line).groups()
        table = read(sha, page).splitlines()
        source = next(l for l in patch.decode().splitlines() if l.startswith("-Expect "))
        new = next(l for l in patch.decode().splitlines() if l.startswith("+Expect "))[1:]
        assert new in doc and source.split(" (`P1")[0][1:] in new
        for offset, label in enumerate(("P1", "G1", "G2", "G3", "G4")):
            row = table[int(start)-1+offset].split("|")
            values = [x.strip(" `") for x in row[2:6]]
            assert label in row[1] and label+" "+"/".join(values) in new
            if not offset:
                old = re.search(r"`P1` `([^\x60]+)`, `p = ([\d.]+)", source).groups()
                assert list(old) != values[2:]
                assert ", ".join(old) in line and ", ".join(values[2:]) in line
                if (float(old[1]) < .01) != (float(values[3]) < .01):
                    crossings.append(number)
            checked += 1
assert checked == 200 and len(crossings) == 6
print(len(rows), "patches,", checked, "rows, p threshold crossings:", *crossings)
