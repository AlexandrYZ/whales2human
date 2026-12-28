# T-4428 · Cleaning the sound can erase sperm whale clicks

@crimeacs with Claude Code · 28 December 2026 · [#4428](https://github.com/DenisSergeevitch/whales2human/pull/4428) · [Plan](plan.md) · [Table](score.csv) · [Check your own sound](clean_check.py)

**Look for clicks in the sound as it was recorded.** Two common cleaners take a sperm whale's click for noise. The Earth Species network [biodenoising](https://github.com/earthspecies/biodenoising), made for calls, keeps 15% of marked clicks at its own rate. The filter [noisereduce](https://github.com/timsainb/noisereduce) keeps 83% by default. When we added sea sound, no cleaner kept more than 23%.

## Result

Clicks marked by people near Dominica, 16 days or boat recordings, that a plain click finder finds before cleaning. The same finder and bar are used after cleaning. **Days weigh alike.** Ranges are 99.3%, because seven questions of one plan shared .05.

| Cleaner | Kept, sound as it is (4,155 clicks) | Kept, sea sound added (3,337 to 3,470 clicks) | Level of the clicks, as it is |
| --- | ---: | ---: | ---: |
| noisereduce, default | .83 (.70 to .94) | .13 (.06 to .21) | −9 dB |
| noisereduce, steady noise | .86 (.75 to .96) | .23 (.12 to .35) | −6 dB |
| Network, 16 kHz, its default | **.15 (.03 to .34)** | .03 (.01 to .08) | −36 dB |
| Network, full rate | .36 (.18 to .59) | .14 (.07 to .23) | −25 dB |
| No cleaning (control) | 1.00 | 1.00 | 0 |
| Click remover (control, must fail) | .75 (.63 to .86) | .58 (.48 to .69) | −36 dB |

By the plan a cleaner is safe if it keeps 95% or more, with and without added sea sound. **None passed.** For noisereduce with steady noise on sound as it is, the range reaches .96, so harm is not shown there.

- **noisereduce makes clicks weaker, it does not move them.** On sound as it is, 98% of the marked clicks stay among the loudest peaks, so a lower bar would bring most back. With sea sound added only 84 to 90% stay there.
- **The network removes them.** What is left has another shape, and 9 to 10% of the clicks still found move by more than 1 ms. It works as made: it lifts invented falling calls out of noise by 11 to 15 dB.

## The share depends on how you count

- **Days alike or all clicks in one pot.** noisereduce by default keeps .83 with days alike and .95 in one pot. Two of the 16 days fall below one half. The network at 16 kHz keeps .15 and .58.
- **The finder.** A second one, on wave height, gives .91, .91, .24 and .48 for the four cleaners. The order is the same, the loss milder.
- **A separate program,** `clean_check.py`, gives .84 and .87 for noisereduce with days alike, .96 and .96 in one pot. It takes every mark of a clip, 5,042 clicks. It does not test the network.

## What this cannot show

- Anything about faint clicks. Only clicks 12 dB over the middle level were followed, mostly loud ones.
- Other seas. The clicks are from Dominica, the added sea sound from two shelf places off the United States.
- Other settings or other cleaners. A cleaner made for clicks may do better.
- That cleaning is bad for calls. The network was made for calls, not for clicks.

## Try it on your own sound

```sh
uv run --no-project --with numpy --with scipy --with soundfile --with noisereduce==3.0.3 python experiments/clean-clicks/clean_check.py LIST.csv FOLDER
```

`LIST.csv` has the columns `sound`, `channel`, `day` and `clicks` (times in seconds, separated by spaces). [Our output](check_output.txt). We cannot share the clips here, so our numbers repeat only with the source collections below.

The plan was locked by checksum on our own computer before the score and became public after it. The study's own programs need our folders and are not included. The network was written out from its description, and its weights were read without running outside code.

## Credit

Sound and clicks: Dominica Sperm Whale Project and Project CETI, [S07](../../SOURCES.md#s07-wham-clips), [S04](../../SOURCES.md#s04-may-recordings) and [S62R](../../SOURCES.md#s62r-remote-codas). Sea sound: NOAA SanctSound, Gray's Reef and Channel Islands. Cleaners: Marius Miron and colleagues, Earth Species Project ([paper](https://arxiv.org/abs/2410.03427), weights CC BY-NC 4.0); Tim Sainburg, noisereduce.
