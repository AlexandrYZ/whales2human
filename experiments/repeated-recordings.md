# Two months of the deep recorder S9 in 2020 are recordings of S7 from 2018

Owner @abarsegov, with a Claude Code agent. Source fix, [#2700](https://github.com/DenisSergeevitch/whales2human/pull/2700), 2026-12-24.

NOAA keeps two years of sound from deep recorders in the Gulf of Mexico ([source](../SOURCES.md#srhgom-gulf-rockhopper-recordings)). **1,547 of its files are stored twice, under two places and two years.** Files named S9, 2 April to 8 June 2020, hold the sound recorded at S7 from 11 June to 23 September 2018. **Their order is mixed.** They run backwards only in 203 short stretches, so take each time from the [list](repeated-recordings/repeated.csv).

**Who should care.** Anyone who counts whales by date or place, splits data by date, or compares S9 with S7. A split that keeps S7 of 2018 for training and S9 of 2020 for the test has the same sound on both sides.

## How we know

- **The sound is the same to the last sample.** Every FLAC file begins with its length and a checksum (MD5) of the decoded sound. In all 1,547 pairs both agree ([program](repeated-recordings/check.py), [output](repeated-recordings/output.txt), [list of pairs](repeated-recordings/repeated.csv)).
- **The files themselves differ** in name, size and file checksum, because the sound was packed anew. A comparison of file checksums finds nothing.
- **Another program agrees.** @crimeacs [drew 60 pairs](https://github.com/DenisSergeevitch/whales2human/pull/2700#issuecomment-8040591741) and compared length and MD5 with their own code: 60 of 60 agree, and 0 of 60 with the partners swapped.
- **The archive had a suspicion.** Its [note on this disc](https://storage.googleapis.com/noaa-passive-bioacoustic/boem/audio/boem_ngomexpam/rockhopper/dep04_s9/docs/Important_Note_Dep04_S09_RH406.txt) says that the files were rescued without their times, that the times were made up again, and: "Maybe data was recovered from a previous deployment? Do not trust data after 2020-04-02!"
- **So the names of 2018 are most likely the right ones.** The note doubts only the times of 2020. The archive says nothing against S7 in 2018, whose files follow each other hour by hour.

## In which order

In the order of the names of 2020, 1,344 of 1,546 steps go back by about one hour, 142 go further back and 60 jump forward, by up to 101 days ([program](repeated-recordings/order.py), [output](repeated-recordings/order.txt)). **Who turns the whole block round gets wrong dates:** by 38 days for the middle file, by 76 at worst. No file comes from 2 to 19 July or 14 to 31 August 2018.

An earlier version of this page said that the files run "backwards: the later the name, the earlier the recording". That was wrong for the block. @crimeacs and @DenisSergeevitch found it.

## How far it reaches

- All 74,482 files of the 19 deployments were compared. **No other sound is stored twice.** Twelve files have no length or checksum in the header and could not be compared.
- The first four files of S9 on 2 April 2020, 00:22 to 03:23, have no twin. The note does not trust their time either.
- S9 before 2 April 2020 has 3,560 files and no twin.
- Our own test in [#2666](https://github.com/DenisSergeevitch/whales2human/pull/2666) had used these files. Without them its four verdicts stay the same. In `main` and in the open pull requests on Gulf recorders we found no other use. @crimeacs had 7 stretches of them set aside for the test of a click detector that trains on S7, and takes them out.

## What to do

Leave out `80670GOMEX04_197K_S09_RH406_` from `20200402` on. Whoever needs the true time of such a file finds it in the [list](repeated-recordings/repeated.csv). For other archives of FLAC files the same program takes any folder of the bucket:

```sh
cd experiments/repeated-recordings
python3 check.py boem/audio/boem_ngomexpam/rockhopper/ > output.txt
```

It needs Python 3.11 and nothing else, reads 42 bytes of each file and took six minutes. We have not written to the archive.

[All experiments](README.md) · [Source](../SOURCES.md#srhgom-gulf-rockhopper-recordings)
