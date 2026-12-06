# XNU Fusion: Toward bootstrap

December 6, 2026. Editorial development snapshot at CP1359 / open DP361. Results 61 through 64 are recorded; result 65 is work in progress. No new checkpoint, release, or qualification closure.

The small experiments did their job. We can execute selected original Monterey routines from a separate Mach-O mapping under Linux, and we have actual unwind evidence. The next question is how to start the kernel itself without taking the machine away from Linux.

## What ran

- Result 61: dedicated Linux image 5, separate Mach-O map, actual effective page and alias permissions, native return handling and scoped text/ORC recognition. No foreign entry in that result.
- Result 62: dedicated Linux image 6, original strlen and CRC32, a fixed Linux callback, and an NMI inside the original CRC body. Both Broadwell-v2 and EPYC-Milan-v1 TCG guests recover 12 actual ORC frames, continue execution and shut down. Six guest exits are zero. Production FKI still refuses clock admission with -95.
- Result 63: original qsort and startup comparator sort all 2,724 original records in private Linux userspace, preserving records and code. No startup callbacks executed.
- Result 64: original PAL and simple-lock initialization runs in private userspace with 39 checked relocations and 28 initializations. No lock acquisition or startup phase advance.

These are different scopes of evidence. Neither a TCG diagnostic nor a userspace function experiment establishes a running hosted Darwin kernel.

Six distinct locally runtime-tested dedicated Linux image identities are retained. Image 6 SHA-256: `53721972ace8914af3125ca09ae43dfb4a80124016dce04fee246e13d76da962`. Image 7 has not been built. The owner runs image builds; the development agent prepares and checks the components. Temporary diagnostics should leave the product as soon as the successor makes them redundant, with evidence retained.

## What we are assembling

The current work is a connected startup path, not another series of isolated lock probes. The staged built-in FKI caller uses its existing blob interface to select an owner-provided XNU image, checks the pinned identity and prepares the admitted code before publishing services. The earlier clock-loader candidate has native return handling, W^X and alias checks, bounded ORC lookup and original clock postconditions. Those checks compile and link; the new path has not run.

The linked Monterey candidate now contains the real early clock call, a hosted boot-argument branch and restrictive x86 CSR branches that grant no security exceptions. CSR is not complete security qualification. Original startup and qsort objects are linked, with all 2,724 records and 5,393 local table pointer relocations checked in the latest image. All 562 early callback records now lead to ENDBR64 entries, compared with 80 at the first link. Entry coverage does not prove every instruction or data dependency is safe.

AFK-surf's ARM64 implementation keeps Linux's TPIDR_EL1 and task stack under Linux ownership, with a separate XNU context. The x86 port keeps Linux GS, exception handling and resource ownership. The shared XNU CPU accessor uses a private native FKI provider, rather than treating Linux's current task as a Darwin thread. A direct provider call replaces the mutable function pointer in the staged design. The latest image contains two exact call sites that still need loader binding.

Original Monterey boot order matters. The first boot CPU object exists before the first XNU thread. We retain the actual 4,608-byte master cpu_data and 11,160-byte per-CPU section, and link the real cpu_data_alloc(TRUE) and machine_set_current_thread paths. The initial active thread is NULL. Creating a thread merely to satisfy an early accessor would reverse the original initialization order.

The latest full offline Mach-O link has no undefined symbols. Its SHA-256 is `fb87b3fc677f8287a50e440b7518e5fd3e32a5b7a7f3c7cb59188d25c43e6eaf`. The staged native provider and previous loader/common objects pass a partial link and objtool. This is not a complete integrated executable candidate: the previous loader still pins an older image and does not supply the new owned context. Two original CPU pointers refer to native shadow and interrupt-stack resources and need explicit hosted ownership or deferral. The new image needs actual copy/relocation, direct-call binding, return and ORC closure, startup argument and metadata review. Compiler and linker warnings remain in the retained evidence. No GS or MSR takeover, fake boot thread, startup phase shortcut or mitigation bypass.

## The desktop is still the reason for doing this

The product direction is Intel and AMD hosted execution first, followed by dedicated GNU GRUB packaging of Linux/FKI and the separate XNU kernel. Direct GRUB-to-XNU is a VM diagnostic, not a physical product target. Linux owns device drivers. The graphics research follows AFK's XnuCpuMetal, metal2vulkan, Venus and XnuDrm path to Linux Vulkan; CPU rendering and physical Intel, AMD and NVIDIA backends need separate evidence. This is a research direction, not a working x86 Metal stack.

Audio is a first-class desktop requirement. The intended Darwin/CoreAudio adapter uses Linux ALSA/PipeWire as appropriate, covering analog HDA, HDMI/DP, USB DACs and ordinary shared audio. An exclusive bit-perfect PCM option must preserve actual sample values and supported formats without hidden mixing, resampling or gain. Measure timing, underruns and stream integrity under load. Do not claim HDMI formats, passthrough or DSD support without end-to-end proof. Driver configuration in image 6 is not runtime hardware qualification.

## Evidence and next work

The following identify retained evidence receipts, not downloadable binaries.

- Result 61: `248afa7ffac14ff267b574f26a6bc318c43c888d07ef6f210dad8a85db67559b`
- Result 62: `2c43b368dccb767d237aab68eb7ae9b0fff15ed2ec15650b40037c824d208b0e`
- Result 63: `0cae959b477fb55050f4d34a59cdc2f34e7f7e0aca82cc09914e3115d15bcf09`
- Result 64: `c9b0f34af0822dcf5af75fb896aa46a0774baccd068aee550d933f745529ced0`

Open result 65, selected staged evidence:

- BOOTSTRAP-IMAGE-RECEIPT.json: `2c26b50d0b56412b87b15ac749461b4e95068fe4a46caf0f59b9ec8cd424161c`
- BOOTSTRAP-LIFECYCLE-RECEIPT.json: `5c73eb731ef0f48e755102ff841a22f99559dc681633ccafc4ce923389386fca`
- CLOCK-LOADER-RECEIPT.json: `3eef9f3c84ff76ef8337b3a611abc2c55966d4db4ebc1232ab1ef1d7dbde63c6`
- STARTUP-REMAINING-RECEIPT.json: `0335cdb4d69c2e2f2f96c17b21c48b6c8958bcbf0cf0d5c59fb1a4ae7644a4c3`
- CPU-CONTEXT-RECEIPT.json: `8b2c2948f0571bf55552bcf52fc20e6bb94dc784bde0c737f10d9e66f69384e8`
- MASTERCPU-RECEIPT.json: `ae6f0d1364adeea14e655a0ffa438b47a8591e610c62d30773b1e066daa46029`
- MASTERCPU-BINDING-RECEIPT.json: `4d00456a51c618864cbbc9b07b5e29f2042f39ce77af1183b0bc7c283b697ef9`

Two of eight scoped desktop milestones remain complete (25%). All five P0 HOLDs remain open. DP362 is not promoted. Production clock refusal remains intact. The next step is a coherent owned master CPU mapping and direct provider binding, followed by the real original startup dependency closure. Build 7 is not ready. No full hosted boot, physical performance or distribution clearance is claimed.

[DP361 baseline and report index](../README.md).
