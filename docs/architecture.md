# Target architecture

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, then integrate the qualified GPL provider directly into the production Linux kernel. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[DP361 development report, results 81-87](../research/2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md).

DP361 extraordinary update, results 81-87: exact XNU Fusion Build15 completed a checked hosted early bootstrap and returned to Linux in an isolated Broadwell-v2 TCG guest. Both negative controls refused correctly. Original TUNABLES and LOCKS_EARLY and logical pmap are required by the successful entry contract. No scheduler or Darwin userspace ran; independent Build15 terminal readback, AMD hosted, physical operation and release qualification remain open.

BaseSystem First is the next graphical Darwin target after hosted kernel prerequisites. We intend to boot version-matched Monterey Recovery before the full desktop. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified.

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../research/2026-12/dp361-interim/README.md).

The project brings XNU to standard x86_64 PCs running Linux, targeting Intel and AMD x86_64 hardware. [Adapt XNU to the PC, not the PC to the Mac](project-philosophy.md). QEMU is a development and regression environment, not a required production layer.

<a id="product-plan-hosted-first-dedicated-grub-boot-next"></a>

## XNU Fusion: hosted first, dedicated GRUB boot next

1. AFK-surf on Intel x86_64: functional hosted XNU, a version-matched Darwin userspace and a complete compatible desktop.
2. The same architecture on AMD x86_64: a shared XNU core and FKI, with processor-specific adapters only where necessary. AMD work can proceed in parallel.
3. A dedicated GNU GRUB boot package with both kernels: once the hosted infrastructure works on Intel and AMD, package Linux, FKI and XNU as one independently installable system.

The third phase uses the results of the first two. It is not a new port, a new desktop or another product. Standard GNU GRUB starts Linux; Linux initializes and owns the hardware and drivers, then FKI starts the separate XNU payload when its dependencies are ready. The user enters Darwin. A minimal Linux initramfs and necessary host services are sufficient in principle; the actual requirements must be established by testing. No custom bootloader or mandatory conventional VM is intended.

Performance is a design requirement: minimize avoidable boot work, start independent services concurrently where safe, and measure time from GRUB to a usable Darwin desktop on physical Intel and AMD machines. Measure FKI overhead, scheduling and interrupt latency and jitter, storage, networking, graphics, memory footprint and stability. Reuse Linux drivers and avoid unnecessary copies and context switches. Optimize from measurements without weakening isolation, recovery, driver correctness or security. No native boot time, speedup or performance parity is claimed yet.

Liquorix is the owner-selected primary development and production Linux candidate, not a qualified final binary. The existing 7.3.5-2 reference maps to package tag 7.3-7 and Zen tag v7.3.5-lqx2. Keep the integration patch set small, retain broad driver coverage and host protections, review applicable upstream updates, and compare against independent Linux controls. The final configuration and performance must be measured on Intel and AMD.

The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

![Development sequence](assets/parallel-boot.svg)

![Dedicated dual-kernel boot](assets/architecture.svg)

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

## Boot paths

The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified. See the [product plan](#product-plan-hosted-first-dedicated-grub-boot-next).

## Platform layers

The architecture is intended as a complete PC-oriented compatibility platform, beyond the initial architecture port. A vendor-aware machine layer handles actual CPU identity, cache geometry, topology, time and processor-resource contracts. A common hosted execution and FKI boundary must preserve Linux ownership; a shared Darwin runtime provides the intended application modes. Each layer has independent acceptance criteria. See [platform scope and evidence](platform-scope.md).

## Source versions

| Architecture | XNU baseline |
| --- | --- |
| x86_64 Monterey (active) | 8020.140.41 |
| x86_64 Tahoe (active preparation; implementation gated) | 12377 family; 12377.121.6 comparison reference |
| x86_64 Golden Gate (research only) | Source pin and feasibility unverified; [research plan](golden-gate-research.md) |
| ARM64 reference | Upstream 12377.121.6, preserved separately |

Independent source pins, build configurations and patch series are intentional. The shared FKI contract requires explicit version compatibility.

## Execution modes

Headless execution targets a minimal open Darwin runtime. Desktop mode targets a compatible complete graphical environment. Seamless mode additionally requires a real Linux window, compositor, input and focus integration layer, not merely hiding the macOS desktop.

## Post-kernel platform

The approved [post-kernel platform plan](post-kernel-platform.md) reuses Linux-owned device services, graphics and presentation infrastructure where independently qualified. Darwin-facing IOKit, graphics and runtime interfaces are target-specific until tested. The preserved ARM GPU and kext files are reference sources, not x86 drivers.

The first graphical path uses an owned framebuffer and a Linux viewer. CPU Metal candidates use metal2vulkan and lavapipe. The hardware path evaluates Venus, XnuDrm, the DRM bridge and virglrenderer over the host Vulkan driver, with independent device qualification. Desktop and seamless share services, but seamless needs an actual window/surface bridge to Wayland/X11. The open headless path is independent of proprietary Apple software.

## Boundaries

Linux owns host resources. CPU state, memory, exceptions, interrupts, SMP and module lifecycle require independent hosted qualification. Standalone boot evidence cannot substitute for these tests.

The APSL and GPL components retain their existing license separation. Proprietary frameworks remain separate dependencies, subject to their applicable licenses.

## CPU vendor portability

Intel is the established reference lane, not the platform boundary. AMD compatibility development is now active in parallel with Intel. Keep reusable host interfaces vendor-neutral where their semantics permit, and qualify vendor-specific machine-layer behavior separately. Earlier Milan TCG UP observations establish machine_init return and the RTC/lock-timeout observation boundary. CP622 records a separate explicit unqualified admission rejection. Complete clock return, CPU admission, SMP and hosted ownership remain open. See [current qualification matrix](qualification-matrix.md).

The design goal is a single x86_64 implementation across Intel and AMD, analogous to Linux CPU portability: common platform source, FKI ABI, build system and a version-matched runtime for each target, with capability-driven selection of vendor-specific machine-layer behavior. See [cross-vendor testing](testing.md#planned-cross-vendor-x86_64-test-strategy).

## Multi-version platform goal

One XNULINUX is intended to maintain Monterey 8020 and Tahoe 12377 targets for Intel and AMD x86_64; Monterey is the active implementation baseline and Tahoe is an active preparation target with its implementation gate unchanged. Golden Gate is research only. Share versioned FKI contracts, build orchestration, regression tests, Linux backends and compatible application integration. Keep each XNU source pin, build configuration, generated headers, patches, binaries and Darwin runtime/SDK version matched. Use version and vendor adapters only where necessary. All three product modes are intended for both qualified targets. Source similarity is not a binary ABI guarantee. The existing ARM64 reference is unchanged. See [CP628 comparison](../research/2026-11/checkpoint-628.md).

Adding a version target must extend the existing platform rather than duplicate it. Use explicit target descriptors and validated common interfaces, with per-version artifacts and regression evidence. See [version-target entry plan](version-targets.md).

The repository layout in the version-target entry plan was approved by the owner on November 27, 2026. Introduce it incrementally without invalidating existing builds or moving historical artifacts.

<a id="hosted-first-architecture-review-cp915-status-updated-through-dp236"></a>

<a id="hosted-first-architecture-review-cp915-status-updated-through-dp256"></a>

<a id="hosted-first-architecture-review-cp915-status-updated-through-dp316"></a>

## Hosted-first architecture review (CP915; status updated through DP356)

This is the historical review. The current AFK-first direction and DP361 evidence are described at the top of this page.

**A: Historical reproduction.** 1,099/1,114 regenerated inputs; 15 retained. This is CP602 byte identity, not product completion.

**B: Functional Monterey.** DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open.

**C: Linux-hosted Monterey.** Primary architecture objective: bounded hosted kernel execution and dependable lifecycle/recovery, then a controlled project-owned Darwin program in that hosted context. DP027-DP056 establish isolated Linux guest FKI resource lifetime, private IPC/thread/stack ownership, fixed Mach-O entry with actual snapshots and bounded typed elapsed callbacks, including Broadwell and Milan guest controls. Native Darwin startup and native syscall dispatch remain HOLD. No execution architecture has been selected; A need not finish before eligible B/C work.

The public FKI reference is synchronized with AFK-surf v5; x86 integration and qualification remain open. The dedicated GRUB package targets built-in GPL FKI in Linux, with XNU as a separate payload. Compare hosted execution models using compatibility, failure containment, maintainability, host ownership and existing evidence before choosing one; the historical shadow-CR3 proposal is a hypothesis. A versioned semantic host-service contract and version/vendor adapters are intended, not an implemented production interface.

The intended product runs on the same physical Intel or AMD CPU as its Linux host, without mandatory conventional VM or instruction emulation. Linux retains hardware ownership. Real GPU acceleration through qualified Linux graphics infrastructure and maximum practical measured performance are goals, not demonstrated capabilities. Desktop may be the primary fullscreen startup session; Headless and Seamless remain separate modes of the shared runtime. Prefer compact maintainable code, mature host services, measured memory and runtime cost, focused defect regressions and preserved negative evidence. Lossless distribution compression is separate from runtime optimization. No fixed performance ratio, universal device support, bug-free claim or new release gate.


## CP975 update

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../research/2026-11/updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](../research/2026-11/updates-996-1015/README.md). [Latency charts and data](../research/2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](../research/2026-11/updates-1016-1035/README.md).

The installed product goal is one coherent XNULINUX directory containing necessary qualified kernel and runtime components. Pinned source, exact patches, build tools, commands, hashes and tests are reconstruction recipes. Prefer verified regeneration and reuse over redundant artifacts; no arbitrary installation size or production footprint claim.

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](../research/2026-11/updates-1036-1055/README.md).


## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](../research/2026-11/updates-1056-1075/README.md).

## Unified core and direct boot boundary

One shared XNU core and one Linux/FKI product architecture, with independent Intel and AMD hosted qualification. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified. The two historical upstream-oriented GRUB compiler flag corrections remain diagnostic engineering evidence, not mandatory XNULINUX-specific modules.


## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](../research/2026-11/updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](../research/2026-11/updates-1096-1115/README.md).
