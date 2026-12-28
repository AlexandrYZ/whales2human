# Gulf ASV towed-array intake

28 December 2026 · @a-sido · [#4588](https://github.com/DenisSergeevitch/whales2human/pull/4588). This page records what can be downloaded today from the LADC-GEMM autonomous-surface-vehicle surveys named by @yesetsissenov in [issue #1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7958515420). It does not score a listener forecast.

That note asked for array spacing and coda dates, and said the sound was available by email. The public zip for each cold-storage set is a manifest, a hash list and a readme. The WAV files themselves are not in that zip. The readme says a set larger than 25 GB is obtained by email to `griidc@gomri.org`.

## What the public files contain

| Set | Archive page | Direct zip | Public contents | Not in the zip |
| --- | --- | --- | --- | --- |
| 2015 ASV audio | [R4.x261.233:0001](https://data.griidc.org/data/R4.x261.233:0001), [doi:10.7266/N7222RSW](https://doi.org/10.7266/N7222RSW) | [download 2263](https://data.griidc.org/download/dataset/2263) | Readme, file manifest, hash list. 1,450 WAV names. | 1.38 TB of WAV, GPS, AIS, depth and calibration files |
| 2017 ASV audio | [R4.x261.233:0002](https://data.griidc.org/data/R4.x261.233:0002), [doi:10.7266/N7154FDQ](https://doi.org/10.7266/N7154FDQ) | [download 2337](https://data.griidc.org/download/dataset/2337) | Same three text files. 941 WAV names. | 1.22 TB, including WAV, GPS, AIS and hydrophone depth |
| 2015 visual log | [R4.x261.231:0001](https://data.griidc.org/data/R4.x261.231:0001), [doi:10.7266/N75T3HH9](https://doi.org/10.7266/N75T3HH9) | [download 2261](https://data.griidc.org/download/dataset/2261) | One workbook, `LADC-GEMM Observation Data (GMT).xlsx` | Nothing else listed |
| 2017 visual log | [R4.x261.231:0002](https://data.griidc.org/data/R4.x261.231:0002), [doi:10.7266/N7BK19QW](https://doi.org/10.7266/N7BK19QW) | [download 2262](https://data.griidc.org/download/dataset/2262) | Workbook and ethogram PDF | Nothing else listed |

Credit Chris Pierpoint, Lorenzo Scala, Seiche, Stan Kuczaj, Danielle Greenhow, Natalia Sidorovskaia and the LADC-GEMM field teams. GRIIDC distributes the files. The [repository terms](https://www.griidc.org/terms-and-conditions/) place downloadable data and metadata in the public domain under CC0, and ask for credit to the originating investigator. On 28 December 2026 a command-line request to `data.griidc.org` received a Cloudflare challenge. The same zip URLs returned the files above from a browser session. Keep the zips outside the clone.

The hash lists name archive paths on the distributor's storage. Those lists are not copied here.

## Sampling rate, channels and bit depth

On 28 December 2026 no WAV from these two surveys was downloadable without email. The public zips hold three text files each and no RIFF header. The public file lists show only those manifest files. The 2017 page also names `ASV dataset file inventory.docx`; a download of that file returned an error because the stored object was missing. The per-file tables `CE_WavMetadata.txt`, `CW_WavMetadata.txt` and `CW5_WAVmetadata.csv` are named in the manifests and sit in cold storage. The readme of each set says a subset is obtained by email to `griidc@gomri.org`. No email was sent.

The public sample set [R4.x261.000:0011](https://data.griidc.org/data/R4.x261.000:0011) is not from these surveys. It holds MATLAB amplitude excerpts from EARS buoys, dated 12 July to 30 September 2015, with buoy file names such as `52737DBB.013`. It is not a WAV and it is not an ASV recording.

Because no survey WAV was public, no header was opened. Sampling rate, channel count and bit depth were not read from a file. The rates used below come only from the landing pages:

- [2015 page](https://data.griidc.org/data/R4.x261.233:0001): raw data collected at 500 kHz, in 16-bit wav-format files. The abstract says each vehicle towed a two-element array. The page names the fields Channels, SamplingRateHz and BitDepth, and does not give their values.
- [2017 page](https://data.griidc.org/data/R4.x261.233:0002): raw data collected at 500 kHz, in 16-bit WAV-format files, from a two-element hydrophone array. The page says two hydrophones were towed behind the C-Worker. It does not state the channel count stored in each WAV.

Caller attribution and surface echoes cannot be checked. Those checks need the waveform, the channel layout and the arrival times. None of those are in the public files.

## Counts from the pinned zips

`parse.py` checks the four zip digests in [inputs.sha256](inputs.sha256) and prints [summary.txt](summary.txt).

- 2015 C-Worker: 1,299 WAV files, 24 June to 1 July 2015. Hashed bytes equal 157.99 h if each file is two-channel, 500 kHz, 16-bit. That rate and depth are the landing-page statement, not a header reading. The hour total matches the earlier public note of about 157 h on the C-Worker. The one-channel reading would be 316 h.
- 2015 C-Enduro: 151 WAV files, 24 to 27 June 2015, 33.62 h on the same two-channel reading. The archive manifest lists calibration files for C-Enduro channels 1 and 2. The 2015 landing page says the C-Enduro towed a two-element array. A Seiche poster of the 2015 cruise says the C-Enduro towed one hydrophone. No WAV header was public, so the channel count of those files is unread.
- 2017 C-Worker: 941 WAV files, 9 to 16 June 2017, 168.75 h on the two-channel reading. The landing page says two hydrophones, 500 kHz, 16-bit, and instrument time synchronized to UTC. One file, `CW_20170614_122641_208.wav`, is 88 bytes.
- Visual logs, counted from the workbooks, with no positions copied: 2015 has 7 encounters and 4 sperm-whale sightings, on 25 and 27 June. One of those sightings has a fluke-out dive, and one cue field mentions a vocalization on the hydrophone. 2017 has 28 encounters and 12 sperm-whale sightings, on 9, 12 and 16 June. Seven of those sightings list a fluke-out dive. These are sightings from R/V Pelican, not a continuous track of a listening whale.

Mahmud's 2017 thesis and poster describe two spherical hydrophones 2 m apart, Pamguard bearings, and sperm-whale detections, including a high false-positive rate on the surface vehicle. The 2015 poster reports codas in one of three regions. Those statements are publication evidence. They are not a check of the unreleased WAV files, and they are not a reading of sampling rate, channels or bit depth from a header.

## What this does not provide

No public file here gives a listener's depth, a tagged identity, or a verified arrival of one call at a second whale. A two-hydrophone bearing can separate directions after the audio is obtained. It does not by itself name the caller or the listener. Caller attribution and surface echoes cannot be checked, because no survey WAV was public to open.

The same June 2015 weeks already appear in the Gulf buoy records [S2851L](../../SOURCES.md#s2851l-clicks-of-the-ladc-recorders-in-the-gulf) and [S1619G](../../SOURCES.md#s1619g-gulf-pulse-intervals). Keep a date from this cruise with those records. The 2017 cruise overlaps the 2017 buoy detections already cited beside S2851L.

Related cold-storage glider sets from the same campaigns, [R4.x261.233:0003](https://data.griidc.org/data/R4.x261.233:0003) and [R4.x261.233:0004](https://data.griidc.org/data/R4.x261.233:0004), also return only a manifest zip. They were not counted here.

This intake does not pass a translation check. Stage 1 still needs the audio before bearings can be tested. Stage 4 still needs an identified listener and that listener's later behavior.

## Replay

```sh
python3 -I experiments/ladc-asv-intake/parse.py --self-test
python3 -I experiments/ladc-asv-intake/parse.py "$D"
```

`$D` is a folder outside the repository holding the four zip files under the names in `inputs.sha256`. Expect `SELF_TEST_PASS`, then the lines in `summary.txt`. The script prints counts. It does not print coordinates, and it does not fetch the cold-storage WAV files.
