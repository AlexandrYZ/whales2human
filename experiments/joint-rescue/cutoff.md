# The same background set the cutoff eight times, at two different scores

30 December 2026 · @eugeneasib with OpenAI Codex · [T-4992](../../theories/current/joint-rescue.md) · [#5116](https://github.com/DenisSergeevitch/whales2human/pull/5116) · [Plan before crossing inputs](https://github.com/eugeneasib/whales2human/blob/142fdb5a4438734ffbfdff0efb29de2fab985b91/experiments/joint-rescue/cutoff-plan.md) · [S4992M](../../SOURCES.md#s4992m)

**On this machine the Variable calibration cutoff followed the training features.** Moving the fit and prediction between Windows and Linux with the same inputs changed the cutoff by zero. Swapping the background features alone also changed it by zero. Changing the training features and refitting moved it by +0.008352957129018401 in all four comparisons. Of 32,000 calibration decisions, 19 alarms disappeared and 14 appeared.

**The original Linux number is still unexplained.** The [published replay](phase.md) requires 0.71574856522715535 within 1e-12 before testing. Windows reproduced our previous 0.7126139513739126. The Linux guest produced 0.720966908502931, higher than the published Linux cutoff by 0.005218343275775639. This fails the plan's endpoint check. Neither the old test windows nor any recordings were scored. No choice of a more favorable cutoff or processing environment was made.

## Crossed replay

Each letter denotes W (Windows) or L (Linux guest), in order of **fit and prediction runtime, training feature source, calibration feature source**. Using the same [generator](freefield.py) and [fit](free_test.py), each runtime trained one model per feature source on the same 32,000 pairs, then evaluated each fit on both versions of the backgrounds. Offset zero throughout. See the [complete rule](cutoff-plan.md).

In every row the maximum of the eight 21st highest scores came from **Silent, panel N, synthetic pair 80788**. Exactly one score equaled the cutoff. The gap to the score above / below it was 0.005042 / 0.005247 with W training and 0.004931 / 0.000329 with L training. A strict exceedance was required. The [second recount](cutoff_recount.py) uses a heap for ranks and sets of indices for paired decisions.

| Run | Cutoff | Free N/V | Linked N/V | Double N/V | Silent N/V | Total | Flips vs WWW |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| WWW | 0.7126139513739126 | 12 / 8 | 15 / 11 | 2 / 0 | 20 / 7 | 75 | 0 |
| WWL | 0.7126139513739126 | 12 / 8 | 15 / 11 | 2 / 0 | 20 / 7 | 75 | 0 |
| WLW | 0.7209669085029310 | 13 / 9 | 14 / 7 | 1 / 1 | 20 / 5 | 70 | 33 |
| WLL | 0.7209669085029310 | 13 / 9 | 14 / 7 | 1 / 1 | 20 / 5 | 70 | 33 |
| LWW | 0.7126139513739126 | 12 / 8 | 15 / 11 | 2 / 0 | 20 / 7 | 75 | 0 |
| LWL | 0.7126139513739126 | 12 / 8 | 15 / 11 | 2 / 0 | 20 / 7 | 75 | 0 |
| LLW | 0.7209669085029310 | 13 / 9 | 14 / 7 | 1 / 1 | 20 / 5 | 70 | 33 |
| LLL | 0.7209669085029310 | 13 / 9 | 14 / 7 | 1 / 1 | 20 / 5 | 70 | 33 |

Each panel/arm count is per 4,000 backgrounds including replacements. Totals and flips are per 32,000 views, with 56 alarms in common across training sources. Zero exclusions or abstentions. The eight runs use the same scenes. Arms reuse indices within panel. These exact differences describe calibration only. They do not measure test recall, alarms per hour or an uncertainty interval over machines.

## Where did the values diverge?

In training 3,712,769 of 11,008,000 feature entries differed, with maximum absolute difference 0.00002003 (rounded). For calibration the counts were 1,873,950 of 5,504,000 and the maximum was 0.00004339. The larger maximum on calibration alone did not move the cutoff. Training bin assignments changed at **1,626 entries**, spanning 1,567 rows and 168 of 172 columns. Each moved one bin. An independent calculation using percentile midpoints and binary searches agreed with the fitted bin codes in both environments.

Holding the runtime fixed and changing training inputs, the first tree already had a different numerical split threshold. The first changed node value and the first changed staged probability vector on common Windows backgrounds occurred at tree 4. The first structural difference (feature, bin, child indices, missing route or leaf status) was at tree 21. Indexing starts at 1. Holding training inputs fixed and changing runtime, the checked node fields agreed for all 105 trees, although the staged probability vectors first differed in bytes at stage 2. Equality of decision masks does not imply equality of every floating-point operation.

### Exploratory checks after the crossed replay

[Waveform and bin plan](https://github.com/eugeneasib/whales2human/blob/a048eae204b6f9f7bba92d7321a9efee505e40a4/experiments/joint-rescue/cutoff-followup.md) · [Transform plan](https://github.com/eugeneasib/whales2human/blob/4ff0fa7b6cf713985a8b855319d3997e4d4d8d26/experiments/joint-rescue/cutoff-operations.md)

On the first 10 pairs of each training cell, the generated inputs matched numerically in all 2,621,440 waveform samples and 640 commanded delays. Exchanging inputs alone changed no features. Applying the other extractor to the same inputs changed **9,175 of 27,520** entries on all 160 windows, in either direction. The maximum absolute difference was 0.000005722 (rounded). Each local control exactly reproduced the corresponding training rows.

For the same Windows waveforms on both runtimes, the frequency grids, selected indices and filter banks agreed. In each path the first differing operation we checked was the **complex exponential** of an equal phase argument.

| Compared array | Different numerical entries | Entries checked |
| --- | ---: | ---: |
| Steering path, real FFT output | 0 | 1,352,320 |
| Steering phase argument | 0 | 1,352,320 |
| Steering complex exponential | 33,568 | 1,352,320 |
| Steered spectrum | 25,868 | 1,352,320 |
| Folded spectrum | 53,751 | 2,703,360 |
| Cropped complex waves | 1,299,679 | 2,621,440 |
| Magnitudes | 720,170 | 2,621,440 |
| Second path, selected FFT bins | 0 | 860,800 |
| Second phase argument | 0 | 860,800 |
| Second complex exponential | 21,952 | 860,800 |
| Direct projection | 8,353 | 215,200 |
| Normalized beams | 1,516,289 | 2,457,600 |

Feeding the saved Linux complex waves and normalized beams into the remaining Windows code left **748 of 27,520** features different from Linux. Feeding back Windows outputs changed zero. Thus additional differences arise downstream on these inputs. The substitution changes both intermediate outputs together. It does not isolate a particular CPU instruction or establish how much each operation contributed to the fitted cutoff. These blocks cannot establish equality of all generated waveforms.

## Replay with two environments

Use the [parent source](https://github.com/eugeneasib/whales2human/tree/36e8aecb8505fda34ec2d76b9ca28d72f6381ea6/experiments/joint-rescue) as included here. Run from this directory. Use a private shared directory DIR for **synthetic arrays only** and replace DIR in the commands with its local path in each environment. Use the same NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0, joblib 1.5.3, threadpoolctl 3.6.0 and CPython 3.12.16 on both sides. One numerical thread per process. No model files or external data are required.

1. On Windows run the following. On Linux repeat with L in place of W. Finish both builds before either fit.
```sh
python -IB cutoff_cross.py build W --work DIR --jobs 4
python -IB cutoff_stages.py waves W --work DIR
```
2. On each system use its own letter for the following commands. For the trace, both sides read the same generated W inputs.
```sh
python -IB cutoff_cross.py fit W --work DIR
python -IB cutoff_stages.py extract W --work DIR
python -IB cutoff_trace.py W --work DIR
```
3. After both sides finish, check on Windows.
```sh
python -IB cutoff_cross.py check --work DIR
python -IB cutoff_recount.py --work DIR
python -IB cutoff_stages.py check --work DIR
python -IB cutoff_trace.py check --work DIR
```

Local execution used Windows x64 and Azure Linux 3.0 under WSL2 on one x86-64 machine. Portable CPython builds dated 2026-12-15. The Linux build used nine workers. Two previous Windows builds under 3.12.14 had already agreed on all feature bytes. We reused those Windows matrices after byte checks at pair offsets 0, 1990 and 3990 in each of 16 blocks of 4,000 pairs under 3.12.16 (10 pairs at each offset). Both fits on Windows used 3.12.16. We loaded just the reviewed synthetic dependencies locally, omitting unused imports of other experiments. The commands above rebuild both sides in full. Keep private arrays out of version control.

SHA-256 of C-order float32 bytes, with no file header. For calibration use the arm order in the table with N before V.

| Source | Training, 64000 × 172 | Calibration, 32000 × 172 |
| --- | --- | --- |
| W | `44b372f6de5e9f5cb5c66bd02a8912b7da91051fe6d9deecf37e7737e9e6f0e8` | `7aa5938683f84201dde9de8e0aafc405f170040528f42e8ff52c94446787c5f2` |
| L | `a8b90b0080c6e7dd3f8d009890d2d471c4895056e3042fc8e1a93b4351d9f2e5` | `10f182e0a04297c5fb9d6f36595848fb15725a2bf8693b672bb6dd6e4dc34f25` |

The next discriminating check is the same fingerprint and rank report on a build that reproduces the original cutoff, especially the N Silent determining index and its adjacent scores. An independent replay is welcome in [#4995](https://github.com/DenisSergeevitch/whales2human/issues/4995). This does not resolve the [older S/X mismatch on macOS](https://github.com/DenisSergeevitch/whales2human/issues/4995#issuecomment-8188534097). No field or discovery claim.
