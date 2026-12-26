# T-2124 · Clicks marked about 8 ms wrong could make a fixed percentage look like fixed milliseconds

**In the Mediterranean 4-click codas, the usual marking error of 2.8 ms per click is far too small to create our fixed-ms result. About 8 ms would do it, or 7 ms without one heavy date. That is close to 7.4 ms, the worst figure known, from another archive.** So marking error of the kind tested is ruled out as the only cause up to 6 ms, and stays possible from 7 or 8 ms up. Nobody has measured the marks of this catalogue.

2026-12-27 · exploratory · @lebedevilya with Claude · follow-up to [T-2124](weber-mediterranean.md) and [T-1427](weber.md) · [Plan](../../experiments/marking-error-4click/plan.md) frozen in `15f6fb3bae` and [one rule changed](../../experiments/marking-error-4click/plan-note.md) in `77dff34872`, both before any surrogate score was seen · [Results](../../experiments/marking-error-4click/results.json) · [Replay](../../experiments/README.md#t-2124--marking-error-in-4-click-codas)

## What we did

We built calls whose true error is a fixed percentage of each gap, added an error to the time of every click, and ran the published scoring unchanged. A late click makes one gap longer and the next shorter. Rhythms, call lengths, groups and dates are the real ones. The percentage was set so that the total scatter matches the real one. Each level has 1,000 made-up tables. The score is the loss under fixed percent minus the loss under fixed ms, in nats per gap, so above 0 favours fixed ms.

Marking error is per click. [T-1374](inner-clock.md) gives 2.8 ms from calls marked on two Dominica tags, or 7.4 ms with the worst 5% of gaps included.

## Answer

| Table | Published score | Smallest marking error that reaches it | Share of the scatter from marks | Marks alone would fill the scatter at |
| --- | ---: | ---: | ---: | ---: |
| **Mediterranean** ([S782M](../../SOURCES.md#s782m-mediterranean-dialects), decides) | +0.348 | **8 ms** | 43% | 12.2 ms |
| Without 2006-08-09 | +0.271 | 7 ms | 33% | 12.1 ms |
| Pacific ([S02](../../SOURCES.md#s02-pacific-codas), [#3184](https://github.com/DenisSergeevitch/whales2human/pull/3184), open) | +0.227 | 11 ms | 50% | 15.6 ms |
| Pacific without coarsely timed rows | +0.256 | 12 ms | 61% | 15.4 ms |

| Marking error per click | Mediterranean, middle score (95% range) | Pacific, middle score (95% range) |
| ---: | ---: | ---: |
| 0, true percent | −0.265 (−0.285 to −0.243) | −0.166 (−0.186 to −0.146) |
| 2.8 ms | −0.077 (−0.103 to −0.045) | −0.126 (−0.148 to −0.105) |
| 5 ms | +0.128 (+0.098 to +0.161) | −0.052 (−0.077 to −0.026) |
| 7.4 ms | +0.305 (+0.271 to +0.337) | +0.048 (+0.020 to +0.079) |
| 8 ms | **+0.343 (+0.311 to +0.374)** | +0.072 (+0.043 to +0.105) |
| 11 ms | +0.517 (+0.483 to +0.550), scatter missed | **+0.196 (+0.163 to +0.232)** |
| Marks alone | +0.578 (+0.544 to +0.609), scatter missed | +0.358 (+0.327 to +0.395) |
| True fixed ms, no marks | +0.577 (+0.550 to +0.609), scatter missed | +0.357 (+0.326 to +0.392) |

Both controls pass on all four tables: a true percentage scores below 0 and a true fixed-ms error above 0. The first and last 500 made-up tables give the same answers. The real scores and counts were reproduced first, and a second program repeats every number.

## What it means

- **At 2.8 ms the scoring still finds the percentage.** Marks of that quality come out on the fixed-percent side in both seas. They cannot be the only cause of the published scores.
- **The Mediterranean margin over 7.4 ms is thin.** The range there ends at +0.337, just below +0.348. Without the one date known to weigh heavily, 7 ms is enough. By the plan the reading is "more than either Dominica figure is needed", but that hangs on this date.
- **The Pacific needs more,** 11 to 12 ms per click, or half and more of its scatter of about 26 ms.
- **This is no proof of fixed milliseconds.** A true fixed-ms error of the same size would score +0.577 and +0.357, well above the published +0.348 and +0.227. The real score lies between the two pure rules in both seas, as the fitted exponents of 0.36 and 0.27 already suggested.

## Limits

- "Ruled out" holds for the tested levels and this shape only: independent, Gaussian, the same size for every click, one percentage for all calls.
- **Still open:** marks that are mostly good with a few large misses, several rhythms under one type label, percentages that differ between groups, and marking error that depends on the gap. Any of them might give a fixed-ms score with a smaller typical marking error. None was tested. The 7.4 ms figure itself comes from a few large misses, so a Gaussian error of that size is a rough stand-in.
- The made-up tables vary less than real dates do. The published date interval for the Mediterranean, +0.217 to +0.537, is far wider than any range above. So "8 ms" is where the published value is met. It is not an estimate of the marking error.
- Gaps that came out under 15 ms were drawn again, as such gaps are not in the real table. From 10 ms up this cuts the Mediterranean scatter by more than the 3% allowed. Those levels are shown but could not be the answer. The fixed-ms control misses it too (19.1 instead of 20.5 ms).
- Both catalogues were scored before. This adds no new recordings and says nothing about listeners.

**Next test.** Mark 100 Mediterranean 4-click codas twice, blind, from the sound. An error clearly below 7 ms per click, large misses included, would rule out marking error of the kind tested here for that archive.
