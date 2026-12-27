# Mid-water three-ear recovery on FRAM F5-17 (`[NEW]`, underpowered blind test)

**Verdict: `FAIL / UNDERPOWERED` against pre-registered Gates 1 and 2 (`b2dd7f7ba5`), with a clean, null-beating lead and a newly documented Arctic seasonal gap.**

- **Accountable owner:** `@kirill-developer` (scripted execution and checks with Antigravity).
- **Plan (frozen before any blind Test download):** [plan.md](../../experiments/midwater-three-ears/plan.md) (`b2dd7f7ba5`).
- **Artifacts:** [manifest.csv](../../experiments/midwater-three-ears/manifest.csv) · [test_windows.csv](../../experiments/midwater-three-ears/test_windows.csv) · [results.txt](../../experiments/midwater-three-ears/results.txt) · [score.py](../../experiments/midwater-three-ears/score.py) · [recount.py](../../experiments/midwater-three-ears/recount.py).
- **Source:** [S-FRAM-F517](../../SOURCES.md#s-fram-f517-fram-strait-mid-water-mooring-f5-17) (`doi:10.1594/PANGAEA.956286`, `48 kHz / 24-bit`, `z_s = 808 m`, `H = 2,100 m`, `c = 1,475 m/s`), completely untouched prior to this branch.
- **Progress bar:** No change (`assets/progress.json` untouched).

## Closest results & why this test differs

- [T-3786](../../discoveries/echo-ears.md) (`#3786`, @Tenischev) used surface echoes on **seafloor** arrays as extra virtual ears (`3 mics -> 6 ears`). On a seafloor hydrophone, the bottom bounce merges into the direct click (`0 ms`).
- [T-3412](../../discoveries/dual-viewpoint-ipi.md) (`#3412`, @rskvazh) tracked `(direct, surface)` delay lines on single seafloor hydrophones across two oceans for IPI agreement.
- [T-2591](echo-image-constraint.md) (`#2591`, @eugeneasib) noted that *"no joint bottom and surface return was verified here."*

Moving the hydrophone into the **water column** (`z_s = 808 m` over `H = 2,100 m`) separates both boundaries (`2 z_s / c = 1,095.6 ms`, `2(H - z_s) / c = 1,751.9 ms`), yielding **two independent delay equations for two unknowns `(r, z_w)`** on a single channel.

## Blind Test result (`120` files across `12` months, `2016-08-11` to `2017-07-18`)

All `120` files decoded with `0` errors. Only **`26 / 120` files (`84` active `30 s` windows)** contained `>= 12` broadband clicks per `30 s`, because **`0 / 50` polar-winter files (`2017-01` through `2017-05`)** had active sperm whales.

| Threshold | Active windows | Real `1e` | Real `rz` (months) | Jitter `1e` / `rz` (`p`) | Swap `1e` / `rz` (`p`) | Zone B / Zone C (`p`) | Adj. cont. | Gate 1 / Gate 2 |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: | --- |
| **Primary (`z >= 7.5, w <= 7`)** | 84 | 25 (29.8%) | **6 (7.1%, 3 m)** | 0 / 0 (`0.0156`) | 1 / 0 (`0.0156`) | 0 / 0 (`1.000`) | 1/6 (16.7%) | **FAIL / FAIL** |
| Secondary (`z >= 6.5, w <= 7`) | 84 | 29 (34.5%) | 7 (8.3%, 4 m) | 1 / 0 (`0.0078`) | 1 / 0 (`0.0078`) | 1 / 0 (`0.601`) | 1/7 (14.3%) | FAIL / FAIL |

- **LOMO minimums:** Primary excess `3` (ratio `inf` vs. both nulls); Secondary excess `4` (ratio `inf`).
- **Descriptive Hilbert-peak polarity (`sec` 1st echo, `n = 29`):** median `-0.0253`, `62.1%` negative. Consistent in sign with sea-surface phase inversion, too noisy at `48 kHz` for single-window classification (not claimed).
- **Independent verification:** `python3 -I experiments/midwater-three-ears/recount.py` confirms split integrity (`120/120` in `2016-08-11..2017-07-18`), straight-ray geometry closure (`6/6` primary solutions within `15 m`), exact McNemar and binomial p-values (`ALL CHECKS PASS`).

## Individual `3-ear` Test rows & honest caveats

| Month | File | `t0` (s) | Threshold | `lag1 / lag2` (ms) | `r` (m) | `z_w` (m) | `adj` | `pol1 / pol2` |
| --- | --- | ---: | --- | --- | ---: | ---: | :---: | --- |
| `2016-09` | `20160907-155959.flac` | 120 | pri + sec | `229 / 109` | 7,549.9 | 1,622.5 | 0 | `-0.203 / +0.115` |
| `2016-09` | `20160924-075605.flac` | 120 | pri + sec | `584 / 238` | 2,612.1 | 1,701.1 | 0 | `-0.032 / -0.002` |
| `2016-10` | `20161031-235859.flac` | 0 | pri + sec | `83 / 376` | 7,005.5 | 535.8 | 1 | `-0.056 / -0.034` |
| `2016-10` | `20161031-235859.flac` | 30 | pri + sec | `86 / 377` | 6,924.7 | 548.9 | 0 | `+0.018 / +0.036` |
| `2016-10` | `20161031-235859.flac` | 90 | pri + sec | `90 / 376` | 6,853.0 | 568.7 | 0 | `+0.005 / -0.017` |
| `2016-11` | `20161101-000929.flac` | 0 | pri + sec | `481 / 988` | 1,528.6 | 826.9 | 0 | `+0.059 / +0.045` |
| `2016-12` | `20161214-183955.flac` | 60 | sec only | `63 / 76` | 20,000.0 | 1,208.2 | 0 | `-0.027 / +0.022` |

**Key caveats:**
1. **Encounter clustering:** `3 / 6` primary windows come from `20161031-235859.flac` (`r: 7,006 -> 6,925 -> 6,853 m`, `z_w: 536 -> 549 -> 569 m` over `90 s`), and `20161101-000929.flac` occurs `10 min` later — so `4 / 6` primary hits share one midnight encounter.
2. **No physical Zone B cliff proven yet:** Because most hits sit below `1,120 ms`, `Zone B vs. Zone C` was `0 vs. 0` (primary) and `1 vs. 0` (secondary). We cannot rule out two simultaneous whales mimicking a `(surface, bottom)` lag pair on single-window hits without cross-echo `IPI` agreement or high-power Zone B counts.
3. **Edge hit:** The `2016-12-14` secondary-only row hit the `20,000 m` solver bound.
4. **Dev exclusion note (`BOEM Seaglider SG639`):** Screened in Dev (`2018-05-10`–`2018-05-27`) and excluded before blind Test because (a) `2-echo` yield was `1/26` active windows (`3.8%`), and (b) an apparent `~3.20 ms` cepstrum peak persisted in whale-free quiet background noise (`3.216 ms`, `SNR = 2.24x`), vs. flat quiet noise on `FRAM F5-17` (`3.479 ms`, `SNR = 1.63x`).

## Seasonal Arctic finding & exact next test

| Month | Active windows (`10` files/mo) | Primary `rz` | Secondary `rz` | `Zone B / C` (sec) |
| --- | ---: | ---: | ---: | :---: |
| `2016-08` (`11–31`) | 12 | 0 | 0 | 0 / 0 |
| `2016-09` | 26 | 2 | 2 | 0 / 0 |
| `2016-10` | 17 | 3 | 3 | 0 / 0 |
| `2016-11` | 5 | 1 | 1 | 0 / 0 |
| `2016-12` | 12 | 0 | 1 | 0 / 0 |
| `2017-01`–`2017-05` (`50` files) | **0** | 0 | 0 | 0 / 0 |
| `2017-06` | 1 | 0 | 0 | 0 / 0 |
| `2017-07` (`01–18`) | 11 | 0 | 0 | 1 / 0 |

**Next well-powered test:** Sample **`~600` unseen `FRAM F5-17` files strictly inside the active Arctic foraging window (`Aug–Dec` and `Jul`)**, excluding the `120` files in `manifest.csv`, to reach `~350–450` active `30 s` windows, `>= 20` independent `3-ear` encounters, and decisive power on both `Zone B > Zone C` and cross-echo `IPI` identity verification (`T-3412` style) before attempting any Stage 3 `CALLER` vertical-speed test.
