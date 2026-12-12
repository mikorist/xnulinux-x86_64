# Monterey: the last eleven imports

December 12, 2026. DP361 results R91 and R92. Two owner-built development Linux images, incremental Monterey integration and exact external MODPOST. No original Monterey BSP execution, module activation or release.

A successful link is one thing. Getting back into Linux with its own return mechanism intact is another. The previous report ended with 27 withheld imports and no matching Linux image. We now have two actual images and a considerably smaller loader dependency boundary. No export policy was changed to get there.

## Two owner builds

| Artifact | R91 (`bsp-vm`) | R92 (`bsp-exec`) |
| --- | --- | --- |
| Monterey SHA-256 | `dc586e43a6f6c37a6fdf1cd6f2c99455b7572f196468c5173305cdccb4bb0b22` | `d79ea597d708542e12bff535a5ef92b829d39a912a385f926e55cbfc945b8091` |
| Linux tree | `0dbdfb789b21e5e6f62e7b8df8652a5fcfb003e0` | `5dd373b143651e6010b3f251f20e064cb02a02bb` |
| bzImage SHA-256 | `2188748331da2769f6aec3f14e87ca22bd3ffdcf13d0af0dcbdca0df7d8d30ad` | `7c94703c8764cf4fbbf287ff0ff17448b8efd235860202e4cf66972d310acdd3` |
| xnu.o SHA-256 | `e2fefd678bba615db7e87a2d05218be6500f1699a76343ee369a22a0c6df4fc9` | `7289b9d684a55d2ae1dd6861128ca980c3c54ef512ed2a7c38dcec0196ec039d` |
| FKI/BH imports | 32 | 13 |
| Imports exported / withheld | 5 / 27 | 2 / 11 |
| Linux image | Built and verified | Built and verified |
| External MODPOST | Expected failure | Expected failure |
| DIRECT / xnu.ko | Held / absent | Held / absent |

Both builds use the retained development configuration, release `7.3.5-lqx2-p01-dev`. This is not the final USB product configuration. The actual Module.symvers is byte-identical across the two images: `6692e35a5c72ae124d1b4db4b1ac7598f25d76da853ae73508bb72d57a54331c`. The initial R91 owner preflight stopped on two cloud-only absolute symlinks. The integrator resolved the exact targets against the pinned source without changing a hash or suppressing an input check. R92 inherited that correction. All 162 inputs, 349 candidate manifest entries, nine image artifacts and seventeen R91 rollback files were independently verified. The second owner build recompiled three units; the interval from the configuration log to the MODPOST log was about 31 seconds, excluding the earlier checks and rollback copy. Not a boot benchmark or a full build duration.

## Fewer imports, one source

The common loader now separates the ordinary service dispatcher and unused legacy channel lifecycle from the interval path using the existing target configuration. The interval build uses five objects; the ordinary Hosted configuration retains six. The new interval loader reproduced the component object exactly. Thirteen required FKI/BH names remain, with two exported. The full external MODPOST reports ten names and suppresses one more diagnostic; the exact undefined-symbol/export comparison confirms eleven withheld names. All remain part of the existing review boundary. The built-in export policy is unchanged. No loadable module was produced. Process fixtures cover cancellation, stale stop, restart, failure and resource ownership; their provider and devices are modeled.

## Return to Linux

The R91 linked interval epilogue ended in a plain ret, without an entry in .return_sites. The new image has the corrected jump to the Linux return thunk and exactly one matching return-site record. The independent integrator reran the linked-byte checker against the real vmlinux. Boot-time alternatives and the executed return path remain untested. The four inherited objtool diagnostics in the legacy world-switch and vector code are exactly unchanged. They remain visible, not waived. The new loader compile has no warning. Four new Clang unsafe-buffer-usage diagnostics in the Monterey early console are preserved with the source-line review; bounded indexing under the single-BSP assumption is not a hardware test.

## The first real log

The new Monterey Mach-O linked twice identically, with four rebuilt objects, 1,114 retained objects, 23,340 external names and no undefined symbols. The early console buffers up to 2,048 bytes before the accepted Idle transition and then uses the existing interval service, one byte at a time without a guest pointer. Output may be absent before binding or incomplete on cancellation. A Linux acknowledgment of Idle publication does not prove the next XNU instruction ran. The original i386_init call to kprintf with the string `kprintf initialized` follows cpu_init and is a useful later witness; it is not interchangeable with an earlier debug string in vstart. No such output or actual RIP was observed.

The Linux-owned timer implementation now has ARM, CANCEL, TAKE, WAIT and retirement operations. A pinned hrtimer publishes a generation-bound event; modeled tests cover lifecycle and cancellation. Actual asynchronous interrupt delivery to a running XNU thread is still missing. The revised recall and MM return checks require the expected Linux state and TLB acknowledgment. These are source and modeled-control results, not a demonstration of hardware TLB or timer IRQ behavior. DIRECT still refuses before the worker is submitted. The eleven missing imports are not the only remaining obstacle. A future image must not be treated as permission to execute held interfaces.

## Evidence and next step

| Receipt | SHA-256 |
| --- | --- |
| R91 independent owner-build review | `85fc0209eb848432d1cbd8402c96740b3738deacc8a12e4a324ef14a9db7cc98` |
| R92 implementation result | `901d30ea5cd1f43dd864ed276b72eed3a0f21e93305a570a9edd8a2052b32d51` |
| R92 independent owner-build review | `6059c6d48919b10deaf36e8fa90496327bae2bc90c5f06acc215588ab447ea0e` |
| R92 vmlinux | `ccbbaa45faf1014ebd49104817bbf04d880deb353f90bf8eb0bcdd48814c70b1` |

The maintainer ran both builds. OpenAI Codex/Astra handled the connected implementation, with six parallel areas in the recorded handoff; GPT-6.2 independently checked the stored identities, actual builds, imports and linked return. Full independent source and runtime review remain open. Continue with the real provider's lifecycle, asynchronous delivery and all-alias invalidation before any admission, not another unchanged image build. Hosted and Fusion retain one source direction, with separate Intel/AMD qualification. No proprietary Apple inputs, binaries, new candidate source or private logs are distributed with this report. Earlier reports retain their own exact scopes.

[Previous BSP/clock/VM report](2026-12-11-monterey-bsp-clock-and-vm-integration.md) · [Qualification matrix](../../../../docs/qualification-matrix.md) · [AFK-surf](https://github.com/AFK-surf/xnulinux/tree/583b9a1e08b3af0f697031c3c7078c930d71162a) · [Beringia](https://github.com/cxgreat2014/Beringia/tree/39980d4b397360cd65b0adeff35b8fd8b68dacc5).
