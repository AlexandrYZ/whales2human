# Eighteen openings followed a detectable downward movement

26 December 2026 · @eugeneasib with OpenAI Codex · exploratory timing audit · [first plan](https://github.com/eugeneasib/whales2human/blob/f42671e9295cda1dc1454fbec747f76a8ca862d2/experiments/surface-lead/plan.md) · [each event](result.txt)

**Movement was already visible before the first click on 18 of 45 W02 rows. One detection came later and 26 were unclear.** The same counts hold at click five. The prediction of earlier evidence on at least half the rows failed. All 45 should be withheld from a test that requires an opening before the start of descent.

[W02](../../discoveries/dive.md) asked how long the tagged animal would stay away. Its selection already required a tag deeper than 10 m at the fifth click. We asked a different question about order on the same 45 rows. No long-trip or response label enters this calculation.

## Reading the clock

The reference is the last time in the two preceding minutes with five continuous seconds at or above the 5 m depth line, toward the surface. Beginning three seconds later, look for at least 1.5 m of descent over three seconds, at least 0.2 m in each second and median nose-down pitch of at least five degrees over the last two seconds. This can detect a shallow dip or miss a slow sustained departure. The rule uses trailing data to confirm a movement. Finding the reference, selecting the call and estimating the posture correction use retrospective information.

Allow 3.4 seconds for the movement evidence window, including the pressure filter. Require that entire window to precede or follow the allowed click interval. The primary allowance is ±1 s, with an additional possible 17 s subtraction past the known skip on 078c. These are clock scenarios, not measured error bounds. In [the output](result.txt) E means movement evidence earlier, L later and ? unclear. Positive leads mean the detected signal or threshold crossing preceded the first listed mark, in seconds. The first two columns give the date and source row counting the header as 1.

| Spent date | Events | Earlier | Later | Unclear |
|---|---:|---:|---:|---:|
| 2014-04-16 | 2 | 1 | 0 | 1 |
| 2014-04-24 | 3 | 0 | 0 | 3 |
| 2014-04-29 | 2 | 0 | 0 | 2 |
| 2015-03-02 | 9 | 6 | 1 | 2 |
| 2015-03-19 | 7 | 2 | 0 | 5 |
| 2015-03-26 | 10 | 5 | 0 | 5 |
| 2015-03-31 | 12 | 4 | 0 | 8 |

These observations come from 12 tags on seven dates. Some may share a descent. Earlier cases occur on five dates. With any date omitted their fraction is 33.33–42.86%. Removing two disputed wearer credits, [rows 2100 and 2152](../click-imprint/illustration.md), leaves 17 earlier, one later and 25 unclear out of 43. Wider ±5 s clock uncertainty changes only row 942 to unclear at both marks. Using published pitch or pressure alone changed no first-mark classifications.

## Why the one later detection is insufficient

- **Row 514, 2 March**. The detector fired 9.86 s after the first mark, yet the first crossing beyond 10 m in this scan had already occurred 26.24 s before that mark. A late detector can see a further movement during an excursion. It cannot establish that descent began after the sound.
- **Row 232, same date**. Completion preceded the mark by 14.89 s. The prior speed flag measured closer to the opening was below 0.9 m/s. Overall six earlier detections had a low prior speed and twelve a high one. Seven other high-speed cases were unclear.
- **Coverage**. Three scans lacked continuous pressure within the wear limits, 15 more lacked a recent shallow reference and eight had no qualifying movement by 30 s after the fifth mark. No missing row counts as a known non-departure. Among 27 scans with a reference, 26 first crossed 10 m before the nominal first mark. Among the 18 earlier detections, confirmation preceded that crossing in 16, coincided once and followed once. This comparison describes the selected scans only.

Masking two seconds of pressure through the first click made all 45 scans unclear. Cutting the pressure and pose inputs immediately after each qualifying sample preserved all 19 detections given the same reference. The fixed reference and retrospective posture remain limitations. The study does not test T-1667 outcomes or reserve new encounters. A forward test needs independently synchronized recordings beginning in a documented shallow state, movement monitored before any cue, and independently supported caller and recipient labels.

## Replay

Use Python 3.12, NumPy 2.3.5 and SciPy 1.16.3 from the project root. Keep inputs outside the checkout. The final argument points to the project tables and [fault list](../../tools/s06.py) at c8df707ac1229b0bf98614b11d9ed48c404cf089. All hashes are checked, normalizing LF on project text inputs.

```sh
python -I experiments/surface-lead/check.py "$D/S01/sperm-whale-dialogues.csv" "$D/S06" .
```

- [S01](../../SOURCES.md#s01-dominica-dialogues), Sharma, Gero, Payne, Gruber, Rus, Torralba and Andreas (2024), [Contextual and combinatorial structure in sperm whale vocalisations](https://doi.org/10.1038/s41467-024-47221-8). [Dialogue table](https://github.com/Project-CETI/sw-combinatoriality/blob/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv). Article CC BY 4.0, separate dataset terms unclear. Credit Gero and the Dominica Sperm Whale Project for collection and original annotation and Project CETI for curation. We extract times for [W02 manifest](../dive-events.csv) rows. Role 1 is a provisional local attribution.
- [S06](../../SOURCES.md#s06-depth-and-posture), Jacobs, Gero, Malinka, Tønnesen, Beedholm, DeRuiter and Madsen (2024), [The active space of sperm whale codas](https://doi.org/10.1242/jeb.246442), [Mendeley Data v2](https://doi.org/10.17632/msvscjgtfp.2), CC BY 4.0. Use p, A, pitch and fs from the 10 Hz MAT files for 2014 tags 106a/b, 114b, 119a/b and 2015 tags 061b, 078a/b/c, 085a, 090a/b. The [download checker](../s06_host_check.py) takes names such as `sw15_061bprh10.mat`.
- [S1821W](../../SOURCES.md#s1821w-wear-estimates), @yesetsissenov, [estimated wear](https://github.com/DenisSergeevitch/whales2human/pull/1632), 2026. Read locally with 30 s inward buffers. Separate terms unclear. [Pressure faults](../pressure-faults/README.md) by @sergey-nechaev via [T-2428](../../tools/s06.md) by @Danikanik are masked. [T-2647](../../discoveries/drifting-posture.md) by @sergey-nechaev supplies revised pitch from [stays](../nose-axis/stays.csv). No roll or heading used. These are project checks on the same observations.

Codex wrote the protocol, scorer and report. A separate scalar loop, sharing the sensor loader and posture corrections, recomputed trailing pressure medians, shallow runs, first qualifying movements and crossings. It agreed on all 45 first-click classifications and all reported movement and crossing leads. No raw trajectories or original table rows are bundled.
