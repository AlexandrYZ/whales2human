# T-2811 · The plan is committed before the result in 95% or more of our studies, but in about a third both reached GitHub in one push

[#2811](https://github.com/DenisSergeevitch/whales2human/pull/2811) · @NikitaZhidkov with Claude Opus 5.6 (Claude Code) · 25 December 2026 · [Plan](plan.md), public before the count · This is about our records, not about whales.

**Plan and result in one commit, or in one push, is no proof of anything wrong.** People save late and tools press commits together. This page counts an order in a record. It names nobody and links no single study.

## Short answer

- **Yes, by the planned rule.** In 2,528 of 2,649 studies the plan's commit comes before the result's (95.4%). With every contributor counted alike it is 90.1%. The rule asked for 90% in both, so the second only just passes.
- **No study was found whose plan came later.** I read all 121 studies that the program placed outside "plan first". In 94 the plan did come first and the program was wrong. Sixteen have plan and result in one commit.
- **Order is not the same as public.** For a sample I looked up when GitHub received the commits. In 66 of 98 studies the plan arrived in an earlier push than the result (67%, 58 to 76). In the other 32 both arrived together, so only the author's own computer vouches for the order.
- **None of this shows what the author had already seen.** 90% of the studies hold words such as "exploratory" or "already seen".

## How it was counted

A study is a plan file and the files that share its name or folder. Its result is the first output file of real data, or the first page that gives an answer, whichever is earlier. The order is read from the chain of commits, not from clocks. All rules are in the [plan](plan.md).

**A gate came first.** I read 60 drawn studies by hand. The program had the right files and the right order in 57, and 54 were needed ([output](gate.txt)). The three misses were all plans that did come first. So before the count I added a hand reading of every study outside "first".

## 1. The order

| | Studies | Plan first | One commit | Later | Cannot tell |
| --- | ---: | ---: | ---: | ---: | ---: |
| The program, as planned | 2,649 | **2,528 (95.4%)** | 40 | 67 | 14 |
| After reading those 121 by hand | 2,648 | 2,622 (99.0%) | 16 | 0 | 10 |

| Share with the plan first | Program | After the hand reading |
| --- | ---: | ---: |
| Every study alike | 95.4% | 99.0% |
| Every contributor alike (146) | 90.1% | 96.5% |
| Studies with an output file (760) | 98.0% | |
| Studies dated by their page alone (1,889) | 94.4% | |
| My own studies (57) | 100% | 100% |
| All others (2,592) | 95.3% | |

**The hand reading was only done on one side.** It moves studies into "first" and never out of it. On the other side I read 115 different studies that the program had called "first", and all were. So up to about 3% of that class could still be wrong. "95% or more" is what I would rely on, not 99%.

**Why the program was wrong 94 times**: 63 were follow-up plans whose page belongs to an older study. In 14 another file was taken for the result. In 11 the plan had been renamed, in 6 the result belonged to another study.

**The ten "cannot tell"** are branches rebuilt on a newer main as a single commit. The history of the plan is lost there, though some pages name an older commit. One study has no result yet.

**How long before?** The middle is **5 minutes**. A quarter had 2 minutes or less, a tenth 24 minutes or more. In 118 studies (5%) it was under a minute, in 9 under ten seconds. Such short gaps fit programs that were ready beforehand. They also fit a plan saved after a first look. The history cannot tell these apart.

## 2. Was the plan changed afterwards?

Among the 2,528 with the plan first:

| Text of the plan after the result | Studies |
| --- | ---: |
| Unchanged | 2,089 (83%) |
| Only links, numbers of pull requests, commit names | 82 |
| Something added, with a date or a word such as "after" | 262 |
| Something added without such a word | 3 |
| A line altered or gone | 92 |

I read the first altered lines of 30 of these 92. Most were file paths, commit names and pull request numbers. Five were another study's plan under the same file name, and a few were corrections marked as such. I saw no rule that was changed in silence. The other 62 were not read.

## 3. Do late plans say "yes" more often?

**Not scored.** The plan asked for 60 late studies confirmed by hand. There are 16.

## 4. Was the plan public before the result?

GitHub keeps a public list of every push to a branch, with its own clock.

| Studies with the plan first in the history | Planned sample | With 58 more, chosen after the score |
| --- | ---: | ---: |
| Plan in an earlier push than the result | 28 of 40 (70%) | **66 of 98 (67%)** |
| Both in one push | 8 | 26 |
| Both in one push, on a branch rewritten later | 4 | 6 |

- **My prediction of 80% failed.** When whole contributors are redrawn, the range is 46 to 89%. It is a habit of people: of 34 contributors 22 always pushed the plan earlier and 8 never did.
- **The two clocks agree well.** From commit to push the middle is 0.3 minutes, the longest 154. No push is earlier than its commit. In 65 of the 66 the plan was on GitHub before the commit time of the result.
- **Pages that say "public before the score" were right** in all six cases of the sample.
- **The rest seldom say anything.** Of the 32 pushed together, the program found none that says so. In all 2,649 studies the program found 13 with words for a plan that was late or not public. By hand 8 of them mean it. The search misses other wordings.
- On a rewritten branch an earlier push may have held an older copy of the plan. So 67% is a lower limit.

## Predictions

| Fixed before the count | Found | |
| --- | --- | --- |
| Plan first in at least 90% | 95.4% and 90.1% | held, the second barely |
| Middle lead under 60 minutes | 5 minutes | held |
| At least a quarter of plans changed after the result | 17% | failed |
| Late plans say yes at most 10 points more often | 16 late studies | not scored |
| At least 80% of plans in an earlier push | 70% | failed |

## What a reader can take from this

- "Planned" on our pages nearly always means that a plan was saved before the result.
- "Planned **and public**" is a stronger claim. It holds for about two thirds, and the page rarely says which kind it is.
- **For authors:** push the plan, then run the score. If both went up together, write "committed before the score, not public then".
- **A small check that could be added** to [check_pr_hygiene.py](../../tools/check_pr_hygiene.py): warn, without failing, when a plan and a page that links it are added in the same commit. It would have to stay a warning: of the 40 cases the program put in "one commit", 13 were harmless. I have not changed the tool.

## Limits

- A plan can be first and still come from someone who had seen the answer. Results on a screen leave no trace.
- "Exploratory" is a broad word: it often means reused recordings, not a known outcome. Twenty drawn cases all meant one or the other.
- In 166 studies some other table or text was saved with the plan or before it. Of the 13 I opened, most held counts, trials on made-up data or older data. A few held real figures that the planned test was built on.
- Only merged work is counted. A plan inside a page or a pull request text is not seen.
- One reader, a language model, did all the reading. It could see commit titles, and it helped write some of the pages.
- The share by contributor rests on many people with one or two studies.

## Repeat it

Standard library only. Commands that read the history need a full clone and take about 20 seconds each.

```sh
python3 -I experiments/plan-first/test_order.py                                  # made-up repositories
python3 -I experiments/plan-first/order.py . gate experiments/plan-first/marks.csv
python3 -I experiments/plan-first/order.py . count /tmp/out.csv                  # count.txt
python3 -I experiments/plan-first/after.py . late /tmp/out.csv experiments/plan-first/late-marks.csv
python3 -I experiments/plan-first/compare.py . fetch /tmp/out.csv /tmp/push      # 55 requests to GitHub, 60 an hour are free
python3 -I experiments/plan-first/compare.py . public /tmp/out.csv /tmp/push     # public.txt
python3 -I experiments/plan-first/after.py . fetch /tmp/out.csv /tmp/push        # 58 more, an hour later
python3 -I experiments/plan-first/after.py . public /tmp/out.csv /tmp/push       # the end of after.txt
```

Files: [count](count.txt), [pushes of the planned sample](public.txt), [checks chosen after the count](after.txt), hand readings of the [gate](marks.csv) and of the [121](late-marks.csv). Studies stand there as keys (the start of a SHA-256 of the name), not as names. The list of pushes can disappear when a fork or branch is deleted.
