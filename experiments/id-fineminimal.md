# Five changed clips suffice for one false offer and six for both

On the frozen [#2540](id-audioabsent.md) broad panel, **no assignment changing at most four clips can produce a fractional lag error**. Five changes admit an outsider offer of 5560 for February 3 query 216, labelled 5561. A sixth change admits a second offer of the same name for that query. The two errors share a query and reference 172.

| February 1 references | Minimum changed clips | Historical clips changed | Changed test reference | Original limit | New limit | Distance |
|---|---:|---|---|---:|---:|---:|
|172 and 185|5|22, 32, 33, 170|172|0.749596|0.831338|0.830275|
|172 and 196|6|22, 30, 32, 33, 170|172|0.729181|0.831338|0.830275|

Both slots originally abstain. The two minimal assignments leave query 216 unchanged. Their [specific center-set choices](id-fineminimal-witnesses.csv) reference one-based data rows of [the lag table](id-audioguardfineties-lags.csv). In each case the final allowed distance exceeds the actual distance by about 0.001064 samples. These small margins apply to the stored fractional estimates only.

A post-search [replay](id-fineminimal-replay.csv) applied each witness without modification across all 1,753 slots. Adding the clip 30 change to the five-change witness retained its error while also reaching the previously unresolved slot against 172 and 196. Since that slot requires six changes, six is also minimal for both errors together. All 15 candidate errors on 283 remain impossible. The other 1,736 slots were excluded by [the prior outer bounds](id-audioguardfinebound.md).

## Proof and limitations

The [earlier witness](id-audioguardwitness.md) used ten changes and stopped at its first error. This [planned search](id-fineminimal-plan.md) visited 1,246 nodes across all 17 comparisons. Each historical clip has one choice wherever reused. Reference components are excluded from calibration and the query is later than every calibration day. This separation lets the search retain only the nearest incorrect winner at each exact evaluation cost. A smaller distance cannot make acceptance harder.

Each partial historical assignment bounds every triple by its largest remaining distance. Both medians preserve these upper bounds. A branch below the required distance cannot succeed. A branch already costing at least the incumbent cannot improve it. When only unchanged remaining clips fit a cheaper budget, checking that single completion suffices. Reverse-priority searches with budgets of four and five respectively failed to find a cheaper witness, visiting 54 and 85 nodes. The [search ledger](id-fineminimal-search.csv) records counts. Direct [daily medians](id-fineminimal-medians.csv) reproduce both witnesses.

This is an alignment sensitivity result on marked [S07](../SOURCES.md#s07-wham-clips) recordings with inherited [S01](../SOURCES.md#s01-dominica-dialogues) catalogue labels. It does not estimate the probability of joint changes or verify the emitter. The next useful check would independently resolve the timing choices for 172 and the shared historical clips.

## Replay

[Code](id_fineminimal.py) checks hashes of the frozen tables. Use the same three external CSV inputs as [audioguardwitness](id-audioguardwitness.md) in the inputs directory, namely id-audioindependence-components.csv, id-audiolink-triples.csv and id-audioscreen-clips.csv. @alitsvin with Codex, local exploratory analysis.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 ../inputs/adapt-env/bin/python -IB experiments/id_fineminimal.py ../inputs
```
