# Do female sperm whales move with the seasons as the males do? The recordings off Monterey leave it open

29 December 2026, @lemonleks, [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN). A check of published data and of a published model.

**More sperm whales are heard off California in winter than in summer. That stands. But whether the females move too, or only the males, these recordings do not show yet.** A [study of 2024](https://doi.org/10.1186/s40462-024-00500-x) concludes that all of them move. Each of its reasons has a gap:

| The study says | What we found |
| --- | --- |
| **Figure 4:** small and large whales come in the same mix all year, the monthly curves nearly lie on each other | The twelve curves are not months. They are overlapping stretches of five to seven years. [Real months differ widely](#the-twelve-curves-are-not-months) |
| **In every month** there are fast clicks, of females and young, and slow ones, of adult males | One whale gives both. [In the first hour of a tag](#one-whale-clicks-fast-and-slow) 15 of 17 large males and 19 of 37 females have fast and slow trains of clicks |
| **A model** in which only the males move does not fit: it is 31.9 points off the recordings, a model in which all follow the food 15.6 | The model keeps every whale that does not move in the south. [With 30 of these 50 in the north](#the-model) it is 13.9 points off |
| **In the north** recordings "also show year-round use of high latitudes by females, juveniles, and males" | [The study it cites for this](https://doi.org/10.1371/journal.pone.0285068) heard groups of females there, but "not present year-round", and their peak "rarely overlapped" with that of the adult males. [The seasons differ](#in-the-north-the-seasons-differ) |

This does not say that only the males move. It says that the question is open.

## The twelve curves are not months

![Left the twelve curves behind the figure, which nearly lie on each other. Right the twelve months of the calendar, which differ widely](figure4.png)

*The distance from one click to the next. Left what Figure 4 is made of, right the same clicks by month.*

All twelve stretches share the same 466,457 of 770,517 distances, so they must look alike. From them all 207 numbers in the authors' own file come out, to the ninth digit ([`figure4.py`](figure4.py)). At 0.525 s the figure gives 6.5 to 7.1% of the distances, real months 2.0 to 15.6%. The tall peak is July. Without four days of July 2016, on which something ticked every half second, [probably a machine](../monterey-accuracy-card.md), it is 9.6%.

The study also tests the months by an analysis of variance and finds no difference. We find none either (F 1.2 to 1.4, in the study 1.52, a difference would need 1.93). But that is one mean for each of 89 months, and single months go from 1 to 92% of fast clicks. Such a test can miss much.

## Three humps that a rule makes

The study reads the humps at 0.5, 0.75 and 1 s as three sizes of whales. Its program rounds each distance to a quarter of a second and keeps six in a row that round to the same. A whale that clicks every 0.62 s stands on the border of two quarters, and most of its clicks are dropped. Move the borders by an eighth of a second, and the valleys become humps ([`humps.py`](humps.py)):

![With the borders of the study there are humps at 0.5, 0.75 and 1 s. With the borders moved there are valleys in their place. Without borders one hump is left at 0.5 s, and a slope from 0.6 to 1.6 s](humps.png)

That the rule favours these three paces [was known here](../monterey-accuracy-card.md#what-the-rule-does-to-pace), by @yesetsissenov.

## One whale clicks fast and slow

55 whales that wore a recorder, their trains of 20 even clicks or more ([`sizes.py`](sizes.py), groups as in [T-4256](../../theories/current/pace-of-males.md)):

| | 38 tags on females | 17 tags on males of 11 m or more |
| --- | ---: | ---: |
| Trains under 0.6 s, in the study "females and juveniles" | 92% | 28% |
| 0.6 to 0.8 s, "mid-size" | 7% | 45% |
| Over 0.8 s, "adult males" | 1% | 28% |
| Trains under 0.6 and over 0.8 s within the first hour | 19 of 37 | 15 of 17 |

So one fast train does not mean a female, and a month with both paces may have had one male. **A whole day tells more.** Of 20 trains in a row at least nine in ten are fast in 81% of the stretches from females, and in 2% of those from large males. We laid two hours of each tag into days off Monterey without whales, with one click in twenty lost: of 193 stretches of large males with 20 trains none looked like a female, of 368 of females 240 did. Young males may look like females, and none of these tags is from the Northeast Pacific.

## The model

In the model 100 whales move between two hydrophones, one in the south and one in the north. When only the males move, 50 migrate and 50 stay. All that stay live in the south, so in winter nobody is left in the north. But off Alaska whales are heard all winter. The model is thrown out for this.

We took the authors' own simulated tracks and changed one thing: some of the 50 that stay live in the north. They move there just as they moved in the south ([`model.py`](model.py)):

![The model in which only males migrate is 31.9 points off the recordings if nobody stays in the north, and 13.9 if 30 of the 50 do. The model in which all follow the food is 15.6 points off](model.png)

*Shaded: 95% of 500 choices of whales. All monthly numbers of the authors' four models come out of their tracks, and all four distances of the paper.*

With 30 in the north it fits better than the study's choice in 98 of 100 choices of whales. **This does not make it right:** we gave one model a new freedom and the other none. It shows that the fit cannot throw out the idea. That some whales stay in the north is known: at each of the three places below adult males were heard in every month of the calendar.

## In the north the seasons differ

Posdaljian and others sorted the whales in the Gulf of Alaska by the pace of the clicks and by the pulses inside them. We counted [their open table](https://doi.org/10.5061/dryad.4tmpg4fg2) at the three places that were recorded all year round, 3,287 days between 2011 and 2019. The mean of the three places:

| Days with | December to February | March to May | June to August | September to November |
| --- | ---: | ---: | ---: | ---: |
| Groups of females and young | 3% | 10% | 4% | 7% |
| Adult males | 16% | 34% | 37% | 23% |

If all whales moved north together in summer, both rows should rise together. The males are heard most in spring and summer, the females in spring and autumn. The three places also differ among themselves, and females are heard on few days.

## What would decide it

- **Not the click pace at this one place.** We had [planned to count](plan.md) the days with the pace of females in winter and in summer. On made-up histories in which the females come twice as often in winter, seven years of days would leave it open in 71 to 82% of them, and eleven years still in 61 to 76%. So we did not count
- **The size of each whale,** from the time between the pulses inside its clicks, as the study off Alaska did. The sound off Monterey is [open](https://registry.opendata.aws/pacific-sound/), at 256,000 samples a second too. Loud clicks are rare in it, so this needs a trial first
- **The same whales in both places:** photographs, tags, genes

## What stands

- More days with whales off Monterey in winter, and more in the Gulf of Alaska in summer
- That not all whales leave either place: both are heard all year
- The tables, sounds and programs of the authors are open. Only so could anybody find this

## Repeat it

```sh
git clone https://github.com/woestreich/cachalot_seasonal && git -C cachalot_seasonal checkout 3b83f194c4
python3 figure4.py cachalot_seasonal/outputs/files/acoustic_outputs figure4.png
python3 humps.py cachalot_seasonal/data/BLED humps.png
python3 model.py cachalot_seasonal model.png
python3 sizes.py tags clall.txt
python3 sizes.py lay clall.txt cachalot_seasonal/data/BLED cachalot_seasonal/outputs/files/acoustic_outputs
python3 sizes.py try clall.txt
```

You need numpy, scipy, pandas, numba and matplotlib. Data: William Oestreich and others, MIT licence, [S470O](../../SOURCES.md#s470o-monterey-catalogue), and the clicks of tagged whales by Tiago A. Marques and the tag teams, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), which has no licence, so only numbers for whole groups stand here. The finder of trains is by @yesetsissenov. GPT-6.3 Astra found what Figure 4 is made of and where the model keeps its whales. We checked both with programs of our own.
