# Can an overlap supply its own next activity label?

25 December 2026 · T-3022 · post-score diagnostic

We saw the four-cell scores, both opposite signs for IDN 5151, the
May interaction, the five informative triples and the absence of triples
after greedy thinning. These dates remain spent. The following audit
addresses structural dependence. It does not select a new prediction.

An A start s witnessing X at B start b is in (b−1,b]. For the next
eligible B at c, it enters G exactly if 1 ≤ c−s < 7. A short return
can thus help label the **next** observation busy. It is important
to distinguish label carryover from activity by a third individual.

1. Within each primary unit and cluster, take adjacent eligible
   observations in chronological order including unknown Y. Rebuild
   G and X with integer row IDs. Count all links from an X, how often
   the witness sets intersect the later activity set, and how often
   deleting just the immediately previous X witnesses turns high to
   low. Show the same counts where the previous row has Y=1 and the
   next eligible B is its actual next B, and separately on G changes
   from low to high. Assert the clock condition for every witness.
   Compare consecutive eligible and actual B explicitly.
2. Keep every origin and X fixed. Recalculate four cells and spell
   counts removing only that preceding witness set from G. Recompute
   using all earlier eligible X witnesses in the same cluster. This
   removes some genuine history too. It cannot tell who was calling.
3. Check party size support on S19A. In (b−7,b−1] count distinct
   positive A slots above one within the **same REC and Bout** as B.
   Compare G=0 (no A in the original window) with at least two
   such slots, dropping intermediate and unmatched histories. Report
   the four cells, full support and how many have three observations
   per cell. This is a label feasibility check only. Never equate
   slots with independently identified animals.
4. For each named wearer with all four known classes on two or more
   deployments, and each informative May sheet, show known signs,
   plus how many single known Y flips (one at a time, other cells
   fixed) break a strict reversal on each. Check it after the 1 ms
   screen and witness removal above. Also omit one informative May
   sheet at a time. No independence or population claims.
5. Greedy thinning changes the order of activity spells. As an
   alternative count each originally informative triple for which
   a disjoint X and non-X can be chosen in each **original** spell
   without changing order, requiring no shared point of [b−7,E+4].
   Use all known pairs, retaining the earliest feasible finish of
   each spell. Verify by full enumeration. This does not search over
   arbitrary mergers of noncontiguous spells.
