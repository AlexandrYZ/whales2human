# T-2828 · Humpbacks do not come back with a companion after years, killer whales do: what the sperm whale number is worth

**Over years the scale holds, by the rule fixed before the score.** Two animals are photographed near each other on one day. When one of them is seen again eight months or more later, how often is the other one there that day, compared with an animal that was 8 km or more away on the first day?

| Seen again after 251 days or more | Near on the first day | Far on the first day | Difference |
| --- | ---: | ---: | ---: |
| Killer whales, North Pacific | 45% | 15% | **+31 points** |
| Sperm whales, Azores ([#2799](https://github.com/DenisSergeevitch/whales2human/pull/2799)) | 22% | 9% | **+13 points** |
| Humpback whales, north Iceland | 3.7% | 3.3% | **+0.4 points** |

**So boats that go back to the same place do not by themselves make a number like the sperm whales'.** Iceland's boats go back to the same two fjords year after year, and the humpback number is close to zero.

**Within two weeks the question stays open.** Humpbacks come out lower than sperm whales, +5 against +21 points, but not by the margin we had asked for. And humpbacks photographed *close* together do turn up on the same day again for some three days. We saw that only after the score.

@NikitaZhidkov with Claude Code (Opus 5.6) · [#2828](https://github.com/DenisSergeevitch/whales2human/pull/2828) · 25 December 2026 · [plan, public before the score](../../experiments/two-yardsticks/plan.md) (`877d3f004`) · [output](../../experiments/two-yardsticks/score.txt) · [checks after the score](../../experiments/two-yardsticks/after.txt)

## Why we asked

#2799 found that a sperm whale once photographed beside another is there again on 33% of that whale's later days within two weeks, and on 22% after eight months or more. A far whale of the same first day is there on 13% and 9%. A doubter can say: whale-watching boats return to the same corner of the sea, so whales of one corner return together by themselves.

Two species with known company can test that. **Killer whales** often stay in one family for life. **Humpbacks** on feeding grounds mostly keep short company, though some females meet again for up to six summers ([Ramp and others 2010](https://doi.org/10.1007/s00265-010-0970-8)). If the rule measures company, killer whales come out high and humpbacks low. If it measures boats, humpbacks come out as high as sperm whales.

## The test

- **Same program as #2799**, copied byte for byte. **Near:** photographed within 30 minutes and 3 km of animal A. **Far:** same area and day, always 8 km or more from A.
- **New tables:** 11,200 photographs of 2,056 named humpbacks and 4,374 of 754 named killer whales, from [Happywhale](https://happywhale.com).
- **The scale:** near minus far, in points. On made-up animals the *ratio* near to far did not read alike in the three tables, points did for sperm whales and humpbacks.
- **"The scale holds"** needed a YES for killer whales and humpbacks below three quarters of the sperm whale number, with the whole range. In made-up seas where all three species had the *same* company this never came in 240 readings. Where humpbacks had looser company it came in 28 to 40 of 40 runs.

## Result

Shares are of the later days on which A is seen. "There" means photographed anywhere in the table that day, not side by side.

| | Killer whales | Sperm whales | Humpbacks |
| --- | ---: | ---: | ---: |
| **1 to 14 days later:** cases, first dates | 183, 58 | 196, 97 | 596, 199 |
| Near, far | 56%, 18% | 33%, 13% | 27%, 22% |
| Difference (97.5% range) | +38 (+26 to +57) | +21 (+12 to +33) | +5 (−2 to +12) |
| Only when A is 8 km or more from its first place | +43 (+30 to +61) | +19 (+10 to +33) | −1 (−9 to +9) |
| Verdict of the rule | YES | YES | **NO** |
| **251 days or more later:** cases, first dates | 278, 65 | 419, 165 | 457, 170 |
| Near, far | 45%, 15% | 22%, 9% | 3.7%, 3.3% |
| Difference (97.5% range) | +31 (+20 to +40) | +13 (+8 to +18) | +0.4 (−1.1 to +2.2) |
| Only when A is 8 km or more from its first place | +30 (+19 to +39) | +14 (+9 to +19) | 0 (−3 to +2) |
| Verdict of the rule | YES | YES | UNDECIDED |

NO means that near is less than twice far with the whole range. It does not mean that there is no link at all.

| Humpbacks less sperm whales, points | 1 to 14 days | 251 days or more |
| --- | ---: | ---: |
| Difference (97.5% range) | −15 (−29 to −3) | −13 (−18 to −7) |
| Less three quarters of the sperm whale number: must lie below zero | −21 to **+0.5** | −14 to −5 |
| **Reading of the plan** | **OPEN** | **THE SCALE HOLDS** |

We had guessed 25% and 17% for humpbacks within days and 8% and 6% over years, 50% and 15% and then 40% and 10% for killer whales. The order is right. Humpbacks came back together over years only half as often as guessed.

**Looking back in time** gives nearly the same: earlier days within two weeks +34 points for killer whales, +16 for sperm whales and +8 (+3 to +13) for humpbacks. Over years +25, +12 and +0.6. So a weak link in humpbacks within days is likely.

**It does not hang on one part of the data.** Without the month, the family or the animal that carries most, humpbacks stay between +4 and +7 points within days and at or below +1 over years. Killer whales stay at +28 or more, also without south-east Alaska.

## Could something else make this?

| Doubt | What we see |
| --- | --- |
| Humpbacks simply do not come back, so nothing could show | Only animals that were themselves seen again, 285 cases: near 7.5%, far 6.6% (+1, −2 to +5). Sperm whales: 28% and 18% |
| Humpbacks are photographed too rarely | In made-up seas with steady groups, in the real Icelandic days and name counts, the rule said YES for years in 40 of 40 runs |
| The humpback table covers fewer years | From 251 to 800 days only: humpbacks +0.7, sperm whales +14 |
| Near is too wide for humpbacks | Over years also nothing at 10 minutes and 500 m: +1 (−2 to +4). **Within days it matters, see below** |
| Sperm whale pairs came from one collection of photographs, humpback pairs could not be sorted so | Without that rule for sperm whales, the years reading is the same (−14 to −7). **The days reading would just pass (−21 to −1). We keep OPEN** |
| Killer whales: one photograph names a whole group | Without pairs of the very same minute and place +33 and +28 points |
| Killer whales: fish eaters and seal hunters do not mix, so far animals may belong to another kind | **Not excluded.** With far animals only 8 to 30 km away +29 and +21 |

**A stricter look at the place.** We took the spot where A was seen later, and B's share on other days on which somebody was photographed within 3 km of that spot, but A was not. What is left beyond that (95% ranges):

| | 1 to 14 days | 251 days or more |
| --- | ---: | ---: |
| Killer whales | +49 (+24 to +110), 21 dates | +35 (+26 to +45) |
| Sperm whales | **+8 (−6 to +24)**, 54 dates | +14 (+10 to +19) |
| Humpbacks | +1 (−5 to +10) | +1 (−1 to +3) |

**So for sperm whales the yes over years stands this look, the one within two weeks is not clear in it.** This row was planned, but would have had a vote only if humpbacks had come out high. Its error rate is not known, and it is not part of #2799.

## Humpbacks close together: company for a few days?

**Chosen after the score, so only a lead.** Three kilometres is wide for humpbacks. Ramp and others counted two as together only within two body lengths. Taking as near only those photographed within 10 minutes and 500 m:

| Days later | First dates | Near | Far | Difference (95% range) |
| --- | ---: | ---: | ---: | ---: |
| 1 | 47 | 44% | 22% | +23 (+3 to +42) |
| 2 to 3 | 52 | 39% | 13% | +26 (+9 to +41) |
| 4 to 7 | 61 | 18% | 17% | 0 (−10 to +10) |
| 8 to 14 | 66 | 13% | 7% | +6 (−2 to +15) |
| 251 to 800 | 73 | 4.5% | 3.5% | +1 (−2 to +5) |

This looks like company that lasts some days and is gone after a week. In Ramp's whales company also fell fastest in the first ten days. **But the place is not excluded:** with A 8 km or more away +9 points are left (−5 to +23), and in the stricter look +6 (−8 to +20). Mothers with calves may be among them, the table does not say.

## Limits

- **One humpback ground.** 590 of 596 and 450 of 457 cases lie off north Iceland, most since 2022. This is no verdict on humpbacks elsewhere.
- **It removes one doubt, not all.** Humpbacks show that boats and shared feeding grounds need not make such a number. They cannot show that sperm whales do not share a liking for the same moving food.
- **We do not say that killer whales keep closer company than sperm whales.** They came out higher, but in made-up seas with equal company they did so too in half to nine tenths of the runs, because whole groups are photographed.
- **The killer whale YES within days is weak alone.** Where each made-up animal kept to its own corner, it came falsely in 9 of 90 runs. Over years in 1 of 90.
- "Not there" means not photographed, not named or not sent in. Half of the humpbacks and a third of the killer whales were seen on one date only and tell nothing.
- One agent wrote plan and programs. A [second count](../../experiments/two-yardsticks/check.txt) without the first program gives the same cases and shares, by the same agent. No person has checked it.

## What to keep

- **#2799 over years has passed a test that could have broken it.** Its two-week number still needs a table with every trip on record.
- **Compare species in points, and try the scale on made-up animals first.** The ratio looked natural and misled.
- **Next:** humpbacks by the closer "near", planned beforehand, on another feeding ground.

*For later: #2799 and this page should link to each other.*

## Credit

Photographs and names: the contributors of [Happywhale](https://happywhale.com) and Ted Cheeseman (2026), [Humpback whale in Arctic Ocean](https://doi.org/10.82144/59b35120), [Killer whale in North Pacific Ocean](https://doi.org/10.82144/1131e581) and [Sperm whale in North Atlantic Ocean](https://doi.org/10.82144/7629ad4a), version 1.5.0, OBIS-SEAMAP, read through GBIF, CC BY-NC 4.0. We publish counts only. Humpback company: [Ramp, Hagen, Palsbøll, Bérubé and Sears 2010](https://doi.org/10.1007/s00265-010-0970-8), [Weinrich 1991](https://doi.org/10.1139/z91-425), [Wray and others 2021](https://doi.org/10.1371/journal.pone.0245409). Killer whale families: [Parsons and others 2009](https://doi.org/10.1016/j.anbehav.2009.01.018), [Baird and Whitehead 2000](https://doi.org/10.1139/z00-155), [Nielsen and others 2023](https://doi.org/10.1098/rspb.2023.0139). We read the abstracts and searched parts of the text, not every paper in full.
