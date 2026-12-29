# T-5028 · Quick rows beside the short creaks of 1990

[Result](../../theories/current/chirrups.md). Nothing here was planned before we had looked. All agents named here are AI agents, Claude like the author.

| | |
| --- | --- |
| The counts of the page | [compare.py](compare.py), [compare.txt](compare.txt) |
| Does the reader of T-3250 make rows even? | [laid.py](laid.py), [laid.txt](laid.txt) |
| The picture | [figure.py](figure.py), [three-rows.png](three-rows.png) |

## Count again

CLALL.txt is `clall.txt` of [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), S01.csv is `sperm-whale-dialogues.csv` of [S01](../../SOURCES.md#s01-dominica-dialogues), S02.csv is `pacific_coda_data.csv` of [S02](../../SOURCES.md#s02-pacific-codas). Their checksums stand in SOURCES.md. The rows of T-3250 lie in [own-clicks](../own-clicks). NumPy, and Pillow for the picture. A few seconds.

```sh
python3 compare.py CLALL.txt S01.csv S02.csv > compare.txt
python3 figure.py CLALL.txt S01.csv
```

With sound, as in [T-4390](../hunts-in-sound/README.md), about ten minutes with six processes. SHEET2 and SHEET3 are the two data sheets of [S243C](../../SOURCES.md#s243c-individual-buzz-clicks), KEEP is a folder with `donors.pkl`, which `python3 ../own-clicks/donors.py KEEP` makes.

```sh
python3 laid.py CLALL.txt SHEET2,SHEET3 KEEP 200 6 > laid.txt
```

## Notes

- **What we did not read.** compare.py drops the last eight gaps of every row of T-3250 with 17 clicks or more as soon as it reads the line, the last seven of the 214 rows with 16, and all columns that say how a row ends.
- **The numbers of 1990** are typed in from the [thesis](http://whitelab.biology.dal.ca/lw/publications/Weilgart%201990%20Ph.D.%20thesis.pdf): 278 creaks, p. 83, with 16.7 clicks (3 to 100) and gaps of 0.05 s (0.01 to 0.27 s) on average, p. 85. Length 0.77 s (0.10 to 3.9 s), p. 85. Creaks by number of clicks, 94 below 11, then 75, 46, 39 and 24, and codas of nine clicks, 1.70 s, Table 2, p. 38. Creaks by average gap: 67 up to 25 ms, 140 up to 75 ms, 73 above, Table 2. The two numbers read off Fig. 26 are ours and rough, because its dots lie on one another.
- **A puzzle on p. 43.** The steps of her gaps are given there as "2 to 5 clicks/0.05 s". That would be 10 to 25 ms, and it fits neither her average of 50 ms nor Fig. 26, where the dots stand near 25, 50, 75 and 100 ms. With "2 to .5" it fits both, so we take it for a lost point. She played the tapes at half speed (p. 26). Her codas of nine clicks are as long as those in the later table (1.70 and 1.64 s), so her times are those of the whales and not of the slow tape.
- **Even** means that the middle one of the last six gaps that we read is less than 1.15 times as wide, and less than 1.15 times as narrow, as the middle one of gaps 3 to 8. We tried this one limit. Short rows have less time to change: of the rows of 26 to 35 clicks 82% are even in the Gulf, 50% in the Pacific and 48% in hunts. So the page compares rows of about the same length. For all rows of 36 clicks and more the shares are 72%, 52% and 13%.
- **How many of the long rows of the Gulf could be hunts?** If every chirrup kept its pace and hunts did so in 13%, 72% even rows would leave room for 33% hunts. With every encounter and tag alike, 48% and 18%, it is 63%.
- **Longer rows are a little quicker** in all sets, as in 1990 (r = -0.30). Here it is a rank correlation: -0.19 in the Gulf, -0.13 in the Pacific, -0.57 in hunts. This tells little.
- **Rows come in bursts.** To the next row it is 3.4 s in the Gulf and 5.1 s in the Pacific, in the middle. At least 13% and 7% of the rows begin before the one before them is over, so two whales click at once, or one row was read as two. [Blasi and colleagues](https://doi.org/10.1371/journal.pone.0250888) describe a whale in a net that made 43 rows, 21.9 clicks and 0.86 s on average, 2.4 s apart. It was alone, and no other whale was seen or heard near it. They find the number of clicks like that of the chirrups of Goold (1999), which we have not read, but the rows slower than usual social creaks.
- **laid.py** takes the first 200 long rows of the list and no random ones. They come from 19 of its 35 tags.
- **The picture** shows no real row. Every gap is the middle one of many rows at that place: 72 calls off Dominica of 17 clicks and more, 121 rows of the Gulf of more than 60, 233 hunting rows of more than 100. We found no licence for S429C, so we publish only counts and such middle values, no click times.
