# Plan: after a call, who goes down, the caller or a whale that can hear it?

@sergey-nechaev with Claude Code (Claude Opus 5.6) · 28 December 2026 · public before the count of rule 7 was run on a real call. **Exploratory all the same,** see [what we have seen](#what-we-have-seen).

## The question

@Tenischev found that whales of the Gulf of Mexico go down 6 to 18 minutes after a call, more than at other times of the same hours, and it held on new sound ([T-4386](https://github.com/DenisSergeevitch/whales2human/pull/4386)). One microphone cannot tell two things: **who goes down, the caller or another whale, and whether the call tells more than the moment does.** Whales that have just come up will soon go down again, call or no call.

A tag can tell both. It knows the depth of one whale all the time, and its list of calls says which are the wearer's own. So we ask twice, off Dominica:

1. After its own call, does **the caller** go down 6 to 18 minutes later more than it does from the same point of its dive without a call?
2. After a call of another whale, does **the wearer, who can hear it,** do so?

| | |
| --- | --- |
| The sound | the first coda on the tag after half an hour or more without one. This is the "what a listener could know at the time" of T-4386 |
| Moment of the forecast | the first full second after the last click of the call |
| Caller, and whale that is forecast | question 1: the wearer is both. Question 2: another whale calls, the wearer is forecast |
| Behavior and time | the net way of the wearer from 6 to 18 minutes later (rule 3) |
| Compared with | moments without a call at which a whale was at the same point of its dive (rule 5) |
| Unit | the recording day. Every day counts the same |
| Our bet | no difference: the moment explains the turn |
| Strongest rival | that the wearer is not at the same point after all. We match depth, way and time, not company: a whale that calls is in company, and company may make a rest longer or shorter |

**Closest results.** Off Dominica a tagged whale seldom left the surface in the first minute after a coda ([T-1577](../../theories/current/next-move.md)) and in the five minutes after another whale's ([T-1606](../../theories/failed/silence-before-leaving.md)). Both pages say that the moment may explain it. Other whales left as often as at other times ([T-2892](../../theories/failed/untagged-listeners.md)). In the Azores whales stayed up for four minutes after their own coda, just short of the threshold ([T-2139](../../theories/failed/coda-then-stays.md)). None asks about 6 to 18 minutes, and none puts the same question to the caller and to a listener. On the Gulf recordings two studies ask whether the call tells more than the moment. Knowing the call lowered the error of a forecast from the last 36 minutes by 5.2%, and zero was not excluded ([T-4387](https://github.com/DenisSergeevitch/whales2human/pull/4387) by @alitsvin). It helped almost as much to tell the *past* (3.6% against 4.6%, [T-4397](https://github.com/DenisSergeevitch/whales2human/pull/4397) by @weals-theater). We share tags with T-1577 and T-1606 and days with T-2892, and no recording with T-4386. What tells the explanations apart is a turn that is more frequent than after alike moments without a call.

## What we have seen

**The moment alone foretells a turn.** This needs no look at what follows a call ([output](states.txt)). Of the 17 own calls that count, 10 come while the whale rises from the deep and 5 while it is at the surface. When a whale is at such a point and nobody has called, its net way 6 to 18 minutes later is **+.33** on average, and at the points of the calls of others +.27. At any minute of the records it is +.003.

**So a comparison with other moments of the same hours says "yes" without any call.** We put stand-ins in the place of the calls: moments at which nobody had called for half an hour, with the whale at the same point of its dive. We held them against the moments 15 to 54 minutes away, as T-4386 does first. In 400 studies of this kind the stand-ins "went down more" (chance at most .025) in **100%** for question 1 and **98%** for question 2, by +.45 and +.35 ([output](rehearse.txt)). T-4386 says itself that the moment may explain much of its result. Here is how much it can be for a whale whose depth we know. How much it is in the Gulf, tags off Dominica cannot tell.

**One look too early.** While we tried the program on stand-ins, one line without a vote ran on the real calls by mistake. It was the line for calls after ten minutes of silence, and the 17 and 21 calls of this plan are among those. It said: own calls 24, seen +.417, foretold +.298, more by +.119, chance .007. Calls of others 28, seen +.229, foretold +.263, more by −.035. The trial can no longer reach a real call. But the answer to question 1 is partly known. **So this study is exploratory, and a "yes" will need other whales** ([below](#what-comes-after)).

**One rule was changed after that look:** moments from the call's own cycle no longer count as alike. Our [second program](second.py), written from the text of this plan, left them out and showed the difference. A later moment of the same rest is there only if the whale stayed up long after the call, so it must not be used. The change moves what is foretold by +.002 and +.004. What it does to the answer we do not know.

These tags have been used for dozens of studies in this project, some of them about leaving the surface.

## Data

- **Calls:** Maor and colleagues, [S19A](../../SOURCES.md#s19a-retagged-deployment), 23 tags on 14 days from 2014 to 2016. `Focal` = 1 is the wearer's own. Where the field is empty (133b) all calls are of others, as [known-faults](../../tools/known-faults.md) says. The label may rather be one of loudness ([T-748](../../theories/current/caller-audio.md)), so "own" can be wrong for a loud neighbour.
- **Depth:** Jacobs and colleagues, [S06](../../SOURCES.md#s06-depth-and-posture), through [tools/s06.py](../../tools/s06.py) with its repairs of the pressure and its end of every record. 106a ends at 30,625 s, when its tag came off, and 078c at 16,346 s, where its clock skips.
- **The list has holes.** Near the surface (0 to 2 m) a tag lists 23 of 263 calls that a second tag of the day has, and below 400 m none of 199 ([T-1653](../listing-share/README.md)). So "half an hour without a call" means "without one that the tag heard". Among the moments without a call some had one. This makes a "no" weaker.

## Rules

**1. Depth** is read at full seconds *t*: the sample nearest to *t*.

**2. Where a whale is in its dive** comes from the seconds up to *t* alone.

- The *surface* is 22.5 m or less, as in T-2139. A *deep dive* is one that reaches 200 m. It ends with the first second at the surface.
- Not yet down to 200 m since the last deep dive: *at the surface* (22.5 m or less) or *under water*. Its *age* is the time since that dive ended.
- In a deep dive: *coming up* if it rose by 13.5 m or more in the last 60 s, *going down* if it sank by as much, else *level*. Its age is the time since the last second at the surface.
- Before the first deep dive of a record we do not know the point, and the call does not count.

**3. Net way.** Take the twelve minutes from 6 to 18 minutes after the moment, from full minute to full minute. The net way is the share of them in which the whale sinks by 13.5 m or more, less the share in which it rises by as much. (13.5 m a minute changes the delay of the surface echo above a deep microphone by .3 ms each second, the limit of T-4386.) Its value goes from −1 to +1. T-4386 divides by the number of pieces and 3. Here there are always twelve.

**4. Calls.** A coda counts if no coda on this tag's list ended in the 1,800 s before its start (the record's start counts as an end), and if 18 more minutes of the record follow. The second condition is known only later. It has to do with the tag coming off, not with the whale. The moment is the end of the coda, rounded up to a full second.

**5. Alike moments.** A *cycle* runs from the end of one deep dive to the end of the next. From every cycle of every tag we take one moment, the one whose age is nearest, if

- it is not the call's own cycle;
- the whale is at the same point (rule 2), and no coda ended in the 1,800 s before (here, too, the record's start counts as an end);
- the ages differ by at most 60 s at the surface, 300 s under water, 600 s in a deep dive;
- not at the surface: the depths differ by at most 25 m or 15% of the call's, whichever is more;
- at the surface or under water for 20 minutes or longer: compared only with such moments, whatever their age. Every 60th of the seconds of a cycle that qualify counts, together as one cycle. Younger ones are compared only with younger ones;
- it is on another day, or on the same tag at least 54 minutes away. Other tags of the same day are left out, as they may show the same event;
- 18 more minutes follow.

A call with fewer than 10 such cycles does not count.

**6. Foretold** is the mean net way over these cycles, each counted once. For every call: seen less foretold. First the mean over the calls of a day, then over the days.

**7. Chance.** For every call draw one of its cycles by lot (and one of its moments, if it has several), 100,000 times. If one coda is a first call on two tags of a day ([coda-pairs.csv](../../tools/coda-pairs.csv)), both get the same cycle where they share it. *p* is the share of draws that reach what was seen, or stay as low, with what was seen counted as one more draw. The 95% limits come from 10,000 sets of days drawn anew.

**8. The words.** For each question: "more than the moment foretells" if at most .025 of the draws reach it, "less" if at most .025 stay as low, else "no difference shown". If the upper limit lies below +.18 (question 1) or +.24 (question 2), we add that a call which sends every second whale down is unlikely. That is what such a call gives, see below.

**9. Without a vote:** leaving the surface 6 to 12 minutes later. The net way from 0 to 6, 6 to 12 and 12 to 18 minutes. Only calls while the whale comes up or is at the surface. Only while the tag is 2 m deep or more. Without each day. First calls after ten minutes of silence. Against the moments 15 to 54 minutes away, whatever the whale did then, as in T-4386. Both questions together.

## What could it see?

The same stand-ins in 400 studies each ([output](rehearse.txt)). All stand-ins of a day come from one other day where possible, so that what the whales of a day share stays in. In some of them we made the whale leave the surface 6 to 12 minutes later.

| The call makes a whale leave in | 1. more by | 1. "more" | 2. more by | 2. "more" |
| --- | ---: | ---: | ---: | ---: |
| none of the cases | +.01 | 3% | .00 | 2% |
| every fourth | +.10 | 38% | +.11 | 35% |
| **every second** | +.18 | **80%** | +.24 | **84%** |

T-4386 found about one more whale leaving for every fourth call. If the caller alone did that, we would miss it in two of three studies. **So a "no difference" refutes little.** With nothing there the study says "less" in 2% and 3%. The 95% limits are too narrow with so few days: they hold the truth in 85 to 91% of the studies.

Nothing that comes after a moment changes what the program says of it: at 300 moments we exchanged all that followed ([output](known.txt)). The second program finds the same 38 calls and the same alike moments for each of them, and foretells the same (+.332 and +.269).

## What it cannot show

- That a whale heard the call, or that the call sent anybody down. A whale in company may be about to leave, and call for that reason.
- What happens in the Gulf of Mexico.
- Who called, where the label is wrong.

## What comes after

If the caller goes down more than the moment foretells, the same rule can be tried on whales that had no part in this: the seven tags of the Azores in 2010, whose depth and codas stand in a drawing of a thesis ([S300Z](../../SOURCES.md#s300z-azores-overlap-and-short-depth-bins)). @ponikarovskii has read it for T-2139, about the first four minutes only. That would be a plan of its own, public before anything is counted.
