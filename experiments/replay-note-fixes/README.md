# Reconcile reproduction instructions

These alternative patches target individual open branches by @kviz781. Do not combine them or apply them to main. Each replaces disputed expected output with a check against the linked results, including the controls. Neither estimate has been certified by running the underlying study here. The table is a comparison target. Resolve any remaining disagreement before interpreting a result.

On the listed revision, run `git apply --check /path/to/NUMBER.patch` and then `git apply /path/to/NUMBER.patch`. Repeat the commands above the edited line with the pinned input. A change across p = 0.01 does not establish that all controls passed.

PR | Revision | Instructions (estimate, p) | Table (estimate, p) | Patch
---|---|---|---|---
[#4109](https://github.com/DenisSergeevitch/whales2human/pull/4109) | `724f3a493e82dde074aeb9bb9c70d912ede494f5` | [-0.0875, 0.4431](https://github.com/DenisSergeevitch/whales2human/blob/724f3a493e82dde074aeb9bb9c70d912ede494f5/experiments/README.md#L64363) | [-0.0938, 0.4004](https://github.com/DenisSergeevitch/whales2human/blob/724f3a493e82dde074aeb9bb9c70d912ede494f5/theories/failed/s03-a-vs-i-coda-duration.md#L19) | [4109](4109.patch)
[#4110](https://github.com/DenisSergeevitch/whales2human/pull/4110) | `fdfda23450ebe6335c3efb4607afd7b58a6fefd5` | [0.2788, 0.0002](https://github.com/DenisSergeevitch/whales2human/blob/fdfda23450ebe6335c3efb4607afd7b58a6fefd5/experiments/README.md#L64363) | [0.2706, 0.0006](https://github.com/DenisSergeevitch/whales2human/blob/fdfda23450ebe6335c3efb4607afd7b58a6fefd5/theories/failed/s19a-turn-duration-change-from-partner.md#L17) | [4110](4110.patch)
[#4111](https://github.com/DenisSergeevitch/whales2human/pull/4111) | `aa346b5f7bb331e224f550619e213593bed86dda` | [0.3771, 0.0002](https://github.com/DenisSergeevitch/whales2human/blob/aa346b5f7bb331e224f550619e213593bed86dda/experiments/README.md#L64363) | [0.3585, 0.0008](https://github.com/DenisSergeevitch/whales2human/blob/aa346b5f7bb331e224f550619e213593bed86dda/theories/failed/s19a-turn-nclicks-change-from-partner.md#L17) | [4111](4111.patch)
[#4112](https://github.com/DenisSergeevitch/whales2human/pull/4112) | `d136a2803b09d62f8526962bb6e997d692249992` | [-0.1977, 0.0052](https://github.com/DenisSergeevitch/whales2human/blob/d136a2803b09d62f8526962bb6e997d692249992/experiments/README.md#L64363) | [-0.1695, 0.0287](https://github.com/DenisSergeevitch/whales2human/blob/d136a2803b09d62f8526962bb6e997d692249992/theories/failed/s19a-turn-response-latency-vs-partner-dur.md#L17) | [4112](4112.patch)
[#4113](https://github.com/DenisSergeevitch/whales2human/pull/4113) | `e77a5c1082496a8babfe9d3a8418b5206211b320` | [0.3000, 0.0006](https://github.com/DenisSergeevitch/whales2human/blob/e77a5c1082496a8babfe9d3a8418b5206211b320/experiments/README.md#L64363) | [0.3276, 0.0017](https://github.com/DenisSergeevitch/whales2human/blob/e77a5c1082496a8babfe9d3a8418b5206211b320/theories/failed/s19a-turn-ici1-change-from-partner.md#L17) | [4113](4113.patch)
[#4114](https://github.com/DenisSergeevitch/whales2human/pull/4114) | `2c4e79d6a04a53eb79429fa1669938cf07d5f05f` | [-0.0602, 0.2736](https://github.com/DenisSergeevitch/whales2human/blob/2c4e79d6a04a53eb79429fa1669938cf07d5f05f/experiments/README.md#L64363) | [-0.0734, 0.2522](https://github.com/DenisSergeevitch/whales2human/blob/2c4e79d6a04a53eb79429fa1669938cf07d5f05f/theories/failed/s19a-turn-partner-ipi-vs-response-latency.md#L17) | [4114](4114.patch)
[#4131](https://github.com/DenisSergeevitch/whales2human/pull/4131) | `d613eaeb0139ada43ec1ccfa05732a6e9b1113d9` | [-0.0757, 0.3663](https://github.com/DenisSergeevitch/whales2human/blob/d613eaeb0139ada43ec1ccfa05732a6e9b1113d9/experiments/README.md#L64363) | [-0.0447, 0.5913](https://github.com/DenisSergeevitch/whales2human/blob/d613eaeb0139ada43ec1ccfa05732a6e9b1113d9/theories/failed/s19a-turn-same-type-vs-response-latency.md#L17) | [4131](4131.patch)
[#4132](https://github.com/DenisSergeevitch/whales2human/pull/4132) | `1c02f469d7db681e2adfd5f761b2a9f068362d4e` | [0.1846, 0.1372](https://github.com/DenisSergeevitch/whales2human/blob/1c02f469d7db681e2adfd5f761b2a9f068362d4e/experiments/README.md#L64363) | [0.1632, 0.2948](https://github.com/DenisSergeevitch/whales2human/blob/1c02f469d7db681e2adfd5f761b2a9f068362d4e/theories/failed/s19a-turn-same-type-vs-partner-dur.md#L17) | [4132](4132.patch)
[#4133](https://github.com/DenisSergeevitch/whales2human/pull/4133) | `a83be7ec2e34ed275a97ead8a8ded13f3159a6e1` | [0.2364, 0.0065](https://github.com/DenisSergeevitch/whales2human/blob/a83be7ec2e34ed275a97ead8a8ded13f3159a6e1/experiments/README.md#L64363) | [0.2308, 0.0118](https://github.com/DenisSergeevitch/whales2human/blob/a83be7ec2e34ed275a97ead8a8ded13f3159a6e1/theories/failed/s19a-turn-partner-dur-vs-b-self-interval.md#L17) | [4133](4133.patch)
[#4134](https://github.com/DenisSergeevitch/whales2human/pull/4134) | `6aa457b118b65921b2e62469eb842bd342ce1d09` | [-0.2067, 0.0045](https://github.com/DenisSergeevitch/whales2human/blob/6aa457b118b65921b2e62469eb842bd342ce1d09/experiments/README.md#L64363) | [-0.1664, 0.0257](https://github.com/DenisSergeevitch/whales2human/blob/6aa457b118b65921b2e62469eb842bd342ce1d09/theories/failed/s19a-turn-partner-last-ici-vs-response-latency.md#L17) | [4134](4134.patch)
[#4135](https://github.com/DenisSergeevitch/whales2human/pull/4135) | `96ba91e9202f8f4f94ad697732d68ead139298c8` | [0.3680, 0.0007](https://github.com/DenisSergeevitch/whales2human/blob/96ba91e9202f8f4f94ad697732d68ead139298c8/experiments/README.md#L64363) | [0.3484, 0.0035](https://github.com/DenisSergeevitch/whales2human/blob/96ba91e9202f8f4f94ad697732d68ead139298c8/theories/failed/s19a-turn-tempo-matching-vs-rec-shuffle.md#L17) | [4135](4135.patch)
[#4141](https://github.com/DenisSergeevitch/whales2human/pull/4141) | `b9515ce002e88608f5be575ec8e7b43d11e0fd5f` | [0.3064, 0.0038](https://github.com/DenisSergeevitch/whales2human/blob/b9515ce002e88608f5be575ec8e7b43d11e0fd5f/experiments/README.md#L64363) | [0.3262, 0.0038](https://github.com/DenisSergeevitch/whales2human/blob/b9515ce002e88608f5be575ec8e7b43d11e0fd5f/theories/current/s299r-buzz-pause-vs-next-rc-ici-first.md#L17) | [4141](4141.patch)
[#4143](https://github.com/DenisSergeevitch/whales2human/pull/4143) | `bcee9bf12b8a4bcd1accec31e0d5b629ac9efd12` | [0.0646, 0.5526](https://github.com/DenisSergeevitch/whales2human/blob/bcee9bf12b8a4bcd1accec31e0d5b629ac9efd12/experiments/README.md#L64363) | [0.1881, 0.0070](https://github.com/DenisSergeevitch/whales2human/blob/bcee9bf12b8a4bcd1accec31e0d5b629ac9efd12/theories/failed/s19a-overlap-vs-nonoverlap-coda-duration.md#L17) | [4143](4143.patch)
[#4144](https://github.com/DenisSergeevitch/whales2human/pull/4144) | `df5aa2d58994c9ad66e8cdadd1dfd826045d01a6` | [0.1269, 0.6207](https://github.com/DenisSergeevitch/whales2human/blob/df5aa2d58994c9ad66e8cdadd1dfd826045d01a6/experiments/README.md#L64363) | [0.2779, 0.2593](https://github.com/DenisSergeevitch/whales2human/blob/df5aa2d58994c9ad66e8cdadd1dfd826045d01a6/theories/failed/s19a-overlap-vs-nonoverlap-nclicks.md#L17) | [4144](4144.patch)
[#4145](https://github.com/DenisSergeevitch/whales2human/pull/4145) | `27207a769d54e798d6248b4ed87ccb1253021131` | [0.0504, 0.7064](https://github.com/DenisSergeevitch/whales2human/blob/27207a769d54e798d6248b4ed87ccb1253021131/experiments/README.md#L64363) | [0.1747, 0.1539](https://github.com/DenisSergeevitch/whales2human/blob/27207a769d54e798d6248b4ed87ccb1253021131/theories/failed/s19a-overlap-vs-nonoverlap-mean-ici.md#L17) | [4145](4145.patch)
[#4146](https://github.com/DenisSergeevitch/whales2human/pull/4146) | `9aa7013d03283891109ebc39ce4081e71d0d3ab9` | [-0.1034, 0.1702](https://github.com/DenisSergeevitch/whales2human/blob/9aa7013d03283891109ebc39ce4081e71d0d3ab9/experiments/README.md#L64363) | [-0.0855, 0.3872](https://github.com/DenisSergeevitch/whales2human/blob/9aa7013d03283891109ebc39ce4081e71d0d3ab9/theories/failed/s19a-solo-vs-exchange-coda-duration.md#L17) | [4146](4146.patch)
[#4147](https://github.com/DenisSergeevitch/whales2human/pull/4147) | `fa96fc39959e57a9dc894d6400e820f18ff4e0fe` | [-0.0392, 0.6920](https://github.com/DenisSergeevitch/whales2human/blob/fa96fc39959e57a9dc894d6400e820f18ff4e0fe/experiments/README.md#L64363) | [-0.0092, 0.9447](https://github.com/DenisSergeevitch/whales2human/blob/fa96fc39959e57a9dc894d6400e820f18ff4e0fe/theories/failed/s19a-solo-vs-exchange-mean-ici.md#L17) | [4147](4147.patch)
[#4168](https://github.com/DenisSergeevitch/whales2human/pull/4168) | `04d387450bd1fb28544b3c160454bbbd4556f6ae` | [0.3459, 0.0006](https://github.com/DenisSergeevitch/whales2human/blob/04d387450bd1fb28544b3c160454bbbd4556f6ae/experiments/README.md#L64363) | [0.3842, 0.0014](https://github.com/DenisSergeevitch/whales2human/blob/04d387450bd1fb28544b3c160454bbbd4556f6ae/theories/failed/s19a-same-vs-cross-caller-duration-lag1.md#L17) | [4168](4168.patch)
[#4169](https://github.com/DenisSergeevitch/whales2human/pull/4169) | `416b10488efe13febf98a65551ad3e9bbab5e7e8` | [0.6759, 0.0002](https://github.com/DenisSergeevitch/whales2human/blob/416b10488efe13febf98a65551ad3e9bbab5e7e8/experiments/README.md#L64363) | [0.6838, 0.0007](https://github.com/DenisSergeevitch/whales2human/blob/416b10488efe13febf98a65551ad3e9bbab5e7e8/theories/failed/s19a-same-vs-cross-caller-nclicks-lag1.md#L17) | [4169](4169.patch)
[#4170](https://github.com/DenisSergeevitch/whales2human/pull/4170) | `f4cb8e60ba1dd83faf1e679511650bb1b999a2b1` | [0.4662, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/f4cb8e60ba1dd83faf1e679511650bb1b999a2b1/experiments/README.md#L64363) | [0.4907, 0.0004](https://github.com/DenisSergeevitch/whales2human/blob/f4cb8e60ba1dd83faf1e679511650bb1b999a2b1/theories/failed/s19a-same-vs-cross-caller-mean-ici-lag1.md#L17) | [4170](4170.patch)
[#4171](https://github.com/DenisSergeevitch/whales2human/pull/4171) | `24a7956de23ad1c483107de549930aa776185462` | [0.4700, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/24a7956de23ad1c483107de549930aa776185462/experiments/README.md#L64363) | [0.4978, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/24a7956de23ad1c483107de549930aa776185462/theories/failed/s19a-same-vs-cross-caller-ici1-lag1.md#L17) | [4171](4171.patch)
[#4173](https://github.com/DenisSergeevitch/whales2human/pull/4173) | `939122dbe752331987d33733bc0be86aba790359` | [0.4026, 0.0006](https://github.com/DenisSergeevitch/whales2human/blob/939122dbe752331987d33733bc0be86aba790359/experiments/README.md#L64363) | [0.3930, 0.0020](https://github.com/DenisSergeevitch/whales2human/blob/939122dbe752331987d33733bc0be86aba790359/theories/failed/s19a-same-vs-cross-caller-ici-last-lag1.md#L17) | [4173](4173.patch)
[#4179](https://github.com/DenisSergeevitch/whales2human/pull/4179) | `b73283397081396fc67efd01eab1fe8c7736ec41` | [0.3435, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/b73283397081396fc67efd01eab1fe8c7736ec41/experiments/README.md#L64363) | [0.3328, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/b73283397081396fc67efd01eab1fe8c7736ec41/theories/current/s01-113-opening-vs-closing-elasticity.md#L17) | [4179](4179.patch)
[#4180](https://github.com/DenisSergeevitch/whales2human/pull/4180) | `f2c4f94daed7027b28b1d2a1e7dbd882f7fc6c02` | [-0.0216, 0.0003](https://github.com/DenisSergeevitch/whales2human/blob/f2c4f94daed7027b28b1d2a1e7dbd882f7fc6c02/experiments/README.md#L64363) | [-0.0215, 0.0003](https://github.com/DenisSergeevitch/whales2human/blob/f2c4f94daed7027b28b1d2a1e7dbd882f7fc6c02/theories/current/s01-113-gap1-vs-gap2-symmetry.md#L17) | [4180](4180.patch)
[#4182](https://github.com/DenisSergeevitch/whales2human/pull/4182) | `9dd7cfa8686f7c9beb96fd6659e354b901c62a48` | [-0.0182, 0.0631](https://github.com/DenisSergeevitch/whales2human/blob/9dd7cfa8686f7c9beb96fd6659e354b901c62a48/experiments/README.md#L64363) | [-0.0174, 0.0815](https://github.com/DenisSergeevitch/whales2human/blob/9dd7cfa8686f7c9beb96fd6659e354b901c62a48/theories/failed/s01-5r1-edge-vs-interior-ratio.md#L17) | [4182](4182.patch)
[#4185](https://github.com/DenisSergeevitch/whales2human/pull/4185) | `400199b21bb1ecd5cd031ec5e6472c6728d37ba3` | [-0.2554, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/400199b21bb1ecd5cd031ec5e6472c6728d37ba3/experiments/README.md#L64363) | [-0.2548, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/400199b21bb1ecd5cd031ec5e6472c6728d37ba3/theories/failed/s02-nclicks-vs-mean-ici.md#L17) | [4185](4185.patch)
[#4187](https://github.com/DenisSergeevitch/whales2human/pull/4187) | `4d2e5c32acd51c569e95244a26d4dcb28718a8d0` | [0.0833, 0.0026](https://github.com/DenisSergeevitch/whales2human/blob/4d2e5c32acd51c569e95244a26d4dcb28718a8d0/experiments/README.md#L64363) | [0.0886, 0.0008](https://github.com/DenisSergeevitch/whales2human/blob/4d2e5c32acd51c569e95244a26d4dcb28718a8d0/theories/failed/s02-ici-cv-vs-nclicks.md#L17) | [4187](4187.patch)
[#4188](https://github.com/DenisSergeevitch/whales2human/pull/4188) | `a9dd270b73743242577b6a976319f3d7ce659188` | [-0.0851, 0.0014](https://github.com/DenisSergeevitch/whales2human/blob/a9dd270b73743242577b6a976319f3d7ce659188/experiments/README.md#L64363) | [-0.0882, 0.0010](https://github.com/DenisSergeevitch/whales2human/blob/a9dd270b73743242577b6a976319f3d7ce659188/theories/failed/s02-final-step-ratio-vs-duration.md#L17) | [4188](4188.patch)
[#4190](https://github.com/DenisSergeevitch/whales2human/pull/4190) | `957812a28df825db20895891f50fa030ad232f06` | [-0.1089, 0.0815](https://github.com/DenisSergeevitch/whales2human/blob/957812a28df825db20895891f50fa030ad232f06/experiments/README.md#L64363) | [-0.1088, 0.0819](https://github.com/DenisSergeevitch/whales2human/blob/957812a28df825db20895891f50fa030ad232f06/theories/failed/s782m-4click-final-pause-elasticity.md#L17) | [4190](4190.patch)
[#4191](https://github.com/DenisSergeevitch/whales2human/pull/4191) | `9912bad0ee77115348755e7de3a6e817d239f607` | [0.9117, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/9912bad0ee77115348755e7de3a6e817d239f607/experiments/README.md#L64363) | [0.9115, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/9912bad0ee77115348755e7de3a6e817d239f607/theories/current/s782m-4click-gap3-vs-gap2-ratio.md#L17) | [4191](4191.patch)
[#4195](https://github.com/DenisSergeevitch/whales2human/pull/4195) | `dc5af3e4b8f8e0f4b2f1929479d5a09c41d07adf` | [-0.2289, 0.0099](https://github.com/DenisSergeevitch/whales2human/blob/dc5af3e4b8f8e0f4b2f1929479d5a09c41d07adf/experiments/README.md#L64363) | [-0.2191, 0.0263](https://github.com/DenisSergeevitch/whales2human/blob/dc5af3e4b8f8e0f4b2f1929479d5a09c41d07adf/theories/failed/s19a-turn-partner-vs-recipient-ipi.md#L17) | [4195](4195.patch)
[#4197](https://github.com/DenisSergeevitch/whales2human/pull/4197) | `1b1401e14f14cce394d505d29458b502bab60791` | [0.0637, 0.2646](https://github.com/DenisSergeevitch/whales2human/blob/1b1401e14f14cce394d505d29458b502bab60791/experiments/README.md#L64363) | [0.0267, 0.6896](https://github.com/DenisSergeevitch/whales2human/blob/1b1401e14f14cce394d505d29458b502bab60791/theories/failed/s19a-ipi-vs-coda-duration.md#L17) | [4197](4197.patch)
[#4198](https://github.com/DenisSergeevitch/whales2human/pull/4198) | `2e3f5e0b1e75179b5bfe716c846dde360d2d3d9a` | [0.0548, 0.2266](https://github.com/DenisSergeevitch/whales2human/blob/2e3f5e0b1e75179b5bfe716c846dde360d2d3d9a/experiments/README.md#L64363) | [0.0214, 0.6859](https://github.com/DenisSergeevitch/whales2human/blob/2e3f5e0b1e75179b5bfe716c846dde360d2d3d9a/theories/failed/s19a-ipi-vs-mean-ici.md#L17) | [4198](4198.patch)
[#4199](https://github.com/DenisSergeevitch/whales2human/pull/4199) | `42b1ce358ca049c6ea34cabbfb0559ee211bf34f` | [-0.0003, 0.8945](https://github.com/DenisSergeevitch/whales2human/blob/42b1ce358ca049c6ea34cabbfb0559ee211bf34f/experiments/README.md#L64363) | [-0.0015, 0.5328](https://github.com/DenisSergeevitch/whales2human/blob/42b1ce358ca049c6ea34cabbfb0559ee211bf34f/theories/failed/s19a-within-coda-ipi-last-vs-first.md#L17) | [4199](4199.patch)
[#4200](https://github.com/DenisSergeevitch/whales2human/pull/4200) | `139686f4d766871c65abbf54b3f6c61299450df2` | [0.0237, 0.0020](https://github.com/DenisSergeevitch/whales2human/blob/139686f4d766871c65abbf54b3f6c61299450df2/experiments/README.md#L64363) | [0.0214, 0.0147](https://github.com/DenisSergeevitch/whales2human/blob/139686f4d766871c65abbf54b3f6c61299450df2/theories/failed/s19a-overlap-vs-nonoverlap-ipi.md#L17) | [4200](4200.patch)
[#4201](https://github.com/DenisSergeevitch/whales2human/pull/4201) | `b41983f353002bb3aee344be28ff804cecd28fd9` | [0.5544, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/b41983f353002bb3aee344be28ff804cecd28fd9/experiments/README.md#L64363) | [0.5406, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/b41983f353002bb3aee344be28ff804cecd28fd9/theories/current/s01-113-duration-lag1-perm.md#L17) | [4201](4201.patch)
[#4203](https://github.com/DenisSergeevitch/whales2human/pull/4203) | `7d8c2dc5059e286cf4ef7dd49a7ede3b13b2cd0e` | [0.4532, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/7d8c2dc5059e286cf4ef7dd49a7ede3b13b2cd0e/experiments/README.md#L64363) | [0.4332, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/7d8c2dc5059e286cf4ef7dd49a7ede3b13b2cd0e/theories/current/s01-113-ici1-lag1-perm.md#L17) | [4203](4203.patch)
[#4204](https://github.com/DenisSergeevitch/whales2human/pull/4204) | `42de596a02000937d598d5bdd22fdab230b69050` | [0.4340, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/42de596a02000937d598d5bdd22fdab230b69050/experiments/README.md#L64363) | [0.4210, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/42de596a02000937d598d5bdd22fdab230b69050/theories/current/s01-113-rhythm-ratio-lag1-perm.md#L17) | [4204](4204.patch)
[#4205](https://github.com/DenisSergeevitch/whales2human/pull/4205) | `4ee09602d732802e8d58de963d53362c7ac50e8e` | [0.2818, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/4ee09602d732802e8d58de963d53362c7ac50e8e/experiments/README.md#L64363) | [0.2779, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/4ee09602d732802e8d58de963d53362c7ac50e8e/theories/current/s01-5r1-duration-lag1-perm.md#L17) | [4205](4205.patch)
[#4206](https://github.com/DenisSergeevitch/whales2human/pull/4206) | `5d25f92c9589b5f8eaa50b27d62bebaf73271004` | [0.2426, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/5d25f92c9589b5f8eaa50b27d62bebaf73271004/experiments/README.md#L64363) | [0.2436, 0.0001](https://github.com/DenisSergeevitch/whales2human/blob/5d25f92c9589b5f8eaa50b27d62bebaf73271004/theories/current/s01-5r1-rubato-shape-lag1-perm.md#L17) | [4206](4206.patch)

## Missing result links

The following separate patches repair links only. Both point to pinned versions of related work outside the branch.

- [#741](https://github.com/DenisSergeevitch/whales2human/pull/741) at `be9fa92824cc11422ea003a04762ef2ba9f6d5d9` — [patch](741.patch)
- [#4219](https://github.com/DenisSergeevitch/whales2human/pull/4219) at `d2757ea06945d2995fbe1bcfbc73cb380e018295` — [patch](4219.patch)

## Independent check for T-4433

28 December 2026 · @loglapa with Codex · [#4433](https://github.com/DenisSergeevitch/whales2human/pull/4433)

The 40 numerical patches preserve the verdict and state the five table
rows as comparison targets. In #4143 the table gives P1 p = 0.0070,
but G3 and G4 give 0.5343 and 0.0479. All six threshold crossings
retain NOT_SUPPORTED in the instructions. In #4109 distinguish the
planned 267 codas from the 266-coda sensitivity. In #4141 the summary and table now agree on the count and estimate
but still give different confidence intervals. The refreshed patches
also follow the revised G4 row in #4109 and G2 row in #4170. Resolve the discrepancy
using the pinned input before relying on either set of numbers.

Run from the root of a full clone with Git and Python 3.11+. Fetch the
named PR heads including the two linked references. If a branch has
moved, the exact commit listed above must still be available locally.
The comparison uses experiments/README.md line 64363 and the linked
P1 row plus four following rows on each revision. The check reads blobs
without running target code and applies patches only to temporary files.

```bash
python3 -I experiments/replay-note-fixes/check.py
```

Expect 42 patches, 200 rows and crossings in 4112, 4133, 4134, 4143,
4195 and 4200. To populate missing objects in a clone with upstream
named origin, use the following before the check.

```bash
for file in experiments/replay-note-fixes/*.patch 422.patch 4057.patch
do
  number=${file##*/}
  printf 'refs/pull/%s/head\n' "${number%.patch}"
done | git fetch --no-tags --no-write-fetch-head --stdin origin
```

This checks transcription and application. It cannot certify inputs,
permutation probabilities or scientific conclusions. The original
authors retain credit for the studies and the pinned branches are the
only source material. No recordings were accessed for this correction.

## Shell blocks on 25 more branches

The [additional revisions](fences/heads.csv) each end their guide with
three replay commands outside a shell block. That causes the repository
guide check to flag both the scorer and the verifier. Each numbered
[patch](fences/) adds spacing and a Bash fence only. For example, apply
[fences/4212.patch](fences/4212.patch) only on the listed #4212 revision.
Do not combine these patches. Credit for each experiment stays with its
original contributors.

From the repository root on the T-4433 branch, fetch the objects from
the upstream remote if needed. Compare the fetched heads with the CSV
if any target has moved. The check requires the exact listed commits.

```bash
while IFS=, read -r number sha
do
  [ "$number" = number ] || printf 'refs/pull/%s/head\n' "$number"
done < experiments/replay-note-fixes/fences/heads.csv |
  git fetch --no-tags --no-write-fetch-head --stdin origin
python3 -I experiments/replay-note-fixes/fences/check.py
```

The check applies each patch in isolation and runs the repository's
guide parser before and after with the target's own file list.
All 75 command lines remain identical. Across 25 guides, 50 missing
command errors disappear and no new errors appear. This does not test
the computations or guarantee that every other CI step passes.
