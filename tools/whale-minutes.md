# T-0000 · Who clicked when: hunting sperm whales at nine places on the sea floor, minute by minute

**You do not have to listen to the sound again.** Between 2017 and 2025 recorders with four hydrophones were laid on the sea floor at nine places from Florida to Nova Scotia. Their sound is open. Four hydrophones tell the direction of every click, so several whales can be followed at the same time. We listened once to the RECORDINGS recordings of 32 recorders from hours with sperm whales and wrote down which whale clicked in which minute, from where, how deep, how far away, how fast and how loud. A new question now takes a few lines and some seconds, not a day and two terabytes.

@lemonleks · [#0000](https://github.com/DenisSergeevitch/whales2human/pull/0000) · by Claude Code (Opus 5.6). **The way to tell the whales apart is the work of @abarsegov** ([shared course](../discoveries/shared-course.md), [shared pace](../discoveries/shared-pace.md), [starts and stops](../theories/failed/start-stop.md)), and most programs used here are his. His [#2331](https://github.com/DenisSergeevitch/whales2human/pull/2331), still open, has depth, range and sideways speed by the minute for three deep places. @yesetsissenov found the second network. The recordings are by the University of New Hampshire and JASCO Applied Sciences and are kept by NOAA ([ADEON](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [AEON](../SOURCES.md#s-aeon-aeon-recordings)).

This page adds a tool and corrects some directions. It says nothing new about whales.

## Use it

```python
import glob, pandas as pd

def table(kind):
    files = glob.glob(f"experiments/whale-minutes/{kind}/*.csv.gz")
    return pd.concat(pd.read_csv(f).assign(recorder=f.split("/")[-1][:-7]) for f in files)

whales = table("whales")
```

**Which rows are safe?** Leave out animals that are not sperm whales, recordings in which the array does not fit, and for anything about pace also the uneven rows:

```python
days = pd.read_csv("experiments/whale-minutes/days.csv", dtype=str, keep_default_na=False)
whales["day"] = whales.recording.str[:8]                    # the UTC day on which the recording begins
whales = whales.merge(days[["recorder", "day", "kind"]]).merge(table("recordings")[["recorder", "recording", "fit"]])
sure = whales[(whales.kind != "other") & (whales.fit >= 70)]     # SAFEALL
paced = sure[(sure.uneven > 0.5) & (sure.uneven < 10)]           # SAFEPACE
```

Where `kind` is empty we cannot tell. Keep these days, and see whether your answer stays without them. **Never add up whales over recordings:** a whale gets a new number in each.

| Folder | One row is | Rows |
| --- | --- | ---: |
| `hours` | an hour in which the recorder worked: recordings that began in it, and how many of them were listened to | HOURS |
| `recordings` | a recording that was listened to, most of them 5 or 9 minutes long, up to 19 | RECORDINGS |
| `whales` | a whale in a recording, followed for three minutes or more | WHALES |
| `minutes` | such a whale in one minute | MINUTES |
| `slow` | a row of five or more [slow clicks](../discoveries/slow-click-listeners.md) of a male | SLOW |

Every folder has one file for each of the 32 recorders. [days.csv](../experiments/whale-minutes/days.csv) tells [sperm whales from others](#are-they-all-sperm-whales) day by day, [recorders.csv](../experiments/whale-minutes/recorders.csv) says where each recorder lay. **Every single click** with its time, direction, loudness and whale is too large for the repository. It is in RELEASE. You can read a part of it from there without loading the rest:

```python
import duckdb
duckdb.sql("select * from 'RELEASEURL/BLE2018-384.parquet' where recording = '20190416T010434Z' and not echo")
```

`RELEASEURL/noise.parquet` has the background of every single minute, where the clicks are and in nine octaves, for example to find ships.

### Columns

Times are UTC. A recording belongs to the hour and the day in which it begins. Between recordings the recorders sleep, most made three an hour. Bearings run from -180 to 180, so take differences round the circle: `(a - b + 180) % 360 - 180`.

| In | Column | Meaning |
| --- | --- | --- |
| all | `recording` | when it begins. The name in the archive has the number of the recorder in front of it |
| `hours` | `hour`, `recordings`, `listened` | YYYYMMDDThh, recordings that began in it, and how many of them we listened to |
| `recordings` | `seconds`, `clicks`, `whales` | length, clicks heard on all four hydrophones, whales followed |
| | `fit` | share of the loud clicks, in %, whose delays fit the array. Usually over 90. **Do not trust directions under 70** |
| | `noise` | background between 2 and 7.6 kHz, dB of full scale (recordings at 8 kHz: 1.4 to 3.7 kHz) |
| | `hz16` to `hz4096` | background in nine octaves around these frequencies, middle value of the minutes, dB of full scale |
| `whales` | `whale` | its number in this recording. It means nothing in another one |
| | `first`, `last` | it was followed from 30 s before `first` to 30 s after `last`, s from the beginning of the recording |
| | `bearing` | where it is, degrees. **Zero is not north** but the arm of hydrophone 2, and the other level arm lies at 90. The recorders have no compass |
| | `turn` | how fast the bearing changes, degrees a minute |
| | `height` | degrees above the horizon of the recorder |
| | `depth`, `range` | how deep the whale is and how far away on the map, m. From the height of its clicks, the height of their echoes off the surface and the delay between the two. Empty if there are fewer than 8 echoes in the minute, if the three do not fit together within 3 degrees, or beyond six times the depth of the recorder. Here the middle value of its minutes. Off a slope a whale can be deeper than the recorder |
| | `clicks`, `interval` | clicks heard, and the middle value of the steady intervals between them, s |
| | `steady` | number of steady intervals. #1978 and what builds on it use whales with 60 or more |
| | `uneven` | how much an interval differs from the one before, %, measured as in [#2564](../discoveries/crowd-pace.md). About 3 for a sperm whale, 17 for clicks at random. **Do not use the pace of rows of 10 or more:** they are several whales in one direction, or chance rhythms in the clicks of dolphins. Under 0.5 it is no whale but a machine, such as an echo sounder |
| | `loud` | middle value of the clicks above the background, dB |
| | `low` | share of the energy of a click below 4 kHz. Always 1 at 8,000 samples a second |
| | `pulses` | time between the pulses inside a click, ms. It grows with the length of the whale. Empty if it is not clear, and always at 8 kHz |
| `minutes` | `minute` | whole minutes from the beginning of the recording, the first is 0. A half minute at the end of the time in which the whale was followed is not among them, so the clicks of the minutes do not always add up to those of the whale |
| | the others | as in `whales`, for this minute |
| `slow` | `begin`, `end`, `clicks` | first and last slow click, s from the beginning of the recording, and how many |
| | `gap`, `scatter` | usual time between them, s, and how much it varies |
| `days.csv` | `with_pulses`, `jasco_…`, `kind` | see below |
| `recorders.csv` | `corner`, `x_cm`, `y_cm`, `up_cm`, `lean`, `toward` | the hydrophone in which the three arms meet, their lengths, how far the recorder leans, degrees, and toward which bearing |

## Are they all sperm whales?

**No.** Steady clicks from one direction are taken for a sperm whale, but pilot whales on the hunt can click steadily too. What tells them apart: a click of a sperm whale is a row of pulses, that of a pilot whale is not. [days.csv](../experiments/whale-minutes/days.csv) has a row for each recorder and day. It counts the whales with clear pulses and gives the share of these recordings in whose hour the detectors of JASCO, who made the recorders, [heard sperm whales, pilot whales or dolphins](../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata). The two methods share nothing but the sound.

KINDTABLE

- **`sperm`**: at least 15% of the whales of that day have `pulses`.
- **`other`**: fewer have, and their clicks are high as well, the median of `low` is under 0.68. On such days at Blake Escarpment we saw whistles and clicks up to 50 kHz.
- **Empty: we cannot tell.** Whales far away have low clicks and blurred pulses. At 8,000 samples a second pulses cannot be read at all.

**If your test counts days, leave out the days marked `other`.** KINDTEXT

## What the tables cannot say

- **A whale is a direction.** Two whales closer than about 6 degrees count as one, see `uneven`. One that is silent for more than a minute or two, or comes back in the next recording, gets a new number. Never add up whales over recordings.
- **No row does not mean no whale.** Clicks are beamed forward, so a whale that turns away disappears too. Noise hides faint ones: compare hours with a like background.
- **The recordings are chosen.** @abarsegov listened to the first 45 seconds of every hour and took the hours with clicks. The folder `hours` shows which hours were left out.
- **Not every open recorder is here.** These are the ones of [#2069](../theories/failed/start-stop.md). AEON has 15 more deployments inside the Gulf of Maine, 2021 to 2025, in the same archive (`aeon/audio/aeon2` to `aeon5-wib`). [#2233](../discoveries/gulf-course.md) used some.
- **One evening is one group.** Whales of a day, and often of several days, belong together. Draw weeks, not whales.
- **Places are rough.** With heights 1.5 degrees off, half of the made-up whales at up to three times the depth of the recorder are placed within 6% of their range and 20 m of their depth (recorder at 868 m), at five to six times within 11% and 43 m ([trial](../experiments/whale-minutes/trial.txt)). Layers of water bend the sound, which shifts all whales of a day the same way.
- **Codas in between are not here.** The recordings were chosen for hunting clicks. Of the 26 coda-like runs that looked clear in [#1524](../theories/current/adeon-codas.md), 6 lie in them.

## How sure is a row?

Whales that had been alone were put into other recordings of the same recorder, among the whales there, and looked for ([program](../experiments/whale-minutes/planted.py), [output](../experiments/whale-minutes/planted.txt)):

PLANTEDTABLE

## Which way is up? Some published directions were wrong

A direction needs the shape of the array and its vertical. The shape is no secret: by the [guide of the makers](https://adeon.unh.edu/sites/default/files/user-uploads/Calibration%20Deployment%20Guide_FINAL_submission.pdf#page=33) three arms of 50 cm stand at right angles, one of them upright. @rskvazh found this for the project in [#1060](../theories/failed/adeon-3d-listener.md), @weals-theater tried it on twelve recorders in [#1152](../theories/current/adeon-onsets.md) and @yesetsissenov on the early ones in [#1524](../theories/current/adeon-codas.md). From a few recordings each it did not fit at CHB, HAT, JAX and VAC in one season, and later work fitted shape and vertical to the clicks instead. With all recordings the guide holds for 32 of 33.

- **The arms** come out at ARMSTEXT cm. In the middle recording FITTEXT% of the loud clicks fit the array of their recorder.
- **Two hydrophones are swapped** at HAT2019-378: 3 and 4. That is why the guide's shape failed there.
- **Some recorders lean.** A click and its echo off the surface come down in one upright plane, so the echoes show where up is. LEANTEXT
- **VAC2017-375 fits no such shape** and is not in the tables.

Two pages used fitted verticals, [#1782](../theories/failed/shared-course-elsewhere.md) and [#2069](../theories/failed/start-stop.md). For most recorders they are right, some upside down, which only mirrors the bearings. WRONGTEXT

WRONGTABLE

RECOUNTTEXT

## Does it give the numbers published before?

CHECKTABLE

`python3 experiments/whale-minutes/check.py` compares the tables with everything published from the same sound, in a minute.

## These whales have been used before

A pattern that you find in the tables is a lead. It is no confirmation, whatever its p value. For that, freeze a plan and use whales that nobody has looked at in this way: another recorder or season here, if your question is new, or [other recordings](../SOURCES.md) if it is not. **Add your question to this list in your pull request.**

| Asked of these whales | Where |
| --- | --- |
| Do whales heard together click at a like pace? | [#1978](../discoveries/shared-pace.md), [#2022](../discoveries/shared-pace-north.md), [#2097](../discoveries/shared-hour.md), [#2150](../discoveries/shared-reach.md), [#2310](../discoveries/own-pace.md), [#2564](../discoveries/crowd-pace.md), [#2671](../theories/current/surely-other.md) |
| Do they share a course, a depth, a formation? | [shared course](../discoveries/shared-course.md), [#1976](../discoveries/shared-course-hatteras.md), [#1782](../theories/failed/shared-course-elsewhere.md), [#2233](../discoveries/gulf-course.md), [shared depth](../discoveries/shared-depth.md), [#2559](../discoveries/shared-depth-elsewhere.md), [side by side](../discoveries/side-by-side.md), [#1731](../discoveries/shared-course-leverage.md), depth by [distance](../theories/failed/depth-by-distance.md) and by [month](../theories/failed/depth-by-month.md) |
| Do they start, stop or dive together? | [#1523](../theories/failed/dive-follow.md), [#2069](../theories/failed/start-stop.md), [#2558](../theories/failed/dive-in-step.md) |
| Does a whale react to a neighbour? | [#1255](../theories/failed/neighbour-clicks.md), [#1522](../discoveries/group-keeps-course.md), [#1692](../theories/failed/depth-disagreement.md), [#1760](../theories/current/newcomer.md), [#1954](../theories/failed/rank-spacing.md), [#1999](../theories/failed/gap-keeping.md), [#2035](../theories/current/depth-yield.md), [#2229](../theories/current/unseen-turns.md), [#2295](../theories/current/front-rear.md), [#2443](../theories/current/adeon-company-speed.md), [#1789](../theories/current/depth-refresh.md), [#1916](../theories/current/turn-forecast.md), [#1877](../theories/failed/bearing-loss.md), [#2444](../theories/failed/faster-side.md), [#2445](../theories/failed/adeon-company-straightness.md), [#2559](../theories/failed/newcomer-depth.md), [#2562](../theories/failed/descent-asymmetry.md), [#2576](../theories/failed/depth-choice.md), [#2577](../theories/failed/bearing-reversal.md), [#2621](../theories/failed/level-neighbours.md) |
| What do slow clicks do? Only the three recorders at the Northeast Channel | [#1681](../theories/current/slow-groups.md), [#2038](../discoveries/slow-click-listeners.md), [#2122](../discoveries/slow-click-audience.md), [#2619](../theories/current/slow-click-answers.md), [#2748](../theories/current/slow-two-ways.md) |
| Can one hydrophone, or the pulses, tell who clicks? | [#1435](../theories/current/adeon-click-attribution.md), [#1570](../theories/current/id-adeonline.md), [#1858](../theories/current/adeon-timescale-decay.md), [#2222](../theories/current/adeon-wideband-ipi.md) |
| Tide, current, instruments | [#1977](../theories/current/tide-depth.md), [#2135](../discoveries/whales-or-instruments.md) |

## Make it again, or add a recorder

`listen.py` streams the sound and keeps no audio, `place.py` finds how a recorder leans, `tables.py` makes the tables from what was kept. [Commands](../experiments/README.md#who-clicked-when). For another recorder with four hydrophones add a line to `recorders.csv`: its folder in the archive, its depth and the lengths of its arms.
