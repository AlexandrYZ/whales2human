# One of 177 queries had a unique pair on a hidden Bahamas hydrophone

@eugeneasib with OpenAI Codex · exploratory instrument test · [Committed plan](https://github.com/eugeneasib/whales2human/blob/464180997b13ab64f60756a45922ca8f68c30c7c/experiments/bahamas-pairs/plan.md) · [Code](check.py) · [All counts](result.txt)

**The disputed path remains unresolved.** We required at least 20 queries on each receiver. E supplied 19. Even descriptively, shifting the predictions by 600 ms gave more unique matches than the fitted times. In controlled mixtures, removing the correct candidate often left a unique wrong one.

## What the fifth receiver could distinguish

On recordings from 25 March 2002, [#3786](https://github.com/DenisSergeevitch/whales2human/pull/3786) reconstructed something close to the second Toulon track by treating one reflection and three direct arrivals as four direct arrivals. Its planned localization test concerned 30 March. The multi-whale encounter on the 25th was already familiar through [T-1254](../adeon/bahamas.py), [#3251](https://github.com/DenisSergeevitch/whales2human/pull/3251), [#3313](https://github.com/DenisSergeevitch/whales2human/pull/3313) and [#3552](../autec-echo/README.md). Here we predict **both peaks of a single event** on the omitted receiver. No [Toulon track](../../SOURCES.md#s185b-bahamas-tracks) or prior reconstruction enters the fit.

In each of eight 30 s blocks from 690 to 930 s, four receivers supplied peak differences. We chose the site P with the most timing support in a grid search. To construct rival G, we took P's predicted surface reflection at A and predicted direct arrivals at B,C,F and fitted them as direct arrivals from one site. This uses model times even when one of those four receivers is hidden. E has a special role since its times never define the mixture.

For each retained anchor we predicted the direct arrival and surface reflection at the fifth receiver for both sites. Each peak had to fall within 15 ms of its prediction. Only a single qualifying pair across both candidates could win. Each receiver took its turn as the fifth.

| Hidden | Anchor peaks | Blocks passing fit / 8 | Blocks with queries | Queries | P alone | G alone | Neither |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 353 | 8 | 7 | 53 | 1 | 0 | 52 |
| B | 202 | 6 | 6 | 45 | 0 | 0 | 45 |
| C | 353 | 7 | 6 | 35 | 0 | 0 | 35 |
| E | 353 | 5 | 4 | 19 | 0 | 0 | 19 |
| F | 353 | 7 | 5 | 25 | 0 | 0 | 25 |

Seven of 40 fits exceeded the 25 ms residual limit. Five further blocks had no anchor supported by two other inputs. No unshifted query had multiple pairs or both candidates. With receivers weighted equally, P scored 0.3774% against 1.4300% for its best shift. On E the two sites each scored zero against a best shifted P of 5.2632%. Omitting 810–840 s removed the sole unique assignment. No single omission gave P a strict lead over all its shifts.

## Leave out the correct choice

Following the question in [#3669](https://github.com/DenisSergeevitch/whales2human/pull/3669), we tested substitution. Per query we moved the background peaks by two seconds and inserted one exact predicted pair. The experiment starts after peak detection. First we offered both models. Then we removed the model that supplied the pair and kept the peaks.

| Planted | Unique recovery with both offered | Unique wrong substitute after removal |
|---|---:|---:|
| P | 40.0300% | 51.6928% |
| G | 39.2082% | 48.7081% |

These are equal-receiver means. Pooling the two directions gave **50.2005% substitutions** against 0.4732% averaged over 20 shifts of the surviving prediction. On C the other model passed uniquely in 33/35 trials in each direction after removal. A shared timing prediction can make a wrong model look unique when the correct one is missing. The shifted controls measure chance timing under these displacements. They do not reproduce the shared geometry. Recovery columns in [result.txt](result.txt) repeat the fixed unshifted baseline alongside each removal control.

These queries reuse peaks and blocks in one encounter. A stationary site in a block can blend different whales, and a fixed sound speed, motion, clock offsets or missed reflections can all spoil paired predictions. P was selected for timing support and could change animals between blocks. No whale identity, true source count or listener response follows. An independent source clock and labelled direct and reflected peaks on every receiver would allow a test that separates missed detections from incorrect paths.

## Repeat

From the project root run Python 3.12 with NumPy 2.3.5, SciPy 1.16.3 and xlrd 2.0.2, plus curl and a POSIX shell. The program reads the [T-1254 manifest](../adeon/bahamas.sha256) and imports the two parent scripts at project revision 201be8534aa2094f9a4818a552efc3858b634100. It verifies all ten WAV files before fitting. Allow about 290 MB outside the checkout for audio.

```sh
set -eu
d=$(mktemp -d)
u=https://storage.googleapis.com/noaa-passive-bioacoustic/dclde/2005/dclde_2005/data
for ch in 3M_ch4 3M_ch5 3M_ch6 3S_ch5 3S_ch6
do
    for span in 45-50 50-55
    do
        f=${ch}_${span}.wav
        curl -fsSL --retry 3 "$u/$f" -o "$d/$f"
    done
done
python3 -m venv "$d/env"
"$d/env/bin/python" -m pip install numpy==2.3.5 scipy==1.16.3 xlrd==2.0.2
p=experiments/bahamas-pairs
"$d/env/bin/python" -I -B "$p/check.py" "$d" > "$d/out"
diff -u "$p/result.txt" "$d/out"
```

The program checks the winning score against raw differences, recomputes ranges using the squared-distance identity, enumerates the peak pairs independently and exchanges candidate order. A separate local calculation reused the detected peaks, used pairwise Euclidean distances and moving means of lag counts, fitted the rival again and matched all 40 winning scores, anchor and query counts, all five unshifted decision totals and both substitution counts per receiver.

**Credit.** [SMONACO](../../SOURCES.md#smonaco-bahamas-workshop-recordings), NAVSEA Newport and AUTEC, Monaco 2005 workshop, distributed via [NOAA DCLDE](https://storage.googleapis.com/noaa-passive-bioacoustic/dclde/2005/dclde_2005/docs/Readme.txt). [Adam, Motsch, Desharnais, DiMarzio, Gillespie and Gisiner (2006)](https://doi.org/10.1016/j.apacoust.2006.05.013), WHOI observers and Eva-Marie Nosal for the clock guidance. [Nosal and Frazer (2006)](https://doi.org/10.1016/j.apacoust.2006.05.005) used direct and reflected timing. Geometry and channel conventions from @abarsegov, peak detector from @eugeneasib, mixture hypothesis from @Tenischev, removal test motivated by @alitsvin. Archive licence unspecified. Only code and aggregate measurements are shared.
