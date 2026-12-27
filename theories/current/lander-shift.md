# T-3882 · Can changing viewing directions imitate a lander shift?

@eugeneasib with OpenAI Codex · [#3882](https://github.com/DenisSergeevitch/whales2human/pull/3882) · Conditional simulation with unresolved motion · [Report and replay](../../experiments/lander-shift/README.md) · [Plan](../../experiments/lander-shift/plan.md) · [Counts](../../experiments/lander-shift/result.txt)

Can a stationary pair appear to move by at least 26.65 m when early and late views share the same angular cells? At both scenario spacings each calibration must give at most 5 false shifts and detect at least 80 of 100 known steps on the shared cells.

**Across four settings equal weighting of five shared cells gave 41 to 58 false shifts and 55 to 68 detections per 100. All angles with equal track weights gave zero false shifts and 98 to 100 detections.**

After excluding 22 pairs, 602 rows on 179 tracks remained. Neither stricter date screen covered both periods. The 250 m and 280 m spacings are scenarios only. No biological response was tested. Five late rows carry 60% of the balanced weight. Cell selection and weighting change together. No separate daily tilt or position record establishes a real move.

**Next check**

Check independent position and orientation records before applying any correction across 5 November 2019.

[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive), [SADEONP](../../SOURCES.md#sadeonp-adeon-hourly-marine-mammal-presence-spreadsheets-and-ctd-metadata) · Related work [#3617](https://github.com/DenisSergeevitch/whales2human/pull/3617) · [#3512](https://github.com/DenisSergeevitch/whales2human/pull/3512) · [#2968](https://github.com/DenisSergeevitch/whales2human/pull/2968) · [#3612](https://github.com/DenisSergeevitch/whales2human/pull/3612) · [#3620](https://github.com/DenisSergeevitch/whales2human/pull/3620) · [#3448](https://github.com/DenisSergeevitch/whales2human/pull/3448) · [#3198](https://github.com/DenisSergeevitch/whales2human/pull/3198)
