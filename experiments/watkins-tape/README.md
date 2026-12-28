# T-4425 · In a public whale sound test the tape number alone names the species

@crimeacs with Claude Code · 28 December 2026 · [#4425](https://github.com/DenisSergeevitch/whales2human/pull/4425) · [Plan](plan.md) · [Program](tape.py) · [Output](output.txt)

**Do not read a high score on the Watkins task of the BEANS benchmark as skill with new whales.** Without any sound, the tape number names **317 of 339** test clips rightly: 93.5% (89.6 to 96.9%, test tapes drawn anew). The best published scores we read are 87.0% in [the benchmark's paper](https://arxiv.org/abs/2210.12300) and 92.6% for a later model that had also trained on Watkins sound.

## Why

The benchmark deals single clips at random. Most clips were cut from few tapes, and a tape mostly holds one species.

| | |
| --- | ---: |
| Clips, species, tapes | 1,695, 31, 149 |
| Test clips with a clip of the same tape in training | 96.8% |
| Named rightly by the tape alone | **93.5%** |
| Commonest species for every clip | 6.5% |
| Each tape left out in turn, tape alone | 2.7% |
| Sperm whale test clips named by the tape | 8 of 15 |

Without any one species the tape still names 93.1 to 95.4%.

## A fairer way to use it

- **Keep whole tapes on one side.** 29 of the 31 species have two tapes or more.
- **Name the species that can carry a test.** 24 species have three tapes or more and at least 10 clips outside their largest tape.
- **Always print the tape lookup** beside the score of a model.

## What this does not show

- That any published model uses the tape. A model hears sound, not file names. The score cannot tell whether it knows the whale or the recording.
- Anything about other tasks of the benchmark.
- That the first five signs of a cut name are the year and the tape is second hand: we could not open the archive's report. In the archive's catalogue the first two signs agree with the year of the recording in 92% of the cuts.

## Checks

The plan was locked by checksum on our own computer before the count and became public after it. We had already seen 93% on random splits made the same way. `tape.py` was written in review. It reads the parts from the benchmark's own list and gives the same 317 as our first program.

## Repeat it

```sh
curl -LO https://raw.githubusercontent.com/earthspecies/beans/main/data/file_hashes
python3 -I experiments/watkins-tape/tape.py file_hashes
```

The list has SHA-256 `ce59076ac6f5eaf9…`. Expect [output.txt](output.txt).

## Credit

Recordings: William A. Watkins, William E. Schevill and colleagues, Woods Hole Oceanographic Institution and New Bedford Whaling Museum, [S63W](../../SOURCES.md#s63w-watkins-database). Benchmark: Masato Hagiwara and colleagues, Earth Species Project, [BEANS](https://github.com/earthspecies/beans), MIT licence. The archive does not allow reposting of its sound or metadata, so no file list is included here.
