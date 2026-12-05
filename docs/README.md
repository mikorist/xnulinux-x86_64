<!-- SPDX-License-Identifier: GPL-2.0-only -->
# Documentation

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../research/2026-12/dp361-interim/README.md).

Start with [Getting started](getting-started.md) if you are new here. For current engineering status use the [root README](../README.md#current-status); for exact evidence use the [qualification matrix](qualification-matrix.md). For the story of how we got here, read the [research monograph](../research/monograph/README.md). The rest of this page records the original repository separation and retained reference components.

The original ARM64 implementation is preserved in the [arm64-reference branch](https://github.com/mikorist/xnulinux-x86_64/tree/arm64-reference), pinned at `7ed7153bd34b4d906a0f02320efc774850d5a5b0`. Its [original README](https://github.com/mikorist/xnulinux-x86_64/blob/arm64-reference/README.md), documentation, graphics screenshots, build scripts, CI and source remain available there. The historical license notice about the screenshots refers to those archived files.

This cleanup retires the ARM-specific deployment path, DGX tools, ARM world-switch/entry code, in-tree ARM FKI driver, ARM CI, ARM test programs and the old macOS 27 patch series from the active x86_64 tree. They are not replacements for the x86_64 implementation. No supported x86_64 build or installation procedure is supplied by this cleanup.

## Platform scope

The project has evolved beyond an architecture port into development of a shared Intel/AMD PC-oriented XNU/Darwin compatibility platform. See [platform scope and evidence](platform-scope.md) for the intended layers, qualification boundaries and current reviewed results.

## Retained reference components

| Directory | Reason for retention |
| --- | --- |
| `fki-ko/`, `linux/include/linux/` | Existing interface and host-service sources for individual compatibility and license review; not the qualified Intel FKI. |
| `xnu-ko/` | Mach-O parsing, flattened device-tree and freestanding helpers; candidate reuse only. |
| `xnu-patches/` | Existing shared interface and crypto-provider reference sources; version-specific review required before reuse. |
| `kexts/` | Device and open provider code for later ABI review. |
| `gpu/` | Original Metal, Vulkan, Mesa, Venus and DRM code retained in full; no Intel, AMD or NVIDIA GPU support claim. |
| `scripts/`, `tools/`, `tests/` | Selected generic or potentially reusable tooling; inherited references to retired ARM scripts are historical and do not constitute supported instructions. |
| `LICENSE`, `LICENSES/` | Original licenses and attribution preserved. |

GPU acceleration is deferred until the shared x86_64 runtime reaches the required graphics interfaces. Retained graphics scripts may assume ARM64 or Apple Silicon; do not assume they apply to x86_64. The x86_64 source and tested build entry points will be integrated separately after review. See the [project README](../README.md) for the current research status.

## Current research: Intel reference and parallel AMD development

The [individual monograph](../research/monograph/README.md) has 47 public historical accounts through CP68; the source journal inventory contains 1,334 records through CP1355. These are separate from technical acceptance and the chronological reports.

The current research snapshot is open DP361; the last closed regular review is CP497. See the [project state manifest](../PROJECT-STATE.json) and [DP337 to DP356 chronological research](../research/2026-12/updates-1336-1355/README.md). See [project navigation](project-navigation.md) and [chronological outcomes CP613-620](../research/2026-11/checkpoint-613-620.md). See the [qualification matrix](qualification-matrix.md), [CP599-612 report](../research/2026-11/hosted/commpage-reproduction-599-612.md) and [research journal](../research/README.md). The [Mach-O validator regression](../tests/hosted/monterey/mach-header-validator/README.md) is independently runnable in userspace.

<a id="research-update-dp117-to-dp136"></a>

<a id="research-update-dp177-to-dp196"></a>

<a id="research-update-dp197-to-dp216"></a>

## Research update: DP337 to DP356

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1336-1355/README.md). [Previous cycle: DP317-DP336](../research/2026-12/updates-1316-1335/README.md).

## Research update: DP317 to DP336

DP317-DP336: validated private CPU/VMM metadata, established direct canonical-reader and pointer-lifetime constraints, and separated absent historical loader epoch from live clock conversion. DP325 retained scoped controls and DP328 observed one natural timer cycle on one host. DP330 rejects the unqualified native AMD construction before canonical writes. DP333 implements a one-owner immutable private bundle; DP334 and DP336 separate selected workaround consumers and lazy versus explicit refresh entry. DP335 verified exact DP334 Intel GRUB/CP627 and AMD legacy/ordinary controls. DP336 is experimental; no public AMD record, actual AMD mitigation or post-publication refresh qualification. DP311 remains active; DP325 private reference; all five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1316-1335/README.md). [Previous cycle: DP297-DP316](../research/2026-12/updates-1296-1315/README.md).

## Research update: DP297 to DP316

DP297-DP316: native Milan TCG UP reached SYSCTL, project PRNG/crypto/pthread, IOKit and EARLY_BOOT. DP310 observed one complete natural LAPIC timer cycle, EOI and resumed bootstrap with interrupts enabled on one development host; DP311 adopted that exact image with scoped controls. Same-image Intel commpage returned; AMD reached the original public CPU admission rejection. DP315 observed two threads interleaving construction of the same unpublished CPU record. DP316 validated a separate private post-FPU record before original interrupt enable. DP311 remains the active scoped candidate. Public AMD CPU/VMM admission, historical clock epoch, repeated and both-host timer qualification, physical/hosted execution and all five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1296-1315/README.md). [Previous cycle: DP277-DP296](../research/2026-12/updates-1276-1295/README.md).

## Research update: DP277 to DP296

DP277-DP296: the native Milan TCG UP path returned from lowmem and machine initialization, measured the LAPIC clock, completed original clock initialization, then reached the first bootstrap thread and THREAD_CALL. KDP exposed a public CPU admission dependency. A naturally expired LAPIC timer was pending with IF clear; no handler delivery occurred. DP296 integrates clean construction of unpublished CPU metadata with exact-image native, legacy and Intel controls. Public CPU refresh, ordinary AMD admission and timer delivery remain open, as do all five P0 HOLDs. [Chronology](../research/2026-12/updates-1276-1295/README.md). [Previous cycle: DP257-DP276](../research/2026-12/updates-1256-1275/README.md).

## Research update: DP257 to DP276

DP257-DP276: original OSLOG, MACH_IPC and mapping reserve initialization returned on Milan TCG UP. Native diagnostic CPU display, LAPIC, topology, VMM, FPU/XSAVE, clock configuration, MTRR and PAT boundaries were observed, with actual legacy-context rejections retained. DP276 records native and legacy PAT readback and original return, reaching lowmem entry; exact-image Intel owned PID 1 controls passed and ordinary AMD still rejects. All five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1256-1275/README.md). [Previous cycle: DP237-DP256](../research/2026-12/updates-1236-1255/README.md).

## Research update: DP237 to DP256

DP237-DP256: the unchanged DP225 diagnostic kernel completed original ZALLOC, VM bootstrap, PERCPU, LOCKS and CODESIGNING initialization on Milan TCG UP. A legal VM map entry free and magazine reuse exposed a wrong observer invariant, not a demonstrated kernel defect. DP256 verifies credential ownership, allocated bitmap state and sampled RO/NX page permissions, reaching OSLOG dispatch. All five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1236-1255/README.md). [Previous cycle: DP217-DP236](../research/2026-12/updates-1216-1235/README.md).

## Research update: DP217 to DP236

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](../research/2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](../research/2026-12/updates-1196-1215/README.md).

## Developer documentation

### Start using the documentation

| Document | Purpose |
| --- | --- |
| [Getting started](getting-started.md) | macOS, Hackintosh, Linux and developer starting points |
| [AI kernel engineering cookbook](../WORKING_FOLDER/README.md) | Practical agent setup, tests, evidence and handoff |
| [FAQ](faq.md) | Project scope and common questions |
| [Hardware compatibility](hardware-compatibility.md) | Observed and target CPU environments |
| [Glossary](glossary.md) | Technical terminology |
| [Roadmap](roadmap.md) | Development stages and acceptance criteria |

### Understand the design

| Document | Purpose |
| --- | --- |
| [Platform scope](platform-scope.md) | Complete PC platform goal and reviewed evidence |
| [Architecture](architecture.md) | Target hosted execution model |
| [Version targets](version-targets.md) | Monterey, Tahoe and extensible target layout |
| [Subsystem reference](subsystems/README.md) | Boot, Mach, scheduler, IOKit, BSD and FKI |
| [Source map](source-map.md) | Pinned XNU source layout |
| [Architecture decisions](adr/README.md) | Accepted project decisions |

### Build, test and reproduce

| Document | Purpose |
| --- | --- |
| [Build reference](build.md) | Recorded toolchain and source revisions |
| [Dependencies](dependencies.md) | Provenance and publication gates |
| [Public tests](../tests/README.md) | Runnable userspace tests and scope |
| [Testing](testing.md) | Evidence classes and verification requirements |
| [Reproduction](reproduction.md) | Evidence and replay requirements |
| [Qualification matrix](qualification-matrix.md) | Confirmed results and remaining tests |

### Research and contribution

| Document | Purpose |
| --- | --- |
| [Research journal](../research/README.md) | Experimental results and limitations |
| [Kernel history](kernel-history.md) | Experimental images 1–25 |
| [Contributing](../CONTRIBUTING.md) | Contribution and review rules |
| [Maintainer handbook](maintainers/README.md) | Review, triage, publication and releases |
| [AI methodology](../AI-METHODOLOGY.md) | Parallel research and evidence policy |
| [Wiki plan](wiki-plan.md) | Proposed documentation navigation |

### Evidence and downloads

| Document | Purpose |
| --- | --- |
| [Evidence index](evidence/README.md) | Measured results and future real visual evidence |
| [Distribution plan](maintainers/distribution-plan.md) | Release stages, prerequisites and packaging rules |

These documents describe an experimental project. Supported installation instructions will be added only after the corresponding workflows have been verified.

[Project philosophy: XNU for the PC](project-philosophy.md)

For a first visit, use [Getting started](getting-started.md); for a quick explanation of unfamiliar terminology, use the [glossary](glossary.md). Historical research is kept at its original level of technical detail.

[Post-kernel platform reuse](post-kernel-platform.md): approved development direction, ARM reference inventory, GPU/device portability, open runtime, desktop/seamless backlog, licensing and qualification sequence.

## CP975 update

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../research/2026-11/updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](../research/2026-11/updates-996-1015/README.md). [Latency charts and data](../research/2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](../research/2026-11/updates-1016-1035/README.md).

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](../research/2026-11/updates-1036-1055/README.md).

## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](../research/2026-11/updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](../research/2026-11/updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](../research/2026-11/updates-1096-1115/README.md).

---

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>

<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>
