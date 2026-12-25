# T-2815 · Four of our nine timing tests report a link too often between birds that never met; one count passes on birds, but not for one animal under two names

**The planned answer is no: as a group, our timing tests cannot be trusted blindly.** We ran nine of them on Java sparrows, where the truth is known. Birds recorded **alone** and glued together cannot have answered each other. Birds **face to face** do, within a fifth of a second.

- **Four tests see a link too often where there is none:** T-124, T-465, T-178 and T-866. The first two clearly, the last two only just over our limit. Three were enough for "no". Without the two close ones the answer would be "undecided".
- **Six tests see the real pairs.** T-178 and both tests made for humpback whales miss them.
- **One test is a good witness by our rule,** the simpler version of the count in T-2381: quiet for birds that never met, and it sees real pairs even with half of the calls. But it says yes in 99% of sets when *one* lonely bird is written down under two names.

**No verdict about whales changes.** On real sperm whale rhythms the same tests do better. For whales that never met, their own rules said yes in 0 to 6% of the sets.

@NikitaZhidkov with Claude (Opus 5.6) through Claude Code · [#2815](https://github.com/DenisSergeevitch/whales2human/pull/2815) · 25 December 2026 · [plan, public before the score](../../experiments/sparrow-control/plan.md) (`ec198f9f5`) · [output](../../experiments/sparrow-control/output.txt) · [replay](#replay) · a check of our methods, nothing new about whales

## Why birds

Many pages here ask whether one whale's call sets the time of another's. Most say "no link" or "a small link". With whales nobody knows the truth. [Kikuchi, Kondo and Koda (2025)](https://doi.org/10.1371/journal.pone.0327024) recorded six Java sparrows alone for 15 minutes, face to face for 15, and alone again. They report that a bird often calls right after the other.

A count of our own, made after the score, agrees. Share of calls that the other bird follows:

| Time after the end of a call | Face to face | Met only on paper: both in company, with others | Met only on paper: both alone |
| --- | ---: | ---: | ---: |
| 0.1 to 0.3 s | **14.3%** | 1.4% | 1.4% |
| 0.5 to 1 s | 8.4% | 3.3% | 3.0% |
| 5 to 10 s | 38.1% | 22.7% | 18.8% |

The link is strong but not everywhere. Taken one by one, 14 of the 32 real pairs show it, against 3 to 6% of pairs that never met.

## The result in one table

A **set** is 16 pairs of birds, 15 minutes each. The table gives the share of sets in which a test **notices** a link, in either direction. A fair test does so in about 5% when there is none. In brackets: the share in which the rule of the test's own page says **yes**.

| Test, and what it asks | Never met: alone | Never met: in company | **Real pairs** | Real pairs, half of the calls | One bird, two names | Our label |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| [T-2381](../failed/kogia-turns.md), simple: more changes of caller than chance? | 5% (0%) | 1% (0%) | **100%** (74%) | 92% (7%) | **100% (99%)** | sound, sees |
| [T-548](join-cycle.md): more starts in the second after the other's start? | 0% (1%) | 6% (2%) | **100%** (69%) | 67% (34%) | 4% (12%) | sound, sees, weaker with few calls |
| T-2381, strict: chance only 1 to 5 s away | 1% (0%) | 1% (0%) | **99%** (19%) | 38% (0%) | 93% (24%) | sound, sees, misses with few calls |
| [T-1027](voice-dependence.md): is the pattern of lags special? | 9% (1%) | 11% (1%) | **86%** (82%) | 54% (51%) | 25% (19%) | unclear, sees |
| [T-465](own-cycle.md): fewer starts in the 2 s after the other's end? | 12% (**12%**) | 11% (**20%**) | **100%** (0%) | 77% (0%) | 16% (0%) | **fooled**, sees |
| [T-124](reply-gap.md): are quick changes of caller rare? | **24%** (2%) | **28%** (4%) | **87%** (0%) | 59% (0%) | 11% (0%) | **fooled**, sees |
| [T-866](../failed/omnibus-voices.md), timing part: do the other's calls help a forecast? | 10% (0%) | **15%** (0%) | **80%** (40%) | 53% (15%) | 70% (30%) | **fooled, just**, sees, just |
| [T-178](../failed/phase-response.md): does a late call of the other put off the next? | **16%** (3%) | 12% (7%) | 10% (0%) | 10% (1%) | 15% (12%) | **fooled, just**, misses |
| [T-2408](../failed/humpback-reply.md): starts after 10 quiet s, within 5 s of the other? | 2% (0%) | 3% (0%) | 2% (0%) | 5% (1%) | 8% (1%) | sound, misses |
| [T-2573](../failed/hump-answer.md): starts after 8 quiet s, within 4 s of the other? | 2% (1%) | 3% (2%) | 1% (1%) | 15% (15%) | **98% (95%)** | sound, misses |

**Labels, fixed before the score.** Fooled: notices more than 12% or says yes in more than 10% of sets that never met. Sound: at most 8% and 5%. Sees: 80% or more. Misses: under 50%. Sets: 200 in the first four columns; 100 for T-465 and T-548; 40 for T-866, so its 15% is 6 of 40 and could be anything from 6 to 30%. The column with two names has half as many.

**T-124 and T-465 ask whether quick answers are *rare*.** In sparrows they are frequent. So their own rule rightly never says yes for real pairs, and "notices" is the fair number.

## What this means for each kind of page

- **T-465 and T-124 find a shortage that is not there.** For birds that never met they see 0.86 to 0.93 of the expected quick answers instead of 1. These birds rest often and long.
- **On whale rhythms this fault is small or absent.** We glued spells of codas of tagged sperm whales from different dates. T-465 noticed a link in 6% of sets and never said yes, with a middle value of 1.03. T-124: 11%, never yes, 1.03. The pause of 0.49 of chance that T-124 reports is far outside all this. T-1027 7%, T-548 5%, T-866 8%, T-178 13% (yes in 6%).
- **T-124 and T-178 give ranges that are too narrow.** They draw whole dates again, and seven dates are few. A result of theirs that only just excludes "no link" should not be leaned on.
- **T-178 did not see birds that answer.** Its "no" for whales is weak support. Quick answers shorten the wait, and it was built to find a longer one.
- **T-2408 and T-2573 did not see them either.** They look only at the first call after 8 to 10 quiet seconds. Sparrows answer in the middle of busy spells. A whale that does the same would be missed. This limits our own "not shown" for humpbacks.
- **A wrong name is worse than a wrong chance level.** With one bird under two names T-2381 and T-2573 say there are two animals in contact. With only 10% of the calls under the wrong name, T-2381 notices a link in 48 to 88% of the sets.
- **Busy together is not the same as answering.** When we silenced two lonely birds in the same pauses, T-2381 simple noticed a link in 29% of sets and T-124 in 20%. A yes from them can mean shared minutes.

## Mirror in time

**These tests do not show who answers whom.** With the recordings run backwards all six still see the real pairs (T-124 in 79%). They notice that calls lie close together. T-178 even notices more backwards, 55% against 10%. We do not know why.

## Checks made after the score

- **Own code.** A second program with its own reader finds the same 66 lonely recordings and 32 pairs. Its count for T-2381 simple gives p ≤ .05 in 16 of 32 real pairs, 7% of strangers and 9% of lonely pairs ([output](../../experiments/sparrow-control/check.txt)). The other eight tests were not written anew.
- **All 32 real pairs at once** give the same picture for the seven quick tests ([output](../../experiments/sparrow-control/after.txt)).
- **More dates.** With 16 dates instead of 7, T-124 still notices 12 and 19%, T-178 12 and 6%. So few dates explain part of the false alarms, and T-124's shortage stays (0.92).
- **One bird less.** B1 and B4 give over half of the lonely recordings. Without either, T-178 stays at 17 to 21% and T-2381 simple at 0 to 3%. T-124 falls to 16% without B4. Without B1 it gives no answer in 67% of sets, so that cannot be told. T-1027 rises to 15 and 16%, which would make it "fooled" too.
- **Why T-465 fails.** It stops watching at the last call of a spell, so the empty time after that call is not counted. Watching 30 s longer moves its value for lonely birds from 0.92 to 1.08 and for strangers from 0.84 to 0.94, and its false yes from 10 to 5% and from 23 to 15% (60 sets, [output](../../experiments/sparrow-control/edge.txt)). So this is part of the reason, not all of it.

## Limits

- **Six birds.** The sets share birds and recordings, so the shares describe these birds and are not independent trials.
- **A miss is no proof that a test is useless for whales.** Sparrows answer in 0.2 s, whales would take seconds. We stretched time so that the usual gap between calls is that of the animals each test was made for. That does not match the speed of an answer. With seconds left as they are, T-2408 notices 13% and T-2573 41% of the real sets, but T-2573 then also notices 17% of lonely ones.
- **"Half of the calls" is not only a slower rate.** Our rule cut each bird to the count of a lonely bird if that was lower. A set then has 1,158 calls instead of 2,116, while lonely sets have 1,980. So this column mostly shows what less data does. That the birds call more in company turned out to matter little: among recordings with 10 calls or more the counts are nearly the same.
- **We saw it coming.** Invented birds had already pointed at T-124, T-178, T-465 and the two humpback tests, and the plan says so.
- **The list of tests** was picked by a written rule, but by reading about 260 log rows. Tests for steady clicking, such as [T-429](../failed/next-click.md), could not be run: only 6% of these birds' calls are steady enough. [Frogs](frog-control.md) have served for that one.
- The birds shared a room. A noise that sets off both would count as a link.
- We ran the tests with fewer random draws than their pages did. The plan lists them.

## What to do with it

1. **Before a timing test meets whales, run it on animals that never met,** with their real rhythm, and on one animal under two names.
2. **Say which kind of answer a test could find.** "No answer after a silence" is not "no answer".
3. **Next test:** animals with known callers that answer after seconds, not at once, and that were also recorded alone. A test sees this if it notices 80% of real sets and at most 8% of glued ones.

## Replay

Python 3.14, NumPy 2.5, SciPy 1.18, pandas 3.1. The bird files come from [figshare](https://doi.org/10.6084/m9.figshare.29329889), checksums in [inputs.sha256](../../experiments/sparrow-control/inputs.sha256). About five hours on one core.

```sh
S=experiments/sparrow-control
for t in T-124 T-178 T-1027 T-2381 "T-2381 whole" T-2408 T-2573; do python3 -I $S/score.py score BIRDS OUT "$t" 200; done
for t in T-465 T-548; do python3 -I $S/score.py score BIRDS OUT $t 100; python3 -I $S/score.py whales S19A.csv OUT $t 100; done
for t in T-124 T-178 T-1027; do python3 -I $S/score.py whales S19A.csv OUT $t 200; done
python3 -I $S/score.py score BIRDS OUT T-866 40
python3 -I $S/score.py whales S19A.csv OUT T-866 40
python3 -I $S/score.py table OUT        # output.txt
python3 -I $S/check.py BIRDS            # own code
python3 -I $S/after.py BIRDS 100        # chosen after the score
python3 -I $S/edge.py BIRDS 60          # chosen after the score
```

Data: Kikuchi, Kondo and Koda, [doi:10.6084/m9.figshare.29329889](https://doi.org/10.6084/m9.figshare.29329889), version 1. The record names no licence, so we link to it and give counts only. Whale rhythms: [S19A](../../SOURCES.md#s19a-retagged-deployment). The nine tests belong to the owners named on their pages. Nothing on those pages was changed except a dated note on our own two, T-2381 and T-2408.
