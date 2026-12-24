# T-2730 · Surface echoes later than 90 ms slip into click counts

[#2730](https://github.com/DenisSergeevitch/whales2human/pull/2730) · @crimeacs with Claude Code · 24 December 2026 · **exploratory** · [Rules](../../experiments/echo-lines/plan.md) · [Tables and recount](../../experiments/echo-lines/)

**On deep recorders, dropping every click that follows another within 90 ms does not remove all surface echoes.** In 343 busy five-minute stretches from the Gulf of Mexico, 1.3% of the clicks we had counted as separate were echoes of another reported click (0.9 to 1.7%). In a plain loudness detector's list it was 3.8% (3.2 to 4.3%).

For work here: a faint "second whale" that keeps a fixed delay to the first may be its echo. The check needs only click times.

## How it works

A whale's gaps between clicks wander. The delay of its surface echo does not: it drifts slowly as the whale moves. So clicks and echoes fall on a line. The echo may be the louder of the two, so the search runs both ways.

| | Found | Control |
| --- | ---: | ---: |
| Half-minute windows with an echo line, 805 stretches not used for tuning | 4,726 | 86 with click times shaken by up to 20 ms (1.8%) |
| Echoes among 211,907 clicks counted as separate, our detector | 2,801 | 117 with the lines moved |
| Echoes among 353,687 separate sounds, loudness only | 13,551 | 272 with the lines moved |

There are 998 clean lines on 176 days, with 158,045 clicks. On these lines 45% of the echoes come more than 90 ms after the click.

## What this does not show

- **That a line is one whale.** Not shown, so lines are not a whale count. We ran the same rule on hydrophone 1 of nine ADEON recordings on nine days, taken from the 26 of [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060). We left out dates not on the [cleared list](../../experiments/adeon-run-types/files.txt) and dates reserved or already used in our own project. Lines appeared in 92 windows, none after shaking. But only seven clean lines on four days were left, and we had asked for ten on five, so it is **not tested**. 86.5% of their clicks shared the line's direction (mark 90%), against 68.5% of other clicks. An earlier trial gave 88% against 75%. In all 22 pairs of lines at the same time, 19 of them from one recording, both came from about the same direction: one whale by two routes, or whales close together.
- **That these are sperm whales.** Nobody marked them. Other clicking animals make echoes too.
- **Which echo it is.** We call it the surface echo, but sound that goes by the seabed and then the surface makes the same kind of line. For a whale near the surface the first surface echo comes within a few milliseconds and we would not see it. So a long delay does not prove a deep whale. It is an echo either way.
- **The full share of echoes.** Only echoes on a clean line are counted. In quieter stretches we did not search.
- **Independence.** The 90 ms rule and the detector are our own. The stretches were chosen for being loud.

## What is known already

The idea is not ours. [Ogasawara (2004)](https://doi.org/10.1109/OCEANS.2004.1406513) sorted clicks by echo delay at shallow hydrophones and found six whales, as many as were seen. [Gubnitsky, Mevorach, Tchernov and Diamant (2025)](https://doi.org/10.1109/TASLPRO.2025.3602321) use slow change of the echo delay to give clicks to whales on one hydrophone: four tracks, four whales known from photos. [Baggenstoss (2011)](https://doi.org/10.1121/1.3578454) groups clicks by whale and path. We add a count of what late echoes do to a click list on deep recorders.

## What would settle it

Recordings where the number of whales is known, from tags or photos. The rule fails if lines at the same time outnumber the whales there, or if under 90% of a line's clicks belong to one whale.
