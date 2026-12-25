"""Offline unit tests for tools/blinded_pilot.py.

Usage:
    python3 -I tools/test_blinded_pilot.py
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

TOOL = Path(__file__).resolve().with_name("blinded_pilot.py")


def load_module():
    spec = importlib.util.spec_from_file_location("blinded_pilot", TOOL)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["blinded_pilot"] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> None:
    mod = load_module()

    # 1. score_v1 unit tests (None filtering, minimum 3 eligible, majority vs tie)
    assert mod.score_v1([]) == "inconclusive"
    assert mod.score_v1([1, 1]) == "inconclusive"
    assert mod.score_v1([1, None, 1, None]) == "inconclusive"
    assert mod.score_v1([1, 1, 0]) == "passed"
    assert mod.score_v1([1, 0, 0]) == "failed"
    assert mod.score_v1([1, 1, 0, 0]) == "failed"  # strict majority required
    assert mod.score_v1([1, None, 1, 0]) == "passed"

    # 2. pilot() end-to-end state-machine invariants
    log = mod.pilot()
    assert len(log) >= 10
    statuses = [row[-1] for row in log]
    assert "reserved" in statuses
    assert "declined" in statuses
    assert "held" in statuses
    assert "retry-cleared" in statuses
    assert "consumed-uncertain" in statuses
    assert "failed" in statuses
    assert "no-score" in statuses
    # Ensure no private alias or encounter key leaks into any log field or serialized CLI output
    private_tokens = {
        "dm119", "S01:119a", "S19A:119b", "tag", "excerpt", "retagged",
        "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth",
    }
    for row in log:
        for field in row:
            s = str(field)
            for tok in private_tokens:
                assert tok not in s, f"Private token {tok!r} leaked in field {s!r}"

    # 3. CLI execution under python3 -I
    res = subprocess.run([sys.executable, "-I", str(TOOL)], capture_output=True, text=True, check=False)
    assert res.returncode == 0, res.stderr
    lines = res.stdout.strip().splitlines()
    assert lines[0] == "batch draft plan code status"
    assert len(lines) == len(log) + 1
    for tok in private_tokens:
        assert tok not in res.stdout, f"Private token {tok!r} leaked in CLI output"

    print("All blinded_pilot tests passed.")


if __name__ == "__main__":
    main()
