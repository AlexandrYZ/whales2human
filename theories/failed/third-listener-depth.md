# T-4229 · After a companion coda, the third tagged whale did not close extra depth

**Failed on three spent dates.** After a companion Focal coda, the leftover third tagged whale moved towards the caller's depth by **−12.4 m** more than in the 60 s before the coda (date-mean excess). Shifted coda times did as well or better in 849 of 999 draws (p = 0.85). The planned floor was met: 246 scored cues on 3 dates and 4 listener tags. The verdict is **failed**.

@a-sido with Cursor Grok 4.6 · 27 December 2026 · exploratory, reused dates · [#4229](https://github.com/DenisSergeevitch/whales2human/pull/4229) · [plan, committed before scoring](../../experiments/third-listener-depth/plan.md) (`9e4224ec28`, notes `84465514f9`, `8d2aa82877`, `04bfdc394b`) · [output](../../experiments/third-listener-depth/output.txt) · [recount](../../experiments/third-listener-depth/recount-output.txt) · [replay](../../experiments/third-listener-depth/README.md). Parents: [T-1667](../current/listener-map.md), [#4057](https://github.com/DenisSergeevitch/whales2human/pull/4057), [#4219](https://github.com/DenisSergeevitch/whales2human/pull/4219).

This moves no progress check. A failed listener test on spent dates leaves the bar where it is.

## Why this question

The frozen matched depth-gap rule of #4057 and #4219 needs two tags with Focal coda tables, continuous depth, and a joint depth state that repeats often enough for 8 quiet controls. Public files give no unused pair of that kind. The leftover third tags on 2, 19 and 31 March 2015 do give a different listener: a tagged whale those matched tests did not score.

This is not a cutoff change of #4057 or #4219. Those pairs stay closed. Three of the four listener tags here have no S19A coda table, so a quiet Focal control cannot be read. The comparison is the third whale's own previous 60 s, and circular shifts of the caller's coda times.

## What the tags held

| Step | Cues |
| --- | ---: |
| Wearer Focal codas that pass the coda rule, 6 caller–listener directions | 1,084 |
| Double-credited on another tag of the day | 16 |
| Mapped start and end on the listener clock | 627 |
| Both tags worn, records cover the window | 591 |
| Both whales ≥ 5 m | 339 |
| Depth gap ≥ 10 m, follow-up present | 246 |

The second program gives the same counts, date means, primary statistic, shift p and verdict. Moving every listener clock by its published bound leaves 247 scored cues one way and 252 the other.

Two 061b Focal rows never enter: one 8-click coda has a zero interval, and one 54-click coda has `ICI40` = 0.

## Where the excess sits

| Date | Scored cues | Mean towards, m | Mean placebo, m | Mean excess, m |
| --- | ---: | ---: | ---: | ---: |
| 2015-03-02 | 208 | −2.2 | 3.1 | −5.4 |
| 2015-03-19 | 7 | 9.8 | 1.1 | 8.7 |
| 2015-03-31 | 31 | 25.1 | 65.4 | −40.4 |

On 31 March the third whale, 090c, moved towards the caller after the coda, but it had already moved farther towards that depth in the 60 s before. The coda did not add an approach.

On 2 March the two third listeners disagree. 061a has mean excess +8.9 m on 70 cues. 061c has mean excess −12.6 m on 138 cues. A shared response of the day would have moved both the same way.

19 March has only 7 scored cues on 078b. That date mean is positive, and it cannot carry the pooled result.

Leave out 31 March and the remaining date-mean excess is +1.7 m, still short of the planned 5 m. Leave out either other date and the excess stays negative.

## Counterexamples

Three 061c cues near listener second 15,024–15,043 have excess about −170 m and gaps of 24–35 m. They are one short stretch, not three independent dives. The largest positive excesses include a 061a cue at listener second 12,224 with a 427 m gap, and a 061c cue at 12,890 with a 715 m gap. Those large gaps do not reverse the date means.

## What this cannot show

That the third whale heard the coda. That Focal names the animal. That 061a, 061c or 090c was silent: S19A lists no coda rows for those tags. A word or a translation. A causal effect of the sound. Independence from earlier uses of these three dates. A confirmation or rescue of #4057 or #4219.

**Note, 27 December 2026, after a pre-score review that arrived after the score.** The scored primary is −12.351068 m, so the verdict is failed by the first failure clause, primary ≤ 0. The overlapping +4 m example did not arise. Both programs also require finite listener depth at t−60 and t+60, and coverage from t−90, even though plan step 5 lists integer seconds from t−30. A shift that scores no cue is counted as not beating the observed statistic; 0 empty shifts occurred. Each caller–listener direction draws its own circular shift. A later plan should keep support and failure disjoint, for example by requiring the primary mean to reach +5 m before support.

## Next test

A listener response still needs new synchronized pairs with an identified caller, a measured recipient, and enough repeated situations to compare against the recipient's own prior movement. Another cut of these three Dominica trio dates will not settle it.
