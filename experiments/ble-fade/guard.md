# Does the label simply expire?

27 December 2026 after [the first calculation](first.txt), before this check.
The score was 17/18, including a possible level drop in 2x where the A
template also passed. Some paired arrivals have negative fitted delays.
They could precede cutoff at 705. Many others have peaks without the expected
label. Test [the track time limit](../whale-minutes/listen.py) directly.
Also challenge fitting and testing on the same channels.

1. For the original selected beats in deficit tracks, require both arrival
   centres in their own [0,10 s) follow-up. Count retained series (≥3).
   Split the 705 picks at the final permitted sample of B, inclusive
   (last centre plus 30 s at 16 kHz, T-2986 whales/BLE2019-705.csv.gz,
   [pin](../ble-missing-middle/plan.md#sha-256)). Within each part classify
   peaks within ±32 samples by first applicable class, own non-echo,
   other assigned non-echo, unassigned non-echo, echo, none. At the edge
   also count how many lie more than 32 samples beyond it. Count series
   of ≥3 outside the edge plus 32. The end of support can explain missing
   assignments even where no raw level change is required. Check whether
   tracks with room for the whole interval also go missing.
2. Repeat original real and ±120 ms searches requiring full follow-up
   membership of both picks before clustering. Keep the 384 search.
   On 705 let channels 1 and 2 choose the maximum over shifts and templates.
   Apply the same 0.50 and 0.10 margin on those channels and again on 3
   and 4 at that exact sample with the winning B template and strongest A
   rival. Keep the original clipping rule across all channels. Repeat the
   channel split with A as target at 705 only. Compare the original series,
   split series and the subset clearing all original and split rivals.
   No threshold changes to the first result.
3. Independently recompute timing, scores, clusters and levels on the
   original windows. Report individual failures. Keep the case 7 comparison
   separate. A surviving series is evidence of acoustic continuity only.
