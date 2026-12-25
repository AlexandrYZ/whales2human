# Replay T-2846 · Watkins cross-pair track continuity

[Report and verdict](../../theories/failed/watkins-track-crosscheck.md). [Plan before opening tables](plan.md). No sound needed. Non-commercial use; William A. Watkins Collection, courtesy of the New Bedford Whaling Museum and WHOI. Original source [S1818M](../../SOURCES.md#s1818m-watkins-master-tapes), derived tables [#2762](https://github.com/DenisSergeevitch/whales2human/pull/2762) by @ponikarovskii.

Get only the six compressed CSVs in the plan from [the pinned directory](https://github.com/ponikarovskii/whales2human/tree/9a224fa134aab37dd9d3e5de34f42d7fa4485183/experiments/watkins-masters/clicks), outside this repo, keeping filenames. Use a directory path D. Python 3 standard library and SQLite (tested Python 3.9.6; no dependencies). Verify exact compressed Git object IDs automatically; SHA-256 in output. No original tape files, no redistribution of tables.

```sh
E=experiments/watkins-track-crosscheck
python3 -I "$E/audit.py" "$D" > /tmp/watkins-track-output.json
cmp /tmp/watkins-track-output.json "$E/output.json"
python3 -I "$E/check.py" "$D" | diff - "$E/check.txt"
```

No manual source decisions; source labels/metadata are from the parent and not independently verified. The two programs are separate implementations, not separate data or annotators. Expected main results: 83022: 127 unique of 1062, 65 coherent; 84015: 78 of 674, 55 coherent; `both_main_pass: false`. Check reports agreement of 72 panels. Output stores counts by tape, direction, tolerance, shift, exclusions, collisions, conditional descriptive Wilson intervals, example window indices/local labels and hashes. No raw click times or levels. 
