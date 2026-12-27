# echo-forensics
What one underwater microphone can say about a whale from echoes. Rust, no Python needed.

    cargo build --release
    echo-forensics call SOUND.flac upto=1500 steady=1 < calls.txt     has this call an echo of its own? one call per row: id, then click times in seconds
    echo-forensics track depth=880 water=water.txt < track.txt        where the whale can have been
    echo-forensics tag water=water.txt < delays.txt                   depth of a recorder that rides on the calling whale
    echo-forensics follow < curves.txt                                link the calls of one whale (rows of `call ... curve=1`, time in front)
    echo-forensics verdict < clicks.txt                               each sharp sound: click, echo, machine or undecided
    echo-forensics clicks | count | size | lines | model | locate     `echo-forensics` alone lists them all

## Give it what you know

A row for `track` is `t line_ms bounce_ms`, `-` for not measured, and then any of `angle=DEG:ERR echo_angle=DEG:ERR range=M:ERR depth=M:ERR`. Angles are above the horizon, at the microphone.
`water=` is rows of depth and speed of sound (`python3 water.py LAT LON MONTH` asks the World Ocean Atlas). `seabed=` is rows of distance and depth in evenly spaced directions from north.

The answer has two parts. **`limits` is every place that fits; use it.** The 5%, 50% and 95% columns assume that every place was equally likely before, and real whales are not spread like that: they missed the true distance in two moments out of three.

## How it did on real whales

| Test | Result |
| --- | --- |
| Echo found in the sound against the delay expected from arrival times at five hydrophones (7 whales, 93 pieces) | 74% within 30 ms with bent rays, 10% with one speed of sound, 16% with expectations swapped |
| Depth and distance from the echo line alone, 90% columns | **Failed**: true depth inside in 71%, distance in 36% (asked 80%) |
| The same with `limits` (second look at the same whales) | 92% and 93%, but the limits are nearly the whole sea |
| Landers: line alone predicts the click's angle (109 tracks, 13 days) | 97% inside, but empty: 94% with angles swapped |
| Landers: line and click angle predict the echo's angle | 81% inside, 77% with days equal, 38% with angles swapped |
| Landers: what the click angle adds | depth range from 770 m down to 150 m |
| Calls with a depth meter (one tagged whale) | **Just failed** at first: 11 of 14 right (asked 80%). 13 of 16 after a change made for speed |
| Every call we have sound for (11,342 tested) | 32 have an echo of their own that stands out, all in Dominica. 4 of 4 with a depth meter agree within 4 m |
| Neighbouring clips (14 pairs) | delays differ by 11.5 ms in the middle, 72 ms when shuffled (p .00005) |

## Limits
- An echo line alone gives neither depth nor distance. Add one more fact.
- `call` trusts your click times. If `click_db` is under 6, they do not belong to this sound.
- `follow` was made after seeing the tagged whale. It has no test of its own yet.
- Up to about 45 ms (a tag at 35 m) the click's own tail looks like an echo.
- Give a bounce only when it is known to be the seabed. A wrong one narrows the answer falsely.
- `count` and `size`: "at least two whales" is safe; "one" proves nothing; `size` favours 7 to 11 ms even in noise.
