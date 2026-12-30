"""When do the weights of missing outcomes stop being enough?

30 December 2026. T-5044, @eugeneasib with OpenAI Codex. Synthetic audit.
Commit this specification before scoring. Preserve it when adding the code.
Parent https://github.com/DenisSergeevitch/whales2human/pull/5044
at 1678ec180ffa06965bbcb9f21fba2d82663ea6eb uses a shared error limit
but has complete follow-up, another rhythm and a window after the last click.
Reuse the fictional comparison and already seen A/B results from
https://github.com/DenisSergeevitch/whales2human/pull/5115
at 06e55fdbd9c2c385ac724edc90cb12d5bc70ab8e by @eugeneasib with Codex,
experiments/one-outcome-rhythm/weighted-gaps.md and weighted-gaps-plan.md.
The known-sign minima at weight 3/4 are +6.25 and -6.25 points. This is
exploratory. No new encounters, external data, training, split or field test.

Two independent fictional groups H and L each have four pairs of distinct
encounters in order quiet/level, quiet/down, active/level and active/down.
The second term is prior motion. Caller and recipient are distinct and known.
The recipient is at the surface with no dive in progress. At first arrival
the sender's assigned gaps are 100,200,300,400 ms (+) or reversed (-).
Score a new dive start in (0,10] seconds from FIRST arrival, including starts
during the train. This is a retrospective contrast. No live prediction.
Retain all 16 encounters. Each pair truly contains one of each sign.
Withhold if this balance, clocks, group membership, weights or pairing are
unverified. Do not equate an absent pair with a missing binary outcome.

In each pair list reported movements in nominal (+,-) slot order. Use 0,1
or ? (unknown). For the baseline grid vary H1+,H1-,L1+,L1- over {0,1,?}^4.
H2,H3,H4,L4 are (0,0). L2,L3 are (1,0). A uses (?,0,0,?) and B (0,?,?,0).
Add X and Y. Both have H1=L1=(?,0), H4=(0,0), L2=L3=L4=(1,0).
In X take H2=(1,0), H3=(0,1). In Y take H2=(1,1), H3=(0,0).
Compare the nominal weighted known contribution C (missing set to zero),
missing weights M+ and M- by sign and counts of 0,1,? by group and sign.
We suspect these summaries can agree while the concentration of opposite
outcomes within pairs changes which sign errors are most damaging.

Use h = 1/2, 2/3, 3/4, 4/5, 9/10 for H and 1-h for L, fixed in advance.
Within a group give each pair 1/4. Compute the weighted mean of true
plus minus true minus outcomes. Each missing movement can be filled freely.
Each wrong known movement costs one. Keep movements attached to encounters.
True signs either agree with the slots or reverse together. A reversal costs
one per reported sign contradicted. Missing signs are free. Slot names alone
provide no evidence. Check budgets b=0..4, including two full pair reversals,
with at most b errors TOTAL in both groups, allowing arbitrary dependence.
A wrong order and wrong movement on the same encounter cost separately.

Modes in every pair:
fixed  trusted signs, fallible movements
two    both opposite signs reported, fallible movements
one    only the nominal + sign reported, fallible movements
blind  neither sign reported, fallible movements
order  only nominal + reported, known movements trusted
loose  same as one but allow b separately in EACH group as a deliberately
       overgenerous comparison.

Report attainable extrema, no sampling inference. Also bound the weighted
mean causal difference over both members per pair by consistency alone,
letting every unobserved binary potential outcome vary independently.
A shared cause remains possible. Require zero to be feasible for causation.
Primary challenge: compare X and Y at h=2/3, b=1 in one. If summaries differ
or both lower endpoints give the same strict sign decision (>0), the proposed
counterexample fails. Also check >1/20 (illustrative, one in twenty).
Keep ties as failures. Tabulate A/B and X/Y sensitivities including b=0,
the cost of doubling the allowance and the first failures of both decisions.
Test whether two always agrees with fixed. Report any mismatch.

Check the full grid against an independent implementation, the known-sign
formula [C-M-, C+M+] at zero errors with at least one reported sign per pair,
outcome complementation, monotonicity and a wholly missing control [-1,1].
Stop on unexplained differences. No discovery, translation or absence claim.
Repeat from the repository root with Python 3.11+ and standard library:
python3 -IB experiments/unread-orders/weighted.py
python3 -IB experiments/unread-orders/weighted.py --json
"""
