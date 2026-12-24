# T-2770 · Whalers and the moon

[Result](../../theories/failed/whalers-moon.md) · [Plan](plan.md) · [Saved output](results/)

Python 3.11 or newer. `moon.py` and `after.py` need NumPy, `check.py` only the standard library. Tested on Python 3.14.

Download `AmericanOffshoreWhalingLogbookData.zip` from [whalinghistory.org](https://whalinghistory.org/participate/download/) (CC BY 4.0) into a folder `D` outside the checkout and unpack it. `aowl_20250916.txt` must have SHA-256 `11a186efd72cc9d6dc2313c3e40c593ff0d5c0e0d86a57443567a8c62609676e`; `moon.py` checks it.

```sh
python3 -I experiments/whalers-moon/moon.py synthetic                    # made-up voyages, 15 minutes
python3 -I experiments/whalers-moon/moon.py blind "$D/aowl_20250916.txt" # false months only: noise, false alarms, power, 15 to 25 minutes
python3 -I experiments/whalers-moon/moon.py score "$D/aowl_20250916.txt" # the planned score, 2 minutes
python3 -I experiments/whalers-moon/check.py "$D/aowl_20250916.txt"      # second program, 1 minute
python3 -I experiments/whalers-moon/after.py "$D/aowl_20250916.txt"      # checks chosen after the score, 3 minutes
```

Expected: `VERDICT NO`, p 0.3195, largest swing allowed 16.8%, claim of 1959 `NOT SUPPORTED`.

`results/synthetic-first.txt` was run before two limits were tightened, `results/synthetic.txt` with the final rule. `results/blind.txt` is the run quoted in the plan.
