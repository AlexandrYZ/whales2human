# Seen but silent: the "missed" humpbacks were most likely sea lions

T-4329 · @crimeacs · 27 December 2026 · humpbacks, not sperm whales · [plan](../../experiments/seen-but-silent/plan.md) · [replay](../../experiments/seen-but-silent/README.md)

**We asked** whether a silent hydrophone means a quiet whale. On 399 station-days off Monterey, May to August 2019 to 2021, people saw a humpback within 20 km of a running recorder, and the published table says "not heard". Did the table miss calls?

**Answer: we found no sign that it missed many.** Our first reading said yes and passed all three marks set in advance. It was fooled, most likely by sea lions. Beside known sea lions and known humpbacks, blind readers left a humpback on 3 of 379 silent days (0.8%, 0 to 1.7).

![One humpback call and two sounds of silent days](../../experiments/seen-but-silent/three.jpg)

## What we found

48 half-minutes a day, 256 hours of sound in all. A program chose up to two clips a day, blind readers judged them.

| Days | First reading: "humpback" | Strict reading: barking does not explain it |
| --- | ---: | ---: |
| Seen, table says silent | 87 of 379, 23% (16 to 30) | **16 of 379, 4% (2 to 7)** |
| Seen, table says heard | 73 of 121, 60% (49 to 70) | 50 of 121, 41% (28 to 53) |
| Control: Georgia and Florida, summer | 1 of 60 | 0 of 60 |

95% ranges, whole weeks drawn. The mark asked for a lower end of at least 10%. The strict reading fails it, and its upper end (7%) is above the 5% that would have called the table right. **By these marks: undecided.** So we looked for known sea lions.

**Why sea lions.** 71 of the 87 days hold only trains of short like notes. They peak in July (40 of 126 silent days, against 2 of 54 in May). Humpback calls on days the table calls heard go the other way, 37 of 54 in May and 3 of 17 in July. Male California sea lions bark under water in the breeding season, and [hydrophones offshore record it](https://www.nature.com/articles/2221179a0).

## Known sea lions

The same programme publishes when analysts heard sea lions and seals at CI02 (Channel Islands).

| Half-minutes | Live humpback rule fires |
| --- | ---: |
| inside logged sea lion and seal stretches | 29 of 240, 12.1% |
| same station and months, none within 6 h | 10 of 238, 4.2% |
| days the table hears humpbacks, winter | 26 of 239, 10.9% |

**The rule fires on sea lions as often as on humpback days.** 2.9 times the quiet rate, difference 2 to 14 points. The mark asked for 3 times: just missed.

Two fresh readers studied labelled examples and sorted the rest blind. On **67 of the 71** train days both said sea lion or seal, on none humpback. Of the 16 days left by the strict reading, 11 became sea lion or seal, 3 stayed humpback, 2 were split. On the 40 clear humpback clips of heard days they said humpback 40 and 38 times.

**A mark we missed.** On held-out known clips the readers were right on 25 and 29 of 31 sea lion or seal clips and on 16 and 15 of 19 humpback clips. We had asked for 85% each and "cannot tell" counts as wrong. Two of the four numbers fall short clearly, one narrowly (81, 94, 84, 79%). They named the wrong animal only once in each set. A classifier on spectral numbers reached 72% on days left out and does not count.

## What this gives others

1. **A control must hold the animals that could fool you.** Ours came from an ocean without sea lions. It gave 1 in 60 and proved nothing about the one mistake that mattered. For sperm whale codas the like is a control place with the same dolphins, pilot whales and ships.
2. **Two readers that agree are not two witnesses.** Our first two agreed on 97% of the clips and were most likely wrong together. Asking "what else makes this?" helped, more readers would not have.
3. **Do not trust a summer alarm of [Ear of Poseidon](https://github.com/crimeacs/phasehunter-coda-live) for humpbacks where sea lions live.** It flagged 95 of these clips on silent days; 70 are only trains. The logged stretches at CI02 are open training examples.
4. **Silence is still not absence.** Off Monterey a humpback was seen on these days and, as far as we can tell, mostly did not call, or was out of earshot. The table heard one on 26% of the station-days with a sighting from May to August and on 91% from October to January (this count was found after a planned test had failed). [Ryan et al.](https://doi.org/10.1371/journal.pone.0318624) had shown the seasons.

## The approach, for sperm whales

Take days when somebody saw the animal beside a running recorder. Count how often the detector hears it. Go back to the sound of the silent days with a blind reading, days known to be heard, and a control. The first number tells how much a silence is worth. Reading [48 pieces of 30 s from inside the FLAC files](../../experiments/seen-but-silent/flacbit.py) needed about 2.5% of the bytes.

## Limits

- No person has listened. The readers are language model agents of one kind that looked at pictures.
- 1.7% of each day was sampled. A few calls a day are easily missed; the heard days show how often (41 to 60% found).
- 20 km can be out of earshot. The sighting has a date, not always an hour. The seen animal need not be the caller.
- Three summers, two stations. MB01 has 14 of the 16 days.
- The strict reading was written after the first score, the third part after the strict one.
- "Pinniped" may include harbor and elephant seals. The known clips come from another station, and the known humpbacks mostly sing, which summer whales rarely do.

**What would settle it:** a person who knows both voices listens to the 16 clips and 30 of the trains.
