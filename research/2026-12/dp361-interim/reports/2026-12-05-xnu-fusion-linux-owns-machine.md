# XNU Fusion: Linux owns the machine

December 5, 2026. DP361 development report, results 31 through 40. Last closed checkpoint CP1359. The XNU baseline remains unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`.

The last report ended at modpost. Linux refused to link an external module against its private executable-memory allocator. That refusal was useful. We want Linux to keep its protections, not to make an exception for our kernel.

We now have a dedicated Linux build, and a place to put the FKI work without exporting internal Linux interfaces.

## Results 31 through 40

| Result | What was established |
| --- | --- |
| 31 | Owner-built Liquorix 7.3.5-lqx2-xnufusion-dev1 reaches Linux PID 1 and powers down on both Intel and AMD TCG models. All 9,771 enabled reference configuration options retained. No FKI in the booted image. |
| 32 | CONFIG_FKI=y is the sole configuration delta in the isolated Kbuild candidate. Clock and memory objects compile into the built-in archive; no new exports. |
| 33 | Generation/cookie lease and foreign fd adapter compile. The revised hostcall object compiles separately; legacy foreign ioctl wire format is rejected by the new adapter. No runtime proof at this stage. |
| 34 | Exact allocator/foreign adapter sources tested as an isolated module on both reference guests. Revoke returns busy until fd/VMA references drain; stale identity rejected after actual same-PA reuse. Shared mapping works, executable mmap and mprotect fail. No concurrent GUP/DMA qualification. |
| 35 | Common, channel and hostcall partial-link with the provider. Four architecture hooks remain. Idle task reference acquisition and migration pin requirements corrected, compile-only. |
| 36 | A real Linux scheduling interval separates two trusted execution steps: 32 rounds total, sampled x87/SSE/AVX state and userspace state retained. Competing same-CPU task rejected. No XNU entry. |
| 37 | Synchronous entry on the original Linux task stack: 32 rounds, 64 nested host callbacks, explicit no-AVX rejection. Exact execution source added to Kbuild. Two architecture hooks remain unresolved. |
| 38 | Independent execution gate closes admission and drains a sleeping callback before restart, on both guests. All internal FKI symbols resolve in an eight-object partial link. Strict clock admission rejects both guests. Final clock-gated common startup remains untested. |
| 39 | Both guests have calibrated TSC and lack constant/nonstop/invariant TSC. Independent raw logical clock passes 512 ordered cross-CPU reads, 4,096 IRQ-off reads and 4,096 deadline arithmetic vectors per guest. XNU clock-domain adaptation remains open. |
| 40 | Fixed private execmem probe builds with Linux Kbuild; nine objects partial-link. Six in the built-in archive, three staged separately. No executable memory allocation or instruction execution tested. |

## A kernel build is not a boot test

The dedicated build retains PDS, the reference driver configuration, strict kernel/module RWX and IBT. The source is pinned to Zen `093781a37fe2de7f455949068c46dfa4105c9222`. The owner built the image once; subsequent work uses bounded component builds rather than repeatedly rebuilding the entire kernel.

The two guest boots establish a Linux baseline, not a Fusion boot. The baseline bzImage SHA-256 is `227c16365e1dc4a01c6c7dbdc3adbc295ac1e0c583b55edaba141dc5cd835fa7`. We keep that image and its original configuration intact while working on FKI.

The AFK v5 reference is `c7ae8f629b716f77177ab46d6576bf422a993640`. The later runtime diagnostics use the original Liquorix 7.3.5-2 control kernel (SHA-256 `5e5946ac155d35a2427b05be7f0a58e1e008b2c576e4e1b03d3ebe9076d20040`), not the unbuilt dedicated FKI image.

## The caller still belongs to Linux

The foreign memory lease now has an identity independent of its physical address. Both guests actually reused the same physical base after release. An old cookie or generation still fails. Closing the descriptor does not free pages owned by a surviving VMA. The test checked that ownership boundary with real references rather than just comparing numbers.

The execution experiments use the original Linux task stack. We pin migration and admit only one owner per CPU. Before a host callback can schedule, the candidate state is saved and Linux gets its FPU ownership back. On return the candidate state is restored. The callback test actually sleeps and lets another task attempt entry; the competing task is refused.

That is a small, working part of the execution contract. It is not a complete world switch. The XSAVE mask covers x87, SSE and AVX; the tests sample registers rather than qualifying every extended state. NMI, hotplug, unbalanced callback recovery and full service teardown need more work. Common/channel/hostcall objects remain staged, not active services.

## Two clocks are not one clock

The two TCG models reported a calibrated TSC, but neither advertised constant or nonstop TSC. Linux had not marked either counter unstable at the measurement point. Our stricter admission check refused both. We kept the refusal.

Linux already has a timekeeping subsystem. A separate diagnostic used its raw fast nanosecond counter, with no forced CPU flags or altered TSC trust. It observed no backwards or ordering failures in the measured interval. The deadline arithmetic test retains the existing microsecond rounding. No timer wake, NMI, suspend or clocksource-switch test was performed.

This does not make the logical counter a drop-in replacement for physical TSC. Monterey's nanotime initialization, assembly reader, commpage, SMP timeouts and LAPIC deadline code still have native TSC assumptions. Logical nanoseconds have a logical frequency of one billion units per second, not the processor's TSC frequency. We will not mix the two domains. Standalone timing remains unchanged.

## A page for code

The local Linux execmem implementation is now available for review. The first built-in candidate prepares one private page with a fixed entry stub and a branch to an ordinary compiled Linux function. It has no user-supplied code or address, no exported allocator and no initcall. The intended transition removes write access before enabling execution and checks the main mapping and direct-map alias.

The object compiles and uses the compiler's normal indirect branch machinery. The first compile failed because a memory header was missing; the corrected compile and the original failure are retained. Linux still has to prove the actual page permissions, alias safety, return behavior and unwind/mitigation contract. No instructions have run from that page. No Mach-O entry has executed.

## Evidence and next work

The following SHA-256 values identify retained local result receipts, not public downloads. These are documentation updates; no new kernel or unfinished source package is released here.

- Result 31: `d4daf980b5d3d45b81402b8d78f28a8d098492c199db926ea9eaf2e39079adfd`
- Result 32: `87b26c8f0cc87a39b51bc09006aa6f5c19160aac03cf3d1ed116813b9e12d4b6`
- Result 33: `5b91363b0bcca5aac755a85146f9f3a5b8505b94fde443f64136c29696acd95a`
- Result 34: `7a0278f2d642f0a3fbef764fd8f5a9afe607f5a572e8e241c012b1109d293b90`
- Result 35: `3201ad9e7c35af6e711c46045fc2082a84a0458e5cf7ca5a2225c459ebbdb83f`
- Result 36: `bc4fafadab5ded11b07cca8efa33fca6403808e687fb87f23a350facd185a0d3`
- Result 37: `bca9a625844c0f692dd7340569a743d5ae25e4702cfb92318b36eff1f1bcf99a`
- Result 38: `30a8171a47772eb64d94fc8d327a9c3a3971fae196c8d431dd62d6eb06a3c43e`
- Result 39: `6c25ac80ad0c2f4f01c8c8b8599b9f3ba35aff565f7276755ba9f65eb55c9f5a`
- Result 40: `aa0e7c9382498b69c05763d0c5a7ca57805c95f6bc7764a1d2f11d1357795a25`

Two of eight scoped desktop milestones remain complete (25%). All five P0 HOLDs remain open. DP362 is not promoted. Physical Intel and AMD hosted execution, the full built-in image, service runtime and XNU entry remain unqualified. Next: review the fixed execmem probe before an owner-run incremental build; retain the independent clock work.

[DP361 baseline and report index](../README.md).
