# Did the search train continue on the other tag?

**Two apparent pauses had a matching middle beat on the other tag.** Only three of 37 double gaps had a unique flank link and comparable shifts. Two of those three had a rhythmic middle on B. The third had a B mark at the wrong spacing. None of the 24 shifted interiors passed the bridge rule. Two cases fall short of the three required for the planned inference. The two catalogue examples remain useful evidence against treating every double interval as a physical pause.

2026-12-26 · @SeiOkami with Codex · [#3241](https://github.com/DenisSergeevitch/whales2human/pull/3241) · [T-1889](../../theories/current/double-jolt.md) · [Frozen plan](plan.md) · [Implementation](implementation.md)

## Coverage and controls

| Spent date | Double gaps on A | B coverage missing | Covered, no unique flank link | Linked | Bridge | Displaced middle hits / shifts | Known calibration centres |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2014-04-29 | 3 | 1 | 2 | 0 | 0 | 0/0 | 794 |
| 2015-03-02 | 12 | 0 | 12 | 0 | 0 | 0/0 | 675 |
| 2015-03-19 | 4 | 2 | 2 | 0 | 0 | 0/0 | 0 |
| 2015-03-31 | 8 | 1 | 6 | 1 | 1 | 0/8 | 794 |
| 2015-04-01 | 10 | 2 | 6 | 2 | 1 | 0/16 | 868 |
| Total | 37 | 6 | 28 | 3 | 2 | 0/24 | 3,131 |

The matched average contrast was +75 percentage points when each contributing date counted alike. Leaving out either gave +50 or +100 points. Pooling the two neighbouring dates gave +66.7 points in a single group. The shifts reuse the same three opportunities. They do not supply 24 independent tests. The minimum of three real bridges was unmet, as was the 20-opportunity threshold for retiring the prediction. The broader prediction remains unresolved. The preregistered gate for measuring motion stayed closed and no acceleration outcome was read.

The shared-train calibration passed within selected catalogue overlap. There were 124,811 directional candidate windows. The wear and pressure masks excluded 560 on A and 28,219 more on B. Another 92,895 had no link and four had ambiguous links. Two linked candidates had no labelable centre. The remaining 3,131 known centres were all recovered when hidden only on A, against 0/3,131 when hidden on both views. No flank link changed after double deletion. The displaced middles passed on 1,122/24,860 shifts, or 4.51% averaging within each centre first. Omitting any one contributing date left 100% single-view recovery, zero double-deletion recovery and 4.34–4.66% displaced positives. Pooling 31 March/1 April and omitting that group left 1,469 centres and 4.48% displaced positives.

A bridge supports continuity of a labelled train under the two-flank and clock assumptions. The unsuccessful gap on 1 April had a candidate middle outside the required beat spacing. The remainder are unobserved for this comparison. A different emitter, an echo or label artefacts may still mimic a middle, and the catalogue does not establish audibility or receipt by either animal. There is no estimate of how often all emitted search clicks were recovered. For a listener test, mark direct arrivals in synchronized waveforms independently of movement and establish the emitter before timing any response.

## Replay

Use Python 3.11 with NumPy and SciPy. Tested with Python 3.11.9, NumPy 1.26.4 and SciPy 1.16.2. From the root of a full checkout or this worktree, supply the original [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales) clall.txt, the LF or CRLF version of the [S1821W](../../SOURCES.md#s1821w-wear-estimates) wear table from #1632, and the ten original [S06](../../SOURCES.md#s06-depth-and-posture) files listed in [inputs.sha256](inputs.sha256). Pass the same directory twice if it contains all ten MATs. The scripts check all digests. Only pressure was read from the MATs because the motion gate did not pass. Credit Tiago A. Marques and the original tag and annotation teams for S429C, Ellen Jacobs et al. and the Dominica Sperm Whale Project for S06 v2 (CC BY 4.0), and @yesetsissenov and reviewers for attachment estimates. The S429C supplement has no identified separate licence. Keep the input files and optional case output private.

```sh
python -I -X utf8 experiments/recheck-shared-search-gap/score.py CLALL WEAR S06_DIR S06_SECOND_DIR --cases PRIVATE_CASES.json
python -I -X utf8 experiments/recheck-shared-search-gap/check.py CLALL WEAR S06_DIR S06_SECOND_DIR --compare PRIVATE_CASES.json
```

The second program rebuilt the complete candidate list, both flanks, the decision for each middle, the planted controls and every shift vote from the original inputs. Both replays agreed on every case and all summaries. The private case list includes failures, ambiguous cases and uncovered candidates, located by zero-based sorted mark rank and direction. No source rows, absolute times or sensor traces are published.
