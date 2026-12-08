# Frequently asked questions

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, then integrate the qualified GPL provider directly into the production Linux kernel. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[DP361 development report, results 81-87](../research/2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md).

DP361 extraordinary update, results 81-87: exact XNU Fusion Build15 completed a checked hosted early bootstrap and returned to Linux in an isolated Broadwell-v2 TCG guest. Both negative controls refused correctly. Original TUNABLES and LOCKS_EARLY and logical pmap are required by the successful entry contract. No scheduler or Darwin userspace ran; independent Build15 terminal readback, AMD hosted, physical operation and release qualification remain open.

BaseSystem First is the next graphical Darwin target after hosted kernel prerequisites. We intend to boot version-matched Monterey Recovery before the full desktop. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified.

> **Current product direction (December 5, 2026):** The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified. See the [product plan](architecture.md#product-plan-hosted-first-dedicated-grub-boot-next).

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../research/2026-12/dp361-interim/README.md).

New to XNU? Start with the [guide for macOS, Hackintosh and Linux users](getting-started.md). No kernel-development vocabulary test is required.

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

## Can I learn kernel engineering with AI here?

Yes. The [AI kernel engineering cookbook](../WORKING_FOLDER/README.md) includes step-by-step setup, copy-and-paste prompts, scoped public exercises, research methods, independent review and handoff. The guide does not require access to the private lab or imply that the full kernel can be rebuilt from public inputs today.

## Is this a Hackintosh?

No. The goal is to adapt XNU to standard PC hardware through Linux, rather than make a PC pretend to be a Mac. The primary product design hosts XNU within Linux rather than replacing Linux with a conventional macOS installation. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified. See [project philosophy](project-philosophy.md).

## Is this still just an x86_64 port?

The initial port is now part of a larger engineering goal: one PC-oriented XNU/Darwin compatibility platform for Intel and AMD Linux systems, including the machine layer, hosted execution, a common runtime and headless, desktop and seamless modes. The platform is still experimental; kernel boot alone does not establish application compatibility. See [platform scope and evidence](platform-scope.md).

## Why PC rather than Intel?

PC describes the intended platform, x86_64 the architecture, and Intel the established reference and qualification lane. AMD development now runs in parallel on a Ryzen 7 5700X WSL2 environment and the established Intel Linux lane. AMD-model standalone startup now reaches the RTC/lock-timeout observation boundary after machine_init returns; native AMD KVM component replay is qualified at CP460. CP525 separately records native Linux SMCA inventory. Complete AMD boot and hosted execution remain open. Other configurations likewise require separate evidence.

## Can I download an installer or an EFI folder?

Not yet. There is no supported x86_64 release, no verified installation procedure and no new Hackintosh EFI here. The current public material includes research reports, reviewed source components and a few small userspace tests. See [what you can run today](getting-started.md#what-you-can-run-today).

## Is XNU Linux?

No. XNU is Apple's kernel; Linux is the intended host. Darwin is not all of macOS, either. XNULINUX is the project name, not a declaration that the two kernels have suddenly become the same thing.

## Does it need QEMU?

QEMU is used for isolated XNU diagnostics and regression tests. The intended hosted product does not require a conventional macOS virtual machine. That final execution model must still be demonstrated independently.

## Can I run macOS applications today?

Standalone research has demonstrated root mount, native file reading and execution of an owned Darwin Mach-O PID 1 program. It has not demonstrated a supported macOS application runtime or hosted XNU boot. Follow the [qualification matrix](qualification-matrix.md).

## Why Monterey?

The shared Monterey development baseline uses XNU 8020.140.41 as an independent baseline. Newer XNU versions are not mandatory for the first port. See [ADR 0001](adr/0001-independent-xnu-versions.md).

## Will I need the whole macOS desktop?

The intended modes are headless, desktop and seamless. For each version target they share its runtime; the minimal open headless path should not require a complete proprietary macOS installation.

## Can you distribute macOS or its frameworks?

The project intends to publish its own code and redistributable dependencies according to their licenses. Compatibility does not grant redistribution rights. Proprietary components are separate.

## Why keep failed experiments?

They record actual constraints and prevent repeated work. See [lessons learned](../research/2026-11/lessons-learned.md).

## How is AMD development organized?

A Ryzen 7 5700X WSL2 development environment is now operational alongside the Intel Linux host. Both use the shared source and kernel targets. TCG establishes scoped emulated behavior; nested KVM component runs on actual Ryzen now match 94/94 functional marker groups on both selected kernels, with strict SRSO HOLD in Hyper-V. Native Ryzen Linux KVM subsequently passed strict 94/94 on both selected kernels (CP460); SRSO Safe RET is confirmed for that configuration. Guest TSA, CPU feature dependency and complete AMD XNU boot remain open. See [testing](testing.md#planned-cross-vendor-x86_64-test-strategy).

## What is the latest documented result?

CP700 reproduces the exact CP602 executable with 95 regenerated and 1,019 retained inputs. CP745-747 establish scoped dual-host compiler and Blocks compile/link regressions; CP754 reaches 249 staged SDK headers. CP755 reproduces an instrumented object from one shared preprocessed input and passes 229 native checks per host; independent preprocessing and final binaries still differ. CP627 remains the ordinary Intel-model owned PID 1 boot result. Complete AMD boot, physical hosted XNU, clean-source build, full SDK/runtime, graphics and release remain HOLD. See [CP643-755 research update](../research/2026-11/updates-643-755/README.md) and [qualification matrix](qualification-matrix.md).

## Is Tahoe replacing Monterey?

No. Monterey remains the active baseline. Tahoe is an active development target in preparation; implementation requires stable physical Linux-hosted Monterey Intel execution. Both targets are intended to share qualified platform infrastructure and retain version-matched runtimes. Golden Gate is a separate [research-only feasibility target](golden-gate-research.md). See [version targets](version-targets.md).

## Does a PASS mean my machine is supported?

Only if the documented test actually covers your configuration and the feature you are asking about. A build on Ryzen, a Broadwell TCG guest on Ryzen, and native Ryzen execution are three different things. See [hardware evidence](hardware-compatibility.md). A green checkmark cannot do the work of a driver.

## Is this GNU/Linux with a different kernel?

No. GNU/Linux refers to a system using Linux and GNU components. XNU is a separate kernel. The project aims to host XNU on Linux, without replacing the Linux host or requiring a particular GNU userland. The recursive-acronym joke is a joke; the architecture is serious.

## What does PID 1 actually mean here?

The current standalone test executes a small project-owned Darwin program as the first userspace process. It is not Apple launchd, Finder or an application compatibility demonstration. [CP627](../research/2026-11/checkpoint-627.md) describes the ordinary boot evidence.

## Do I need a particular GPU?

No GPU support list is qualified yet. The design uses Linux-owned graphics services and targets a software-display path before hardware acceleration. A GPU vendor is independent of the CPU vendor. See the [post-kernel plan](post-kernel-platform.md); source presence is not a working driver.

## Can I download the research tools yet?

The two [public userspace tests](../tests/README.md) are available as source. CP742 and CP744 reproduce separate private source-only packages; CP755 matches shared-input objects but not final binaries. No package or release has been published. See the [distribution plan](maintainers/distribution-plan.md).

CP642 independently checks the retained framebuffer-to-PNG helper using owned synthetic buffers. It is not a working x86 display driver or GPU demonstration.

Previous snapshot (CP936-955): accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [Research update](../research/2026-11/updates-936-955/README.md).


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
