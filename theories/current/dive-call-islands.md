# T-3049 · Is the diving call of Dominica made on other islands?

**The call has the same timing on six other islands of the Caribbean, and we found it only in groups that also use the clan call 1+1+3.** Off Dominica this quick call of five clicks speeds up: gaps of 93, 90, 73 and 68 ms. Its wearers were going down in 160 of 160 cases. Off St Vincent the gaps are 90, 92, 73 and 66 ms. Off Martinique there is none in 787 calls of five clicks. **The tables of the other islands have no depth, so that whales dive there when they make it is a guess.**

2026-12-25 · exploratory, counts by island planned · @crimeacs with Claude Code · [#3049](https://github.com/DenisSergeevitch/whales2human/pull/3049) · follows [T-1947](way-down.md) · [Program](../../experiments/dive-call-islands/count.py) · [Output](../../experiments/dive-call-islands/count.txt)

## What was known

[T-1947](way-down.md) showed that 5R1 is made on the way down, 98% of 196 calls. That 5R1 and 1+1+3 belong to the clan EC1 is [published](https://doi.org/10.1098/rsos.150372), and so is the [spread of the clans over the islands](https://doi.org/10.1098/rsos.211737). New here are the exact timing of the call by island, the zeros elsewhere, and the gap before 1996.

## The shape

Five clicks, each gap 50 to 125 ms, spread of the gaps at most a quarter of their mean, and the last two gaps together at most 0.9 of the first two. The last condition was seen on the Dominica tags in this work and then fixed. **The 160 of 160 are the calls it was seen on, so they do not test it.** Other quick even fives went down in 20 of 23, slow fives in 173 of 769.

## By island

Tables [S28V](../../SOURCES.md#s28v-caribbean-repertoires). "Shuffled" is the mean count after the four gaps of every call are put in random order.

| Place | Five-click calls | Days | Exact shape | Days with it | Shuffled | Middle gaps, ms |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Dominica | 8,838 | 104 | 1,343 | 66 | 380.9 | 94, 92, 74, 68 |
| **St Vincent** | 413 | 4 | **68** | 3 | 16.7 | 90, 92, 73, 66 |
| **Grenada** | 340 | 4 | **8** | 2 | 2.3 | 99, 97, 76, 69 |
| St Kitts | 102 | 1 | 23 | 1 | 6.2 | 103, 100, 85, 71 |
| Guadeloupe | 119 | 2 | 10 | 1 | 2.8 | 99, 100, 77, 72 |
| Antigua | 79 | 1 | 10 | 1 | 3.1 | 98, 85, 78, 70 |
| Montserrat | 184 | 1 | 7 | 1 | 2.4 | 93, 82, 75, 65 |
| St Lucia | 912 | 12 | 4 | 2 | 4.7 | no more than chance |
| Martinique | 787 | 13 | 0 | 0 | 0 | |

The plan asked for three calls on two days and more than shuffled calls give. **St Vincent and Grenada pass. The other four islands have it on one day only.** One of the St Vincent groups includes unit J, known from Dominica. Moving the limits (last condition .85 to .95, longest gap 115 to 140 ms, spread .2 to .35) leaves the picture as it is, with none off Martinique each time.

## Clan, not place

Seen after the count. Of groups with 20 or more five-click calls, 48 use 1+1+3 in a fifth of them or more, and 28 of these have at least three exact calls. **Of 18 groups without 1+1+3 none has.** Groups are not independent: some are joint meetings of the same units.

## Other seas

- **Pacific** ([S02](../../SOURCES.md#s02-pacific-codas)): 41 of 7,005, 42.9 by shuffling. The Short clan has 20 where 12.1 are expected (p .007, six or more clans looked at), all from the Galápagos in May 2014. A lead only.
- **Mediterranean** ([S782M](../../SOURCES.md#s782m-mediterranean-dialects)): 0 of 563.
- **Azores, from print:** one of two whales drawn by [Oliveira and colleagues (2016)](https://doi.org/10.1121/1.4949478) made its regular fives mainly going down, the other on reaching the surface. [Kather (2023)](http://hdl.handle.net/10400.3/6754) found no clear tie between type and dive in five whales of 2020, and none of her five-click types is quick.
- **Greece, from print:** males used the "three plus" calls going down and coming up ([Frantzis and Alexiadou 2008](https://doi.org/10.1139/Z07-114), abstract only read).

So this is no diving call of the species. Not finding it in another sea says nothing about diving there.

## Almost missing before 1996

| Days when groups used 1+1+3 | Days | With three exact calls | Exact calls | Middle gaps of 1+1+3, ms |
| --- | ---: | ---: | ---: | --- |
| 1981 to 1995 | 13 | 2 | 7 of 1,279 | 372, 353, 177, 168 |
| 2005 to 2020 | 70 | 50 | 980 of 7,427 | 368, 348, 177, 165 |

Fisher by day p = .0002, seen after the fact, and days of one meeting are not independent. The clan call is timed alike in both periods, so a different way of measuring clicks is unlikely. **Two readings stand:** the call is new, or the early boats recorded whales mostly at the surface.

## What would decide

- **Depth.** Tags on this clan off another island. The guess fails if whales make the exact shape level or going up in more than one case in ten.
- **Age.** The old calls come from the [Watkins database](../../SOURCES.md#s63w-watkins-database), whose sound is open. If whales can be heard starting a dive there, with the search clicks beginning, and the call is still missing, it is new. If no dive starts were recorded, the gap means nothing.

## Limits

No sound was heard for this page. Click times are those of the original teams. No source rows are included. Two programs written apart give the same counts, both by the same agent. The recordings off Dominica overlap those of T-1947 and W02 and are no new evidence for them.
