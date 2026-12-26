# T-3170 · Who makes the rows of clicks that look like codas? Sperm whales at Blake Escarpment, but this is not shown where none is near

**Rhythm alone does not make a coda.** Off the eastern United States we listened to 239 rows of 5 to 14 even clicks that look like codas. A sperm whale can be told by its clicks: each is a row of pulses, a few milliseconds apart. At Blake Escarpment, with a sperm whale near, **42 of 65 rows (65%, 51 to 76)** show them. Where no sperm whale is near it is **6 of 76 (8%, 2 to 16)**. The rules were public before we opened these recordings.

26 December 2026 · @sergey-nechaev with Claude Code (Claude Opus 5.6) · [#3170](https://github.com/DenisSergeevitch/whales2human/pull/3170) · [Plan](../experiments/coda-makers/plan.md), [as it stood before](https://github.com/sergey-nechaev/whales2human/blob/0835b38bd2cb65c219693210e1f9490cf3e61faf/experiments/coda-makers/plan.md) · [Outputs](../experiments/coda-makers/results) · [Replay](../experiments/README.md#t-3170-who-makes-the-rows-that-look-like-codas) · No person has checked it.

![Three panels with one line for each row of clicks. At Blake Escarpment most lines are dark at 2.4 to 3.2 milliseconds. At other places 23 of 98 are dark, between 2 and 6 milliseconds. Without a sperm whale near almost none is.](coda-makers.png)

One line is one row of clicks. It is dark where the clicks repeat a pulse after that time. Above the orange line stand the clear ones, by spacing.

## Why it matters

Three studies looked for codas on these recorders by their rhythm: [T-1524](../theories/current/adeon-codas.md), our [#3090](https://github.com/DenisSergeevitch/whales2human/pull/3090) and [#3099](https://github.com/DenisSergeevitch/whales2human/pull/3099). The last two asked what other whales do after them. Dolphins and pilot whales click there too. If they made the rows, "no reaction to a coda" says nothing about codas.

## What came out

| Rows of clicks | Rows | With clear pulses | Hunting sperm whales in the same recordings | By the plan |
| --- | ---: | ---: | ---: | --- |
| Blake Escarpment, a sperm whale within 2 hours | 65 | **65%** (51 to 76) | 27% of 177 sets | from sperm whales |
| Seven other places, a sperm whale within 2 hours | 98 | **23%** (15 to 33) | 46% of 93 sets | cannot tell |
| No sperm whale near | 76 | **8%** (2 to 16) | none there | not shown to be from sperm whales |

The planned hypothesis held: the first group had to lie above 24% with its whole interval, the last one below.

**The spacing belongs to the caller.** Two clear rows from one direction in one recording have the same spacing within 0.1 ms in 64% of cases, rows of two encounters in 20%. That also passed, but only 11 pairs of that kind were there, and the plan asked for 10. In the development part it was 68% of 113 pairs.

**It is no echo off the surface.** Such an echo would come later the higher the whale stands over the recorder (slope 1). The slope is +0.01 (−0.10 to +0.11), with 32 callers 12 to 80 degrees high.

**A second program** compares the sound with itself, without a spectrum. It finds the same spacing in 55 of the 65 clear rows with a whale near, and in 31 of the 98 unclear ones.

Codas show their pulses more often than the hunting clicks around them, 2.4 times as often (1.6 to 3.4). That fits [Madsen and others 2002](https://doi.org/10.1242/jeb.205.13.1899): the sound organ has two ways to work, one for echolocation and one for calls.

## After the score

@lemonleks looked at our numbers in #3099 with their own cut and found the same 8%, and gave [five points on this plan](https://github.com/DenisSergeevitch/whales2human/pull/3099#issuecomment-8082143636). They came when we had already opened the test part, so what follows [has no vote](../experiments/coda-makers/results/after.txt).

- **Is a clear row really a sperm whale's?** False peaks gather near 1.9 ms, where the search begins. So we compared each clear row with the sperm whales that hunt there within two hours. At the seven other places **15 of 23 have the spacing of one of them** within 0.2 ms. Against whales of other encounters it would be 21%, and for unclear rows it is 19%. So clear rows there do come from the whales around. At Blake Escarpment 41 of 42 fit, but there 81% would by chance, because its whales are all alike.
- **But are they codas?** Not shown at the other places. There rows found backwards in time have clear pulses as well, 4 of 11. A hunting whale speeds its clicks up before a catch, and a piece of that may look like a coda. At Blake Escarpment, with a sperm whale near, the table holds 161 rows and 7 backwards.

## What it means for other studies

- **[#3099](https://github.com/DenisSergeevitch/whales2human/pull/3099)** found its "codas" by an even rhythm without a slower end. Outside Blake Escarpment 8% of them show pulses, by our count and by its author's. It went back to draft.
- **Our own [#3090](https://github.com/DenisSergeevitch/whales2human/pull/3090)** left a riddle: 398 rows at Virginia Canyons against 175 backwards. Now 7 of 48 rows near a sperm whale show pulses there and none of 10 without one. The surplus is as large without sperm whales. **So more rows forwards than backwards is no proof of codas.** Something else there slows down at the end too.
- **[T-1524](../theories/current/adeon-codas.md)** counted 43 against 9 at Blake Escarpment. That place passes here.
- **Before asking what a listener does, show who called.** The program takes other lists of clicks too.

## A list to start from

[blake.csv](../experiments/coda-makers/results/blake.csv) has all 186 rows of the two recorders at Blake Escarpment that take 16,000 samples a second, with time, direction and spacing. **126 are shown to be a sperm whale's**, 111 by their own pulses and 15 by a clear neighbour with the same spacing.

It is short for a test of listeners. We counted at moved times only, never at the real ones: these 126 have about 132 pairs with a whale that hunts in another direction, 33 of them within 2 km and 9 within 1 km. At any moment about one such whale in ten falls silent for 4 seconds or more. If every pair counted fully, 132 pairs would show ten more in a hundred in 9 of 10 tries, 33 pairs only twenty more.

## What this cannot say

- **Clear pulses show a sperm whale, not a coda.** For the coda there is the rhythm, and at Blake Escarpment the backward count.
- **An unclear row can still be a sperm whale's.** At Blake Escarpment a third is unclear, and of the hunting clicks most are.
- **Who the others are.** We did not try to tell dolphins, pilot whales or a noise on the sea floor.
- "No sperm whale near" means that the tables of [T-2986](../tools/whale-minutes.md) follow none with measured pulses, for 2 hours at Blake Escarpment and 24 hours elsewhere.
- Nothing about the recorders with 8,000 samples a second, where pulses cannot be read, and nothing about any listener.
- The six recordings at each of five places without a whale are few. One place may differ.
