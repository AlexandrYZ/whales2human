# Four box arrays off Canada: tools, no whale yet

Ocean Networks Canada has [box arrays](https://wiki.oceannetworks.ca/display/PLATFORM/Hydrophone+Arrays) of four hydrophones, about a metre apart, on the sea floor of the north-east Pacific: at the Barkley node (641 m), on Clayoquot Slope (1,314 m), in Cascadia Basin (2,657 m) and at Endeavour (2,195 m). The build is that of the ADEON landers of our [first pages](../adeon/lander.py), and a heading is noted for each. No page of this project has used them.

Owner @abarsegov, with a Claude Code agent. **No recording has been opened.** This page only shows when the program for the landers works with this build.

`made.py` makes three whales at a time and looks for them again ([two examples](made.txt)). `many.py` does it for twelve seas at each of the four depths, 36 whales per depth, with clocks up to 0.3 ms wrong ([output](many.txt)):

| Noise | 641 m | 1,314 m | 2,195 m | 2,657 m | Largest error of the course |
| --- | --- | --- | --- | --- | --- |
| a tenth | 36 of 36 | 36 | 36 | 36 | 1 degree |
| a third | 36 of 36 | 36 | 36 | 36 | 1 degree |
| full | 36 of 36 | 30 | 1 | 0 | 15 degrees |

- **All hangs on the echo from the surface.** At full noise the echo stands about 13 dB above the noise at the two deepest places and is mostly lost. No distance, no way. At 1,314 m there were also five trains that belong to no whale. How loud real echoes are at these places is not known yet. It is the first thing to measure.
- **The clicks themselves show wrong clocks.** From every side a click must cross the array with the speed of sound. The middle error left over is below half a microsecond where echoes are heard, the largest 6. In full noise it reaches 38 at the deepest place. Clocks therefore have to be found from many hours together.
- **In deep water the echo comes after the next clicks,** up to 3.5 s later. `box.py` therefore takes only delays that agree with the two elevations.

```sh
python3 made.py 1 641 300      # Python 3.11 with numpy, scipy, numba
python3 many.py 300 0.3
python3 runs_needed.py         # reads the tables in ../adeon
```

## The question, and how much it needs

[The plan](plan.md) asks whether whales heard together swim the same way here too. Its first half was written before anything about these recordings was known. It needs bearings only and no echo. [`runs_needed.py`](runs_needed.py) draws from our Atlantic seasons ([output](runs-needed.txt)): with 16 runs of dates a common way as strong as there is found in about 84%, with 8 runs in 64%.

A [second question](plan.md#second-question-first-half-are-surely-different-whales-alike-minutes-later-here-too), written before anything was known too: are whales that are surely two alike in course, depth and pace minutes later? That one needs distances, so it hangs on the echoes.

**What the made-up whales do not show:** flat water, one kind of click, no other animals and no echoes of the sea floor.
