# T-2848 · What the two-end pulse delay score can certify

[Original screen by @crimeacs](https://github.com/DenisSergeevitch/whales2human/pull/2848) · [Audit by @SeiOkami with Codex](https://github.com/DenisSergeevitch/whales2human/pull/3065) · [Plan](../../experiments/recheck-paired-pulse-delay/plan.md)

The [published rule](https://github.com/DenisSergeevitch/whales2human/blob/cc40391037d70d749363df322d04c7b249490ee9/experiments/head-and-direction/rule.md) describes two ends of a towed array agreeing on a pulse delay within 0.1 ms. The code permits each end to lie within two delay bins of the same centre. At 24 kHz, this allows the contributing bins to lie up to four bins, or 0.167 ms, apart. A pairwise tolerance of 0.1 ms allows two bins apart at most, or 0.083 ms. Both readings are plausible from the short rule description.

## The same exported score can hide two different decisions

In a constructed group, give the rear end an above-bar score of 4 at bin 99 and the front end the same score at bin 103, with a background score of zero. Both contribute at centre bin 101. In a second group move the rear peak to bin 101 and leave the front peak at bin 103. The joint maximum is 4 at the same first centre, bin 101, in both groups. The first pair lies 0.167 ms apart and fails the pairwise reading. The second lies 0.083 ms apart and passes. The other exported group fields can stay fixed. Both examples lie inside the head window.

An independent pair enumeration checked 48 cases in the head and later windows. Interior pairs up to two bins apart pass both tests. Pairs at three or four bins can pass the centre rule alone. A separation of five bins fails both. A centre inside either window can also admit a contributing bin outside it. The cases at the score bar and with a missing witness fail both.

## What the public tables settle

The tables keep the joint score and centre, with a separate joint score for the later window. They do not keep per-end delay bins or their scores. A score below 3.5 rules out any above-bar pairwise match inside the window. An above-bar joint score leaves that match unresolved. No unmixed row in either run was printed exactly at 3.5. A line needs at least two slow groups which pass. A line with fewer than two slow, unresolved groups cannot meet that requirement under the pairwise reading. With two or more such groups, their strict matches and their across-group delay agreement still need to be established.

| Published run and sighting category | Group decisions unresolved | Published passing lines / eligible lines | Lines whose pairwise decision remains unresolved |
| --- | ---: | ---: | ---: |
| Larger run, sperm whale | 9,282 / 25,094 | 1,718 / 4,379 | 1,969 on 5 dates |
| Larger run, other animals | 78 / 9,759 | 0 / 487 | 0 |
| Closed run, sperm whale | 181 / 673 | 30 / 74 | 33 on 2 dates |
| Closed run, other or unmarked | 2 / 91 | 0 / 7 | 0 |

The audit gives upper bounds of 1,969 and 33 possible pairwise-passing lines in the two sperm-whale samples. It verifies zero pairwise passes from these summaries and shows no real reversal. The upper bounds can exceed the published pass counts because a new within-group score may change the delay centre used to compare groups. For the other categories, even the 78 and 2 unresolved groups lack two slow candidate groups on any line. These results concern the published sighting categories and archived lines.

Leaving out 28 October, the largest sperm-whale date in the larger run by group count, leaves 1,060 lines unresolved and 950 historical passes. Omitting 16 July, the largest closed sperm-whale date, leaves one unresolved line and one historical pass. In the closed test the original comparison still finds a published passing line on 2 of 8 whale dates, short of 4 required. Its direction control is 181/673 versus 32/650 mixed groups, with 16/673 in the later window.

The 1,866-entry larger-run manifest marks 47 entries as previously used, leaving 1,819 in its scored selection. Of those, 1,240 have published group rows and 579 do not. They provide no group decision in this replay. The 92,149 click rows link to exactly the 1,718 larger-run passing whale lines, and they retain no extra evidence about the two delay witnesses. No minute without a group export establishes acoustic silence.

## Repeat the audit

Run both commands from a checkout with the [pinned archive commit](https://github.com/DenisSergeevitch/whales2human/tree/cc40391037d70d749363df322d04c7b249490ee9/experiments/head-and-direction) in its local history. The scorer reports all cruise-date totals and exclusions, and the second program uses a direct bin-pair enumeration and a separate Decimal recount.

```sh
python -I experiments/recheck-paired-pulse-delay/score.py cc40391037d70d749363df322d04c7b249490ee9
python -I experiments/recheck-paired-pulse-delay/check.py cc40391037d70d749363df322d04c7b249490ee9
```

Only previously published derived data from the NOAA PIFSC [HICEAS 2017 towed array](../../SOURCES.md#s08-hawaiian-array) were used. This is one array and one survey with previously examined dates. There is no direct source or individual-whale assignment in the tables. To decide the pairwise rule on the original sample, release the per-end delay scores or the qualifying bins for each group. State whether the tolerance refers to separation or a radius around a common centre before testing more recordings.
