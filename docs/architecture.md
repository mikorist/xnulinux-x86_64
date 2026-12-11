# Target architecture

**Adapt XNU to the PC, not the PC to the Mac.** Linux is the machine owner in Fusion and Hosted. It keeps the physical CPUs, memory ownership, devices and drivers. FKI coordinates XNU's use of those resources. XNU owns its Darwin execution semantics, including Mach, BSD, process startup and its own virtual-memory and security mechanisms.

<a id="xnulinux-development-paths"></a>
<a id="product-plan-hosted-first-dedicated-grub-boot-next"></a>

## Two development paths

**Fusion** starts on a physical PC. GNU GRUB boots Liquorix. Stock Liquorix provides the hardware foundation. The shared development candidate adds a Linux-owned execution interval and first root. Cloud TCG exercised that root with synthetic code. The loader, Linux worker and direct Monterey entry still need a complete handoff. The Core i5-7500T is the first physical target. [Execution evidence and open contracts](qualification-matrix.md#current-status).

**Hosted** starts from an existing Linux installation and uses the same Monterey candidate and service interfaces. Its module pair must match the running Linux kernel. The current build targets `7.3.5-2-liquorix-amd64`. A complete Hosted Darwin startup has yet to run.

The userspace may be built from eligible open Darwin components. Anyone supplying proprietary Apple software must separately establish the applicable rights. Public Fusion and Hosted packages exclude it. [Distribution and external roots](../LICENSES/README.md#user-supplied-apple-software).

![Target start paths for Hosted and Fusion](assets/shared-deployment-paths.svg)

The diagram describes the intended startup chain. In standalone research, XNU starts under a separately qualified boot path and runs on a modeled CPU without the Linux/FKI execution interval. See the [earlier standalone evidence](../research/2026-12/dp361-interim/README.md#one-kernel-two-machines).

### Shared components and upstream provenance

The shared integration follows [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux), with a version-matched Monterey XNU core. The integration uses the reviewed [Beringia](https://github.com/cxgreat2014/Beringia) revision `39980d4b397360cd65b0adeff35b8fd8b68dacc5` for its x86 execution and hosted machine-layer reference. Beringia's `host/cpu.c`, `world.c` and `world_asm.S` (GPL-2.0-only) formed the earlier adapted execution backend in `fki.ko`. The accepted execution-root baseline develops a Linux-owned entry and MM provider; it has not executed Monterey. Its hosted XNU machine layer is ported to DP361 and retargeted to `linux64_x86_call`.

The existing integration retains CMA-backed memory, the `xnu.ko` loader, ordinary `linux64` ABI 9 services and the FKI lifecycle. These are AFK-derived and project-maintained components, not a claim that their upstream authorship belongs to XNULINUX. The candidate uses one common service boundary. The earlier December 11 stock-target component pair resolved all 158 FKI and 54 loader imports. Downstream production loader linkage for the execution-root baseline remains open. The shared executable and module identities are recorded in the [component report](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md). The execution and machine-layer code still requires runtime qualification; source licensing and distribution review remain open.

[IHK/McKernel](https://ihkmckernel.readthedocs.io/en/latest/) was studied for its lifecycle model. In the reviewed IHK revision `3114d9e7101ad52030eb3effa849a5c108972a1f`, the source review counted 37 `kallsyms_lookup_name` uses in its x86 execution path, which also relies on rewriting a Linux trampoline. That dependency on unexported Linux internals is why the project did not adopt IHK as its runtime basis. The count refers to that revision and review, not every IHK release. We came close enough to supercomputer research to learn from it, but the target remains an ordinary PC.

![Shared Monterey component provenance](assets/shared-component-provenance.svg)

*Beringia contributes the x86 execution and machine-layer reference. Existing AFK-derived, XNULINUX-maintained components retain their service boundary. IHK is a lifecycle reference only.*

[Original December 10 integration evidence](../research/2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

<a id="research-update-dp117-to-dp136"></a>

<a id="research-update-dp177-to-dp196"></a>

<a id="research-update-dp197-to-dp216"></a>

<a id="research-update-dp337-to-dp356"></a>
<a id="research-update-dp317-to-dp336"></a>
<a id="research-update-dp297-to-dp316"></a>
<a id="research-update-dp277-to-dp296"></a>
<a id="research-update-dp257-to-dp276"></a>
<a id="research-update-dp237-to-dp256"></a>
<a id="research-update-dp217-to-dp236"></a>

Earlier subsystem experiments are indexed in the [research journal](../research/README.md).

<a id="boot-paths"></a>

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

The APSL and GPL components retain their original licenses. The build accepts a separately supplied userspace subject to the user’s rights. [Distribution policy](../LICENSES/README.md#user-supplied-apple-software).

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

This review documents the earlier Hosted-first plan. The [deployment paths](#two-development-paths) describe the current physical Fusion priority.

At DP356 the project tracked CP602 build reproduction, standalone Monterey on Intel and AMD CPU models, and bounded FKI services in isolated Linux guests. The [DP356 record](../research/2026-12/updates-1336-1355/README.md) preserves its exact results and outstanding tests. [Current status](../README.md#current-status) covers the shared kernel now in development.

The public FKI reference is synchronized with AFK-surf v5; x86 integration and qualification remain open. The dedicated GRUB package and Hosted target share the intended fki.ko and xnu.ko module architecture, with XNU as a separate payload. Compare hosted execution models using compatibility, failure containment, maintainability, host ownership and existing evidence before choosing one; the historical shadow-CR3 proposal is a hypothesis. A versioned semantic host-service contract and version/vendor adapters are intended, not an implemented production interface.

The intended product runs on the same physical Intel or AMD CPU as its Linux host, without mandatory conventional VM or instruction emulation. Linux retains hardware ownership. Real GPU acceleration through qualified Linux graphics infrastructure and maximum practical measured performance are goals, not demonstrated capabilities. Desktop may be the primary fullscreen startup session; Headless and Seamless remain separate modes of the shared runtime. Prefer compact maintainable code, mature host services, measured memory and runtime cost, focused defect regressions and preserved negative evidence. Lossless distribution compression is separate from runtime optimization. No fixed performance ratio, universal device support, bug-free claim or new release gate.

## CP975 update

The retained-input CP602 reproductions and the separate standalone pthread experiments have dated records for [CP956 to CP975](../research/2026-11/updates-956-975/README.md) and [CP976 to CP995](../research/2026-11/updates-976-995/README.md).

<a id="research-update-cp996-to-dp016"></a>
<a id="research-update-dp017-to-dp036"></a>
<a id="research-update-dp037-to-dp056"></a>
<a id="research-update-dp057-to-dp076"></a>

[Archived experiments and chronology](../research/README.md).

## Unified core and direct boot boundary

The earlier direct-GRUB standalone experiments qualified particular XNU entry and userspace paths under emulation. Physical Fusion boots GRUB into stock Linux. The [two deployment paths](#two-development-paths) share the same Monterey kernel and FKI contract.

<a id="research-update-dp077-to-dp096"></a>
<a id="research-update-dp097-to-dp116"></a>

[Archived experiments and chronology](../research/README.md).
