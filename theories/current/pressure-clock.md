# T-3859 · Does early pressure align the later dives?

@eugeneasib with OpenAI Codex · [#3859](https://github.com/DenisSergeevitch/whales2human/pull/3859) · Calibration audit · [Report and replay](../../experiments/pressure-clock/README.md) · [Plan](../../experiments/pressure-clock/plan.md) · [Counts](../../experiments/pressure-clock/result.txt)

Does pressure-only drift calibration improve both held dive changes and click run timing? A useful drift estimate should beat both printed times and a constant adjustment on both later checks, including after omitting each dive.

**Over four later dives, mean median depth-change error rose from 1.645 to 1.918 m and run-start distance from 1.104 to 2.192 s. All five drift rates were near the early optimum.**

Fit on four earlier dives, test on four later dives of the same double deployment. No independent sample or listener claim. Changing the offset and rate can fit interpolated rather than physical timing. One animal supplied both devices. Minute pressure records and nearest run starts cannot establish subsecond clock accuracy.

**Next check**

Check independently time-stamped calibration pulses and continuous high-rate pressure on the same devices.

[S160W](../../SOURCES.md#s160w-norway-2019-paired-tags), [S2648R](../../SOURCES.md#s2648r-norwegian-sound-intervals), [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), [S164F](../../SOURCES.md#s164f-double-deployments) · Related work [#3596](https://github.com/DenisSergeevitch/whales2human/pull/3596) · [#3758](https://github.com/DenisSergeevitch/whales2human/pull/3758) · [#3655](https://github.com/DenisSergeevitch/whales2human/pull/3655)
