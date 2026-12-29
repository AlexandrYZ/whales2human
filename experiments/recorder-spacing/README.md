# Recorders 10 to 20 km apart often heard sperm whales in the same hour, beyond 20 km seldom (16 groups, exploratory)

New here is one count: how often people noted sperm whales on both of two drifting recorders in the same hour, by the distance between the two, from the open notes of the ADRIFT survey off the US west coast (2021 to 2023).
We found no such count for sperm whales, in the authors' report or elsewhere. [#NNNN](https://github.com/DenisSergeevitch/whales2human/pull/NNNN), 29 December 2026, @lemonleks with Claude Code. No plan was fixed before the count.

![Share of hours with sperm whales on both recorders, by distance, in three areas](spacing.png)

Take every hour in which people noted regular clicks of sperm whales on at least one of the two recorders. In how many were they noted on both?

| km apart | groups | hours, one or both | both | range | each group the same weight | without the strongest group | other hours of the day | without silent recorders |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: |
| under 5 | 10 | 249 | 53% | 34 to 91 | 59% | 72% | 36% | 81% |
| 5 to 10 | 13 | 433 | 61% | 47 to 70 | 51% | 57% | 39% | 70% |
| 10 to 20 | 10 | 519 | 43% | 22 to 57 | 38% | 34% | 29% | 56% |
| 20 to 40 | 6 | 289 | 16% | 1 to 24 | 6% | 3% | 12% | 31% |
| 40 to 80 | 5 | 86 | 0% | none | 0% | 0% | 1% | 0% |

- **Group**: recorders of one site whose times overlap, 2 to 8 of them. Two of the 16 are off San Francisco, the others in the three areas of the picture. Some groups have only one or two hours in a row of the table.
- **Hours** are counted once for each pair. The 1,576 in the table come from 411 different hours.
- **Range**: whole groups drawn again 5,000 times, the middle 95%. With so few groups the true doubt is larger.
- **Strongest group**: the one that changes the share most when it is left out.
- **Other hours of the day**: one recorder's hour against the other's hours 3 to 12 hours before or after. This is what two recorders share when there are simply whales about that day.
- **Silent recorders**: 12 on which this table has no sperm whales, while another of their group has some.

## What it says

- **Up to 20 km, two recorders are not two separate witnesses.** They shared more hours than the day explains: 15 points more at 10 to 20 km (4 to 22).
- **At 20 to 40 km they shared few hours, and we cannot tell that from the day alone:** 4 points more (-4 to 9). It is not a safe distance. In November 2023 off Morro Bay it was 26%, and five of the eight recorders, 4 to 24 km apart, had sperm whales in nearly the same hours.
- **The areas differ more than the distances.** At 5 to 10 km: Humboldt 73% (7 groups), Morro and Monterey Bay 61% (2), Oregon 29% (4). This is why the row under 5 km is not the highest: over half of its hours are from Oregon.
- **Distance within one group.** Recorders drift apart with time, so we also compared pairs in the same hour of the same group. The nearer half shared 44%, the farther half 32%, 12 points less (3 to 20; 10 groups, typically 8 and 15 km).
- **Much of that hangs on the silent recorders.** Without them it is 59% and 52%, 7 points (-4 to 18; 8 groups). Leaving them out pushes the shares up, because we choose them by the answer.
- **Near is no promise either.** Off Oregon nobody noted sperm whales on ADRIFT_073 in the 34 hours when another recorder within 5 km had them. For ADRIFT_078 it was 25 hours, 22 of them within 5 km. We cannot tell a recorder that heard badly from one that the clicks did not reach.

**If you plan recorders:** do not count hours on recorders less than 20 km apart as independent. Farther apart, still count days or groups, not recorder hours. Two recorders close together show how much one of them misses.

## What it does not tell

- It is not a detection range. Nobody knows where the whales were. Two recorders can hear different whales in the same hour.
- The notes join clicks up to 30 minutes apart into one encounter. That can turn two near misses into a shared hour.
- Few groups, most of them one to five days long. Two groups carry Morro and Monterey Bay, one (November 2023) most of its hours. At 20 to 40 km off Humboldt there are 15 hours, and there one of the two recorders had no sperm whales for the whole day, so the 0% says little.
- All recorders hung at 100 m. Many recordings are marked "compromised", and some have a first channel that was too quiet. Without the quiet ones the table hardly changes (43% becomes 47% at 10 to 20 km). The pair of June 2021 recorded only about half of the time.
- One log looks 7 hours off. For ADRIFT_017 sperm whales are logged from 12:00 to 15:03 on 25 April 2022, but it began to record at 19:00 UTC. In local time the two fit. The authors' hourly table has no sperm whales for it, and we left that as it is. Moved by 7 hours, no share of all hours in the table changes, only the mean of the groups at 5 to 10 km goes from 51% to 55%.

## Run it

Two files of the authors, both checked by SHA-256. No sound.

```sh
mkdir -p ~/adrift && cd ~/adrift
base=https://raw.githubusercontent.com/SAEL-SWFSC/Adrift/b2a26508f8e19e3606fb503770e9b51c05ca07d9/data
curl -o pmBin_adrift.rdata "$base/Pm/pmBin_adrift.rdata"
curl -o Deployment_Details_-_deployDetails.csv "$base/Deployment%20Details%20-%20deployDetails.csv"
cd -   # back to this folder
uvx --with rdata==1.1.0 --with pandas==3.1.2 --with numpy==2.6.0 --with matplotlib==3.11.2 python3 spacing.py ~/adrift ~/adrift-out
```

It takes a few seconds, tests itself first, and writes [cells.csv](cells.csv) (all areas, distances and variants), [near_far.csv](near_far.csv), [silent.csv](silent.csv), [pairs.csv](pairs.csv) with the authors' quality notes, the picture, and `pair_hours.csv` with every pair and hour (0.8 MB, not kept here).

## Credit

All listening and all notes: Shannon Rankin, Kourtney Burger, Cory Hom-Weaver, Kaitlin Palmer, Taiki Sakai and Anne Simonis, NOAA Southwest Fisheries Science Center, with partners at Oregon State University and others: [Adrift in the California Current Survey](https://espis.boem.gov/Final%20Reports/BOEM_2025-020.pdf), BOEM 2025-020, [data](https://github.com/SAEL-SWFSC/Adrift/tree/b2a26508f8e19e3606fb503770e9b51c05ca07d9) (CC0 1.0), [how the notes were made](https://sael-swfsc.github.io/adrift-analysis-methods/content/ToothedWhales/SpermWhales-Detection.html). Mistakes in the count are ours.

Near to this question: [Barlow and Taylor 2005](https://doi.org/10.1111/j.1748-7692.2005.tb01242.x) heard slow clicks up to 37 km from a ship. [Shabangu and others 2020](https://doi.org/10.3354/esr01089) had two moored recorders 4.8 km apart, one with 22% more sperm whale time. [Merkens and others 2019](https://doi.org/10.3354/esr00960) found high and low rates at sites 10 to 50 km apart.
