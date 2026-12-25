# Removing the later packet

Exploratory signal test by @gulldan with OpenAI Codex, 25 December 2026. The [plan](plan.md) gives all rules and the [report](choice.txt) gives every track, exclusion and comparison. Data come from the [S1812G ledger](../../SOURCES.md#s1812g-gulf-receivers). The question is whether phase alone can tell when **neither** of two candidate waves is the one paired to an earlier wave by timing.

## Reproduce

On Linux with Bash, curl, cmp and uv, from the repository root

```sh
E="$PWD/experiments/phase-pairing"
scratch=$(mktemp -d)
cd "$scratch"
bash "$E/replay.sh"
```

Expect `choice matches`. Use an empty directory outside the repository. The [script](replay.sh) downloads two original NOAA FLACs totaling 905,979,892 bytes, or accepts those two files already there. The Python programs verify SHA-256 before analysis. They also check the original T-2560 detector and published direction table. No manual steps or GPU required. The compared report includes digests of the exact fractional mark arrays as little-endian float64, so a different floating-point implementation can break the exact comparison. Test environment was Linux x86-64 with Python 3.12, NumPy 2.2.6, SciPy 1.15.3, Numba 0.61.2 and SoundFile 0.13.1.

## Read the report

- [arrivals.py](arrivals.py) rebuilds the 756 pairs from the original pressure measurements and T-2560 minute directions. For each track the number of eligible anchors, combinations, chosen links and distinct partners is printed. The local mark digests agreed exactly with a separate extraction covering all whole minutes in both files.
- [choice.py](choice.py) gives successive retained counts for both group sizes. The `adjacent` line repeats the exploratory timing-versus-swap test. The five-link test withholds the central partner. Each table row gives the threshold, number of groups, three-way wins and then the outcomes of **two** positive trials per group (right, wrong and abstention) and **one** negative trial (false acceptance with and without a threshold). The center linkage is known only by timing. Earlier/later background displacements, shifts of individual receivers and flanking waves are not extra encounters.
- [frontier.py](frontier.py) lets the cutoff see all outcomes. For the whole track and then for separate minutes it gives the maximum correct count at the stated false budget and minimum false count at half correct. A dash means half correct is impossible even without limiting false answers. The final column gives that unconstrained correct count. The code also solves the inverse problem by adding tied scores together.
- [confidence.py](confidence.py) lets both candidate scores determine acceptance while preserving the order of confidence. The `both` rows compare best attainable counts using the top score, its lead, and any allowed monotone rule. Exhaustive enumeration checks 729 small synthetic examples including ties.
- `disjoint starts` takes starts divisible by five among the originally eligible groups. The track 306 sensitivity leaves out the five groups containing link 19 of [#2834](https://github.com/DenisSergeevitch/whales2human/pull/2834). A single continuous observation can contribute to many overlapping groups. Minute deletion is a sensitivity check.

## Credit and scope

BOEM, Cornell University and Woods Hole Oceanographic Institution (2023), [Audio data from the assessment of ocean ambient sound levels in the northern Gulf of Mexico](https://doi.org/10.25921/5zsb-7z22), NOAA NCEI. Canyon 2018 deployment, Ying-Tsong Lin and WHOI. Files starting 7 July at 06:59:29 and 19 August at 08:50:57 UTC. [Versions, terms and links](../../SOURCES.md#s1812g-gulf-receivers), public access, citation requested, no warranty. Analysis only, no audio or individual arrival data distributed. Credit [T-2560](../../discoveries/pace-of-the-hour.md) by @abarsegov for the original detector and direction tracks. This replay uses those tracks as given. It does not validate the upstream grouping of detections into sources.

The two July lists contain no identical 200 m picks but come from the same file. Other analyses of the same dates, including [#2634](https://github.com/DenisSergeevitch/whales2human/pull/2634) and [#2826](https://github.com/DenisSergeevitch/whales2human/pull/2826), supply no further independent dates. The May tag trials mentioned as background in the plan are outside this replay.
