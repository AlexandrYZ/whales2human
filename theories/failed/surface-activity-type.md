# [NEW] · At the surface, a coda type did not go with being active or quiet in a way that carries to other units

**Not found.** Off Dominica we asked whether, during long stays at the surface, the type of coda a tagged whale makes goes with what its body is doing (active or quiet), and whether the type chosen on one social unit does the same in the others. On Unit A the rule chose `10i`, made only while quiet (0 of 15 active), but circularly shifted activity records gave as large a difference in 16% of draws (gate p = .157, limit .05). So no rule was carried. **The other units could not have carried it anyway: none of their 63 own codas in the active or quiet thirds is a `10i`.** Off Unit A, 52 of those 63 are `1+1+3`; the other 11 are quiet codas of FORK on 085a.

25 December 2026 · owner to be assigned · Claude Code (Claude Opus 5.5) chose the question, wrote the plan, both programs and this page · PR pending · [Plan, committed before the score](../../experiments/arrive-leave/plan.md) (`b3940eb39`, dated coding note `4678988f3`, scorer `git log` before the first run) · [Output](../../experiments/arrive-leave/results/) · [Replay](../../experiments/arrive-leave/README.md) · Stage 6 Meaning, check *found*: **not passed**.

## The question

[T-1947](../current/way-down.md) and [T-2742](../current/setting-dive.md) tie coda types to the phase of the dive, mostly the way down against the surface. The surface was one class. Sperm whales spend long stays there socialising or resting. A call that told the listener "I am active" or "I am resting", the same way in different units, would be a start of meaning beyond the dive.

## What was done

- **Long stays.** Between foraging dives (deeper than 10 m and reaching 300 m), lasting at least 30 min, only seconds at 20 m or shallower. Depth smoothed over 5 s. [S06](../../SOURCES.md#s06-depth-and-posture) through [tools/s06.py](../../tools/s06.md), repairs `faults,end`.
- **Activity.** VeDBA (length of acceleration minus its 2 s mean), averaged over the 60 s before each second. Per tag, its lower third of all eligible seconds is *quiet*, its upper third *active*.
- **Codas.** The wearer's own (`Focal` = 1) from [S19A](../../SOURCES.md#s19a-retagged-deployment), types as the table gives them, double credits by two tags removed (T-1947 rule).
- **Rule on Unit A only**, then the other units F, J, S, U. Null: the activity series of each stay turned round by 5 min to L − 5 min, 2,000 draws, the choice of type redone each time.

## Result

| | Own codas, active / quiet | `1+1+3` | `10i` | Gate p |
| --- | ---: | ---: | ---: | ---: |
| **Unit A** (ATWOOD, one long stay) | 15 / 90 | 14 / 65 | **0 / 15** | **.157** |
| Units F, S, U (6 test tags with codas in these thirds; J none) | 26 / 37 | 26 / 26 | 0 / 0 | – |

T\* = `10i`, log odds ratio −1.85. The test statistic is undefined, since no test tag has a `10i` there. **Verdict by the plan: not found.**

| Variant | T\* | Gate p |
| --- | --- | ---: |
| Planned (own codas, terciles) | `10i` quiet | .157 |
| Independent recount, its own random stream | `10i` quiet | .147 |
| Halves at the median, no vote | `10i` quiet | .122 |
| Codas of all callers, no vote | `4R2` quiet | .062 |
| *Post hoc:* `1+1+3` forced | `1+1+3` active | .291 |

## Why it could not have worked here

*Seen after the score.*

- **Units do not share surface types other than `1+1+3`.** The types that sorted Unit A (`10i`, `4R2`) are ATWOOD's. Outside Unit A only FORK (Unit U) uses several types in long stays (`1+1+3` 148 of 177 on 085a). TWEAK, TBB and the eligible codas of PINCHY are all `1+1+3`. So "the same type in another group" can only be asked of `1+1+3`. Forced post hoc, its test is undefined as well: within each test tag either all codas in both thirds are `1+1+3`, or one third is empty.
- **Codas fall in one third per tag.** FORK on 085a: 19 quiet, 0 active. PINCHY: 0 quiet, 7 active. SALLY: 12 quiet, 0 active. Calling comes in bouts, and a bout sits at one level of activity. The real number of independent cases is closer to the number of bouts than to the 168 codas. *Post hoc after review:* with a new bout after a gap of more than 5 min, the active and quiet own codas form 4 bouts in Unit A and 11 in the test units, and the 15 `10i` codas fall in 2 bouts ([recount](../../experiments/arrive-leave/results/check.txt)). The gate's null shifts whole activity records, so it keeps the bouts together, but with 2 bouts it can only see a very large tie.
- **One whale chose the rule.** Unit A's long-stay codas are all ATWOOD's, on one day.
- **Fewer encounters than tags.** Test tags 078a/078c and 119a/119b share days, and FORK wears 078a and 085a.

## Rivals, as measured

- **Depth.** Unit A: median 4.4 m quiet, 2.8 m active. Test units: 10.1 and 10.0 m. Depth bands could not be scored (test statistic undefined), so depth is not separated from type here. How complete the annotation is in the top metre ([T-1487](../current/deaf-surface.md)) was named in the plan and not measured.
- **Time in the stay.** Unit A: quiet codas 19 min after the stay began, active 45 min. Test: 64 and 18 min. The direction differs, so a type tied to time in the stay would not look the same in both.
- **Group repertoire.** This decides the outcome: see above.

## What this does not show

- **Not that surface types carry no information about activity.** Only a strong tie in a shared type could have been seen, and the shared type leaves nothing to sort within tags.
- **Not a test of socialising as observers define it.** Activity is from one accelerometer. No group size, contact or behaviour notes.
- **Reused tags.** All of them served earlier questions. The rule was chosen on Unit A only, but the plan's author knew the type tables of T-1947 by depth (not by activity).
- **Order of work, as git can show it.** The plan (`b3940eb39`), the dated coding note (`4678988f3`) and the scorer (`838f91d2f`) were committed minutes apart, and the scorer was written between the first two. The feasibility counts that led to long stays were run before the plan commit with `windows.py`, which the plan commit holds. Git cannot prove that no type was looked at beside activity before the plan. We state it, and the result files came only with `e0e3c6b05`.

## Next test

Needs units whose surface repertoire holds more than one shared type, or many more tags per unit: for example the 1+1+3 tempo forms of [T-1895](../current/exchange-state.md) (fast and slow `1+1+3`), which all units use. Frozen suggestion: on new tags, the share of fast `1+1+3` (under 1.0 s) among own `1+1+3` codas in the active third exceeds the quiet third on at least 6 of 8 tags with 5 codas in each third. This is not tested here.

## Credit

Calls and types: [S19A](../../SOURCES.md#s19a-retagged-deployment). Depth and acceleration: [S06](../../SOURCES.md#s06-depth-and-posture), Jacobs et al. 2024. Both rest on the field work of the Dominica Sperm Whale Project. The double-credit rule is from T-1947 (@boris-timofeenko, #1947). The S06 repairs are from #2428 (@Danikanik) and the people named there.
