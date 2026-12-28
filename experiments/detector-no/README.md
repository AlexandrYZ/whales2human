# T-4477 · Teach a click detector "no" as well as "yes"

@crimeacs with Claude Code · 28 December 2026 · [#4477](https://github.com/DenisSergeevitch/whales2human/pull/4477) · [Plan](plan.md) · [Every network](networks.csv) · [Full reading](result.txt)

**Real whale minutes helped our click detector only after we laid them over other sound and marked that sound "no".** With "yes" marks alone it found far more clicks on a held-out Hawaii day and set off 3.5 to 8 times as many false clicks among dolphins. With "no" marks as well, the gain stays and false clicks among dolphins are 1.1 times the old number.

**It did not hold on unseen days near Dominica.** The test the same day [failed](#the-test-on-unseen-days-near-dominica), and the detector we use hears more there than the new one. The "control" below is our older recipe trained again. It is **not** the detector we use, which finds .36 on the same Hawaii day.

**This is a result on development sound.** The test day had been read before, and the same ship made two of the three training days. We have no fresh day, so we do not use the new networks for counting.

## The recipe

The idea of laying real calls over other real sound comes from [BirdCODE](https://www.biorxiv.org/content/10.64898/2026.07.31.742086v1) of the Earth Species Project. In one training window of ten:

1. Take 5 seconds of a real Hawaii minute with listed clicks. Lay over it dolphins, quiet sea, shrimp or sonar, so loud that the whale stands out 0 to 20 dB less.
2. **Yes:** a listed click that still stands 3 dB over the mixture and over any other peak within 2 ms.
3. **No:** a peak of the laid sound, 12 dB over the noise, 13 ms or more from any listed click, and 6 dB louder than the Hawaii sound at that moment. The last condition protects a whale that nobody listed.
4. **No weight** for everything else.

## Result

Two trainings of each kind, from the same start and with the same ordinary windows. Strict means at most 1 false click a minute in the worst kind of other sound, loose means 10, set for each network. Matches by luck are taken off.

| Training | Hawaii clicks found, strict | Loose | Planted Gulf clicks, loose | False a minute, dolphins | Quiet sea |
| --- | ---: | ---: | ---: | ---: | ---: |
| No real minutes (control) | .21, .16 | .63, .54 | .82, .80 | 9.5, 9.3 | 0.8, 0.9 |
| Real minutes, "yes" only | .66, .71 | .82, .87 | .63, .70 | **79.3, 32.8** | 21.0, 1.9 |
| **Real minutes, "yes" and "no"** | **.66, .65** | .88, .89 | .81, .80 | **11.6, 9.3** | 2.4, 1.0 |
| The same, and a second background under half of all windows | .61, .63 | .91, .92 | .80, .81 | 12.2, 7.2 | 1.1, 0.9 |

False clicks in this table are counted at the control's loose cut. The first two rows were trained on 25 December.

- **Gain at the strict cut over the control:** +.45 (+.42 to +.47) and +.50 (+.45 to +.55).
- **False clicks among dolphins,** both trainings together: 688 against 623, 1.10 times (0.75 to 1.51).
- **The second background adds nothing that we can see.** It passes the same rule, and finds .02 to .05 less at the strict cut.
- **A second program** ([check.py](check.py)) that shares no code with the reader gives .66 and .65 against .21 and .16, and 12.0 and 9.7 false clicks a minute among dolphins against 10.0.

## Where it is weak

- **Killer whales and sonar.** Looked up after the score ([after.txt](after.txt)): at the control's loose cut the new training gives 1.6 times as many false clicks in killer whales (1.0 to 2.7) and 2.7 times in sonar (1.7 to 4.3). With the second background it is 3.3 and 3.7 times. Killer whales were never laid over. At each network's own strict cut every kind stays at 1 a minute or less.
- **One of the two dolphin days carries the pass.** Without the dolphins of 18 September the ratio is 1.55, just over our limit of 1.5. Without those of 31 July it is 1.09.
- **We changed the rule for false clicks before training.** The older rule asked each training alone to stay within a quarter more. Made-up studies showed that a good network would pass it one time in five. By the older rule the new training fails.
- **Quiet sea is thin:** 48 false clicks against 23, from 14 minutes of one day. The limit was 51.

## The test on unseen days near Dominica

28 December 2026, after the result above. 27 recordings of five days that none of these networks learned from, 28.6 minutes, 2,277 clicks that people marked inside codas ([S04](../../SOURCES.md#s04-may-recordings) of 23 May 2018 and boat recordings of 2022 and 2023, [S62R](../../SOURCES.md#s62r-remote-codas)). The [plan](dominica/plan.md) was locked on our own computer after the older networks were scored there and before the new ones were.

**Failed.** Asked: a mean gain of .05 at the strict cut, above 0 without each day, and no loss when both make equally many reports.

| Seeds 1, 2 | Control | "Yes" only | "Yes" and "no" | The detector we use |
| --- | ---: | ---: | ---: | ---: |
| Marked clicks found, strict | .78, .73 | .69, .72 | .81, .79 | **.88** |
| Reports | 2,603, 2,325 | 2,603, 2,885 | 3,771, 3,638 | 3,928 |

- **Mean gain +.044.** Without 13 March 2023 it is +.003.
- **With the control's number of reports it finds .079 fewer** marked clicks. Part of the gain came from reporting more.
- **The same holds in part for Hawaii** ([in_use.txt](dominica/in_use.txt)). With as many reports as the detector we use makes there at its counting cut, "yes" and "no" finds .44 and .45, that detector .36, the control .35 and .34. That detector had heard other hours of the day as "no".
- **What this cannot tell:** only clicks inside codas are marked, so an extra report may be a hunting click or a mistake. A true gain of .04 passes this rule one time in four ([made-up studies](dominica/power.txt)).

[Full reading](dominica/result.txt) · [second count](dominica/check.txt) · [looked up afterwards](dominica/after.txt). The programs need our own files.

## Could the test have failed?

2,000 made-up studies ([rule.txt](rule.txt)): a perfect network passes in 100%, no effect in 1.4%, a gain of .25 with the control's false clicks in 85%, a gain of .12 in 52%, and the earlier "yes only" training in 0%. The test day has 23,535 clicks in 117 minutes, 15 blocks of 10 minutes, the largest 17%. The verdict stays without each block.

## What this cannot show

- **A gain at another place or from another ship.** Learning this ship or these whales would look the same. On coda clicks near Dominica the gain did not hold, see above.
- **Which part helps.** The laid sound and the "no" marks came together.
- **Truth for every click.** The listed clicks come from a program that follows them across several microphones. No expert marked them.

## Repeat it

The programs are here to be read: [marks and mixing](mixed_run.py), [reader](read_mixed.py), [pass rule](rule.py). They need our own training tables and networks, which are not public, so our numbers cannot be repeated from this page. The recipe above can be tried in any detector that gives each moment its own weight.

The plan was locked by checksum on our own computer before the training and became public after the score. The text of the first reading was lost to a file clean-up. The same locked program was run again and gave the same [table](networks.csv).

## Credit

Hawaii whales, dolphins and quiet sea: NOAA Pacific Islands Fisheries Science Center, HICEAS 2017, [S08](../../SOURCES.md#s08-hawaiian-array). Sonar and snapping shrimp: SanctSound, NOAA and U.S. Navy, [doi:10.25921/saca-sp25](https://doi.org/10.25921/saca-sp25). Killer whales: Palmer and Joy, DCLDE 2027, [doi:10.25921/15ey-mh50](https://doi.org/10.25921/15ey-mh50). Planted clicks: [SRHGOM](../../SOURCES.md#srhgom-gulf-rockhopper-recordings), [S04](../../SOURCES.md#s04-may-recordings) and [S07](../../SOURCES.md#s07-wham-clips), laid into sound of [SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) and others. Ideas: BirdCODE and synthetic scenes ([Hoffman and others](https://arxiv.org/abs/2503.00296)), Earth Species Project.
