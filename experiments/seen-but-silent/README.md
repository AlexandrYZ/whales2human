# Seen but silent: files

[Result](../../theories/failed/seen-but-silent.md) · [Plan](plan.md)

```sh
python3 -I experiments/seen-but-silent/replay.py
```

No packages, some seconds. Expected: first reading 87 of 379, 73 of 121, 1 of 60, all marks pass. Strict reading 16 of 379, 50 of 121, 0 of 60, no mark passes, "undecided". 95 flagged clips on silent days, 70 trains only. Known sounds: 29 of 240, 10 of 238, 26 of 239. Train days 71: 67 and 0. Humpback on 3 silent days.

- `days.csv`: the 560 station-days, group, pieces read, and whether the table is silent on both neighbour days.
- `clips.csv`: the 500 clips with start time, the program's score and the four votes (A and B: Y, Q or -; C and D: H, T or N). `blue_whale_sweep` marks the two clips that both readers of the second round named.
- `references.csv`: the 717 pieces of known sea lions and seals, quiet hours and humpback days, with votes of readers E and F on the held-out ones. The columns E and F of `clips.csv` belong to the same round.
- `flacbit.py`: reads a piece from the middle of a FLAC file by byte range. Needs `av` and `numpy`.
- `listen.py`: takes the pieces and scores them. Needs `torch`, `scipy`, the backend folder of [Ear of Poseidon](https://github.com/crimeacs/phasehunter-coda-live) in `POSEIDON_BACKEND`, and `audio.csv` (station, object name, size) listed from the bucket `noaa-passive-bioacoustic`, folder `sanctsound/audio`. About 16 GB of traffic. Usage: `python listen.py days.csv out/main.jsonl 48 6`, make `out/` first.
- The votes are made by eye and cannot be replayed, only read again.
- 20 silent and 20 heard days of the pilot are left out.

The sound and the sighting records are not here.
