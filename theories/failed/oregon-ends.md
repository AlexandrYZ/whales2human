# T-2782 · Hunts of two sperm whales off Oregon do not end together the way the Gulf suggested

**Not as strongly as asked.** When two sperm whales hunted at the same time off Oregon, their clicking ended within five minutes of each other in **301 of 1,267 pairs. Hunts of the same lengths, dealt at random, give 287.3.** That is 1.1 more in 100 pairs (-0.9 to +3.2, p = .16). The Gulf of Mexico had [suggested 8.0](../current/joint-silence.md). Through our program that would look like about 5.5, which lies above our range.

**A weak habit stays possible.** The range allows up to about 5 in 100 before losses. Without the ends we trust least (asked after the score) it is +2.1 (-0.5 to +5.5). We cannot tell that from nothing.

**This does not contradict the Gulf result.** That one was undecided, and its range (-0.7 to +16.9) includes ours. Another sea and other whales may differ.

@solucas1 with Claude Code (Claude designed and ran it, a separate Claude agent looked for errors before publication), [#2782](https://github.com/DenisSergeevitch/whales2human/pull/2782) · [plan, public before the score](../../experiments/oregon-ends/plan.md) · [output](../../experiments/oregon-ends/output.txt) · [replay](../../experiments/README.md#hunts-off-oregon-ending-together)

## Why

[T-1229](../current/companion-stop.md) left a lead from tagged pairs: once a companion falls silent, a whale ends its own hunt sooner, if the two began 3 to 15 minutes apart. [T-2599](../current/joint-silence.md) asked it of hunts heard by moored arrays in the Gulf, could not decide, and asked for about twice as many new days, with ends in rising noise left out beforehand. This is that test, on another recorder in another ocean with five times as many pairs. No encounter is shared.

The sound comes from the seabed station of the US Ocean Observatories Initiative off Oregon, 581 m deep. Two hydrophones one metre apart give each whale a small delay, and that tells whales at different angles apart. The click finder is that of [T-1778](../../experiments/oregon-pair/README.md) by @yesetsissenov.

## The test

A hunt is a track of steady clicks from one delay for 8 minutes or more. A pair is two tracks from clearly different delays, heard at once for five minutes or more. Left out beforehand: echoes, tracks cut by gaps, tracks that seem to resume, uneven tracks (chance rhythms, as [@abarsegov found among dolphin clicks](https://github.com/DenisSergeevitch/whales2human/pull/2560)), the station's own knocking, and ends in rising noise. For chance, the lengths of the hunts that began in the same four hours are dealt anew over their beginnings.

**8,945 of the 10,368 five-minute slots of 36 days (86%), in 16 stays of whales, October 2023 to August 2024, 684 GB of sound.** That is all the archive lists for both hydrophones. 18 days are complete. The thinnest are 20 July (19 of 288 slots), 5 July (53) and 24 November (109). Six of the 8,945 hold under 30 s of sound and were left out, so [count.txt](../../experiments/oregon-ends/count.txt) sums to 8,939. Missing slots are gaps, and hunts that begin or end at a gap were left out. 1,478 hunts on 35 days in 15 stays were kept.

**How the sound was fetched:** by our program from the [raw data archive](https://rawdata.oceanobservatories.org/files/CE04OSBP/LJ01C/) of the Ocean Observatories Initiative, on 24 December 2026, six files at a time, and not kept. The `robots.txt` of that server turns away all automated access. OOI's own [help page](https://oceanobservatories.org/knowledgebase/how-do-i-download-an-entire-raw-data-directory/) tells users to download whole folders with `wget -r -np -e robots=off`. We read both only after the maintainer pointed to the first.

| | Near ends | Expected | More in 100 pairs, 95% over stays | p |
| --- | ---: | ---: | --- | ---: |
| **Planned: ends within 5 minutes** | **301 of 1,267** | **287.3** | **+1.1 (-0.9 to +3.2)** | **.16** |
| Without the day with most pairs | 264 of 1,131 | 258.1 | +0.5 (-1.9 to +3.0) | .32 |
| Without the stay with most pairs | 221 of 899 | 214.0 | +0.8 (-1.9 to +3.7) | .28 |
| Without ends at seams of files | 224 of 912 | 208.1 | +1.7 (-0.5 to +4.0) | .098 |
| *No vote:* within 2 minutes | 130 of 1,267 | 117.3 | +1.0 (-0.1 to +3.9) | .11 |
| *No vote:* within 10 minutes | 548 of 1,267 | 529.8 | +1.4 (-0.1 to +3.5) | .13 |
| *No vote:* only tracks with clicks in 70% of the windows or more | 53 of 212 | 45.4 | +3.6 (-1.1 to +10.4) | .12 |
| *No vote:* begun under 3 minutes apart | 48 of 182 | 47.5 | +0.3 (-8.0 to +7.7) | .49 |
| *No vote:* begun 3 to 15 minutes apart, the lead of T-1229 | 127 of 533 | 132.2 | -1.0 (-4.9 to +2.8) | .70 |
| *No vote:* begun 15 minutes apart or more | 126 of 552 | 107.9 | +3.3 (-0.9 to +7.8) | .021 |

**The lead of T-1229 is not seen.** Pairs begun 3 to 15 minutes apart end together no more often than chance. Those were tagged companions. Here we do not know who belongs together.

**One line has a small p,** hunts begun 15 minutes apart or more. That band was also the largest in the Gulf. Its range includes 0, and it is one of ten side counts, so we note it and claim nothing. The three not in the table lie between +0.6 and +1.5: lengths dealt over the whole day +0.7, earlier dates +1.5, later dates +0.6.

## Could the test see it?

- **A hunt with a known end.** We copied two real whales into other hours of a spent day, as faint as the middle whale there. The program found 38 of 46 ends within 150 s. So it sees both ends of a pair in about 0.68 of cases, and a habit of 8 in 100 looks like 5.5. Both whales clicked steadily, so this is a good case. Joint ends were found a little less often than others (the second whale in 8 of 12 against 10 of 11), too few to tell.
- **A tracker that loses more whales.** Asked by the reviewer after the score: in 1,000 made-up worlds each, a habit of 8 in 100 still looks like 6.1 if 27% of the ends are false, as may be the case here (see below), and like 4.6 if half of them are. Our upper end of 3.2 or less came out in none and in 1.4% of them ([output](../../experiments/oregon-ends/after.txt)). That is the mild case, where a false end comes early by chance. **In the strict case** a whale with a false end shows no habit at all. Then the 8 looks like 4.4 at 25% false ends, 3.8 at 30% and 3.2 at 35%, and our upper end comes out in 1.1%, 1.8% and 4.8% of the worlds ([output](../../experiments/oregon-ends/sound-check/worlds.txt), added on 25 December). So the verdict holds up to about 30% of false ends. The real share is not known.
- **A planted habit.** If one whale in ten followed another's silence within three minutes, the score would say so in 90% of 2,000 made-up worlds (losses included, as a lower rate of following). With no habit it does so in 3%. At one in twenty it does in 45% of 200 worlds, so that size is not excluded.

## Trying to explain it away

- **Ends that are not ends.** At 392 of the 1,478 ends, clicks go on at that delay at half the rate or more. There the program lost the whale, or another whale was at the same angle. Such false ends would hide a habit. Asked after the score: without them **+2.1 (-0.5 to +5.5)**, 171 of 682 pairs, p = .081. With a softer limit +1.1 (-1.9 to +4.4), with a harder one +2.5 (-0.8 to +7.1). None is clear of 0, and all middles lie well under 8. But the upper ends reach 5.5 and 7.1, so the clean tracks alone would not exclude the size of the Gulf. The rise itself is no sign of a hidden habit: leaving out 392 tracks at random gives +2.1 or more in 20% of 2,000 tries.
- **Echoes left?** They would add joint ends. In the kept pairs, clicks repeat each other no more than when one track is moved by 30 to 60 s.
- **File joins.** 8.7% of ends lie in the last 20 s of a file, 6.7% by chance. Our first limit for this was 10%. After eight days it stood at 11% ([plan](../../experiments/oregon-ends/plan.md), gate 4), so we made the rule for "together" stricter before any two ends were compared.
- **Beginnings** within 5 minutes: 275, 287.9 expected. No sign that whales begin together either.
- **Second program,** written from the plan with another way of dealing: 301 of 1,267, 287.5 expected, +1.1 (-1.1 to +3.0).

## Limits

- No whale was seen. The end of a track is the end of steady clicks from one angle, not a dive to the surface.
- There is no distance. Companions cannot be told from strangers kilometres apart, and a habit of close companions would be thinned out. Two whales at nearly the same angle are one track or no pair, so whales side by side are not tested at all.
- Twelve of the 36 dates were added when 17 had been read, because the test was too weak. No real ends had been compared then.
- The clock rule was mended once for the days of 2023, a check for echoes was added and a second score, on which whale stops early, was dropped because made-up worlds showed it could not tell (its number stands in the output and is not to be read). All of this also came before the score.
- The clicks were found by a program. Nobody has listened to this sound. **No end of a track has been compared with the sound yet,** which the maintainer asked for. The [rules and the sample](../../experiments/oregon-ends/sound-check/plan.md) for that are fixed. If more than about 30% of the ends may be false, the verdict becomes undecided.
- Four of the 15 stays hold most pairs, 368 of 1,267 from one of them.

## What would settle the rest

Pairs whose distance is known, or tagged companions. More days of this kind would only narrow a small number further. Do not rescore these days with other windows.

This material is based upon work supported by the [Ocean Observatories Initiative](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), a major facility fully funded by the US National Science Foundation, and the Woods Hole Oceanographic Institution OOI Program Office.
