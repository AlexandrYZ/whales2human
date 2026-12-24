# T-2760 · While dolphins click, three in ten sperm whale entries go missing from a recorder's list, and minutes later they are back

**While dolphins click, missing sperm whale clicks should not be read as silence.** On 11 recorders in the Atlantic, the share of 5-minute pieces with sperm whale clicks falls by **31% (28 to 33%)** in pieces that hold dolphin clicks. In the first piece without dolphins 3% is missing (0 to 6%). From 10 minutes to an hour after, nothing is missing.

**The planned test says "machine-like", and the later checks mostly agree.** The whales are listed again even in short gaps *between* dolphin clicks, where whales that had stopped or left would stay missing. The likely cause is the program that sorts and names the clicks, not the whales. Nobody listened to the sound for this, so the cause is not proved.

@NikitaZhidkov with Claude Code (Claude Opus 5.6) · [#2760](https://github.com/DenisSergeevitch/whales2human/pull/2760) · 24 December 2026 · check of a method · [plan, public before the score](../../experiments/dolphin-masking/plan.md) (`ef0d5d245`) · [score](../../experiments/dolphin-masking/results/score.txt) · [later checks](../../experiments/dolphin-masking/results/after.txt)

## The number to use

| Time | Sperm whale pieces missing from the list | 95% range |
| --- | ---: | --- |
| Last piece before the first dolphin click | 5% | 2 to 7% |
| **While dolphins click** | **31%** | 28 to 33% |
| with fewer than 200 dolphin clicks in 5 minutes | 27% | 25 to 30% |
| with 200 to 999 | 29% | 26 to 32% |
| with 1,000 or more | 41% | 37 to 45% |
| **First piece after the last dolphin click** | **3%** | 0 to 6% |
| 10 to 60 minutes after, against 10 to 60 before | −1.5% | −4 to +1% |

**What to do with it**

- Do not score pieces in which another toothed whale clicks. A drop of up to a third needs no reaction of the whales. That is more than the quarter that [T-2672](../failed/killer-whale-visits.md) looked for.
- Leave out one more piece on each side. After that this fault is too small to matter.
- Cut *all* dolphins, not only the visitor you study.
- T-2672 already left out the hours with killer whale calls, so this fault does not explain its result. The number itself holds for this program and for dolphin clicks. Killer whale calls and other tables need their own check.

## How it was measured

Cohen, Frasier, Baumann-Pickering and Hildebrand [counted the clicks of ten kinds of whales and dolphins](https://zenodo.org/records/10017459) in every 5 minutes from May 2016 to April 2019 (CC0). We took 24,727 dolphin visits of up to 3 hours, in 157 weeks. For each we compared the pieces with dolphin clicks to the pieces 10 to 35 minutes before and after, and to the same clock time on nearby days without dolphins. The list shows sperm whales in 11,842 of 152,964 dolphin pieces. About 17,100 were expected.

| Planned sign | If the machine loses them | If whales stop or leave | Found |
| --- | --- | --- | --- |
| Loss while dolphins click | yes | yes | 31% (28 to 33) |
| Heavy piece against its light neighbour | heavier, larger loss | no need for it | 11% more missing (1 to 21) |
| First quiet piece | back | still low | 3% (0 to 6) |
| The hour after | same | lower | same |
| Without any one recorder | holds | | 29 to 32% |

In made-up visits with no effect the rule never said "machine-like" (0 of 600). With a true loss of 17% it said so every time.

## Checks chosen after the score

| Check | Result | Speaks for |
| --- | --- | --- |
| Quiet pieces in the gaps inside a visit | 3% missing (−1 to +6), 81,254 pieces | machine. Whales would have to start again in every gap |
| Faint whales (under 100 clicks a piece) against loud ones (500 or more) | 48% against 17% missing | machine. One would expect loud, near whales to react most, but they are lost least |
| Whale heard in the piece before *and* the piece after a single dolphin piece | whale in 83% of the pieces between, 90% on usual days | a small loss even where the whale was surely there |
| First dolphin piece of a visit | 27% missing at once | machine, or a very quick reaction |
| Each dolphin kind | common dolphin 36%, pilot whale 26%, Risso's 22 and 24% | not one species |
| Dolphin names while a sperm whale is listed | 16% rarer than in the piece beside it | the two names compete, both ways |
| "Dolphin visits" that are really misnamed sperm whales | whales beside single-piece visits as common as usual (1.03 times, 0.97 to 1.10) | no sign of it |

**It is probably the naming, not one sound covering another.** Even 1 to 75 dolphin clicks in five minutes go with a loss of 30%. So few clicks cannot cover hundreds of others. The authors' program sorts the clicks of a piece into groups, 1.2 on average, and gives each group one name. A few whale clicks can be swallowed by a dolphin group, or fall below the table's smallest count of about 50. Only above some 3,000 dolphin clicks does the loss climb, to about half.

## Limits

- **The cause is not proved.** Whales that stop within five minutes and start again within five minutes would look the same. The planned step test, which speaks against that, holds only just: its range begins at 1%, and with a higher limit (2,000 clicks) it no longer holds.
- **The names compete.** If the whale wins the name, the piece counts as free of dolphins. Then the gaps look a little too good, and the loss in pieces with *real* dolphins is somewhat below 31%. A rough sum gives 27%.
- **Meeting or avoiding.** If whales and dolphins seek the same place within minutes, the true loss is larger. If dolphins come in the whales' breaks, it is smaller.
- **Long visits.** The scored visits hold 23% of all dolphin pieces. Visits over 3 hours hold 72%. A simpler measure, a dolphin piece against the quiet piece beside it, gives 20% for short visits and 17% for long ones.
- **Unlisted dolphins.** Three dolphin click types of the paper are not in the table. They may explain the few percent missing just before and after.
- **Pieces, not clicks.** A piece that keeps its name may have lost clicks too.
- The second count, with plain loops, gave the same loss at two recorders. The same agent wrote it.

## What would settle it

The raw sound of a few hundred pieces, in which a person marks sperm whale clicks. Or known dolphin clicks mixed into recordings of sperm whales, run through the authors' program.

## Replay

Python with NumPy. Files and checksums: [inputs.sha256](../../experiments/dolphin-masking/inputs.sha256).

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
T=folder_with_the_csv_files
cd experiments/dolphin-masking
python3 -I masking.py $T count          # results/count.txt
python3 -I masking.py $T trials 200 7   # results/trials.txt, about half an hour
python3 -I masking.py $T score          # results/score.txt
python3 -I after.py $T                  # results/after.txt
```

## Credit

Recordings, click detection and names: Rebecca E. Cohen, Kaitlin E. Frasier, Simone Baumann-Pickering and John A. Hildebrand (2023), [Spatial and temporal separation of toothed whales in the western North Atlantic](https://www.int-res.com/abstracts/meps/v720/feature/), data [D1WS32](https://doi.org/10.6076/D1WS32). Method: Cohen and others (2022), [PLoS ONE 17(3): e0264988](https://doi.org/10.1371/journal.pone.0264988).
