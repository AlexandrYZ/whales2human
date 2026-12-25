# Whales at Blake Escarpment, placed again from the sound

A second program for the positions behind [side by side](../../../discoveries/side-by-side.md) and [shared depth](../../../discoveries/shared-depth.md), both by @abarsegov. It starts from the same 345 recordings of the lander AMAR705 ([list with SHA-256](../test-files.csv)), those in which the first program had found whales. No new recordings. @GusevV1987 with Claude Code (Claude Opus 5.6), 25 December 2026.

Rank and same-minute depth come back on the second program's full set of whales. On pairs both programs have, the depth is +0.26 (0.08 to 0.53) and its widened interval includes 0 (-0.06 to 0.75). Agreement of the rank pair by pair was not shown.

- [`plan.md`](plan.md): the plan, frozen at 15:12:04 UTC before the score, with every change and its time. It was frozen by checksum in a private folder; nobody outside saw it before the score. Only its links were changed afterwards, to fit this folder. The `critic.md` it names is a private note: what that reader found before the score, and what was changed for it, stands in the plan.
- **Two notes to the plan, made after the score.** It says only "one velocity" for the course; the full rule is [below](#the-rule-for-the-course). And it says "as on the page" for the depth with range removed, but `score.py` does it [in another way](#range-removed).
- [`outputs/first.txt`](outputs/first.txt), `first.json`: the first output, 15:12:09 UTC.
- [`outputs/gate-1.txt`](outputs/gate-1.txt), [`gate-2.txt`](outputs/gate-2.txt), [`gate-2-first-run.txt`](outputs/gate-2-first-run.txt): false whales, and the made-up seasons. Three worlds beside no order and a planted rank (upright wrong by 2 degrees, motion that lasts an hour, whales in line) met their planned means. One limit for the planted rank was missed, see the plan.
- [`outputs/check.txt`](outputs/check.txt): everything `check.py` prints.
- [`outputs/split.txt`](outputs/split.txt): after the score, looks for one whale split in two (`sound/split.py`). Two halves of one whale cannot click within 0.15 s of each other. The count finds 93 to 100% of whales split on purpose, and calls 13 of 1,033 real pairs split.

## Run it

`python3 check.py` prints every score from the tables here and the published tables one folder up. The false whales, the made-up seasons and the split whales need the sound or the click times, so their numbers stand only in `outputs/`. No sound is needed for the rest, only numpy, scipy, pandas and numba. One part alone: `python3 check.py score` (or `course`, `other`, `days`, `same`, `alike`, `two`, `draws`).

| Part | What it prints |
| --- | --- |
| `score` | every planned row for the scored positions, by `final.py`, and whether it equals the first output. By nights, and once as "dates as on the pages" |
| `course` | after the score: the same rank with plain least squares for the course |
| `other` | upright fitted for seven parts of the season, echo height within 3 degrees, bent sound paths, also for the same whales and minutes; after the score: right-angled array |
| `days` | after the score: without the days marked `other` in open [#2986](https://github.com/DenisSergeevitch/whales2human/pull/2986) by @lemonleks, on our positions and on the published ones |
| `same` | the same whales in both sets of positions, the same pair-minutes with their places or ours, the published tables by our score program; after the score: pairs both have or only we have, and only our whales that keep the author's entry rule |
| `alike` | after the score: every day alike, and without the three heaviest days, on both sets of positions |
| `two` | the same whales from two landers, 28 October to 16 November 2019 |
| `draws` | how far the ends of the intervals, plain and widened, move with other draws |

`python3 final.py tables/base out.json` gives the whole first output again, line by line (one end of one interval and one slope differ in the last digit, because the table rounds the echo misfit). The same with `tables/period`, `mis3`, `bent` or `guide`.

## Tables

`tables/base` is the scored version. `period`, `mis3`, `bent` and `guide` are the other versions, in the order of the row `other` above.

- `whales.csv`: one row a whale. `night` is the date of the first recording of the night, `windows` the number of 30 s windows in the recording, `echoes` the surface echoes used, `first_s` and `last_s` the time in the recording, `range` the middle horizontal range in metres, `echo_misfit` the height of the echo less the height its delay asks for, in degrees. Only in `base`: `author_rule`, whether the clicks keep the entry rule of the author's `neighbours.py` (added after the score).
- `pairs.csv`: the pairs that may be scored.
- `windows.csv.gz`: a whale in 30 s. `speed` sideways in m/s with its `error`, `bearing` in radians (the zero is arbitrary, the lander has no compass), horizontal `range` and `depth` in metres.
- `two-landers.csv`: the same whale heard by AMAR384 and AMAR705, once with our upright of AMAR384 for those weeks and once with the one of open [#2968](https://github.com/DenisSergeevitch/whales2human/pull/2968) by @abarsegov. `place_apart` in metres after one shift and one turn for all whales.
- `other-recordings.csv`: 208 further recordings, name, size and the archive's MD5.

## From sound to tables

The programs are in `sound/`. They ran in a private folder and expect `../data/snd` (sound), `../data/clk` (clicks) and the folders `dev` and `trk`. With `PYTHONPATH=.:sound`: `fetch.py`, `clicks705.py`, `calib705.py`, `calib_period.py`, `ghost705.py` (gate 1), `tracks705.py`, `export.py`, then `final.py trk/base out.json`. Gate 2 is `gate_world.py`.

Written after the first score: `alike.py`, `only.py`, `check.py`, `deep.py`, `sound/split.py`, `sound/theirrule.py`, `sound/guide.py`, `sound/two_up.py`, `sound/theirframe.py`, `sound/lean384.py`, `sound/fetch_md5.py`. `sound/two.py` was repaired after it: it had looked for the difference of the two clocks within 20 s only, and they are 51 s apart. All others are as frozen, except that `match.py` no longer writes a side file and names the mirror, `published.py` prints plain names of the sites, and `tables.py` reads the column `author_rule`.

## The rule for the course

Noted after the score, on 25 December 2026. The course of a group is one velocity fitted to the sideways speeds of its whales in 30 s. `score.py` does it like this:

- a speed with error `e` (m/s) weighs `1/(e² + 0.49)`;
- each whale counts once, however many windows it has, and needs at least two windows with a speed;
- no movement counts as one more whale (1 is added to both places of the diagonal), which pulls the course towards zero.

This is the rule of [`formation.py`](../formation.py) by @abarsegov. We opened that program only after the score, but had read the same rule in [`rank.py`](../../rank-third-season/rank.py) by @cheack ([#2710](https://github.com/DenisSergeevitch/whales2human/pull/2710)) before the plan was written. It decides the size of the rank. `python3 check.py course` shows plain least squares instead: the rank of everyone is then -0.44 (-0.61 to -0.26) instead of -0.41, whales that never met give +0.25 instead of -0.07. Without the days marked `other` the interval of the plain rank reaches past 0 (-0.33, -0.57 to +0.07). Less strangers it stays below 0 (-0.47, -0.72 to -0.06), but not when widened (to +0.23).

## Range removed

Noted after the score, on 25 December 2026. The page takes out of every depth what a parabola in the logarithm of range explains (`without_range` in [`vertical.py`](../vertical.py)). `score.py` takes a parabola in range itself. The first output stays as it is, and `check.py` prints the page's way beside it: ours +0.23 (0.09 to 0.47) instead of +0.23 (0.08 to 0.51), the published positions of this site +0.16 (0.03 to 0.47) instead of +0.13 (-0.01 to 0.45).

## Two questions after the score

@solucas1 looked for our whales in their own tracks of the same 345 recordings ([#2725](https://github.com/DenisSergeevitch/whales2human/pull/2725)), which use no echo delay and no range ([their check, with program](https://github.com/DenisSergeevitch/whales2human/pull/3034#issuecomment-8072480449)). No new evidence, the recordings are the same.

- **Are the whales that only this program has real?** At least half are. By their count 58% of our 394 are in their tracks in bearing and height, 2% would be by chance, and 90% of the 442 that the published tables have too. On pairs of which both whales are in their tracks the rank is -0.47 (widened -0.55 to -0.36) and the depth in the same minute +0.39 (widened 0.08 to 0.83). Beyond strangers it stays open, +0.12 (widened -0.28 to 0.48).
- **The deepest whales are doubtful.** 13 of 836 have a middle depth beyond 800 m, four of them beyond 868 m, the floor at the lander. In these four the echo comes from 2.7 to 4.5 degrees higher than its delay asks for. For the middle half of all whales that is -0.7 to 0.5 degrees, and for the nine between 800 and 868 m it is +1.8 in the middle. So delay and height do not fit each other there, and such a depth can be far off. We do not know the floor under the whales; some may be right. Without the four the depth in the same minute is +0.42 (widened 0.13 to 0.80) and beyond strangers +0.11 (widened -0.25 to 0.46), without all 13 it is +0.38 (widened 0.10 to 0.68) and +0.08 (widened -0.30 to 0.38). No verdict changes. `python3 deep.py` prints this ([output](outputs/deep.txt)).

## What both programs share

The choice of recordings, sound at 1,500 m/s on straight paths, the lander at 868 m, nearly the same band for the clicks (2 to 7.6 kHz in `lander.py`, 2 to 7.5 kHz here), pairs at least 5 degrees apart, the rule that a pair repeating a quarter of its clicks within 4 ms is one whale, and the rule for the course. An error there would be in both. That straight paths make far whales look too shallow was shown by @abarsegov in [`rays.py`](../rays.py) ([output](../rays.txt), [T-1977](../../../theories/current/tide-depth.md)). The definitions of the two scores come from @abarsegov's plans and from `strangers.py`, `others.py` and `same_range.py`, read before the score, like `rank.py`. The programs that turn sound into positions (`lander.py`, `scan.py`, `heading.py`, `formation.py`, `neighbours.py`, `vertical.py`) were opened only after it. But our tracker grew out of an earlier one of ours, for which `lander.py` had been read after its own first score.

Sound: University of New Hampshire, JASCO Applied Sciences, the ADEON team and NOAA NCEI, [SADEON](../../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive). No sound is included.
