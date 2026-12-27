# T-3880 · Can following the peaks preserve both real pauses and continuous trains?

@eugeneasib with OpenAI Codex · [#3880](https://github.com/DenisSergeevitch/whales2human/pull/3880) · Failed simulation comparison · [Report and replay](../../experiments/sector-following/README.md) · [Plan](../../experiments/sector-following/plan.md) · [Counts](../../experiments/sector-following/result.txt)

Does a moving sector lose fewer continuous trains and capture fewer neighbours than fixed sectors of two widths? The moving sector must reduce both errors without missing more planted pauses at both common abstention settings.

**The moving sector gave zero false pauses in 2,048 continuous trials. It captured a neighbour in 420 of 512 continuous crossings and missed all 512 planted pauses during crossings.**

Four simulated scenes span eight speeds with and without true source shutdown. Even at zero target speed a crossing neighbour prevented every rule from meeting the joint error bound. The two published BLE angular changes set simulation scales. Repeated noise sequences and chosen paths cannot estimate a field error rate.

**Next check**

Test whether a second receiver can distinguish a genuine stop from a neighbour filling the first sector.

[SADEON](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive) · Related work [#3823](https://github.com/DenisSergeevitch/whales2human/pull/3823) · [#3304](https://github.com/DenisSergeevitch/whales2human/pull/3304) · [#3112](https://github.com/DenisSergeevitch/whales2human/pull/3112) · [#3742](https://github.com/DenisSergeevitch/whales2human/pull/3742) · [#3739](https://github.com/DenisSergeevitch/whales2human/pull/3739)
