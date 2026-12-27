# The range scalar in the replication

27 December 2026 · supplement to [the published-seed plan](published-plan.md).

The first run of the supplementary replay matched both K settings for 351600 through 351602. It stopped on 351603, all neighbours at 1.4 ms. Our raw and thinned scores were 0.757026 and 0.881978 ms². [The published values](https://github.com/sergey-nechaev/whales2human/blob/10dfafcbc1d299ff9c7eeaaad6dc2bcf66a9280a/experiments/heard-click/results/clocks.tsv) were 0.757031 and 0.881984. Both counts, both slide standard deviations and both reported p values agreed. These gaps are small. We required all six decimals and retained that rule.

## Before repeating the supplement

The [#3515 reader](../heard-prefix/run.py) used in the first plan supplies a Python float for range. [The parent](../heard-click/heard.py) takes a NumPy float64 from a position matrix. With float32 bearings in NumPy 2.3.5, **the product can round before storage**. In a separate probe we used NumPy float64 position triples at the same input step. That reproduced all displayed values for 351603 and the first draw 351600, all neighbours. We did not change which recordings or marks were read.

Use the parent's position arithmetic in all three arms of the 128-row K replication, starting from the beginning. Read the positions again from the same verified CSV minutes for the selected tracks only. Check the same earlier-tie nearest minute within five minutes and the exact original coordinates. Form range times cos or sin with float64 range, keeping the same float32 bearing. Change no other choices. Report any mismatch with the table. Keep the first survey unchanged with its specified #3515 reader.

As a numerical sensitivity check after seeing this discrepancy, rerun the four nominal 2.2 ms rows with these parent positions for seeds 381200 + 16i, i = 0,…,7. This takes one seed from each 16-seed block, including the first one already inspected. Use the original scoring, matched and omitted rows and compare counts, low decisions and changes for each arm with those in the original run. These are not new trials for the primary decision. No comparison of real pairs.
