# Click letters

Write each click as a sound letter (A O U E I) plus a rhythm mark (`b s m l . +`), as in `Es`. [Result](../../theories/current/click-letters.md) · [plan](plan.md)

| File | What it is |
| --- | --- |
| [letters.py](letters.py) | The method in full, and a tool: `python letters.py FILE T1 T2 ...` prints a symbol for each click time of one call |
| [letters.json](letters.json) | The five centres |
| [clicks.csv.gz](clicks.csv.gz) | 22,200 clicks: public recording, channel, time, letter, rhythm mark, shape (×50), and whale, date and rhythm where the published table names them. Our own click times and measurements. No sound |
| [atwood.csv](atwood.csv) | Atwood's 86 calls with depth, vertical speed, and the letters of the old and new recipe |
| [check.py](check.py) → [check.txt](check.txt) | Every number that needs only the table, 3 seconds |
| [check_tools.py](check_tools.py) | The sorting (k-means) used by both checks |
| [microphones.py](microphones.py) → [microphones.txt](microphones.txt) | Two hydrophones and added noise, old recipe against new. Needs the recordings |

```sh
cd experiments/click-letters
python3 check.py                       # numpy
python3 letters.py --rebuild AUDIO_DIR > new.csv   # numpy, soundfile
python3 microphones.py AUDIO_DIR
```

Put the original files anywhere under `AUDIO_DIR`: S07 clips by number (`1367.wav`), the others by their archive names. With the 590 recordings at hand, the rebuild gave 20,906 of 20,915 letters as in the table.

Rows named `rowN` (N is the line of `DominicaCodas.csv`, header = 1) and part of the numbered S07 clips were measured from a padded copy. Their times follow the release rule that a clip starts .5 s before its first click. We have not checked them against the original WAV.

Our click detector is not included, so choosing the clicks cannot be repeated from here. The mark uses the gaps of the whole call. A click shared by two calls is listed once, so .2% of the marks differ if you count them again from the listed times. A click enters if the detector gave it at least .94 and its call has three clicks or more.

`atwood.csv` cannot be rebuilt from here: its old letters come from our first alphabet, whose centres are not included. Its depth and speed come from `experiments/galapagos-ocean/extensions/dominica/retag_context.csv`.
