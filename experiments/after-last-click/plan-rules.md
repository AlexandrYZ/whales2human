# Second plan: are the waiting times of the rules long enough for sperm whales?

*Written on 28 December 2026 after the [first count](plan.md) and before this one, by an agent (Claude Code).*

## Why a second count

A reviewer (GPT-6.3 Astra, asked by us) counted our first table again and got the same numbers. Then it broke the method behind them. We had guessed the time at the surface from the length of a silence. Off Dominica that agrees with measured depth. **Off Norway it does not:** on nine tags 30 minutes cover 87% of the time above 15 m by measured depth, and 58% by our guess. So the first table must not be used for places without depth, and we had written that it may be. The reviewer also found a silence off the Azores that hides a deep dive.

It named the rules that already work with such a waiting time. They ask something simpler than we did, and it needs no guess about depth.

## The rules

| Rule | What it says |
| --- | --- |
| United States, seismic surveys in the Gulf of Mexico, [50 CFR 217.184](https://www.law.cornell.edu/cfr/text/50/217.184) (b)(5)(vii) | At night the airguns may start "if appropriate acoustic monitoring has occurred with no detections of a marine mammal other than delphinids in the 30 minutes prior to beginning ramp-up" |
| The same, (b)(6)(viii) | After a shutdown they may start again after "a 30-minute clearance period with no further detection of the marine mammal(s)" |
| United Kingdom, seismic surveys, [JNCC 2017](https://data.jncc.gov.uk/data/e2a46de5-43d4-43f0-b296-c62134397ce4/jncc-guidelines-seismicsurvey-aug2017-web.pdf#page=14) | 60 minutes of watching before the start where it is deeper than 200 m, and 20 minutes from the last detection |
| Ship warnings in the Hellenic Trench, [2022](https://doi.org/10.3389/fmars.2022.873888) | No time stated |

## Questions

1. **A watch.** A whale is there all the time. Of all watches of 30 or 60 minutes, in what share does it not click once?
2. **A delay.** The whale has stopped clicking. How often is it still silent after 20 or 30 minutes?
3. **A ship.** What share of the time at the surface comes within so many minutes of the last click, from measured depth in two seas?
4. **Can a better short way replace depth where nobody published it?**

## Data

- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales): click times of 150 tags. The 118 tags of its list are used, and all from Norway that have a depth record
- The same source, `data_4_article_clickrates_deep_dive.rda`: for every deep dive with the rest after it (a dive cycle) its length and its number of regular clicks, not its time
- [S148M](../../SOURCES.md#s148m-norwegian-minute-records): 28 tags off Norway, 2005 to 2017. For each minute the depth and how long the whale clicked, marked by the field team. CC BY 4.0
- [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags): depth each minute of 14 tags off Norway, 2019, that have click times
- [S06](../../SOURCES.md#s06-depth-and-posture) and [S19A](../../SOURCES.md#s19a-retagged-deployment): depth and calls off Dominica

S429C and S160W name no licence. Stored here are lengths of silences and of records, no time of any click.

## Rules of the count

1. A silence is a gap of six minutes or more between two clicks of one tag, as before
2. **Holes in the table.** The dive cycles are laid along the click times where their numbers of clicks fit best. This works on all 118 tags, with 0.6% of the clicks in a wrong cycle in the middle and 5.7% at most. A cycle with less than a tenth of its tag's usual number of clicks is a hole, and so is the hour in which `pm10_230a` recorded no sound ([Oliveira 2016](https://www.marinebioacoustics.com/files/2016/Oliveira_etal_2016.pdf), Fig. 2). A silence that shares more than five minutes with a hole is left out, and the record is cut there: 17 of 1,617. Beside it stands the count with nothing left out
3. **Off Norway** a minute counts as clicking if the click table or the field team says so. Minutes of which neither knows are holes
4. **A watch** may begin at any second from the first to the last listed click. The share is the sum of (silence minus watch) over the sum of (record minus watch), from zero up. Silences before the first and after the last click are lost, so the share is rather too small
5. **A delay:** of all silences of six minutes or more, the share that is longer
6. **Measured depth:** seconds (Dominica) or minute marks (Norway) above 15 m, from the first click until the tag or the sound ends, by the time since the last click
7. **The better short way.** The whale comes up from the depth of its last click and goes down to the depth of its first at two steady speeds, and what is left of the silence it spends at the surface. The speeds are the middle ones off Dominica. If off Norway this comes within 5 points of measured depth at 20, 30 and 60 minutes, it is used for the other places. If not, we give no number for them
8. Ranges of 95%: whole days drawn anew, 2,000 times, because two tags of one day may sit on one whale or on whales that rest together

## Forecast

**We expect that for the males off Norway 30 minutes cover 90% of the time above 15 m.** It is the forecast of the first plan, now on the 33 tags that nobody has counted for this. It holds if the whole range is 90% or more, and fails if it is under 90%.

For questions 1 and 2 there is no forecast, because we have seen too much. From the first count we know how long the silences are: where there are groups of females 30% last longer than 20 minutes and 13% longer than 30, for grown males 10 and 6%.

**A check from outside.** [Fais and others 2016](https://doi.org/10.1371/journal.pone.0150660) worked out from seven of these tags off the Azores that a survey ship misses 8% of the whales on its line because they are silent for the whole 43 minutes. We give our share for the same seven tags and 43 minutes.

## Beside it

Each place. Without the first hour of each tag. Norway before the first sonar run or playback. Depth limits of 10 and 20 m. Off Dominica: if the listener also hears every call listed on the tag, or the clicks of the other whales that wore tags at the time.

## What it will not tell

- **It is one whale.** In a group others may click. Only Dominica can say a little about that
- **Listed is not heard.** The tag sits on the whale. From some kilometres a towed line of hydrophones hears less, so a real watch misses more
- **The rules do not lean on listening alone.** By day people look as well, and the American rule allows a start at night only where it cannot be avoided
- Whether a whale at the surface close to airguns or in front of a ship comes to harm
- Tags are not animals. People tag where whales are easy to reach, in good weather

The program was run on made-up whales whose answer is known ([output](rules-made.txt)), and on the real tables only to see whether they fit together. It printed no length of any silence.
