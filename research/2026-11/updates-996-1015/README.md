# CP996 to DP016 research update

November 29, 2026. Chronological documentation only. Every PASS is limited to the stated experiment. Native AMD clock return, timer delivery, ordinary admission, physical hosted execution, clean-source build and distribution remain HOLD.

## CP996

PASS: Both development hosts independently verified 70 additional pinned pthread provider headers. Fifty-nine contain explicit APSL 2.0 wording; eleven require additional review. Distribution remains on hold.

Primary evidence SHA256: `560e18ddfa941f5ebe2cd8727327912b877c6e592a1148a8e76df605518eecc2`

## CP997

PASS: Both hosts independently classified the eleven notice exceptions: seven CoreEntitlements headers lack an identified explicit grant, one has Apache-2.0 wording and three have CDDL-1.0 notices. Compatibility and distribution remain on hold.

Primary evidence SHA256: `64b7c3e5edad4c89b17543d44c356f363ec40660d498e6d0935180dc898ef6e6`

## CP998

PASS: Reconstructed eight exact patch transitions for four pinned HFS source/header files locally. Semantic, protection, lifetime, licensing and runtime review remain open.

Primary evidence SHA256: `bb19ba39531e112b2d08a24dc84e92677174ed4095b244c3f8da087da7d89384`

## CP999

PASS: Independent peer reconstruction matched all eight HFS patch transitions and four final hashes. No object compilation or admission.

Primary evidence SHA256: `a291b95c24393993882dd342f5b9559de4ce28b23cc13121767c76d2da6aa8b8`

## DP001

PASS: Bound three retained HFS object identities to archived isolated Intel-model mount, owned file read and protection rejection evidence. No new runtime; transient writes were not independently traced.

Primary evidence SHA256: `0bceab9b7aef439a7245c7f357e59b29db8270f7e815f08b4f64a3a66ee39710`

## DP002

PASS: Resolved 394 unique HFS input paths independently on both hosts, with matching digests. Compilation remains gated; peer storage admission was not verified.

Primary evidence SHA256: `36d1915ac499d1a7d498c241abf88f28e12165cd6bbc138dfb643476e9f82d9d`

## DP003

PASS: Three historical HFS recipes preprocessed successfully and retained registration objects matched the linked diagnostic image. Concurrent registration, cleanup, lifetime and license review remain open.

Primary evidence SHA256: `0c4d2e34eef841366dab80dab66a4e99fb8ad4f0553bb50762762c8aec4c2225`

## DP004

PASS: Implemented a private Linux userspace timerfd backend; 18 one-shot events, cancellation, rearm, stale generation rejection and zero descriptor imbalance. No native XNU scheduler binding.

Primary evidence SHA256: `7185a6ec1cb2bd018c46960601e8c270b40ab84383cc9a9c49fb19373d029c07`

## DP005

PASS: Connected the existing elapsed record to the private timer backend; 16 actual RAW-clock deadlines and a separate controlled early-wake rearm test passed. No native FKI module integration in this test.

Primary evidence SHA256: `3a5775d528597bce1c9b2d8446403d6d65d6ea8a30f55758481d2f8038bb910f`

## DP006

PASS: An isolated Intel-model Linux guest delivered 128 real hrtimer events using the existing FKI provider and independent GPL test consumer. Four sessions closed, none active. No native XNU scheduler or physical performance claim.

Primary evidence SHA256: `0caf204f14db6d42128d7ee1d49389780bc6a092d1b9d798db37af67d07097f5`

## DP007

[Latency charts and measured data](benchmarks/README.md)

PASS: Measured 100,000 generic and 100,000 typed FKI calls plus 100,000 real 20-microsecond deadlines in one TCG run. Typed median 937 ns versus 1,237 ns; guest task CPU 106.27 versus 147.18 ms. Sequential batches, no raw sample sequence or physical speedup claim.

Primary evidence SHA256: `1988439a8235dea434ffaa1aad1856dd93fe2b41d40cc4e2aebdb8571f9a62e3`

## DP008

![ABBA deadline percentiles](benchmarks/dp008-deadline-percentiles.svg)

[Full histograms and correlated extremes](benchmarks/README.md)

PASS: Matched ABBA workload delivered 200,000 events; elapsed dispatch count fell from 200,002 to 100,002 with fresh validation retained. P99.99 lateness was 304,634 versus 230,738 ns in this single guest run. Guest task CPU only; not physical qualification.

Primary evidence SHA256: `7616d78bb56d13a217134968aa964853579b45908586d7dae2d0abb256b38b77`

## DP009

PASS: Actual FKI samples drove source-backed XNU running timer functions on private processor records: 224 test callbacks, 32 cancellations, 256 invalid sample rejections. Ordinary-export-only APSL test client; no native quantum handler.

Primary evidence SHA256: `1f7aba6ce56741b9bd836f81b1c2c99452c5eb3621215b27a8304560668403d8`

## DP010

PASS: Pinned i386 resync selection regions passed 257 checks with private clock and PM fixtures and real FKI samples. Identified a bool-return versus deadline interpretation discrepancy in the i386 caller. Native scheduler context remains open.

Primary evidence SHA256: `eb0943aeb2b125e7b7f1ed9b57f309420e54c3d8ce18ae25f6c0eb910412559e`

## DP011

PASS: Separate i386 caller correction passed 3,528 controlled cases per compiler under GCC and Clang UBSan; original block differed in 3,060 cases. Native translation unit compiled. Pending-at-entry trace semantics, native ISR execution and distribution remain open.

Primary evidence SHA256: `17fd6bc09a26a180f4faf9a36012c52f371c5ce7807dc01838cd2d30224b9511`

## DP012

PASS: Strictly linked a separate kernel with one corrected i386 object after checking all 1,114 reference inputs. Zero undefined symbols and static boot mapping passed. Initial audit timed out; equivalent string-table decoding completed the checks.

Primary evidence SHA256: `ac90c6988649fa3c3df704e6f179d584bd703162e379e0f764cbf01627728ae8`

## DP013

PASS: Corrected kernel reached owned PID1 on Broadwell-v2 TCG UP in 92.11 seconds. Milan retained the expected admission rejection; AMD normal boot and timer delivery remain HOLD. No direct ISR attribution or physical execution.

Primary evidence SHA256: `f914b04df2032ed4546052d86be07b446fe027f635a20e30dd057cac3dcf16d2`

## DP014

PASS: Existing FKI service delivered 128 Linux hrtimer events on each Milan and Broadwell TCG UP model. Both used LAPIC and TSC. Interrupt counts include unrelated Linux events. Native AMD clock return and timer delivery remain HOLD.

Primary evidence SHA256: `9542c261285642265fef1475769483b91458c346da2df6d04ab2704ae32b8968`

## DP015

PASS: Exact retained lock-timeout VMM source passed 65,536 controlled AMD combinations and 65,536 Intel fallback comparisons per compiler. Two AMD cases accepted, 65,534 rejected; no mismatches. Historical candidate remains HOLD; synthetic inputs only.

Primary evidence SHA256: `364565b3fa7c45e8f7772770394688d08c7fd9cc338d942419fe1ee74c7a1bd8`

## DP016

PASS: Fresh native VMM objects matched historical bytes and 1,474 ordered dependencies. Non-diagnostic caller retained its original public feature lookup. Separate corrected diagnostic kernel strictly linked with zero undefined symbols and unchanged memory regions and entry. No runtime, physical qualification or admission change.

Primary evidence SHA256: `dddbc4a129adf7fb40ca40f0c407517526c9c057d7d92ab8ba166eac16f29c6c`
