# The open table of clicks off Hawaii, mended

28 December 2026, @lemonleks, [#4540](https://github.com/DenisSergeevitch/whales2human/pull/4540). A note on data. How we know: [evidence](evidence.md). A smaller note on the [Gulf of Mexico](gulf.md) goes with it.

[S2808H](../../SOURCES.md#s2808h-hawaiian-clicks-by-the-hour) by Morgan Ziegenhorn tells in which recorded hours of 2008 to 2019 eight classes of dolphins and whales were heard at Hawaii Island, Kauai and Manawai (Pearl and Hermes Reef). It is an open table that others can count with. We laid it on the labels from which it was made, which are open too, and found four things to know before counting:

1. **Five of eight columns for Hawaii Island, and two for Manawai, stand partly at the wrong hours.** Off Hawaii Island 1,229 of 4,638 marks in these columns have no label. They belong 54 days to almost four years away, most of them at another hour of the day. Summed by day, the mended hours give the daily counts that the author released in 2023, all 27,096 of them
2. **Eight runs of 11 to 46 days have no label of any class, not even of noise,** and the table is almost entirely zero there. Do not take them for silence. In 338 more hours the recorder had stopped
3. **Three recorders have marks in only 4 to 8% of their hours,** all others in 22 to 59%: Hawaii 25, whose recording was irregular through a malfunction, and Manawai 11 and 12. The author left them out of the later papers. With them dolphins off Manawai seem to vanish after 2017
4. The table is in Hawaiian time, ten hours behind universal time

![Share of hours with a mark off Hawaii Island, as released and with the counts at their right hours](before-after.svg)

## The mended table

[hawaii-hours.csv.gz](hawaii-hours.csv.gz) has all 125,092 rows of the released table, one for each recorder and hour:

```python
import pandas as pd

table = pd.read_csv("hawaii-hours.csv.gz", parse_dates=["utc"])
table = table[(table.effort == "ok") & (table.noaa != "unusable") & (table.site == "Hawaii")]  # or Kauai, Manawai
local = table.utc - pd.Timedelta(hours=10)  # for the hour of the day, the month and the year
heard = table[["Pc", "Sb", "Gm", "St", "Tt_Pe", "Md", "Zc", "Ko"]] > 0
heard.groupby(local.dt.hour).mean()  # share of the recorded hours in which each class was heard
```

| Column | |
| --- | --- |
| `site`, `deployment` | The place and the number of the recorder's deployment |
| `utc` | The hour in universal time |
| `effort` | **"ok"**: labels go on around the hour, use it as listening effort. **"no labels"**: the eight runs. **"few labels"**: the three recorders. **"no recording"**: 338 hours of seven recorders without any sound. An hour that stands twice in the released table is "ok" once |
| `noaa` | What NOAA's archive says of the sound: "good", "compromised" (gaps, or strumming below 1 kHz), "unusable". "not rated": Hawaii 18, 19, 20 and 25, whose sound at 200 kHz is not in the archive. 20 "ok" hours are unusable |
| `Pc`, `Sb` | False killer whale, rough-toothed dolphin |
| `Gm`, `St` | Short-finned pilot whale, stenellids (spinner, spotted and striped dolphins) |
| `Tt_Pe`, `Md` | Bottlenose dolphin with melon-headed whale, Blainville's beaked whale |
| `Zc`, `Ko` | Goose-beaked or Cuvier's beaked whale, *Kogia* (pygmy and dwarf sperm whales) |
| `Pc_as_released` and four more | What the released table has in this row. Only to compare, not to count with |

All counts are the author's own, those of the slipped columns moved back.

## Before you count

- **Use heard or not heard.** A count is the number of five-minute labels in the hour, raised where the recorder rested between pieces: by about 1.33 at Hawaii 3, 6, 15 and 16, 1.17 at Hawaii 8, 1.5 at Kauai 1 and Manawai 1 and 8, 1.67 at Manawai 9 and 10. A recorder that rests also misses short visits, and no factor brings back an hour in which nothing was caught. Compare years with care
- **The hours are uneven.** 2012 has 1,398 "ok" hours off Hawaii Island, 2018 has 7,474. Count the hours behind each month and year first, and see how much hangs on one deployment
- **A zero for one class.** Where the released labels have no file for a deployment and class, the column has zeros. We cannot tell a class that was not found from one that was not looked for. It concerns false killer whales at Hawaii 13, 18, 20, 23, 26, 27 and Manawai 8, goose-beaked whales at Hawaii 3 and *Kogia* at Manawai 11. For false killer whales the paper says that false detections were taken out by hand
- **Goose-beaked whales at Kauai** have eight hours with a label that the table does not have. Kauai 2 ends on 20 August 2010 here, and the recording goes on for ten more days
- **The places differ** in depth, rest and sensitivity. Compare a place with itself

## Cite

The table: Morgan Ziegenhorn (2022), [10.5061/dryad.v15dv4209](https://doi.org/10.5061/dryad.v15dv4209), and the labels [10.5061/dryad.8pk0p2npb](https://doi.org/10.5061/dryad.8pk0p2npb), both CC0. For the mending this page at the commit that you used. It is ours and not the author's: nobody outside has been asked yet, and we do not know why the runs have no labels. If you find a mistake, please open an issue or write to @lemonleks here.
