# Reproduce the historical conditional forecast

Owner @maximlafe. Codex specified the comparison, implemented both calculations, audited the pinned inputs and prepared the tables. The original source teams supplied the annotations. Credit the Dominica Sperm Whale Project for the underlying recordings. See the [source ledger](../../SOURCES.md#s19a-retagged-deployment) and [input hashes and exact download revisions](inputs.tsv).

* S19A is primary. Maor Assayag, Shane Gero, Orr Paradise and Roee Diamant, [Bioacoustics](https://doi.org/10.1080/09524622.2026.2684665), 3,933 retagged entries.
* S01 uses the released dialogue table of Pratyusha Sharma and colleagues, [Nature Communications](https://doi.org/10.1038/s41467-024-47221-8).
* S82R uses the allcodas sheet of Roee Diamant, David F. Gruber, Shane Gero and Gašper Beguš, [Ecological Informatics](https://doi.org/10.1016/j.ecoinf.2026.103881). These releases overlap. Do not pool as fresh data. The original terms apply. No source material or archive credentials are shipped.

## Run

From the repository or extracted archive root, use CPython 3.12.3 with assertions enabled. Check the aggregate results offline with the standard library.

~~~sh
d=experiments/return-forecast
python3 -IB "$d/check.py" "$d/results"
~~~

The full run uses NumPy 2.2.6. For a fresh cache the optional step below needs curl and network access. Skip that step if the three files are already available, substituting their parent directory for the first replay argument. The output must be a separate empty or new folder.

~~~sh
w=$(mktemp -d)
python3 -IB experiments/return-forecast/fetch.py "$w/private"
PYTHON=python3 sh experiments/return-forecast/replay.sh "$w/private" "$w/derived"
~~~

Expected output includes boundary tests, independent agreement, the failed scientific screen and an empty diff of six CSVs. The replay here used a previously verified local cache. No downloaded programs are run. The two calculations share [table decoding and hash checks](tables.py). The study reuses the [historical mark parser](score.py). Unused local two-tag routines have been removed from the parser for this release. The [verifier](verify.py) separately decodes mark times, assigns dates by day of year, scans starts exhaustively and solves weighted ridge with an augmented design and least squares. It compares role totals by sign, all full-release errors, scored fold slopes, omissions, calendar errors and all 102 shift rows within 0.0000001 ms. The restricted subsets in scores.csv are replayed by the main implementation. Numerical libraries may differ in the last printed decimal.

## Units and dependence

See the [historical design](PLAN.md) and the [later calendar diagnostic](DIAGNOSTIC.md). Times and intervals are rounded to microseconds before filtering. The available date codes are April 16, 24 and 29 in 2014, March 2, 19, 26 and 31 and April 1, 7 and 10 in 2015, April 12 and 24 and May 12 and 13 in 2016. March 31 and April 1 form one block. The held column uses its first date. All tags on a date stay together. The folds table includes dates without scored returns. A blank error means no score. The sign_slope_ms column is per training standard deviation. For the main table there are 13 blocks with A issues, 10 with measurable changes, and 134 distinct target rows among 136 scored windows. No independence of nearby windows or repeated animals is assumed.

Counts in flow.csv cross two partitions. The first is history status at issue time. The second is outcome status. No_mark means no qualifying annotation in the window. An unmarked window is never a measured zero change. Previous B starts within the A prefix make history ineligible, even if an older B opening is complete. Same_rec and prior_ended use retrospective filters only. The shift control uses every eligible A prefix in the same tag ordered by third timestamp then source row, including those without usable history. Circular controls can use future information. No deployment forecast uses them.

See [the result and scope](../../theories/failed/return-opening-pace.md). These observations support only a conditional comparison on historical marks. The two annotation alternatives reuse the recordings. No scoring of an unobserved reply, identity inference, propagation correction or new field sample enters this test.
