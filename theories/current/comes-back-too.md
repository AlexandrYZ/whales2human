# T-2799 · When one sperm whale comes back, its companion often comes back too

**Yes, by the rule fixed before the score, for days and for years.** Two named whales are photographed side by side off the Azores. When one of them is seen again within two weeks, the other is photographed on that same day in **33%** of cases. A whale that was there on the same first day but at least 8 km away is photographed in **13%**. After eight months or more it is still **22% against 9%**.

**So a whale seen beside another is often a lasting companion and not a passer-by.** That lasting groups live off the Azores was known. New here are the size of the forecast, its fading, and the comparison with far whales of the same day.

**It does not show that one whale follows the other.** The first day tells as much about earlier days as about later ones. That fits whales that keep together all along. There is no sound in these data.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2799](https://github.com/DenisSergeevitch/whales2human/pull/2799) · 25 December 2026 · [plan, public before the score](../../experiments/comes-back-too/plan.md) (`f9dc795d6`) · [output](../../experiments/comes-back-too/score.txt) · [checks after the score](../../experiments/comes-back-too/after.txt)

## How it was asked

A sperm whale's tail has notches of its own, so a photograph gives it a name. [Happywhale](https://doi.org/10.82144/7629ad4a) holds 6,193 such photographs from the Azores, of 2,629 whales on 1,712 dates.

- **Near:** photographed within 30 minutes and 3 km of whale A.
- **Far:** photographed on the same day at the same island group, but always 8 km or more from A.
- **The question:** on a later day on which A is seen, is the near whale seen too? Is the far one?

Season, weather, boats and the days with a camera are the same for the near and the far whale. Both had to come from the same collection of photographs.

## Result

| | 1 to 14 days later | 251 days or more later |
| --- | ---: | ---: |
| Cases (a whale A on a first day) | 196 | 419 |
| First dates | 97 | 165 |
| **Near whale seen with A again** | **33%** | **22%** |
| **Far whale seen with A again** | **13%** | **9%** |
| Difference, 97.5% range | **+21 points** (+12 to +33) | **+13 points** (+8 to +18) |
| Names exchanged within the day | +1 point, p .0002 | 0 points, p .0002 |
| Difference beyond each whale's own rate | +20 (+10 to +34) | +13 (+6 to +18) |
| Only when A is 8 km or more from its first place | +19 (+10 to +33) | +14 (+9 to +19) |
| Verdict of the plan | **YES** | **YES** |

Near is 2.6 and 2.4 times far. The plan asked for twice in the estimate. The range also allows a little less than twice.

A second program, written from the plan's text, gives the same counts and shares ([output](../../experiments/comes-back-too/check.txt)).

### How it fades

| Days later | First dates | Near | Far | Difference, 95% range |
| --- | ---: | ---: | ---: | ---: |
| 1 | 35 | 29% | 16% | +13 (−2 to +39) |
| 2 to 3 | 50 | 27% | 8% | +20 (+9 to +32) |
| 4 to 7 | 47 | 34% | 13% | +21 (+9 to +40) |
| 8 to 14 | 54 | 31% | 12% | +19 (+7 to +32) |
| 15 to 60 | 77 | 15% | 10% | +5 (0 to +11) |
| 61 to 250 | 35 | 7% | 1% | +6 (−1 to +15) |
| 251 to 800 | 134 | 26% | 12% | +14 (+7 to +20) |
| 801 to 1,600 | 127 | 22% | 11% | +11 (+6 to +17) |
| more than 1,600 | 143 | 17% | 7% | +10 (+6 to +14) |

No fading is seen within two weeks. Over years the share sinks slowly. The dip between two weeks and eight months rests on few dates, and the mirror in time has a smaller one (23% and 25%), so we make nothing of it.

## What else could explain it

| Other explanation | What we see |
| --- | --- |
| Both are simply still in the area | The far whale would come back as often. It does not |
| Each whale has its own place and boats go there | The link stays when A is seen 8 km or more away. In made-up seas of this kind the plan's rule never said yes in 400 runs |
| Some whales are photographed often | The link stays beyond each whale's own rate |
| One whale has two names in two collections | Both whales share a collection. With all collections mixed: +21 and +15 points |
| The meeting began the company | Earlier days give nearly the same: +16 points for days, +12 for years |
| **They keep together because they like the same moving food** | **Not excluded** |
| **Someone who has just found A looks harder for its known companion** | **Not excluded.** It would raise the near share in every row |

## The far whale is no stranger either

This was seen only after the score. Years later a far whale is photographed with A on 9% of A's days. For whales named at the same islands within 30 days of the first day, but not on that day, it is **0.9%**. (These were not matched for how often they are photographed.) So being there on the same day already says much, even at 8 km. A group may spread that wide or cross that distance within a day. Hence our difference between near and far is probably smaller than the one between companions and true strangers.

This also bears on far whales photographed within one hour of A. They return with it in 17% and 19% of cases, and near is then not clearly above far: +19 points (just below 0 to +39) and +7 (−4 to +18), on 22 and 30 dates. With the planned stricter rule, far too wide for one moving group, the difference is clear: +23 (+8 to +38) and +16 (+9 to +24).

## Does it hang on a few whales?

Chosen after the score, near minus far with 95% ranges:

| Left | Days | Years |
| --- | ---: | ---: |
| Without the three families with most cases | +25 (+13 to +39) | +12 (+6 to +19) |
| Only whales A seen on fewer than 20 dates | +24 (+10 to +38) | +12 (+5 to +18) |
| First days up to 2013 | +20 (+8 to +32) | +9 (+4 to +13) |
| First days from 2014 | +22 (+7 to +41) | +17 (+10 to +24) |
| Photographs of Lisa Steiner | +14 (+2 to +28) | +13 (+4 to +23) |
| Photographs numbered DBUAC | +23 (+12 to +35) | +11 (+8 to +16) |
| A seen later by another collection than on the first day | +13 (+3 to +32) | +12 (+8 to +16) |

It does not. A "family" here is all whales linked by standing near each other on two dates or more. In 21 of 41 families near is above far for days, in 6 below, in 14 equal. For years 43, 16 and 55.

## As a forecast

For every later day with named photographs we forecast whether B is seen, from the days gone by, the number of other whales named that day and B's number of dates so far. Then we add whether A is seen. Each later year was forecast from the other years. This is the score of [#2544](https://github.com/DenisSergeevitch/whales2human/pull/2544): the part of the squared error that goes.

| | 1 to 14 days | 251 days or more |
| --- | ---: | ---: |
| A was near on the first day | **14%** (10 to 18) | **2.4%** (0.5 to 4.0) |
| A was far | 2.8% (0.9 to 4.3) | 0.6% (0.1 to 1.0) |

In #2544 the last dive move of a companion took off about 1% within ten minutes. So over days a companion's *presence* tells far more than its last *move* did there. The two are different questions on different whales, and here A is seen on the same day that is forecast, not before.

## Limits

- **Three whales in four were seen on one date only** and tell nothing here.
- "Not seen" means not photographed, not named or not sent in. The true shares are higher than 33% and 22%. We tried to measure by how much, from whales photographed twice on one day (11%, 28 dates). That failed, since people mostly send one picture of a whale per day.
- A first look at the table before the plan had shown that near pairs repeat a little more often than far ones. The plan says so.
- The range takes weeks and families as units. The same whales and groups come back in many cases.
- With such rare photographs, a plain YES for days came in only 12% of made-up seas with constant company. So the plan expected days to stay open. Real companions are photographed together more often than our made-up ones.
- Sex is known for few whales, so nothing is said about males.

## What to keep

- **A listener's neighbour is often no random whale.** A shared move of two whales near each other can come from years of shared habits. Compare a pair with itself at another time, not with strangers.
- **Whales 8 km apart on one day are not independent of each other.** Do not use them as strangers.
- **Next:** the same rule on named whales elsewhere, with a list of all trips and with matching done blind to who was beside whom.

## Credit

Photographs and names: Lisa Steiner, the collection DBUAC (by its letters the University of the Azores, our reading), João Quaresma, Inês Filipa Gonçalves, Ines Clara and the other contributors of [Happywhale](https://happywhale.com), Ted Cheeseman (2026), [Sperm whale in North Atlantic Ocean](https://doi.org/10.82144/7629ad4a), version 1.5.0, OBIS-SEAMAP, read through GBIF, CC BY-NC 4.0. We publish counts only. Lasting groups off the Azores: [Antunes 2009](https://research-repository.st-andrews.ac.uk/handle/10023/827), [van der Linde and Eriksson 2020](https://doi.org/10.1111/mms.12617). Length of stay: [2022 study of Macaronesia](https://doi.org/10.3389/fmars.2022.1021635).
