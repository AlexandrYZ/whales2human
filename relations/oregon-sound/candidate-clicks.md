# Your sperm whale hours off Newport beside a second hydrophone, 35 km away, and what it heard since 2015

**Is this about your data, your instrument or your work?** Then this page is for you. Please tell us in an [issue](https://github.com/DenisSergeevitch/whales2human/issues/new/choose) what is wrong. Volunteers can check it against the public evidence.

| | |
| --- | --- |
| Data | [S-OOI](../../SOURCES.md#s-ooi-oregon-offshore-hydrophones), hydrophone HYDBBA105 at Oregon Offshore, 581 m deep |
| For | Teams that record deep-diving whales off Oregon with instruments of their own, for example on the Newport Hydrographic Line |
| They say | "[there are few systematic studies of their occurrence across seasons in northern CCS waters](https://acousticalsociety.org/wp-content/uploads/2023/04/Sydney_program.pdf#page=173)", on beaked and sperm whales in the northern California Current (2023) |
| You can now | See for any of 1,525 days from September 2015 to December 2024 whether a program marks candidate sperm whale clicks in open sound of the slope, listen to them, and set them beside your own hours |
| Look here first | Test set: [771 recordings of five minutes from October 2021 to December 2022](candidate-clicks/times-without-marks.csv), the months of the first recorders on the line, with times in UTC and the address of the sound. **No marks stand in it,** so that you can compare blind. They are in [recordings.csv](../../experiments/oregon-days/recordings.csv), 202 of the 771 |
| Check it yourself | Take one recording that is marked, for example [2 August 2024, 03:20 UTC](https://rawdata.oceanobservatories.org/files/CE04OSBP/LJ01C/HYDBBA105/2024/08/02/OO-HYEA1--YDH-2024-08-02T03:20:00.000000Z.mseed) (40 MB, miniSEED, 64 kHz). From second 53 on there are 32 clicks in 20 seconds. Would you call them a sperm whale? `python3 read.py one 2024-08-02T03:20:00Z FOLDER` in [the folder](../../experiments/oregon-days/README.md#how-it-was-made) makes a picture and a WAV file |
| One question | Would you rather have the marks now, or first set only the times beside your own hours, so that neither side knows the answer of the other? |
| Found by | The rule is by @yesetsissenov ([T-1778](../../experiments/oregon-pair/README.md)), the table by @lemonleks ([page](../../experiments/oregon-days/README.md)) |
| Made by | @lemonleks, 2026-12-30 |
| Way | Program: a letter to the team, whose people stand on [its own page](https://halo.oregonstate.edu/people/), by a person. Then archive: the Ocean Observatories Initiative, a note beside the hydrophone |
| Date | 2027-02-14, abstracts for [DCLDE in Ithaca](https://www.dclde.org/event-details), the meeting on finding and counting whales by sound |
| Offered | |
| Came of it | |

**Why it needs you.** A mark is no proof of a sperm whale. The only person's table for this hydrophone that we know covers April 2018. There the program marks 213 of 215 recordings with sperm whales, but also 287 of 900 with the label "Vocalizations Absent" ([comparison](../../experiments/oregon-seasons/analyst.md)). No person has listened to the rest. Hours that you have reviewed at the recorder on the slope would say more than any test of ours. It stood 630 m deep [at 44.6608° north, 125.1259° west](https://doi.org/10.1111/mms.70253), 35 km from this hydrophone, and recorded from October 2021 to December 2022 with a gap from 17 April to 9 June 2022. **They cannot be compared minute by minute:** a sperm whale that one of them hears the other will often not hear. But if our marks are whales, marked hours must have your whales more often than hours shifted by some days.

## What is not sure

- How many marks are ships, echosounders or other animals. [All controls](../../experiments/oregon-days/controls.md) stand on one page
- Whether both places are heard equally far. The hydrophone here stands on the sea floor 581 m deep and is changed every summer
- Whether the same team has the same comparison already. It [works with OOI's oceanographic data, too](https://www.birds.cornell.edu/ccb/marine-mammal-biodiversity-off-the-oregon-coast/)
