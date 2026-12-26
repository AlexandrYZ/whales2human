# T-NNNN · Plans, in the order they were written

All three were written on 26 December 2026, each before its own score, in a local folder. They became public only with this pull request, after the scores, so nobody else can check the order. The table is the one used by [T-2687](../../theories/current/boing-answer.md): everything here is exploratory.

`madeup.txt` in the text is [madeup.txt](madeup.txt). "The earlier page" is T-2687.

## Plan 1. Do minke whales tell us the speed of sound?
Written 2026-12-26, before we had the table. The earlier page (whales2human T-2687) has used every row, so this is a sharper test of a known lead, not a fresh confirmation.

**Logic.** A minke that waits after hearing a neighbour must wait later when the neighbour is farther. So the delay of the hush, fitted freely against distance, must grow by 0.67 s per km: sound's own slowness in water. A shared mood, hour or weather gives 0. Sharpest form: one call, two listeners at different distances. Then hour, season and the caller's state are the same for both.
**Data.** Guazzo 2022 (S2687M), 223,727 placed calls off Kauai, 2012 to 2017, tracks cut as on the earlier page.
**Cases.** Caller and listener both slow (at most 7 calls in 640 s), 10 to 45 km apart. Main set: calls with two or more such listeners whose distances differ by 10 km or more.
**Fit.** Listener calls from 0 to 90 s after the call was made, against its own pace 2 to 5 minutes away. Hush = one free shape in 5 s steps, moved by s x distance. s from 0 to 1.5 s per km, best likelihood. Range: whole days drawn again, 200 times.
**"They hear each other" needs all of:** (1) range of s holds 0.67 and leaves out 0 and 0.33 (twice the speed of sound); (2) the same best s, within its range, in calls with two listeners compared within the call; (3) s above 0.33 in at least 4 of 5 seasons; (4) the best s for the time of arrival at the recorders fits worse than arrival at the whale.
**Refuted** if the range leaves out 0.67. **Cannot tell** otherwise.
**What a yes means.** Minkes hear each other over 10 to 45 km and change when they call. It says nothing on meaning, nor on sperm whales.

### Amended 2026-12-26, still without the table
Made-up whales (`madeup.txt`, six worlds each) showed that criterion 1 as first written is no good. Once everything tied to the moment of the call is fitted freely, a world with no listening gives any s at all, and its range can leave out 0. What does tell them apart is the **gain**: twice the log likelihood won by letting the hush move with distance.
Gain, all cases: listening 115 to 150; same moment 44 to 52; recorders losing calls 40 to 65. Gain, one call and two listeners: 75 to 98 against 42 to 59 and 37 to 51.
Criterion 1 is now: (1a) gain above 97.5% of worlds made from the REAL tracks with nothing moving with distance (hush planted at the moment of the call, and at the recorders); (1b) range of s holds 0.67. Those worlds, and worlds with a planted listener, are run before the true timing is scored; if fewer than 80% of planted listeners pass, a miss is called "cannot tell".
Criterion 2 uses the same gain rule inside calls with two listeners. Criteria 3 and 4 stand.
The range of s is wide in made-up worlds (0.30 to 1.48 at worst), so this can show that the hush travels, but not measure the speed of sound closely.

### Program for the real table (2026-12-26, before the true timing was scored)
`real.py`. Real tracks moved by up to 15 minutes each, then: nothing planted, quiet at 18 s after the call for all, quiet by the recorders' clock, faults in each recorder, or a listener's quiet. Quiet planted at about a third, delayed not lost. A first run skipped cases with no listener call 2 to 5 minutes away; that alone made a false quiet, so no case is skipped now.
**Limits fixed from 200 worlds (`worlds.jsonl`), before the score:** gain above 180.0 (all cases) and 151.5 (one call, two listeners); whale's clock ahead of the recorders' by more than 11.1 and 9.0. 40 of 40 planted listeners pass, 0 of 160 others pass both. Planted listeners read s = 0.55 on average for a true 0.67, so s leans low.

## Plan 2. Four more experiments on the same table
Written 2026-12-26 before running them. Same rows as before, so these are sharper questions, not fresh confirmation.
**A. Why did the recount get 0.51 s/km?** Guess, made after seeing its table: nearer calls hold the listener quiet for longer, so the middle of the quiet shifts. Fit the start and the end of the quiet apart, per 5 km. Guess holds if the START moves by a range that contains 0.67, and the END moves more slowly than the start (range of the difference leaves out 0).
**B. The call itself, or the caller's rhythm?** Slow callers are fairly regular, so a listener could be avoiding the beat, not the sound. Take calls that came 60 to 200 s earlier or later than the caller's last three gaps predict. Calls of the listener 10 to 30 s after arrival, at the real moment and at the predicted moment. "They follow the sound" if real minus predicted is below 0 (range) for early calls and for late calls.
**C. A caller nobody could expect.** First call of a track, or first after 20 minutes or more. Holds if seen/due is under 0.85 and its range is under 1.
**D. How many whales?** Listener tracks with 5 or more calls due: share with fewer than due, against tracks moved in time.
Ranges: whole days drawn again. Worlds: 20 with tracks moved and nothing planted, 20 with a planted listener.

## Plan 3. Two last attacks, from the literature study
Written 2026-12-26 before running.
**E. A 28 s association window** (older Navy chain, Martin 2013). Planted in moved tracks: each recorder misses a listener's call for 28 s after the neighbour's call reached it, calls need 4, 8 or 24 recorders. The result survives if none of these worlds passes the score's rule (gain above 180.0 and whale's clock ahead by more than 11.1).
**F. Whose clock does the START follow?** Time measured from arrival at the whale; cases grouped by how much earlier the call reached the recorders (lead). Start against lead: 0 if the whale's hearing sets it, -1 if the recorders do. Survives if the range holds 0 and leaves out -0.5. Checked on worlds of both kinds.
