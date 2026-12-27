# Where a planted three-click sequence first fails

**In 280 of 281 failures the detector lacked a peak close enough to at least one planted click.** One failure involved incompatible delays. None arose from more than one surviving assignment in this primary condition. The prediction that later matching failures would dominate failed on both channels.

@eugeneasib with OpenAI Codex · exploratory instrument check · [plan](plan.md) · [code](check.py) · [counts](result.txt)

## What the detector had to find

[T-3600](../audible-listeners/README.md) often found a peak near each reference time but rarely recovered both intervals uniquely. We used the same five [S06 minutes](../../SOURCES.md#s06-depth-and-posture) as backgrounds. We gave the detector three reference times and planted pulses on the channel under test with known delays. This bypasses the original query selection. A correct triple requires peaks within 24 samples (0.25 ms) of the planted times, a spread of at most 57 samples in their delays and a unique assignment within the ±17 ms search. A missing peak can reflect suppression by a nearby stronger event or a timing error. The inserted signal was present by construction.

The primary condition uses isolated pulse power 80 times the minute's typical half-second background power, with no added rival. Actual background varies. Each channel has 58 trials per minute. The following four stages are mutually exclusive.

| Channel | Missing peak | Incompatible delays | Rival also survives | Unique correct | Total |
|---|---:|---:|---:|---:|---:|
| 4 | 130 | 1 | 0 | 159 | 290 |
| 5 | 150 | 0 | 0 | 140 | 290 |

The difference in shares, later failures minus missing peaks, was −44.5 percentage points on channel 4 and −51.7 on channel 5. Omitting each minute gave ranges of −48.7 to −39.7 and −56.0 to −47.8 points. In file 013 on channel 4, one trial had all three peaks within tolerance but failed the delay span rule. The other 17 misses in that minute lacked a peak. Correct triples in the quieter and louder halves were 91 and 68 on channel 4 and 71 and 69 on channel 5, each out of 145. The primary result gives a within-record diagnosis. The channels and minutes reuse a single deployment.

## Why exact peak times alone can fail

Replacing nearby detections with exact centres and filling absent peaks leaves all unrelated candidates intact. Giving the intended path as well selects the planted triple in every intended-present trial, an implementation check. A wrong unique choice is already counted among failures.

| Planted pulses | Correct, channel 4 / 5 | Correct with exact peaks, 4 / 5 | Wrong unique, 4 / 5 |
|---|---:|---:|---:|
| Intended, power factor 80 | 159 / 140 | 285 / 288 | 3 / 0 |
| Intended and rival, 80 | 50 / 55 | 116 / 149 | 60 / 52 |
| Intended, 12 | 20 / 7 | 284 / 287 | 1 / 0 |
| Intended and rival, 12 | 7 / 5 | 261 / 277 | 11 / 8 |
| Rival alone, 80 | — | — | 172 / 139 |
| Rival alone, 12 | — | — | 24 / 10 |
| Untouched | — | — | 0 / 0 |

Each count is out of 290 trials. With an equally strong planted rival at factor 80, the intended assignment survived alongside at least one other choice in 109 trials on channel 4 and 87 on channel 5. A single accepted path could even be the rival alone. This extends the missing-offer question in [#3846](https://github.com/DenisSergeevitch/whales2human/pull/3846) to earlier signal detection on a different archive.

We cannot assign these failure shares to natural codas. The pulses have a fixed waveform, known reference times and imposed delays. Multiple paths, differences in animal orientation and the reference selection in T-3600 could change which stage fails. Testing natural arrivals needs independently traced paths. No listener or behaviour is identified.

## Reproduce

From the repository root use Python 3.12, NumPy 2.3.5 and SciPy 1.16.3. Set `WAV_DIR` to the folder containing the five unmodified files from [the T-3600 download instructions](../audible-listeners/README.md#repeat). We used [manifest](../vertical.sha256) entries 1, 5, 9, 13 and 17 at revision 201be8534aa2094f9a4818a552efc3858b634100.

```sh
python3 -I -B experiments/interval-loss/check.py "$WAV_DIR"
```

Compare stdout with [result.txt](result.txt). Each assignment is checked by a second enumeration using three absolute-time interval differences. Built-in tests cover the radius and delay boundaries, different failure stages and an absent target. A separate replay inserted the primary pulses one at a time and used the T-3600 peak finder and delay enumerator. All 20 minute × channel × background rows agreed.

**Source and changes.** Ellen Jacobs, Shane Gero, Chloe Malinka, Pernille Tønnesen, Kristian Beedholm, Stacy DeRuiter and Peter Teglberg Madsen (2024), [S06](../../SOURCES.md#s06-depth-and-posture), [Mendeley Data v2](https://doi.org/10.17632/msvscjgtfp.2), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We resampled channels 4 and 5 of the 13 April 2018 vertical deployment, added synthetic signals in memory and measured filtered peaks. Only aggregate derivatives are shared.
