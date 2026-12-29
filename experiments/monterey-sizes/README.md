# Do female sperm whales move with the seasons as the males do? The recordings off Monterey leave it open

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A check of published data and of a published model.

**More sperm whales are heard off California in winter than in summer. That stands. Whether the females take part in this, or only the males, these recordings do not show yet.** A [study of 2024](https://doi.org/10.1186/s40462-024-00500-x) weighs four ideas and favours one in which all whales, females and males, follow their food with the seasons. Its reasons against the idea that only the males move:

| The study says | What we found |
| --- | --- |
| **Figure 4:** small and large whales are heard in the same mix in every month. The twelve monthly curves nearly lie on each other | The twelve curves are not months. They are overlapping stretches of five to seven years. [Real months differ](#the-twelve-curves-are-not-months) |
| **Every month** has short times from click to click, of females and young (under 0.6 s), and long ones, of adult males (over 0.8 s) | One whale gives both. By the same rule both were there [within the first hour of a tag](#one-whale-clicks-fast-and-slow) on 17 of 17 large males and on 31 of 37 females |
| **A model** in which only the males move does not fit the recordings. It is 31.9 points off, the favoured one 15.6 | It keeps every whale that does not move in the south. [Let half of them live in the north,](#small-changes-turn-the-models-around) and it fits as well as the favoured one |
| **Off Alaska** too, females, young and males are there "year-round" | In the study it cites [the seasons differ:](#off-alaska-the-seasons-differ) adult males are heard most in spring and summer, groups of females in spring or autumn, and on few days |

*Points: how far the model's share of days with whales lies from the recorded one, over all months and both places (root mean square).*

This does not say that only the males move. It says that the question is open.

## The twelve curves are not months

![Left the twelve curves behind the figure, which nearly lie on each other. Right the twelve months of the calendar, which differ. June has the fewest short times, July the most](figure4.png)

*How often each time from one click to the next occurs. Left: what Figure 4 is made of. Right: the same clicks by month, without 25 to 28 July 2016, when [something ticked every half second](../monterey-accuracy-card.md).*

All 207 numbers in the authors' file behind the figure come out of these twelve stretches ([`figure4.py`](figure4.py)). We tried every stretch of whole months there is, 4,005 of them. Only these twelve give both the lowest and the highest curve. They share 61% of all clicks, so they must look alike. How it happened we do not know. The authors have not been asked yet, a letter is in preparation.

In the real months 16% of the times are under 0.6 s in June and 52% in July. **That need not be a season.** A few days can make a month: two days of July 2020 give half of July's highest point. An analysis of variance finds no difference between the months, in the study and when we repeat it (F = 1.52 and 1.34, a difference would need 1.93). But it has one number for each of 89 months, and such a test can miss much. The study also notes that the mean time does not go with the share of days with whales. That is so (R² = 0.04), but the mean cannot tell females from males, as the next part shows.

## One whale clicks fast and slow

Whales that wore a recorder. A train here is 20 clicks or more that follow each other evenly ([`sizes.py`](sizes.py), groups as in [T-4256](../../theories/current/pace-of-males.md)):

| Median time from click to click | 38 tags on females | 17 tags on males of 11 m or more |
| --- | ---: | ---: |
| Under 0.6 s, in the study "females and juveniles" | 92% of the trains | 28% |
| 0.6 to 0.8 s, "mid-size" | 7% | 45% |
| Over 0.8 s, "adult males" | 1% | 28% |

So a fast train does not mean a female, and a month with both may have had one male. A slow train is a better sign, of a male. None of these tags is from the Northeast Pacific, and a tag hears more clicks than a hydrophone far away.

## A rule makes three humps out of one

The study reads the humps at 0.5, 0.75 and 1 s as three sizes of whales. Its program rounds each time to a quarter of a second and keeps six in a row that round to the same. A whale that clicks about every 0.62 s crosses the border between two quarters again and again, and most of its clicks are dropped. Move the borders by an eighth of a second, and valleys stand where the humps were ([`humps.py`](humps.py)):

![With the borders of the study there are humps at 0.5, 0.75 and 1 s. With the borders moved there are valleys in their place. Without borders one hump is left at 0.5 s](humps.png)

That the rule favours these three paces [was known here](../monterey-accuracy-card.md#what-the-rule-does-to-pace), by @yesetsissenov.

## Small changes turn the models around

In the model 100 whales swim between two hydrophones, one in the south and one in the north. If only the males move, 50 go north for the summer and 50 stay, all of them in the south. So in winter nobody is left in the north, but the recordings from there have whales all winter. For this the model is thrown out.

We took the authors' own simulated tracks and let some of the 50 that stay live in the north, where they swim just as they did in the south ([`model.py`](model.py)):

![The model in which only males move is 31.9 points off if everybody who stays lives in the south, and 13.9 if 30 of the 50 live in the north. The model in which all follow the food is 15.6 points off](model.png)

*Shaded: 95% of 500 choices of whales.*

- With 25 to 35 of the 50 in the north it is 13.9 to 14.9 points off, a little better than the favoured model
- The gain is all in the north. Off Monterey it fits worse than the favoured one, 14.6 against 9.9 points with 30 in the north
- The favoured model gains as much from a small change: if its northern hydrophone hears a fifth further, it is 13.1 points off

**So the fit does not decide between the two.** It depends on where one lets the whales live and how far one lets the hydrophones hear, and nobody knows either.

## Off Alaska the seasons differ

[Posdaljian and others](https://doi.org/10.1371/journal.pone.0285068) sorted the whales of the Gulf of Alaska into presumed groups of females and presumed adult males, by the pace of the clicks and with a check of sizes. They write that the peaks of the two "rarely overlapped". We counted [their open table](https://doi.org/10.5061/dryad.4tmpg4fg2) at the three places with all months ([`north.py`](north.py)), percent of the days:

| | December to February | March to May | June to August | September to November |
| --- | ---: | ---: | ---: | ---: |
| **Groups of females:** continental slope (CB) | 1 | 3 | 1 | 2 |
| Pratt Seamount (PT) | 4 | 20 | 2 | 4 |
| Quinn Seamount (QN) | 4 | 6 | 9 | 15 |
| **Adult males:** continental slope (CB) | 29 | 59 | 63 | 45 |
| Pratt Seamount (PT) | 10 | 10 | 13 | 9 |
| Quinn Seamount (QN) | 8 | 32 | 37 | 13 |

If females and males moved north together for the summer, their rows would rise and fall together. On the slope and at Pratt the females are heard most in spring and less in summer. At Quinn both rise towards summer, but in autumn the females go on rising while the males fall. Females are heard on few days, so all this is thin.

## What would decide it

- **The size of each whale,** from the short time between the pulses inside its clicks. The sound off Monterey is [open](https://registry.opendata.aws/pacific-sound/), also at 256,000 samples a second. It needs a trial first, because the clicks of far whales may be too faint for it
- **The same whales in both places:** photographs, tags, genes
- **Not the click pace at this one hydrophone.** A day on which nine in ten trains are fast would be a good sign of females: that is so in 81% of the stretches of 20 trains from females and in 2% of those from large males. We had [planned to count](plan.md) such days in winter and in summer. Made-up histories show that even eleven years would mostly leave the question open, so we did not

## What stands

- More days with whales off Monterey in winter, and in the Gulf of Alaska in summer
- In both places whales are heard in every month of the year
- The authors published their tables, sounds and programs. That is why this could be checked

## Repeat it

```sh
git clone https://github.com/woestreich/cachalot_seasonal && git -C cachalot_seasonal checkout 3b83f194c4
python3 figure4.py cachalot_seasonal/outputs/files/acoustic_outputs figure4.png
python3 model.py cachalot_seasonal model.png
python3 humps.py cachalot_seasonal/data/BLED humps.png
python3 north.py AllSites_HourlyBinaryData.csv
python3 sizes.py tags clall.txt
python3 sizes.py try clall.txt
```

You need numpy, scipy, pandas, numba and matplotlib. Data: William Oestreich and others, MIT licence, [S470O](../../SOURCES.md#s470o-monterey-catalogue). Natalie Posdaljian and others, CC0, [S2672G](../../SOURCES.md#s2672g-gulf-of-alaska-recorders). Tiago A. Marques and the tag teams, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), no licence, so only numbers for whole groups stand here. Eight of the tags on females are repeats on the same animals. The finder of trains is by @yesetsissenov. GPT-6.3 Astra found what Figure 4 is made of and where the model keeps its whales, and attacked this page twice. We checked both findings with programs of our own.
