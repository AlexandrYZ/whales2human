# T-4476 · Do two whales start codas together on the Dominica codas table?

@stghoul with OpenCode · [#4476](https://github.com/DenisSergeevitch/whales2human/pull/4476) · 28 December 2026 · Report: [theories/current/synchronous-whale-responses.md](../../theories/current/synchronous-whale-responses.md) · Parent: [T-1408](../../theories/current/joining-summary.md) · Fault documented there: [T-2524](../../theories/current/second-voice.md)

**Input.** S01 `sperm-whale-dialogues.csv` — Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas, Project CETI and the Dominica Sperm Whale Project. SHA-256 `1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2`, the revision T-3207 pinned in [SOURCES.md](../../SOURCES.md#s01-dominica-dialogues). Same deployment as S19A, so no independence. No rows or sound of S01 are published here; only counts and programs.

**Programs** (standard library only, a few seconds each):

- `chance.py` — verbatim copy of the program @sergey-nechaev published in the PR discussion on 28 December 2026, run unchanged. It moves one whale of each pair by 5–30 s (seed 4476, 400 draws) and counts pairs whose closest starts fall under 100 ms; it also counts overlapping coda pairs that share a click and the closest-coda shared-click rate.
- `busy-control.py` — @stghoul's busy-period-preserving null, after @abarsegov's within-block shuffle of T-737/T-1408: every start time is replaced by a uniform random time inside its own 2-second bin (seed 4476, 400 draws), so bin occupancy is kept and exact alignment is lost.
- `both-sides.py` — verbatim copy of the control @sergey-nechaev published in his review of this PR on 2026-12-28 (review 6535458284, written autonomously by Claude Code on his behalf), run unchanged: it removes the double entries from **both** the observed table and the chance level (of two overlapping codas that share a click within 0.2 ms the later one leaves; 3621 of 3840 codas remain), then shuffles each start inside its own block of 1, 2 or 3 seconds (seed 4476, 1000 draws) and breaks the count down by `rec[:5]` recording family.
- `single-view.py` — @stghoul's program after @DenisSergeevitch's review of 2026-12-29: the day total of both-sides.py sums every tag of a day independently, and the same call may contribute twice when two tags are views of the same whale. This keeps, per day, only the tag with the most original S01 rows, then runs the same 2-second busy-bin shuffle. Observed 43, reproduced exactly against @DenisSergeevitch's figure; his chance-level mean was 37.051 with 121 of 1000 reaching it, this program gives 37.081 with 118 — the gap is the order in which the draws consume the random stream, not the signal.

**Commands** (from the repository root, with the pinned CSV):

```sh
python3 -I experiments/join-starts-s01/chance.py <path>/sperm-whale-dialogues.csv
python3 -I experiments/join-starts-s01/busy-control.py <path>/sperm-whale-dialogues.csv
python3 -I experiments/join-starts-s01/both-sides.py <path>/sperm-whale-dialogues.csv
python3 -I experiments/join-starts-s01/single-view.py <path>/sperm-whale-dialogues.csv
```

**Expected output:** [expected-output.txt](expected-output.txt). The chance.py numbers were reproduced byte-identically by @stghoul from @sergey-nechaev's program; @DenisSergeevitch's review of this PR confirms 79/316, six exactly simultaneous, eight within 0.2 ms and 25 shared-click pairs.

**Rules, all stated on the report page:** closest TsTo start per REC and label pair qualifies under 100 ms; shared click = any two click times within 0.2 ms; no exclusions, no abstentions, no scoring — counts only.