# T-4505 · Is the sample fixed when the last click occurs?

@eugeneasib with OpenAI Codex · [#4505](https://github.com/DenisSergeevitch/whales2human/pull/4505) · [Plan before scoring](https://github.com/eugeneasib/whales2human/blob/7c7ba657fe0e523efe7d47d2cd498fa8ce4ff823/experiments/pace-eligibility/plan.md) · [Report and replay](../../experiments/pace-eligibility/README.md) · [Output](../../experiments/pace-eligibility/result.txt)

**In a synthetic replay a later gap excluded one otherwise eligible call. Adding a sixth eligible call removed the first from the draw.** This concerns retrospective selection only. No effect size or outcome leakage is inferred.

A later hole can remove an earlier call, and later calls can displace earlier selections. Both dependencies were visible from code inspection before execution. [T-4480](https://github.com/DenisSergeevitch/whales2human/pull/4480) by @sergey-nechaev and [T-2886](https://github.com/DenisSergeevitch/whales2human/pull/2886) by @Tenischev. Only three functions at d3d7b241 and synthetic inputs. No SRHGOM records.

## Next check

Record eligible predictions from prefixes and report follow-up availability separately. Keep the original result and label any new analysis separately. See [Movement and hunting](listener-summary.md) and [Chance, ranges and power](chance-summary.md) for the wider questions.
