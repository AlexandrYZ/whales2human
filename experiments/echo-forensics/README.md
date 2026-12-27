# T-3791 · echo-forensics: program, tests and tables

Result: [What one recorder can say about a whale from its echoes](../../theories/current/echo-forensics.md). [Plan](plan.md).

```sh
python3 -I experiments/echo-forensics/check.py                       # recount the tables, standard library, 2 s
cd experiments/echo-forensics/tool && cargo test --release           # 17 tests, Rust 1.80 or later
```

Expect `calls tested: 11774 with an echo: 34` and `neighbouring clips: 14 pairs, change 11.5 ms`.

| File | What it is |
| --- | --- |
| [tool/](tool/README.md) | the program in Rust, and `water.py` for the speed of sound of a place and month |
| [calls-with-echo.csv](calls-with-echo.csv) | the 34 calls, the 23 dropped as click tails and the 2 that were the next click. `order_in_file` is the place of the call in its file. `depth_if_wearer_m` holds only if the caller carried the recorder |
| [collections.csv](collections.csv) | every collection: calls, controls, both rules |
| [tests/](tests/) | the programs of the three tests (`real1*.py`, `real2.py`, `real3.py`), of the table of facts (`real4.py`) and of the last step |

The programs in `tests/` are published to be read. They need the recordings and intermediate tables, which are not here, so nobody can run them from this folder alone.

## Added after the plan

- The program looked for the median level around a delay. The first run over all calls was too slow and was stopped unread. It now takes the mean, and stops drawing when 40 draws did as well. That is why test 3 has two scores. The first one counts.
- `steady=1` (forwards against backwards) was added in test 1, before its score, because the whale's own next click was taken for an echo.
- Our working copies of 19 boat files had 1 to 148 s of silence in front ([clocks.py](tests/clocks.py)). The original files and the published times are right, and the final run reads the originals. In 8 clips we moved the times by 14 to 20 ms. A call now counts only if its clicks stand 6 dB over the background.
- The second rule: the cut of a collection is the lowest score that moved clicks reach at most 5% as often as real ones, checked on freshly moved clicks. It was made after the first reading.
- Hits at 40 to 45 ms were dropped after the last reading.
- 174 more calls were tested after the first version of this page, when their sound was found on our disk. They gave 3 more echoes, all by the second rule and all in one tag recording. The first version said 11,342 calls and 32 echoes.
- 258 more calls from reefs, Hawaii and towed recorders were tested on 27 December, from 96 public NOAA recordings, rules unchanged. No earlier answer moved. One new hit turned out to be the call's own next click. The check for that ([own_click.py](tests/own_click.py)) was made after seeing it and then used on all 36 hits: it took out that one and one earlier clip, `s07_809`, which had passed only the second rule.
