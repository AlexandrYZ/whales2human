# T-2754 · Singing fin whales: no shared shift of 0.3 s, and a small link that no reaction explains

**The planned test is undecided.** Male fin whales sing one low note about every 15 to 35 seconds, for hours. We asked whether a listener sings his next note earlier or later when a neighbour's note reaches him. His next note moved by up to 0.12 s, depending on where in his interval the other note fell. That is more than chance (p = .001) but less than the 0.15 s our plan asks for a yes.

**We do not read it as a reaction.** Checks made after the score speak against it. The link is almost as strong with time turned round (0.10 s). Between singers 12 to 40 km apart it is stronger at the moment the other whale *sings* (0.19 s) than when the note *arrives* 8 to 27 s later (0.11 s). Nobody can react to a note he has not heard yet. Notes lost by the automatic finder explain part of it. We do not know the rest.

**What can be said.** If all singers shifted each next note by up to 0.3 s, about 1 to 2% of an interval, we would have seen a stronger link in 99% of made-up worlds (shifts planted in the direction we saw). A smaller shift, or one that differs from whale to whale, stays possible.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2754](https://github.com/DenisSergeevitch/whales2human/pull/2754) · 24 December 2026 · new track · [plan, public before the score](../../experiments/fin-duet/plan.md) · [score](../../experiments/fin-duet/score.txt) · nobody has listened to the sounds, and no second person has checked this

## The planned test

US Navy recorders on the sea floor off Kauai place each note, so we know who sang, where, and when the note reached the other singer. The table is by Guazzo (2025), [doi:10.82144/bc1e1512](https://doi.org/10.82144/bc1e1512), described by [Helble and others (2025)](https://doi.org/10.3389/fmars.2025.1642598). They write that whales singing at the same time "did not seem to alter their song pattern based on the other's notes". Our result fits that.

For each interval we compare its length with the singer's usual one, and ask whether the difference depends on where in the interval the neighbour's note arrived. The "pull" is the largest shift, in seconds. For chance, each singer's track is moved in time by its own random amount, 999 times.

| | Seen | Needed for yes | Needed for no |
| --- | ---: | ---: | ---: |
| Pull | 0.124 s | 0.15 or more | |
| p of the pull | .001 | .01 or less | above .01 |
| Upper bound of the pull | 0.176 s | | below 0.20 |
| p without the day that carries most (28 January 2023; pull 0.108 s) | .003 | .05 or less | |
| p of the second look, pair by pair | .001 | | above .05 |

With the link cut the pull is 0.035 s in the middle world and 0.091 s at the 99% point. The fourth condition for a yes, against lost notes, was not run by the program because the pull was too small. It would have failed: worlds with twice the measured loss pull as hard in 21% of cases.

**How much data.** 9,803 intervals from 133 of 313 singers, in 104 pairs on 46 days. That is about one in eight of the usable intervals. With the link cut about 10,170 were due. Twelve of the 116 pairs that overlap gave no usable interval.

The mean shift by sixth of the interval was -0.07, -0.14, -0.08, +0.10, +0.07 and +0.15 s. A note heard early goes with a slightly shorter interval, one heard late with a slightly longer one.

**Second look.** In the 2 to 14 s after an arrival, the notes of single pairs fall less evenly than chance (1,428 against 1,061, p = .001). Over all pairs, 1,999 notes came 4 to 6 s after an arrival where 2,247 were due. One whale counted as two, or notes lost by the finder, can do this as well as whales in step, and we did not test it further.

### Planned rows that do not decide

| Row | Intervals | Pull | p |
| --- | ---: | ---: | ---: |
| Singers 3 to 6 km apart | 3,483 | 0.152 s | .015 |
| 6 to 12 km | 1,370 | 0.188 s | .10 |
| 12 to 40 km | 4,956 | 0.109 s | .05 |
| Note arrives one interval later | 9,605 | 0.029 s | .74 |
| Note arrived one interval earlier | 10,065 | 0.029 s | .60 |
| Season 2017-2018 | 2,610 | 0.194 s | .01 |
| 2018-2019 | 216 | 0.223 s | .61 |
| 2019-2020 | 1,374 | 0.103 s | .36 |
| 2020-2021 | 411 | 0.069 s | .82 |
| 2021-2022 | 3,281 | 0.168 s | .005 |
| 2022-2023 | 1,911 | 0.239 s | .035 |

Every row reads "undecided" under the rule. The two mirror rows, with notes one interval too late or too early, show nothing. On their own they would have favoured a reaction.

## Attempts to break it, chosen after the score

**1. Time turned round.** A reaction runs forward only. Lost notes have no direction: a note is lost if it is close to another, before or after. We [wrote down the reading](https://github.com/NikitaZhidkov/whales2human/commits/research/fin-duet/experiments/fin-duet/after.py) before looking at the real backward value.

| | Forward | Backward | Difference | Worlds with a forward pull as large as the real one |
| --- | ---: | ---: | ---: | ---: |
| **Real tracks** | **0.124 s** | **0.097 s** | **+0.026 s** | |
| Made up, no link | 0.038 | 0.040 | 0.00 | 0.3% |
| Notes lost as measured | 0.055 | 0.054 | 0.00 | 1.8% |
| Twice that loss | 0.092 | 0.093 | 0.00 | 21% |
| 3 times | 0.142 | 0.137 | 0.00 | 60% |
| Reaction up to 0.2 s | 0.123 | 0.046 | +0.08 | 50% |
| Reaction up to 0.3 s | 0.186 | 0.056 | +0.13 | 99% |

By that reading this check alone is open. The difference is no larger than lost notes give (26% of worlds with the measured loss reach it), and only 8% of worlds with a reaction up to 0.2 s give one as small.

**2. Another travel time for the sound.** We gave the sound 12 different travel times, in three groups of distance. Close singers show about the same pull whatever the travel time, because it is only a few seconds. Far ones tell more:

| Singers 12 to 40 km apart | Pull when the other sings | Pull when it arrives |
| --- | ---: | ---: |
| **Real tracks** | **0.186 s** | **0.109 s** |
| Notes lost as measured | 0.059 | 0.062 |
| Twice that loss | 0.091 | 0.082 |
| 3 times | 0.119 | 0.115 |
| Reaction up to 0.2 s | 0.051 | 0.126 |

None of 200 worlds with a reaction reaches 0.186 s at the moment of singing. Worlds with the measured loss do not reach it either, and 2% with twice that loss do. So something links the two songs before the sound can arrive. Notes that meet at a recorder between the whales are a likely but unproven reason. We picked this cell among 36 after seeing them all, so its size is flattered.

**3. Who carries it.** Without any one pair the pull stays between 0.108 and 0.132 s, and without any one singer at 0.108 s or more. Without the five pairs that carry most it is 0.083 s. Of 69 pairs with 30 intervals or more, 51 lean the way of the others. So the link is broad and not the work of one odd pair.

**4. A second program**, written from the text of the plan, gives the same 9,803 intervals and the same pull.

## Limits

- The finder is automatic. The open table lacks track numbers and note types, so we rebuilt the tracks: 313 of the 331 published.
- Our model of lost notes is simple. The true pattern of loss between two singers is unknown, and that is the main gap.
- Slower answers were not tested: a change of pattern, a pause, or falling silent when another comes near.
- This is another species. It says nothing direct about sperm whales.

**What would settle it:** the sound itself, or the finder's list of notes at each single recorder, for the far pairs. Then one can see which notes were missed because two met. Another cut-off on this table would not help.

## Replay

Python 3.11 or later with numpy. About 25 minutes in all, no manual steps. `fetch` reads the table through OBIS. Its checksum is in [inputs.sha256](../../experiments/fin-duet/inputs.sha256).

```sh
cd experiments/fin-duet
python3 -I duet.py fetch fin.csv
python3 -I duet.py counts fin.csv
python3 -I duet.py score fin.csv        # score.txt
python3 -I check.py fin.csv             # second program
python3 -I after.py real fin.csv        # after.txt, chosen after the score
python3 -I pairs.py fin.csv             # pairs.txt, chosen after the score
```
