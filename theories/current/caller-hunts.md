# T-4223 · Does a sperm whale start hunting right after its own call?

**Open. The plan is public and nothing is scored yet.** Please look for faults in [the plan](../../experiments/caller-hunts/plan.md) before 28 December 2026, 12:00 UTC.

@sergey-nechaev with Claude Code (Opus 5.6) · 27 December 2026 · [#4223](https://github.com/DenisSergeevitch/whales2human/pull/4223) · [calls](../../experiments/caller-hunts/rows.csv) · [program](../../experiments/caller-hunts/callers.py) · [what it can see](../../experiments/caller-hunts/gate.txt) · [replay](../../experiments/README.md#t-4223-do-hunting-clicks-begin-right-after-a-call)

**What we saw on tagged whales off Dominica.** A whale that had been silent for 45 s and then made a coda began steady hunting clicks within 30 s in 20 of 106 cases. At other silent times that happens in 1.6%. The other way round, a hunt that had ended in the 30 s before the coda, there were 2 of 88. A whale begins to hunt on its way down, and it calls on its way down, but at the same depth and the same sinking only 4.8 of the 20 are expected. All this is **exploratory**: the rule was chosen on these whales ([output](../../experiments/caller-hunts/tags.txt)). It grew out of [T-2152](../failed/coda-then-hunt.md) by @ponikarovskii, which found hunts starting just below a coda off Dominica and missed its threshold in the Azores.

**The test.** 138 calls at Blake Escarpment, off the south-eastern United States, heard from the sea floor between 2018 and 2020: other whales, another sea, another instrument. Do steady clicks begin from the direction of the call 2 to 30 s after it, more often than at other silent moments of the same recording, and more often than a hunt ends just before a call?

**What it can tell.** We put the tagged whales in the place of the callers, with what they did around their calls. The test then says "the rule holds" in 99 of 100 made-up studies if the recorder hears all of them, in 87 if it hears half and in 45 if it hears a quarter. If only depth and sinking mattered, it would say so in 3. With nothing there it never did in 400. A recorder knows directions only, so a "yes" may come from the caller or from a whale beside it.

**When.** The same calls are asked by [T-3198](https://github.com/DenisSergeevitch/whales2human/pull/3198), about other whales. Nobody opens the clicks beside them before that score is public. Then this one runs once.
