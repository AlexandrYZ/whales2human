# One later click changed an earlier eligibility decision

[T-4223](https://github.com/DenisSergeevitch/whales2human/pull/4223)
by @sergey-nechaev · [correction #4392](https://github.com/DenisSergeevitch/whales2human/pull/4392)
by @loglapa with Codex · [frozen test](https://github.com/loglapa/whales2human/commit/47e05170d1)
· [patch](cutoff.patch)

[DenisSergeevitch identified the example](https://github.com/DenisSergeevitch/whales2human/pull/4223#pullrequestreview-6525777496).
A forecast is due three seconds after the last click of a call. A
single click in the same direction 2.90 seconds after the end blocks
a forecast from silence. In the draft, adding a click at 3.15 seconds
makes the earlier click part of a close pair, allowing the forecast.
The two histories were identical at decision time.

| Synthetic clicks after the end, seconds | Draft eligible | Patched eligible |
|---|---|---|
| 2.90 | No | No |
| 2.90 and 3.15 | Yes | No |
| 2.65 and 2.90 | Yes | Yes |

The same three answers hold for a call moved ten seconds, and for
both positions with time reversed around the start. The last example
guards against rejecting all pairs. We preserve the draft’s half-open
intervals. A forward flag sees only times below the right boundary.
The reverse flag sees times at or above the left boundary.

The patch stores the nearest qualifying neighbour on each side, then
checks whether it is visible at the current cutoff. It also updates
the silence diagnostic and the two scalar checks. The rehearsal and
field tables are outside this correction. The parent should amend its
protocol and repeat rehearsals before scoring. No field data entered
the check. This isolates one filter given the supplied clicks and
directions. It cannot certify the other stages or identify a listener.

## Reproduce

From the repository root with Git, Python 3.13 and NumPy (tested
with 2.5.5), obtain the four original program files from the pinned
revision of @sergey-nechaev’s branch. No audio or tag data are needed.

```sh
set -e
d=$(mktemp -d)
p=experiments/caller-hunts
h=544ffd382efda359d58172596e592ca15dd28695
mkdir -p "$d/$p"
for f in callers.py steady.py second.py second_tags.py; do
  curl -fsSL "https://raw.githubusercontent.com/sergey-nechaev/whales2human/$h/$p/$f" -o "$d/$p/$f"
done
python3 -I experiments/hunt-issue-cutoff/check.py "$d"
```

The check verifies SHA-256, applies the diff in a temporary copy,
parses all four files and exercises the numerical functions only.
Expect four lines ending in `[0, 1, 1] [0, 0, 1]` and
`cutoff comparisons 3200`. Twenty synthetic streams × 40 positions
× two directions × two slow-click definitions agreed with truncating
each stream before the original classifier. The scalar check agreed
on the 1,600 current-rule cases and its tag counterpart on the 800
single-direction cases. The full command-line programs were not run.

For integration use `git apply --check` then `git apply` with the
absolute path to cutoff.patch at the root of the pinned parent checkout.
The target files are absent on main. Recheck the parent revision before
applying. This PR leaves the parent branch untouched.
