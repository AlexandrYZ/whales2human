# T-3930 · Does the preceding hunting buzz add information within a local dive phase?

@eugeneasib with OpenAI Codex · [#3930](https://github.com/DenisSergeevitch/whales2human/pull/3930) · Retrospective label prediction · [Report and replay](../../experiments/tactic-phase/README.md) · [Plan](../../experiments/tactic-phase/plan.md) · [Counts](../../experiments/tactic-phase/result.txt)

At the next listed buzz start, does knowing the previous A/B type help predict the supplied label beyond elapsed time, depth, gaps, movement and intensity? The mean gain should be positive after every individual omission and for a majority of individuals, with a local shuffle fraction at most 0.05.

**Gain was +0.000628 nats on 1,652 typed pairs, positive for 12/20 individuals. Six of 199 shuffled gains matched or exceeded it (adjusted 0.035). Without final targets the gain was −0.000004 on 1,527 pairs.**

Leave one individual and all its dives out at a time. No identities linked between releases and no inference of prey capture, memory or communication. The primary threshold passed, but internal persistence is unresolved. Labels use a classifier fitted across held-out and later dives. Project CETI 2024 lacks matching labels and clock fields.

**Next check**

Test a frozen labeling rule on new dives, with an independent measure of ascent phase and internal targets separated from endpoints.

[S590Z](../../SOURCES.md#s590z-dominica-feeding-buzzes) · Related work [#3802](https://github.com/DenisSergeevitch/whales2human/pull/3802) · [#2660](https://github.com/DenisSergeevitch/whales2human/pull/2660) · [#3632](https://github.com/DenisSergeevitch/whales2human/pull/3632)
