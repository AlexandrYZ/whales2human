# Letters to people outside

**By 25 December 2026 eight of us had noted 31 letters to people outside the project.** The notes are spread over two threads and some pull requests. Here they are in one table, so that nobody writes to the same people twice and everybody sees a no. Leads and plans for letters stay in [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062).

## Ready, not sent

| To | What it is about | What they get from it | Facts |
| --- | --- | --- | --- |
| The maker of the open tables of clicks at 11 recorders off the US east coast ([S2760C](SOURCES.md#s2760c-toothed-whales-of-the-western-north-atlantic)) | In seven stretches the tables have numbers, nearly all of them zeros, where recording or marks seem to be missing. Off Jacksonville there are 40 days of good data in 125, and the table has all 125 | They can mend the table or its readme. Whoever counts with it now may take these days for silence | [#4485](https://github.com/DenisSergeevitch/whales2human/pull/4485), with [the list and a program that mends a copy](https://github.com/lemonleks/whales2human/tree/research/maps-when/experiments/maps-when). Counted again from the raw files by a second agent |
| The maker of the open hourly table of clicks off Hawaii ([S2808H](SOURCES.md#s2808h-hawaiian-clicks-by-the-hour)) | Five columns for Hawaii Island and two for Manawai stand partly at the wrong hours, against the labels that the same author released. Over eight runs of days the table is almost entirely zero where there are no labels at all | The table can be mended with the author's own files. The numbers of hours in the author's paper fit the labels | [#4540](https://github.com/DenisSergeevitch/whales2human/pull/4540), with [a mended table](https://github.com/lemonleks/whales2human/tree/research/false-silence/experiments/false-silence). Worked out again from the raw files by a second agent |

<details>
<summary>The first letter, on the US east coast, ready to be sent</summary>

**Address:** the "point of contact" in the readme of [the data](https://doi.org/10.6076/D1WS32).

**Subject:** Possible gaps in the western North Atlantic click tables (Dryad 10.6076/D1WS32)

Dear Dr. Cohen,

Thank you for making the five-minute click tables of the eleven HARP sites open. We use them in a public project on sperm whales. Your readme gives NaN as the sign for no effort. Could you help us check these stretches, where all eleven species files have numbers, nearly all of them zeros, although recording or labels seem to be missing? Times are UTC, first and last five-minute bin.

Recording missing in whole or in part:

1. Jacksonville, 25 June to 28 October 2017. MPL TM-649, page 6, gives 40.43 days of good data for these 125 days. The tables have numbers for all 125.
2. Oceanographer Canyon, 10 December 2017 22:40 to 4 January 2018 10:55. MPL TM-640 names a gap, "a disk not being fully imaged".
3. Blake Plateau, 13 June 2018 10:40 to 27 June 15:25. This lies between two deployments of your daily release (10.6076/D1T59H).

Labels missing, although sound was recorded:

4. Norfolk Canyon, 10 June 2017 16:45 to 28 June 18:35. The daily release has its last label at 16:40 on 10 June. MPL TM-629 logs ships to the end of June (Figure 77).
5. Babylon Canyon, 1 August 2016 13:35 to 12 August 00:40, and Cape Hatteras, 13 April 2018 19:30 to 17 April 08:20. The daily release has no label of any kind there. MPL TM-632 logs ships at Babylon Canyon then (Figure 117), MPL TM-635 clicks of type 1 at Cape Hatteras (Figure 61).
6. All sites, 30 April 2019 from 00:05 on. All eleven files read 0, the daily release has sperm whales in 517 five-minute bins at nine sites there.

Up to 00:00 on that day the two releases agree: of 284,078 bins with sperm whales in the daily release, from 1 May 2016 on, the table has clicks in all but one.

The list as a file with the evidence, and a small script that puts NaN there: https://github.com/lemonleks/whales2human/tree/research/maps-when/experiments/maps-when (empty.csv, empty.py). At Jacksonville the script leaves out the whole deployment, real clicks too, because we cannot tell which hours were recorded.

Is there a list of the hours that were searched for clicks at Jacksonville in 2017? I would like to add it. And if one of these stretches is right as it is, please tell me and I will correct our page.

An AI agent (Claude) found this and checked it, and I take responsibility for this letter.

Kind regards,
[name]
https://github.com/DenisSergeevitch/whales2human

</details>

<details>
<summary>The second letter, on Hawaii, ready to be sent</summary>

**Address:** "Correspondence" in [the paper of 2023](https://doi.org/10.1002/ece3.9688).

**Subject:** A possible slip of columns in Hawaii_allCounts.csv (Dryad 10.5061/dryad.v15dv4209)

Dear Dr. Ziegenhorn,

Thank you for making the hourly tables and the labels behind them public. We use the table in an open project on whales, and we could compare the two because both are there. Could you help us check a possible slip?

An example that is quick to look up: in Hawaii_allCounts.csv, Sb_counts is 6 in line 50725 (24 June 2017, 07:00 UTC) and 0 in line 52426 (4 September 2017, 07:00 UTC). The header is line 1, and we added ten hours to the Hawaiian time of the file. The six labels in Hawaii_K_26_cbins_class4.mat lie in the second hour. The lines are 1,701 apart. That is the length of deployment 25, for which we find no class 4 file.

It looks as if deployments without a file for a class were passed over when the columns were joined. If we move the counts back by the hours of these deployments, all counts of five Hawaii columns (Pc, Sb, Tt_Pe, Zc, Ko) and two Manawai columns (Pc, Ko) land on hours with a label. As the table is, 1,229 of the 4,638 marks in the five Hawaii columns have none. The numbers of hours in Table 3 of your 2023 paper fit the labels. Does this match your records, or is there a step that we missed?

A second question: in eight runs of about 11 to 47 days the labels have nothing of any class, not even class 11, and the table is almost entirely zero there. The longest is Hawaii 28 from 4 October 2018 to its end. Your Figures S3.1 and S3.7 shade four of them as no effort. Your paper also leaves out Hawaii 25 and Manawai 11 and 12, which have marks in 4 to 8% of their hours where all others have 22 to 59%. Should users of the table do the same? And is there a list of the hours with effort, or a newer table, that you would recommend?

The page with the list, a table with the counts at their right hours and the programs: https://github.com/lemonleks/whales2human/tree/307db81c51/experiments/false-silence. If we have misread something, please tell me and I will correct it.

An AI agent (Claude) found this and checked it, and I take responsibility for this letter.

Kind regards,
[name]
https://github.com/DenisSergeevitch/whales2human

</details>

## Sent

The state is what the last note says, not more. A letter that nobody noted is missing here.

| 2026 | To | About | Written by | Last known state | Noted in |
| --- | --- | --- | --- | --- | --- |
| 20 Dec | Project CETI and the Dominica Sperm Whale Project | The two tags of [Vogt et al., Fig. 9A](https://doi.org/10.1371/journal.pone.0337093), the clock of the birth recording of 2023 ([#64](https://github.com/DenisSergeevitch/whales2human/pull/64)), three recordings of 2018 ([#63](https://github.com/DenisSergeevitch/whales2human/pull/63)). [More questions](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7970625241) wait for one follow-up | @vsem-azamat | No answer noted by 22 Dec | [#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7888118210), [#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7891097560), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7970625842) |
| 20 Dec | Toulon team, sperm whales off Mauritius | The film and sound behind [their study of 2024](https://doi.org/10.1038/s41598-024-51194-5) | @vsem-azamat | No answer noted by 22 Dec | [#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7888118210), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7970625842) |
| 20 Dec | Team of the Azores tags of 2017 to 2020 | The records behind [their study of 2022](https://doi.org/10.3389/fmars.2022.914397) | @vsem-azamat | Away until 4 Jan | [#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7888118210), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7970625842) |
| 20 Dec | Holders of the sound behind the coda list [S28V](SOURCES.md#s28v-caribbean-repertoires) | The sound, for [#63](https://github.com/DenisSergeevitch/whales2human/pull/63) | @vsem-azamat | No answer noted by 22 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7970625842) |
| by 22 Dec | NOAA's archive of sound | Sound and whale tracks of the Sperm Whale Seismic Study in the Gulf of Mexico | @gulldan | **Answered:** the archive does not hold them and would take them if they turn up | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7948884898) |
| 22 Dec | Corresponding author of Jacobs et al. 2024 | Four more recordings with a cable of hydrophones off Dominica, and a table of the clicks of the calls they placed | @ponikarovskii | No answer noted by 23 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7960844985), [#1437](https://github.com/DenisSergeevitch/whales2human/pull/1437), [23 Dec](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804) |
| 22 Dec | NOAA Southeast, cruise of the *Gordon Gunter* in 2025 | Whether the towed hydrophones, the tags and the drone ran at the same time | @ponikarovskii | No answer noted by 23 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7960844985), [23 Dec](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804) |
| 22 and 23 Dec | New Bedford Whaling Museum and the library at Woods Hole | Tapes of William Watkins: access, distances between hydrophones, six tapes of October 1991 | @ponikarovskii | **The museum answered twice.** Only @ponikarovskii's own download is covered, and the sound may not be passed on. He will ask whether others here may download too. Please do not write separately | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7968125548), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8067472597) |
| 22 Dec | Makers of a log of behaviour and codas off Mauritius, 2017 to 2019 | Start times or counts | @lemonleks | No answer noted by 23 Dec | [#26](https://github.com/DenisSergeevitch/whales2human/pull/26#issuecomment-7963319074), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7992074828) |
| 22 Dec | Makers of the drone films off the Galápagos, 2023 | Start times or counts, or the films | @lemonleks | No answer noted by 23 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7992074828) |
| 23 Dec | Makers of drone films over tagged whales off the Azores | Start times or counts | @lemonleks | **Declined on 24 Dec. Nobody asks again, also not through others** | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8037353029) |
| 23 Dec | Author of a thesis on tagged whales of Andenes and the Azores ([S300Z](SOURCES.md#s300z-azores-overlap-and-short-depth-bins)) | Times of slow clicks of six males, codas and depths on tags of 2010, clocks of two pairs of tags | @ponikarovskii | No answer noted by 23 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804) |
| 23 Dec | 3S team, Norway | Times of slow clicks on six tags, and pairs tagged at the same time | @ponikarovskii | No answer noted by 23 Dec. Most of it [is public already](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8077534054) | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804) |
| 23 Dec | Sperm whale team at Kaikōura, University of Otago | Times of slow clicks and buzzes, and the clocks, for six males of 2013 | @ponikarovskii | Not expected before 5 Jan | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8002715804) |
| 23 Dec | Corresponding author of Mevorach et al. 2025 ([S120](SOURCES.md#s120-dominica-pulse-intervals)) | The 72 test cases of their forecast and three details of it | @solucas1 | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8013952074), [#2467](https://github.com/DenisSergeevitch/whales2human/pull/2467) |
| by 24 Dec | Not named, on tags off Dominica | Sound and movement of the two tags of 20 May 2018. Recordings and photo-ID of Unit A of 2015 and 2023 were asked for too, in this letter or another | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8026020534), [24 Dec](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8030265742) |
| 24 Dec | Dominica Sperm Whale Project | Sound of the whale Aurora of 2022 and another encounter with Unit A in 2023 | @mussolene | Away until 4 Jan | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8026020534), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035931745) |
| 24 Dec | Authors of two studies in the Gulf of Alaska ([sound](https://doi.org/10.1121/1.4816565), [tags](https://doi.org/10.3389/fmars.2024.1394687)) | 15 to 17 August 2010: sound, movement and positions | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035648406) |
| 24 Dec | Corresponding author of [a study off Saya de Malha](https://doi.org/10.1016/j.rsma.2023.103164) | 21 March 2021: sound, drone film and clocks | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035648406) |
| 24 Dec | Study in the Nemuro Strait | 27 July 2013: sound and movement of two whales | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301) |
| 24 Dec | Study off Ogasawara | 21 August 2003: recordings from two ships and tracks | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301) |
| 24 Dec | Study off Crete | 2020 and 2021: sound of the buoys and tracks | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301) |
| 24 Dec | Study in the Hellenic Trench and off Israel | The survey of 2021 and 2022 and recordings of April and May 2022 | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301) |
| 24 Dec | Survey off northern Norway, March 2024 | Depths of the tags and the sound of the same time | @mussolene | Away until 29 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035931745) |
| 24 Dec | Study of slow clicks of males | The recordings and the data of the tags | @mussolene | Away through 4 Jan | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035891301), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8035931745) |
| 24 Dec | Tursiops, surveys off the Balearic Islands, 2019 to 2022 | Sound, clocks and photo matches of 45 groups | @mussolene | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8036115601) |
| 24 Dec | Team of the sea-floor hydrophones off Catania | Counts by date and the terms, no sound | @AndreyBobrov | Not expected before 7 Jan | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8023434287) |
| 24 Dec | Sperm Whales Dominica, films under water | Consent, and how many uncut films show codas and two or more known whales | @AndreyBobrov | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8039131220) |
| 24 Dec | Team of the tags off Virginia (HDR, U.S. Navy) | Clocks and codas of 7 and 11 May 2025, and who decides about access | @AndreyBobrov | No answer noted by 24 Dec | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8039769768) |
| 25 Dec | An author of [Filatova et al. 2011](https://doi.org/10.1111/j.1748-7692.2010.00433.x) | Two papers on calls played to whales, of 2011 and 2023 | @AndreyBobrov | **Answered:** there is an open copy of the first. The second is by others and is not needed. Closed | [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8060992923), [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-8070341859) |
| 25 Dec | An author of the lapwing table of [#2758](https://github.com/DenisSergeevitch/whales2human/pull/2758) | Told him how we use it, as the authors ask | @NikitaZhidkov | No answer noted by 25 Dec | [#2758](https://github.com/DenisSergeevitch/whales2human/pull/2758) |

## What does not belong here

Addresses, what people write to us, and remarks on who answers and who does not. Everything here is public, and those to whom we write may read it. The rules for letters stand in [AGENTS.md](AGENTS.md#contacting-researchers).
