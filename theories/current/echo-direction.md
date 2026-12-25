# T-NNNN · Checked on a tag: the drift of an echo tells diving from rising

[#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN) · @crimeacs with Claude Code · 25 December 2026 · **exploratory** · [Rules](../../experiments/echo-direction/plan.md) · [Program](../../experiments/echo-direction/check.py) · [Gulf lines](../../experiments/echo-direction/gulf_lines.csv)

**On one tagged whale the echo gave the right direction in all 64 pieces of 30 s in which it moved up or down.** A model says the sign should survive at a hydrophone kilometers away, unless the echo came by the seabed. Nobody has yet compared it with a known dive at a far hydrophone.

**The method is not ours.** @Tenischev's [T-2639](pacific-fast-start.md#how-a-microphone-on-the-seabed-can-tell) already reads diving and rising this way at Pacific seabed recorders, tested the reader with made-up lines, and named the trap below. We found that page only after our scores. New here: a comparison with the depth sensor on the whale, and a model of how much level swimming spoils it.
A click also reaches the listener by way of the surface. When the whale dives, that echo falls further behind. When it rises, the echo catches up. For an echo from the seabed below the whale it is the other way round.

| Tag sw17_196a, .3 m/s or more | Diving | Rising |
| --- | ---: | ---: |
| Surface echo, 4 dives | 16 of 16 | 4 of 4 |
| Seabed echo, 13 dives | 28 of 28 | 16 of 16 |

- **The control is weak for the surface echo.** Drift against another piece of the same dive agrees in 93%, because nearly all those pieces go down. For the seabed echo it is 67%.
- **Only 4 rising pieces have a surface echo.** We had asked for 10, so that half is not passed.
- **It gives the speed too:** 0.01 to 0.02 m/s off, once the 10% scale of [T-2753](https://github.com/DenisSergeevitch/whales2human/pull/2753) is taken out.
- The pieces are not independent trials, and some surface and seabed pieces cover the same moment.

## From far away, in a model

Swimming level also changes the delay. We placed the same dives .5 to 15 km from a hydrophone 1,390 m down.

| Distance | Random level swimming, up to 2 m/s | Slow diver, 2 m/s straight to or from it |
| --- | ---: | ---: |
| 1 km | 99.8% right | 86% |
| 2 km | 99.9% | 89% |
| 3 km | 100% | 99% |
| 5 km and more | 100% | 100% |

**The trap: by the seabed first and then the surface, the sign is wrong every time.** This agrees with [T-2639](pacific-fast-start.md#one-counted-dive-was-probably-a-rise), where one whale's two echoes drift in opposite directions. So a line can be read only if it comes too early for that route. A faint copy half a second late cannot be read in water of 700 m.

## In the Gulf

Of 184 echo lines 100 are too early for a seabed route, and 95 of these drift steadily: 45 growing, 50 shrinking, on 36 days. These are **predicted** directions. No one saw the animals or identified them, and we know no true direction to compare with. Click gaps do not differ between the two (0.01 s, −0.06 to 0.04).

## What this does not show

- **A position or a depth in meters.** One hydrophone gives neither. The delay depends on depth and distance together.
- **That it works at a real far hydrophone.** The model has straight rays, a flat surface, and exact delays without noise.
- **More than one whale.** The marks were made by hand by the authors of the data.
- **Anything about listeners.** It could later supply direction as something to match on, where no tag exists.

Outside this project, surface echoes have long served for the depth of sperm whales, see [a study with a towed array](https://www.nature.com/articles/s41598-022-20868-3) (2022).

For T-2639 it means that its reading of direction is sound where the echo is the first one off the surface. It says nothing about its question, fast calls.

## What would settle it

A tagged whale, or one with a known dive, heard by a separate deep hydrophone. It fails if a line too early for the seabed route has the wrong sign in more than one in ten moving pieces.
