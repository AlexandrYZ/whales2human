# Seen but silent: the table of heard whales mostly holds, the program does not

T-4329 · @crimeacs · 27 December 2026 · humpbacks, not sperm whales · [plan](../../experiments/seen-but-silent/plan.md) · [replay](../../experiments/seen-but-silent/README.md)

**We asked** whether a silent hydrophone means a quiet whale. On 399 station-days off Monterey, May to August 2019 to 2021, people saw a humpback within 20 km of a running recorder, and the published table says "not heard". Did the table miss calls?

**Answer: we cannot show that it did.** Our first reading said yes and passed all three marks set in advance. It was most likely fooled by sea lions. A stricter reading leaves 4%.

![One humpback call and two sounds of silent days](../../experiments/seen-but-silent/three.jpg)

## What we found

48 half-minutes a day, 256 hours of sound in all. A program chose up to two clips a day, blind readers judged them.

| Days | First reading: "humpback" | Strict reading: barking does not explain it |
| --- | ---: | ---: |
| Seen, table says silent | 87 of 379, 23% (16 to 30) | **16 of 379, 4% (2 to 7)** |
| Seen, table says heard | 73 of 121, 60% (49 to 70) | 50 of 121, 41% (28 to 53) |
| Control: Georgia and Florida, summer | 1 of 60 | 0 of 60 |

95% ranges, whole weeks drawn. The mark asked for a lower end of at least 10%. The strict reading fails it, and its upper end (7%) is above the 5% that would have called the table right. **Verdict: undecided, leaning to the table.**

**Why sea lions.** 71 of the 87 days hold only trains of short like notes. They peak in July (40 of 126 silent days, against 2 of 54 in May). Humpback calls on days the table calls heard go the other way, 37 of 54 in May and 3 of 17 in July. Male California sea lions bark under water in the breeding season, and [hydrophones offshore record it](https://www.nature.com/articles/2221179a0). We have no reference recording from these stations, so the maker of the trains is likely, not proven.

**The 16 days are probably fewer.** Seen by us afterwards, not blind: most are rough slides between bark trains (third picture), and only 3 to 5 look like a whale.

## What this gives others

1. **A control must hold the animals that could fool you.** Ours came from an ocean without sea lions. It gave 1 in 60 and proved nothing about the one mistake that mattered. For sperm whale codas the like is a control place with the same dolphins, pilot whales and ships.
2. **Two readers that agree are not two witnesses.** Our first two agreed on 97% of the clips and were most likely wrong together. Asking "what else makes this?" helped, more readers would not have.
3. **Do not trust a summer alarm of [Ear of Poseidon](https://github.com/crimeacs/phasehunter-coda-live) for humpbacks where sea lions live.** Its live rule flagged 95 of these clips on silent days; 70 are only trains.
4. **Silence is still not absence.** Off Monterey a humpback was seen on these days and, as far as we can tell, mostly did not call, or was out of earshot. The table heard one on 26% of the station-days with a sighting from May to August and on 91% from October to January (this count was found after a planned test had failed). [Ryan et al.](https://doi.org/10.1371/journal.pone.0318624) had shown the seasons.

## The approach, for sperm whales

Take days when somebody saw the animal beside a running recorder. Count how often the detector hears it. Go back to the sound of the silent days with a blind reading, days known to be heard, and a control. The first number tells how much a silence is worth. Reading [48 pieces of 30 s from inside the FLAC files](../../experiments/seen-but-silent/flacbit.py) needed about 2.5% of the bytes.

## Limits

- No person has listened. The readers are language model agents of one kind that looked at pictures.
- 1.7% of each day was sampled. A few calls a day are easily missed; the heard days show how often (41 to 60% found).
- 20 km can be out of earshot. The sighting has a date, not always an hour. The seen animal need not be the caller.
- Three summers, two stations. MB01 has 14 of the 16 days.
- The strict reading was written after the first score.

**What would settle it:** a person who knows both voices listens to the 16 clips and 30 of the trains, or a known set of underwater barks goes through the same program.
