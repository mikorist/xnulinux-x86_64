# XNULINUX x86_64

<p align="center">
  <img src="docs/assets/xnulinux-logo.svg" alt="XNULINUX mascot" width="160">
</p>

**XNU for the PC. One platform, multiple XNU versions, Intel and AMD.**

**Your PC. Your kernel. Your freedom.**

*GNU's Not Unix. XNU's Not Unix. XNU is not Linux. Hence XNULINUX.*

**[Start here](docs/getting-started.md) · [Status](#current-status) · [Architecture](docs/architecture.md) · [Tests](tests/README.md) · [Evidence](docs/evidence/README.md) · [Documentation](docs/README.md)**

---

XNULINUX is an independent experimental open-source project building a PC-oriented XNU/Darwin compatibility platform on Linux, derived from [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux). The goal is to run compatible Darwin and macOS software directly on standard x86_64 PCs through Linux-hosted XNU and a versioned Foreign Kernel Interface (FKI), without requiring a conventional macOS virtual machine or Hackintosh installation.

> [!IMPORTANT]
> **Research project, not an installable release.** Ordinary standalone execution of an owned Darwin PID 1 test program has been demonstrated under Intel-model emulation on both development hosts. Complete AMD boot, physical Linux-hosted XNU, Apple launchd and macOS application execution are not yet qualified.

## Two parallel boot paths

![Two parallel XNULINUX boot research paths](docs/assets/parallel-boot.svg)

**Linux-hosted XNU (FKI)** remains the primary product architecture: boot Linux directly on physical Intel/AMD PCs, then start the qualified XNU/Darwin runtime. In parallel, **direct standalone XNU boot** is an active research priority: investigate GNU GRUB as a free boot path and prepare a reproducible removable-media diagnostic candidate for physical Intel and AMD testing. This does not require waiting for FKI completion. Physical standalone boot via GRUB and complete hosted execution remain unqualified; no live image is offered yet. See [boot research roadmap](docs/roadmap.md#parallel-boot-research).

## Start here

**Follow the project:** [Official website](https://xnulinux.mikorist.com/) · [Discussions](https://github.com/mikorist/xnulinux-x86_64/discussions) · [Contributing](CONTRIBUTING.md). Star or watch the repository for future milestones and releases.

Coming from macOS, OpenCore or a Linux terminal? You are in the right repository. You do not need to know Mach internals to understand what we are building.

- **[macOS users](docs/getting-started.md#coming-from-macos):** What might run on Linux?
- **[Hackintosh users](docs/getting-started.md#coming-from-hackintosh):** Why a different approach to PC hardware?
- **[Linux users](docs/getting-started.md#coming-from-linux):** How does XNU fit into the existing system?
- **[Developers and testers](docs/getting-started.md#for-developers-and-testers):** Where are the code, tests and evidence?
- **[FAQ](docs/faq.md) and [hardware evidence](docs/hardware-compatibility.md):** Does it work on my machine?

No magic EFI folder, no mystery installer. If your GPU appears in a source directory, that is not yet a driver for your GPU.

> [!TIP]
> Want to try something today? Start with [Tests](tests/README.md). No root, macOS image or kernel module insertion is needed for the two public userspace tests. Downloadable packages are subject to the [distribution gates](docs/maintainers/distribution-plan.md).

[Official XNULINUX project portal](https://xnulinux.mikorist.com/)

## Current status

**DP116 | December 1, 2026 | [Project state](PROJECT-STATE.json) | [Latest research](research/2026-11/updates-1096-1115/README.md)**

| Research milestone | Evidence |
| --- | --- |
| Monterey standalone Intel-model PID 1 | CP627: ordinary boot without debugger on both hosts, 92.08 s and 91.35 s |
| Experimental pthread replacement | CP982: ordinary Intel-model TCG UP (separate integer-header candidate) owned PID 1 PASS on both hosts; provider and license review HOLD |
| Reproducible retained executable | CP985: 1,099 regenerated and 15 retained of 1,114 inputs; exact CP602 retained-link image |
| AMD model startup | DP020: dual-host diagnostic clock return; timer delivery and full boot HOLD |
| Hosted Mach-O component | DP037-DP056: fixed entry, typed live FKI diagnostics, exec and worker controls; not native Darwin startup |
| Native Ryzen Linux KVM components | CP460: strict 94/94 on each of two guest kernels; not full hosted XNU |
| Monterey version descriptor | CP629: offline identity PASS on both hosts, nine negative controls rejected on each |
| Tahoe source preparation | CP652: 13 dependency release associations verified; build HOLD |
| Research tools distribution | CP742-770: scoped source packages, shared-input object and sanitizer checks PASS; full binary/release HOLD |
| Post-kernel platform | CP661-689: graphics inventory and synthetic fixtures; full frameworks/display HOLD |
| Versioned open SDK | CP754: 249 staged headers; declarations only |
| Monterey SDK/runtime providers | DP079: identical dual-host 62-input relocatable link, 177 external definitions, 46 unresolved imports; execution HOLD |
| Direct GNU GRUB standalone research | DP108/DP115: standard GRUB owned signed PID 1 on Broadwell TCG UP; DP113 Milan TSC-only measurement, original rejection retained |
| Clean-source build and complete hosted runtime | HOLD |

**A: Historical reproduction.** 1,099/1,114 regenerated inputs; 15 retained. This is CP602 byte identity, not product completion.

**B: Functional Monterey.** CP627 remains the historical dual-host Intel-model owned PID 1 control. DP108 and DP115 establish scoped standard GNU GRUB Intel-model owned signed PID 1 completion, with DP115 preserving the CP627 legacy control on the same DP113 diagnostic kernel. DP020 retains scoped Milan legacy clock return; DP113 measures TSC on Milan standard GRUB before the original rejection. AMD timer delivery and ordinary admission remain HOLD.

**C: Linux-hosted Monterey.** Primary architecture objective: bounded hosted kernel execution and dependable lifecycle/recovery, then a controlled project-owned Darwin program in that hosted context. DP027-DP056 establish isolated Linux guest FKI resource lifetime, private IPC/thread/stack ownership, fixed Mach-O entry with actual snapshots and bounded typed elapsed callbacks, including Broadwell and Milan guest controls. Native Darwin startup and native syscall dispatch remain HOLD. No execution architecture has been selected; A need not finish before eligible B/C work.

The public ARM64 FKI v0 header is a reference, not a qualified x86 ABI. Compare hosted execution models using compatibility, failure containment, maintainability, host ownership and existing evidence before choosing one; the historical shadow-CR3 proposal is a hypothesis. A versioned semantic host-service contract and version/vendor adapters are intended, not an implemented production interface.

**Next:** Review a separate isolated BSP vstart timestamp observation and its lifetime, ordering and provenance; seek independent TSC stability evidence without inventing a loader boot epoch, publishing unqualified clock values or relaxing admission. Preserve Intel and CP627 controls; advance eligible hosted FKI and source/license work independently.

![DP008 deadline delivery percentiles](research/2026-11/updates-996-1015/benchmarks/dp008-deadline-percentiles.svg)

[FKI latency, histograms and correlated extremes](research/2026-11/updates-996-1015/benchmarks/README.md). Isolated TCG measurements, not physical performance.

See the [qualification matrix](docs/qualification-matrix.md), [roadmap](docs/roadmap.md) and [research chronology](research/README.md). The current public research snapshot is distinct from the last closed regular integration review (CP497).

### Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](research/2026-11/updates-1016-1035/README.md).

### Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](research/2026-11/updates-1036-1055/README.md).

### Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](research/2026-11/updates-1056-1075/README.md).

### Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](research/2026-11/updates-1076-1095/README.md).


## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](research/2026-11/updates-1096-1115/README.md).

**Reading the results:** PASS means the stated test passed, not that the entire platform works. HOLD means qualification is incomplete. Planned means an intended feature, not a supported one.

## One platform, extensible version targets

| Target | XNU family | Current status |
| --- | --- | --- |
| Monterey 12.5 | 8020.140.41 | Active development baseline; [validated descriptor](targets/monterey/target.json) |
| Tahoe 26 | 12377 | Active preparation; implementation gated; [descriptor](targets/tahoe/target.json), [dependency comparison](research/2026-11/checkpoint-640.md); no qualified build |
| Golden Gate 27 | Source pin unverified | Research only; [x86_64 feasibility](docs/golden-gate-research.md) |

Shared platform contracts, build/test infrastructure and Linux backends are reused where compatibility is demonstrated. Source pins, generated headers, patches, binaries, Darwin runtimes and qualification remain version-specific. Intel and AMD qualification is independent for each target. See [version targets and entry gates](docs/version-targets.md).

The original ARM64 implementation remains preserved in [arm64-reference](https://github.com/mikorist/xnulinux-x86_64/tree/arm64-reference). The active tree retains potentially reusable components for review, not an inherited claim of x86_64 support. See [repository inventory](docs/README.md).

## Beyond a conventional port

The goal is a shared Intel/AMD platform with Linux-hosted XNU and version-matched Darwin runtimes. See [platform scope and evidence](docs/platform-scope.md) and the [post-kernel plan](docs/post-kernel-platform.md).

## Project philosophy

**Adapt XNU to the PC, not the PC to the Mac.**

Linux retains hardware ownership in hosted mode; standalone XNU owns its platform resources. XNU should adapt to standard PC hardware rather than require Mac hardware emulation. One kernel core. Four independently qualified execution modes: Intel standalone, AMD standalone, Intel hosted and AMD hosted. No custom bootloader required is the design objective, not a qualified capability. [Design principles](docs/project-philosophy.md).

## What we want to build

For each qualified version target, one hosted XNU kernel and its shared, version-matched Darwin runtime support three intended modes:

| Mode | Goal |
| --- | --- |
| **Seamless** | Launch individual macOS applications (.app bundles) and use their windows alongside Linux applications on X11 or Wayland, without opening a full macOS desktop. |
| **Desktop** | Run a complete compatible macOS graphical environment, including its system services, Finder and Dock, in a Linux window or fullscreen. |
| **Headless** | Run Darwin command-line programs, development tools and services without a graphical environment or a mandatory proprietary macOS installation. |

Seamless application execution is a major practical goal of the x86_64 project. The complete desktop is a separate, optional mode. For each version target, all three modes are intended to share its hosted kernel and version-matched runtime rather than starting a separate kernel for every application.

The intended product runs on the same physical Intel or AMD CPU as its Linux host, without mandatory conventional VM or instruction emulation. Linux retains hardware ownership. Real GPU acceleration through qualified Linux graphics infrastructure and maximum practical measured performance are goals, not demonstrated capabilities. Desktop may be the primary fullscreen startup session; Headless and Seamless remain separate modes of the shared runtime. Prefer compact maintainable code, mature host services, measured memory and runtime cost, focused defect regressions and preserved negative evidence. Lossless distribution compression is separate from runtime optimization. No fixed performance ratio, universal device support, bug-free claim or new release gate.

## Intended architecture

**Applications → Darwin runtime → XNU → FKI → Linux → Intel/AMD PC.**

This is the intended hosted architecture, not a demonstrated end-to-end runtime.

<details>
<summary>Expand architecture diagram</summary>

```mermaid
flowchart TD
    H["Headless / Darwin CLI"] --> R["Version-matched Darwin runtime"]
    D["Desktop"] --> R
    S["Seamless applications"] --> R
    R --> X["XNU version target (x86_64)"]
    X --> L["xnu.ko / machine-layer adapter"]
    L --> F["Versioned FKI"]
    F --> K["Linux kernel / fki.ko"]
    N["Linux applications"] --> K
    K --> P["Intel or AMD PC"]
```

</details>

<details>
<summary>Plain-text architecture diagram</summary>

```text
 Darwin CLI       macOS applications       macOS desktop
      |                   |                     |
      +-------------------+---------------------+
                          |
             Version-matched Darwin runtime
                          |
             XNU version target (x86_64)
                          |
           xnu.ko / x86_64 machine-layer adapter
                          |
                Versioned FKI interface
                          |
                  fki.ko (Linux side)
                          |
            Linux kernel on Intel or AMD CPU
```

</details>

Read [the architecture reference](docs/architecture.md) for the detailed design.

Linux remains responsible for host resources. The shared x86_64 implementation must establish its own CPU-context, memory, interrupt, scheduling and lifecycle contracts. ARM64-specific code is a reference, not a drop-in x86_64 implementation.

CPU-specific behavior is selected by detected capabilities and vendor-aware adapters where necessary. The diagram describes the intended architecture, not a completed implementation. QEMU/KVM are development and regression environments, not intended requirements of the finished product.

<a id="current-development-status"></a>

## Detailed engineering status

**Current published research snapshot: December 1, 2026, DP116. Last closed regular integration review: CP497.**

The [project state manifest](PROJECT-STATE.json) is the compact status snapshot for this publication. Twenty-eight recorded 20-checkpoint evidence windows (CP498-1057), with 18 subsequent checkpoints; 578 primary evidence hashes verified. Technical closure remains CP497. Historical chapters and full individual evidence clearance are tracked separately.

CP936-955: accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [CP936-955 research update](research/2026-11/updates-936-955/README.md).

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](research/2026-11/updates-976-995/README.md).

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](research/2026-11/updates-996-1015/README.md). [Latency charts and data](research/2026-11/updates-996-1015/benchmarks/README.md).

**Next:** Prioritize actionable existing HOLD prerequisites, including independent kernel source regeneration, genuine Monterey SDK declarations, common native build environment and AMD/hosted qualification; review the oldest open technical window. Continue Tahoe preparation and Golden Gate feasibility research without changing implementation gates. Stage A release remains HOLD. The current [roadmap](docs/roadmap.md) and [state manifest](PROJECT-STATE.json) track the exact gates.

[Detailed engineering evidence and checkpoint history](ENGINEERING-HISTORY.md) preserves the earlier research milestones and verification limits.

<a id="standalone-intel-xnu"></a>
<a id="linux-hosted-intel-research"></a>
<a id="cross-host-reproduction-and-amd-component-testing"></a>

[Standalone Intel XNU](ENGINEERING-HISTORY.md#standalone-intel-xnu) · [Linux-hosted Intel research](ENGINEERING-HISTORY.md#linux-hosted-intel-research) · [Cross-host reproduction and AMD component testing](ENGINEERING-HISTORY.md#cross-host-reproduction-and-amd-component-testing)


## Hardware and Linux compatibility

The project targets standard x86_64 PCs, not a single CPU model. Current development proceeds on both Intel and AMD Ryzen, including investigation of older Intel generations, rather than matching a particular Mac model.

- Intel reference and regression host: Core i5-7500T (Kaby Lake), Debian Linux.
- Primary compute and AMD development host: Ryzen 7 5700X (Zen 3, 8 cores / 16 threads), Linux under WSL2.
- Older Intel target under investigation: Core i7-4770 (Haswell).
- Earlier host-service and VM regression series covered representative distribution kernels from Linux 6.0 through 6.19.
- Current focused regression targets: Linux `7.3.5-2-liquorix-amd64` and `6.19.14-2-liquorix-amd64`.

The historical kernel matrix covers specific components and configurations, not a guarantee of full XNU compatibility with every Linux release. AMD development is active in parallel with Intel; full AMD compatibility remains unqualified. A minimum supported CPU or kernel version has not yet been established. The intended implementation shares its source tree, FKI ABI, build system and Darwin runtime across Intel and AMD. Development now uses both an Intel Linux host and an AMD Ryzen 7 5700X Linux environment under WSL2. Ryzen is a primary compute and AMD development host; Intel remains a separate reference and regression host. AMD-model TCG tests, nested hardware virtualization, and bare-metal qualification remain distinct. See the [cross-vendor testing plan](docs/testing.md#planned-cross-vendor-x86_64-test-strategy).

## XNU versions

Monterey is the active baseline; Tahoe preparation is gated, and Golden Gate is research only. See [version targets and entry gates](docs/version-targets.md), including separate Intel/AMD qualification and version-matched runtimes.

## Roadmap

- [x] Standalone Intel-model XNU build and owned test-program completion, including ordinary boot without debugger.
- [x] First declarative Monterey target descriptor, offline identity validation.
- [ ] Complete AMD-model standalone admission and userspace qualification.
- [ ] Clean-source regeneration and versioned build orchestration.
- [ ] Tahoe preparation, then implementation after the approved Monterey hosted gate.
- [x] Bounded physical execution of selected XNU source components and FKI services.
- [x] Initial source-backed hosted VM, startup, clock and scheduler-facing integration tests.
- [x] Establish parallel Intel and Ryzen development environments.
- [ ] Complete shared x86_64 hosted machine layer, address-space and execution-context integration, with vendor-specific qualification where required.
- [ ] Native hosted task, scheduler, Mach IPC, BSD and userspace startup.
- [ ] Open headless Darwin runtime and compatible application execution.
- [ ] Optional graphical desktop and seamless application-window integration.
- [ ] Reproducible source release, installation and hardware compatibility documentation.
- [ ] Active XNU 12377 / Tahoe preparation and gated implementation.
- [ ] Golden Gate 27 research: source availability, x86_64 kernel and userspace feasibility.
- [ ] Continue parallel AMD-model regressions and qualify native AMD execution on Linux PCs.

## Source availability and research documentation

The x86_64 work is being developed with several parallel AI-assisted research agents and a human maintainer. Successful and failed experiments are recorded with their source revisions, test conditions, evidence and limitations.

The public source tree is being reorganized separately from active local research. Reviewed x86_64 implementation files, build procedures and research documentation will be integrated incrementally into the [x86_64-port branch](https://github.com/mikorist/xnulinux-x86_64/tree/x86_64-port). There is no supported x86_64 installation command or public binary release at this stage.

The original discussion and earlier public milestone report are available in [upstream Issue #10](https://github.com/AFK-surf/xnulinux/issues/10) and the [x86_64 progress update](https://github.com/AFK-surf/xnulinux/issues/10#issuecomment-7174745326).

## Open source, licensing and attribution

**Software freedom is an architectural requirement.** See [license compliance and reporting](LICENSE-COMPLIANCE.md).

The x86_64 platform implementation is intended to be fully open source, including its required build tools and dependencies. The Linux FKI and XNU sides retain separate licensing and provenance: GPL-2.0-only and APSL-2.0 respectively, with file-specific licenses preserved. See [LICENSE](LICENSE) and [LICENSES](LICENSES/). License compatibility and source redistribution remain subject to review.

Our [source remediation policy](LICENSES/README.md#source-remediation-policy) requires restoring verified original attribution, finding a compatible licensed replacement, independently implementing required capabilities where necessary, removing unnecessary code after dependency and regression review, and keeping unresolved essential components and affected artifacts on redistribution HOLD. It applies to all supported version targets, Intel and AMD, the kernel, Darwin runtime, SDK, toolchain and their dependencies. Successful builds do not establish redistribution rights.

Proprietary macOS system components, libraries and applications are separate from the open-source platform implementation. No proprietary Apple system images or binaries are distributed by this project. Compatibility does not grant permission to use or redistribute proprietary software; applicable licenses and hardware restrictions must be respected.

This project preserves the Git history and attribution of [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux). The original ARM64 project remains independently maintained by its authors. Its documentation and achievements are not presented as x86_64 results.

Thanks to Heyang Zhou and the original xnulinux contributors, Apple Open Source, [macOS-DroidVM](https://github.com/Droid-VM/macOS-DroidVM), [UniXNU](https://github.com/UniXNU), and the contributors to LLVM, cctools, metal2vulkan, Mesa, virglrenderer and krunkit for their respective upstream work. Original copyright and license notices remain in the source tree and Git history.

Copyright © 2026 Heyang Zhou and contributors (original xnulinux).

macOS, Metal and XNU are trademarks of Apple Inc. This project is not affiliated with or endorsed by Apple.

## Incremental public development

Reviewed research outcomes are published chronologically, including PASS, FAIL and HOLD. Each reporting increment updates this README and the affected status documents. The 20-checkpoint technical integration review remains separate; unqualified code is not promoted merely because its results are published. The first public increment includes the [research journal](research/README.md), [qualification matrix](docs/qualification-matrix.md) and [standalone Intel Mach-O metadata validator test](tests/hosted/monterey/mach-header-validator/README.md). The next increment adds a [standalone replay evidence verifier](tests/hosted/monterey/replay-verifier/README.md) and the research update through checkpoint 337. The third increment publishes the task and ledger report through checkpoint 357. The fourth documents task/thread and IPC resource qualification through checkpoint 377. The fifth reports provenance and reference reproduction through checkpoint 397. Parallel development continues with a single integration history. Passing research tests are not automatically production-ready; unresolved source, license or build dependencies are held for review.

## Evidence and demonstrations

[Evidence index](docs/evidence/README.md) is the entry point for verified results, reports and future screenshots or recordings. No simulated desktop screenshot is presented as a running system.

## Documentation and research archive

New here? Read the [getting-started guide](docs/getting-started.md). If you are looking for installation commands, there are none yet. We do have two small [public userspace tests](docs/getting-started.md#what-you-can-run-today) that require neither a Mac image nor a kernel module.

The [engineering history through CP612](research/2026-11/history/engineering-history-through-612.md) connects the original port investigation with the shared PC-platform effort, retained evidence and development-tool incidents.

- [Project navigation and responsibilities](docs/project-navigation.md)
- [Developer documentation](docs/README.md)
- [Research journal and chronological monograph](research/README.md) (47 individual historical accounts; 1,094 indexed journal records through DP116; [coverage](research/monograph/README.md))
- [Architecture decisions](docs/adr/README.md)
- [Contributing](CONTRIBUTING.md) and [security reporting](SECURITY.md)
- [Changelog](CHANGELOG.md) and [AI-assisted development](AI-METHODOLOGY.md)
- [Planned downloads and distribution gates](docs/maintainers/distribution-plan.md)

The historical reports are edited accounts of recorded experiments; they are not a full public reproduction bundle or a certification of every underlying test.


> If you’re in a hurry, remember: The compiler may ignore copyright. We don't.

**🐃 GNU's Not Unix. XNU's Not Unix. Paranoia is a feature.**

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>
<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>

---

<sub>Personal thanks from the maintainer: to Linus Torvalds, for Linux and the engineering culture that grew around it, and to RehabMan, for years of practical knowledge shared with the Hackintosh community. After two decades of working with Hackintoshes, I owe both of you a great deal. Neither is involved in or endorses this project. The original upstream contributors and their work retain full attribution above.</sub>
