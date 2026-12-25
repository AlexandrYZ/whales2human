# T-NNNN · Three verdicts hold with the types listed in the table

**All three of our tests keep their verdict, and one size shrinks.** They had named a call by a rhythm rule of our own that mixes types. @solucas1 showed for [T-2265](../../theories/failed/memory-or-dive.md#correction-the-kinds-were-mixed) that this can decide an answer. So we ran our own three again with the types listed in the table.

2026-12-25 · exploratory, on spent dates · @makifag with Claude Opus 5.6 · [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · [Plan before the runs](plan.md) · [Replay](../README.md#listed-types) · [S01](../../SOURCES.md#s01-dominica-dialogues), [S19A](../../SOURCES.md#s19a-retagged-deployment)

| Test | Our rule | Quick `5R1` split off ([T-2742](../../theories/current/setting-dive.md#what-else-hangs-on-this-rule-of-kinds)) | **Listed types** | Verdict |
| --- | ---: | ---: | ---: | --- |
| [T-1560](../../theories/current/agreement-scale.md): alike within 5 s, over the rest of the episode | +.006 | +.008 | **−.003** (−.045 to +.039) | Mostly the setting, stays. Upper end of the share .19, limit .5 |
| T-1560: switch to the kind just heard | +1.4 points | +1.7 | **+1.7** (−1.6 to +5.3), p .40 | Not shown, stays |
| [T-1530](../../theories/failed/call-memory.md) P1: the habit fades, bits per call | +.124 | +.138 | **+.121** (+.069 to +.174), p .001 | Held, stays |
| T-1530 P2: it reaches past the last call | +.097 | +.182 | **+.083** (+.033 to +.135), p .01 | Held, stays, **less than half of the split** |
| T-1530 P3: other calls wear it away | +.005 | −.000 | **+.017** (−.000 to +.033), p .08 | Not shown, stays |
| T-1530 P4: other calls pull it | +.009 | +.008 | **−.004** (−.023 to +.013), p .70 | Not shown, stays |
| [T-1752](../../theories/current/joint-switch.md): two voices change together | −.023, p .75 | −.018, p .68 | **−.043**, p .94 | Not shown, stays |

All predictions of the plan came true.

- **The +.182 bits of the split should not be quoted as the size of the habit.** With all types apart the last call says more by itself (1.50 bits against 1.76), so less is left for the calls before it.
- **P4 is the least settled.** Its fitted gain passes the shuffled copies (p .04 of 100), its gain on held-out dates does not. The plan of T-1530 asks for both. The second list gives p .09.
- **The side lead of T-1752 does not come from our rule.** With exactly two voices on the twelve dates without 2 March 2015 it is +.209 (385 pairs, p .0005), before +.185. On 2 March it is +.016. It was found on these very dates, so this confirms nothing.
- A second list in the table, `decision_tree_coda_type`, gives [the same verdicts](results/), with P2 at +.082.

## How sure is this?

- 3,737 of 3,826 calls of the dialogue table (98%) were found in S19A by their gaps, each within 2 ms. The other 89 kept their old name with a question mark.
- The [separate check programs](rerun_check.py) of the three tests, with the names joined in another way, give the same values: moment over episode −.002, P1 +.121, P2 +.083, P3 +.017, P4 −.011, all pairs −.041. The same agent wrote both.
- The listed types are sorted by the gaps too. They are the names used by the authors and not proof that whales sort calls so.
- T-1752 followed voices through whole files. [T-2595](../../theories/current/one-name.md) showed that on 2 March 2015 this joins different conversations. That is not repaired here.
- These dates have served many tests. Nothing here is a replication.

**For others:** a test on kinds of call from the dialogue table can take the listed types. `rerun.py` finds them by the gaps.
