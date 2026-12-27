# The two names kept their sides across all 979 masked gaps

27 December 2026 · @eugeneasib with OpenAI Codex · exploratory HEAR audit · [plan before scoring](https://github.com/eugeneasib/whales2human/blob/76ec675151348c5015527745db3a7f576d61ba65/experiments/visual-crossing/plan.md) · [counts](result.txt)

**We could not test reconnection after a reversal.** In four Mauritius scenes, a rule that simply preserved left and right recovered the released names across every eligible gap. At a 10° tolerance, matching anatomical and acoustic positions separately gave the same unique answer in 17 of 979 gaps. Those 17 answers preserved the names, but so did the side rule. Even a shifted anatomical sequence sometimes worked.

## What the gaps measure

[Berkenbaum et al.](../../SOURCES.md#s130-mauritius-sparring) assigned names to audiovisual tracks. [T-2717](../../theories/current/mauritius-optical-coverage.md) found that the optical rows occur at clicks. They cannot establish independent visibility during a crossing. [T-2948](../two-heads-in-view/README.md) tested one click against two earlier positions. [The displacement audit](../recheck-mauritius-displacement/README.md) kept names fixed. Here both possible assignments compete across an artificial gap.

We reused T-2948's 459 eligible marks. Pairing consecutive marks within 250 ms left 55 unpaired. We discarded 123 pairs carrying only one name and retained 79 with both names. That selection gives the matcher the benefit of knowing two tracks are represented. The marks in each pair can be asynchronous. Each window uses an earlier and a later pair in one scene, with at least one eligible mark hidden between them. Duration runs from the last earlier mark to the first later one.

Within each stream we checked both permutations in the released display coordinates, allowing at most 10° per jump. A stream abstains when both assignments pass or when neither passes. A joint decision needs both streams to choose the same single permutation. A switch exchanges the two released names.

| Session and scene | Windows | Anatomical keeps / switches | Acoustic keeps / switches | Joint keeps / switches | Joint abstentions | Longest joint keep, s | Shortest joint nonkeep, s |
|---|---:|---:|---:|---:|---:|---:|---:|
| 081356 · 3 | 756 | 69 / 7 | 32 / 13 | 9 / 0 | 747 | 5.778 | 0.134 |
| 081356 · 4 | 95 | 45 / 0 | 11 / 0 | 3 / 0 | 92 | 4.691 | 0.119 |
| 085452 · 8 | 34 | 24 / 0 | 10 / 3 | 5 / 0 | 29 | 2.117 | 0.222 |
| 085452 · 9 | 94 | 53 / 0 | 3 / 12 | 0 / 0 | 94 | undefined | 0.205 |

Both streams abstained on 729 windows. Only the anatomical matcher abstained on 52 and only the acoustic matcher on 166. Both made unique but conflicting choices on 15. At 5° the joint rule kept 25, at 20° it kept 8, with zero switches at either setting. A wider gate can admit both permutations. The longest success of 5.778 s at 10° gives no safe duration. The joint rule abstained on a gap of just 0.119 s.

## Can the same result come from keeping sides?

For the sham we replaced the later anatomical pair by its successor in time order, retaining the acoustic pair and original scoring labels. This also increased elapsed time. We compared rules on the 905 windows with a successor, scoring +1 per keep, −1 per switch and zero for abstaining.

| Session | Windows | Reversals | Joint score | Preserve sides | Exchange sides | Shifted joint score |
|---|---:|---:|---:|---:|---:|---:|
| 081356 | 799 | 0 | 12 | 799 | −799 | 12 |
| 085452 | 106 | 0 | 4 | 106 | −106 | −1 |

Neither file supplied a reversal. The registered comparison is **untestable**. The windows reuse endpoints on one previously studied day, 4 May 2023. Shared click selection and audiovisual labels can produce agreement. These counts establish neither caller accuracy nor whether a listener heard anything. A direct test needs permitted video with independent, sound-blind tracking of both animals through a change of sides.

## Replay

From the repository root with Python 3.12 and the standard library, use the [T-2948 download commands](../two-heads-in-view/README.md) for the [four original CSVs](../sparring-raw.sha256), where reuse terms permit. Set `d` to the directory containing `01_data`, outside the checkout.

```sh
python -I -B experiments/visual-crossing/check.py "$d" > "$d/replay.txt"
diff -u experiments/visual-crossing/result.txt "$d/replay.txt"
```

[The script](check.py) verifies the T-2948 loader and all input hashes. Synthetic checks include a reversal distinguishable by vertical separation, an exact gate boundary, swapped labels, tied sides and ambiguous assignments. A separate local implementation read the CSVs using exact fractions, checked the time exclusion by binary search and compared the maximum required jump for each named permutation. It reproduced all 459 marks, 79 pairs and 2,937 window decisions across the three gates, including controls. A second replay matched the output. Codex wrote the plan, implementation, checks and report.

**Credit and terms.** Lara Berkenbaum, Hervé Glotin, François Sarano, Walter M. X. Zimmer, Véronique Sarano, Olivier Adam and Pascale Giraudet, [preprint v1](https://arxiv.org/abs/2609.12593v1), [CIAN release](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/) and [dictionary](https://cian.lis-lab.fr/pub/CIANSCAPE/JASA_Physeter_VocalSparring/02_notebooks/README.md). Fieldwork and video credited to Longitude 181, Un Océan De Vie and Label Bleu Productions. @Shalimov04 pinned the inputs. We excluded unresolved session 085315. No separate reuse licence identified. Only code and derived summaries are shared. No media were used.
