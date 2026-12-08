# XNULINUX x86_64

<p align="center">
  <img src="docs/assets/xnulinux-logo.svg" alt="XNULINUX mascot" width="160">
</p>

**XNU for the PC. One platform, multiple XNU versions, Intel and AMD.**

**Your PC. Your kernel. Your freedom.**

*GNU's Not Unix. XNU's Not Unix. XNU is not Linux. Hence XNULINUX.*

**[Start here](docs/getting-started.md) · [Status](#current-status) · [Architecture](docs/architecture.md) · [Tests](tests/README.md) · [Evidence](docs/evidence/README.md) · [Documentation](docs/README.md) · [AI engineering cookbook](WORKING_FOLDER/README.md)**

---

A PC is a perfectly good computer. Why make it pretend to be a Mac? We are adapting XNU and Darwin to ordinary Intel and AMD PCs using the AFK-surf Linux/FKI architecture. The hardware stays honest.

XNULINUX is an independent experimental project committed to free software, derived from [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux). The goal is compatible Darwin and macOS software on standard x86_64 PCs, with Linux-hosted XNU and a versioned Foreign Kernel Interface (FKI), without a conventional macOS virtual machine or Hackintosh installation.

The [AI kernel engineering cookbook](WORKING_FOLDER/README.md) teaches how to use AI agents in real systems development: from workspace setup and first prompts to evidence, tests, independent review and handoff. The method is worth sharing even if the kernel never reaches every goal.

**One human. Three AI services. A distributed engineering lab.** One human maintainer, three paid Pro-level AI services (OpenAI ChatGPT/GPT, Anthropic Claude and xAI Grok), and a distributed engineering lab: local Intel and AMD machines, remote servers, networked tools and Borg backups. GPT and Claude handle assigned engineering and review; Grok provides occasional independent comparisons. The maintainer directs the work and controls builds and publication. [How we work with AI](AI-METHODOLOGY.md).

If you want the story behind the engineering decisions, start with the [research monograph](research/monograph/README.md). If you want to know what actually works today, read the status below.

> [!IMPORTANT]
> **Research project, not an installable release.** XNU Fusion Build15 has returned from checked early hosted XNU initialization in an isolated Intel-model TCG guest. Earlier standalone Intel and AMD model tests reached a project-owned Darwin PID 1. Full hosted execution, physical operation, Apple launchd and macOS applications remain unqualified.

## XNU Fusion: hosted first, dedicated GRUB boot next

**XNU Fusion. Two kernels. One system.**

XNU Fusion is the planned integrated product of XNULINUX. The development Linux kernel has experimental built-in FKI integration; production integration remains subject to qualification. XNU remains a separate payload. No installable release or complete hosted desktop is qualified.

1. AFK-surf on Intel x86_64: functional hosted XNU, a version-matched Darwin userspace and a complete compatible desktop.
2. The same architecture on AMD x86_64: a shared XNU core and FKI, with processor-specific adapters only where necessary. AMD work can proceed in parallel.
3. A dedicated GNU GRUB boot package with both kernels: once the hosted infrastructure works on Intel and AMD, package Linux, FKI and XNU as one independently installable system.

The third phase uses the results of the first two. It is not a new port, a new desktop or another product. Standard GNU GRUB starts Linux; Linux initializes and owns the hardware and drivers, then FKI starts the separate XNU payload when its dependencies are ready. The user enters Darwin. A minimal Linux initramfs and necessary host services are sufficient in principle; the actual requirements must be established by testing. No custom bootloader or mandatory conventional VM is intended.

Performance is a design requirement: minimize avoidable boot work, start independent services concurrently where safe, and measure time from GRUB to a usable Darwin desktop on physical Intel and AMD machines. Measure FKI overhead, scheduling and interrupt latency and jitter, storage, networking, graphics, memory footprint and stability. Reuse Linux drivers and avoid unnecessary copies and context switches. Optimize from measurements without weakening isolation, recovery, driver correctness or security. No native boot time, speedup or performance parity is claimed yet.

Liquorix is the owner-selected primary development and production Linux candidate, not a qualified final binary. The existing 7.3.5-2 reference maps to package tag 7.3-7 and Zen tag v7.3.5-lqx2. Keep the integration patch set small, retain broad driver coverage and host protections, review applicable upstream updates, and compare against independent Linux controls. The final configuration and performance must be measured on Intel and AMD.

The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

![Development sequence](docs/assets/parallel-boot.svg)

![Dedicated dual-kernel boot](docs/assets/architecture.svg)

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

## Press

- **The Register, December 3, 2026:** Liam Proven, [XNU Linux: macOS running under Arm64 Linux](https://www.theregister.com/applications/2026/12/03/xnu-linux-macos-running-under-arm64-linux/5313707). Coverage of the original ARM64 project, with a mention of XNULINUX x86_64 and a direct link to this repository.

[Press & media](https://xnulinux.mikorist.com/press/)

<a id="current-development-status"></a>

## Current status

**DP361 (open) | December 8, 2026 | XNU Fusion Build15 | Result R87**

The active work is Linux-hosted Monterey. The checked early XNU entry now returns to Linux. We are working toward the next real kernel initialization stage, not starting another standalone port.

| Development area | Current evidence |
| --- | --- |
| Linux-hosted Monterey | Build15: checked early bootstrap return in isolated Broadwell-v2 TCG, with both negative controls correctly refused |
| Product qualification | Full hosted Intel/AMD, physical operation, scheduler/userspace and source/license clearance remain open |

[Project state](PROJECT-STATE.json) · [Qualification matrix](docs/qualification-matrix.md) · [Roadmap](docs/roadmap.md).

<a id="dp361-the-road-to-a-desktop"></a>

### Research update

**December 8, 2026: [XNU Fusion: The first bootstrap return, results 81-87](research/2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md).**

Build15 is the first checked return of this expanded early startup path. The original TUNABLES and LOCKS_EARLY phases and logical pmap preparation are required by the successful entry contract. Linux reported a successful return and its own PID 1 shut down cleanly. Both refusal controls passed. No Darwin scheduler, launchd or desktop ran.

**Next:** Verify Build15 terminal state and owner cleanup where required, then move into the next startup and clock-init stage. Linux retains hardware and memory ownership. Full hosted and physical qualification remain open.

**BaseSystem First:** version-matched Monterey Recovery is the first planned graphical Darwin target, after the hosted kernel prerequisites. Generic AFK-surf hosted installation remains separate from the optional Fusion GRUB/USB profile. No proprietary Recovery image is included.

**25% of the desktop milestone index: 2 of 8 scoped milestones complete.** [How we count progress](research/2026-12/dp361-interim/README.md#road-to-a-desktop-milestone-index). This is not overall OS completion or a time estimate.

[The engineering report](research/2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md) · [The monograph](research/monograph/dp361-the-first-bootstrap-return.md) · [All development reports](research/2026-12/dp361-interim/README.md).

The public FKI source reference follows AFK-surf v5; it is not a qualified production x86 ABI. [FKI integration and upstream provenance](fki-ko/README.md). The shadow-CR3 proposal is historical research. The machine gets the last word. A successful compile is not a boot. A boot is not a desktop. [Why we keep the record](docs/project-philosophy.md#project-continuity).

<a id="earlier-research-dp017-to-dp356"></a>

<details>
<summary><strong>Earlier research and engineering history (CP / DP)</strong></summary>

These are historical snapshots, not the current development target. Original test scopes and failures remain in the reports. [Complete research journal](research/README.md) · [Earlier DP361 reports](research/2026-12/dp361-interim/README.md#dated-reports-within-dp361) · [Engineering history](ENGINEERING-HISTORY.md).

### Earlier DP361 reports

- [December 6, 2026: XNU Fusion, The bootstrap boundary, results 71-80](research/2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-the-bootstrap-boundary.md)
- [December 6, 2026: XNU Fusion, Building the kernel, results 61-70](research/2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-building-the-kernel.md)
- [December 6, 2026: XNU Fusion, Toward bootstrap, results 61-64 and open 65](research/2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-toward-bootstrap.md)
- [December 5, 2026: XNU Fusion, Code and ownership, results 51-60](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-code-and-ownership.md)
- [December 5, 2026: XNU Fusion, Stop before you free, results 41-50](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-stop-before-free.md)
- [December 5, 2026: XNU Fusion, Linux owns the machine, results 31-40](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-linux-owns-machine.md)
- [December 5, 2026: XNU Fusion address ownership and entry, results 21-30](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-address-entry.md)
- [December 5, 2026: XNU Fusion memory, ownership and CPU context, results 11-20](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-memory-context.md)
- [December 5, 2026: XNU Fusion and FKI v5, results 1-10](research/2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-fki-v5.md)

### Earlier DP chronology (DP017 to DP356)

<a id="research-update-dp317-to-dp336"></a>
<a id="research-update-dp197-to-dp216"></a>
<a id="research-update-dp177-to-dp196"></a>
<a id="research-update-dp157-to-dp176"></a>
<a id="research-update-dp137-to-dp156"></a>
<a id="research-update-dp117-to-dp136"></a>
<a id="research-update-dp097-to-dp116"></a>
<a id="research-update-dp077-to-dp096"></a>
<a id="research-update-dp057-to-dp076"></a>
<a id="research-update-dp037-to-dp056"></a>
<a id="research-update-dp017-to-dp036"></a>

- [DP337 to DP356](research/2026-12/updates-1336-1355/README.md)
- [DP317 to DP336](research/2026-12/updates-1316-1335/README.md)
- [DP297 to DP316](research/2026-12/updates-1296-1315/README.md)
- [DP277 to DP296](research/2026-12/updates-1276-1295/README.md)
- [DP257 to DP276](research/2026-12/updates-1256-1275/README.md)
- [DP237 to DP256](research/2026-12/updates-1236-1255/README.md)
- [DP217 to DP236](research/2026-12/updates-1216-1235/README.md)
- [DP197 to DP216](research/2026-12/updates-1196-1215/README.md)
- [DP177 to DP196](research/2026-12/updates-1176-1195/README.md)
- [DP157 to DP176](research/2026-12/updates-1156-1175/README.md)
- [DP137 to DP156](research/2026-12/updates-1136-1155/README.md)
- [DP117 to DP136](research/2026-12/updates-1116-1135/README.md)
- [DP097 to DP116](research/2026-11/updates-1096-1115/README.md)
- [DP077 to DP096](research/2026-11/updates-1076-1095/README.md)
- [DP057 to DP076](research/2026-11/updates-1056-1075/README.md)
- [DP037 to DP056](research/2026-11/updates-1036-1055/README.md)
- [DP017 to DP036](research/2026-11/updates-1016-1035/README.md)

### Selected archived findings

#### Research update: DP337 to DP356

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. At that reporting boundary, DP311 was the active scoped candidate; DP353 was an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open. [Chronology](research/2026-12/updates-1336-1355/README.md). [Previous cycle: DP317-DP336](research/2026-12/updates-1316-1335/README.md).

#### Research update: DP297 to DP316

DP297-DP316: native Milan TCG UP reached SYSCTL, project PRNG/crypto/pthread, IOKit and EARLY_BOOT. DP310 observed one complete natural LAPIC timer cycle, EOI and resumed bootstrap with interrupts enabled on one development host; DP311 adopted that exact image with scoped controls. Same-image Intel commpage returned; AMD reached the original public CPU admission rejection. DP315 observed two threads interleaving construction of the same unpublished CPU record. DP316 validated a separate private post-FPU record before original interrupt enable. At that reporting boundary, DP311 was the active scoped candidate. Public AMD CPU/VMM admission, historical clock epoch, repeated and both-host timer qualification, physical/hosted execution and all five P0 HOLDs remain open. [Chronology](research/2026-12/updates-1296-1315/README.md). [Previous cycle: DP277-DP296](research/2026-12/updates-1276-1295/README.md).

#### Research update: DP277 to DP296

DP277-DP296: the native Milan TCG UP path returned from lowmem and machine initialization, measured the LAPIC clock, completed original clock initialization, then reached the first bootstrap thread and THREAD_CALL. KDP exposed a public CPU admission dependency. A naturally expired LAPIC timer was pending with IF clear; no handler delivery occurred. DP296 integrates clean construction of unpublished CPU metadata with exact-image native, legacy and Intel controls. Public CPU refresh, ordinary AMD admission and timer delivery remain open, as do all five P0 HOLDs. [Chronology](research/2026-12/updates-1276-1295/README.md). [Previous cycle: DP257-DP276](research/2026-12/updates-1256-1275/README.md).

#### Research update: DP257 to DP276

DP257-DP276: original OSLOG, MACH_IPC and mapping reserve initialization returned on Milan TCG UP. Native diagnostic CPU display, LAPIC, topology, VMM, FPU/XSAVE, clock configuration, MTRR and PAT boundaries were observed, with actual legacy-context rejections retained. DP276 records native and legacy PAT readback and original return, reaching lowmem entry; exact-image Intel owned PID 1 controls passed and ordinary AMD still rejects. All five P0 HOLDs remain open. [Chronology](research/2026-12/updates-1256-1275/README.md). [Previous cycle: DP237-DP256](research/2026-12/updates-1236-1255/README.md).

#### Research update: DP237 to DP256

DP237-DP256: the unchanged DP225 diagnostic kernel completed original ZALLOC, VM bootstrap, PERCPU, LOCKS and CODESIGNING initialization on Milan TCG UP. A legal VM map entry free and magazine reuse exposed a wrong observer invariant, not a demonstrated kernel defect. DP256 verifies credential ownership, allocated bitmap state and sampled RO/NX page permissions, reaching OSLOG dispatch. All five P0 HOLDs remain open. [Chronology](research/2026-12/updates-1236-1255/README.md). [Previous cycle: DP217-DP236](research/2026-12/updates-1216-1235/README.md).

#### Research update: DP217 to DP236

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](research/2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](research/2026-12/updates-1196-1215/README.md).

### Earlier milestones and development tracks

| Research milestone | Evidence |
| --- | --- |
| Monterey standalone Intel-model PID 1 | CP627: ordinary boot without debugger on both hosts, 92.08 s and 91.35 s |
| Experimental pthread replacement | CP982: ordinary Intel-model TCG UP (separate integer-header candidate) owned PID 1 PASS on both hosts; provider and license review HOLD |
| Reproducible retained executable | CP985: 1,099 regenerated and 15 retained of 1,114 inputs; exact CP602 retained-link image |
| AMD model startup | DP361: scoped Milan TCG UP owned PID 1 on Ryzen; ordinary AMD and physical qualification HOLD |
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

**B: Functional Monterey.** DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification.

**C: Earlier Linux-hosted Monterey work.** The original architecture objective was bounded hosted kernel execution and dependable lifecycle/recovery, then a controlled project-owned Darwin program in that hosted context. DP027-DP056 establish isolated Linux guest FKI resource lifetime, private IPC/thread/stack ownership, fixed Mach-O entry with actual snapshots and bounded typed elapsed callbacks, including Broadwell and Milan guest controls. Native Darwin startup and native syscall dispatch remain HOLD. The AFK-surf Linux/FKI model is the selected implementation reference; complete x86_64 hosted execution remains unqualified. A need not finish before eligible B/C work.

![Intel PID 1](research/2026-12/dp361-interim/intel-pid1.png)

The console looks the same on both CPU models. [Intel and AMD boot configurations and original captures](research/2026-12/dp361-interim/README.md#one-kernel-two-machines).

![DP008 deadline delivery percentiles](research/2026-11/updates-996-1015/benchmarks/dp008-deadline-percentiles.svg)

[FKI latency, histograms and correlated extremes](research/2026-11/updates-996-1015/benchmarks/README.md). Isolated TCG measurements, not physical performance.

### Historical engineering status (CP and DP review record)

<a id="detailed-engineering-status"></a>

**December 5, 2026 archive snapshot: DP361 (open), regular technical review through CP497.**

The [project state manifest](PROJECT-STATE.json) is the compact status snapshot for this publication. 42 complete 20-checkpoint evidence windows, with 18 subsequent checkpoints; 858 primary evidence hashes verified. Technical closure remains CP497. Historical chapters and full individual evidence clearance are tracked separately.

CP936-955: accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [CP936-955 research update](research/2026-11/updates-936-955/README.md).

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](research/2026-11/updates-976-995/README.md).

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](research/2026-11/updates-996-1015/README.md). [Latency charts and data](research/2026-11/updates-996-1015/benchmarks/README.md).

For current work, see the status above and the [roadmap](docs/roadmap.md) for the remaining qualification and source/license gates.

[Detailed engineering evidence and checkpoint history](ENGINEERING-HISTORY.md) preserves the earlier research milestones and verification limits.

<a id="standalone-intel-xnu"></a>
<a id="linux-hosted-intel-research"></a>
<a id="cross-host-reproduction-and-amd-component-testing"></a>

[Standalone Intel XNU](ENGINEERING-HISTORY.md#standalone-intel-xnu) · [Linux-hosted Intel research](ENGINEERING-HISTORY.md#linux-hosted-intel-research) · [Cross-host reproduction and AMD component testing](ENGINEERING-HISTORY.md#cross-host-reproduction-and-amd-component-testing)

### Historical publication increments

Reviewed research outcomes are published chronologically, including PASS, FAIL and HOLD. Each reporting increment updates this README and the affected status documents. The 20-checkpoint technical integration review remains separate; unqualified code is not promoted merely because its results are published. The first public increment includes the [research journal](research/README.md), [qualification matrix](docs/qualification-matrix.md) and [standalone Intel Mach-O metadata validator test](tests/hosted/monterey/mach-header-validator/README.md). The next increment adds a [standalone replay evidence verifier](tests/hosted/monterey/replay-verifier/README.md) and the research update through checkpoint 337. The third increment publishes the task and ledger report through checkpoint 357. The fourth documents task/thread and IPC resource qualification through checkpoint 377. The fifth reports provenance and reference reproduction through checkpoint 397. Parallel development continues with a single integration history. Passing research tests are not automatically production-ready; unresolved source, license or build dependencies are held for review.

**Reading the results:** PASS means the stated test passed, not that the entire platform works. HOLD means qualification is incomplete. Planned means an intended feature, not a supported one.

**A word about boot times.** The times in our boot test reports are host-side observation times under QEMU TCG software emulation, not native XNU boot times. A screenshot taken 100 seconds into a test tells us when we checked, not when the kernel finished booting.

We're testing whether the thing works, not how fast it boots. So don't mistake a 90-second test run for an operating system that takes a minute and a half to start. Native boot performance will be measured separately on real hardware.

The PID 1 marker is an owned test program, not desktop readiness. Guest kernel timestamps are a separate clock domain, not independent physical wall-clock measurements.

</details>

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

Linux retains hardware ownership in the product. One shared XNU core per version, independent Intel and AMD qualification, and a standard GRUB dual-kernel package after the hosted work. XNU-only QEMU tests remain diagnostic evidence. [Design principles](docs/project-philosophy.md).

Getting a test program to PID 1 is a milestone, not the definition of a working kernel. We study the actual processor documentation, preserve hardware protections, and test Intel and AMD independently. The goal is a kernel someone can eventually trust on a real PC, not a screenshot that makes a good headline. [Why we do the work this way](docs/project-philosophy.md#a-boot-marker-is-not-a-kernel-port).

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

## Hardware and Linux compatibility

The project targets standard x86_64 PCs, not a single CPU model. Current development proceeds on both Intel and AMD Ryzen, including investigation of older Intel generations, rather than matching a particular Mac model.

- Intel reference and regression host: Core i5-7500T (Kaby Lake), Debian Linux.
- Primary compute and AMD development host: Ryzen 7 5700X (Zen 3, 8 cores / 16 threads), Linux under WSL2.
- Older Intel target under investigation: Core i7-4770 (Haswell).
- Earlier host-service and VM regression series covered representative distribution kernels from Linux 6.0 through 6.19.
- Current dedicated Fusion development build: Linux `7.3.5-lqx2-xnufusion-dev1 #15`, tested in isolated TCG. Reference compatibility targets include Linux `7.3.5-2-liquorix-amd64` and `6.19.14-2-liquorix-amd64`.

The historical kernel matrix covers specific components and configurations, not a guarantee of full XNU compatibility with every Linux release. AMD development is active in parallel with Intel; full AMD compatibility remains unqualified. A minimum supported CPU or kernel version has not yet been established. The intended implementation shares its source tree, FKI ABI, build system and Darwin runtime across Intel and AMD. Development now uses both an Intel Linux host and an AMD Ryzen 7 5700X Linux environment under WSL2. Ryzen is a primary compute and AMD development host; Intel remains a separate reference and regression host. AMD-model TCG tests, nested hardware virtualization, and bare-metal qualification remain distinct. See the [cross-vendor testing plan](docs/testing.md#planned-cross-vendor-x86_64-test-strategy).

## XNU versions

Monterey is the active baseline; Tahoe preparation is gated, and Golden Gate is research only. See [version targets and entry gates](docs/version-targets.md), including separate Intel/AMD qualification and version-matched runtimes.

## Roadmap

- [x] Standalone Intel-model XNU build and owned test-program completion, including ordinary boot without debugger.
- [x] First declarative Monterey target descriptor, offline identity validation.
- [ ] Maintain eligible Intel/AMD QEMU diagnostic regressions without making a separate physical XNU product.
- [ ] Clean-source regeneration and versioned build orchestration.
- [ ] Tahoe preparation, then implementation after the approved Monterey hosted gate.
- [x] Bounded physical execution of selected XNU source components and FKI services.
- [x] Initial source-backed hosted VM, startup, clock and scheduler-facing integration tests.
- [x] Scoped Build15 hosted early bootstrap return through LOCKS_EARLY and logical pmap in isolated Intel-model TCG; full hosted qualification remains open.
- [x] Establish parallel Intel and Ryzen development environments.
- [ ] Complete shared x86_64 hosted machine layer, address-space and execution-context integration, with vendor-specific qualification where required.
- [ ] Native hosted task, scheduler, Mach IPC, BSD and userspace startup.
- [ ] Open headless Darwin runtime and compatible application execution.
- [ ] Version-matched Monterey Recovery (BaseSystem First), then compatible graphical desktop and seamless application-window integration.
- [ ] Dedicated GNU GRUB package with Linux, FKI and XNU after both hosted targets work; reproducible release and hardware compatibility documentation.
- [ ] Golden Gate 27 research: source availability, x86_64 kernel and userspace feasibility.
- [ ] Continue parallel AMD-model regressions and qualify native AMD execution on Linux PCs.

## Source availability and research documentation

The x86_64 work uses AI-assisted engineering with independent implementation and review, and a human maintainer who controls integration, builds and publication. Successful and failed experiments are recorded with their source revisions, test conditions, evidence and limitations.

The public tree carries reviewed source and documentation on main and the [x86_64-port branch](https://github.com/mikorist/xnulinux-x86_64/tree/x86_64-port). Active laboratory work is integrated only after the applicable evidence, provenance and license review. There is no supported x86_64 installation command or public binary release at this stage.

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

Reviewed DP361 development results, including meaningful failures, are published every ten distinct verified results. Earlier publication is possible for a significant milestone. The 20-checkpoint technical integration review remains separate. The latest extraordinary report covers R81-R87; the next regular cycle starts with R88. Passing research tests does not promote unqualified code or authorize redistribution. See the [publication workflow](docs/maintainers/publication-workflow.md) and [research journal](research/README.md).

## Evidence and demonstrations

[Evidence index](docs/evidence/README.md) is the entry point for verified results, reports and future screenshots or recordings. No simulated desktop screenshot is presented as a running system.

## Documentation and research archive

New here? Read the [getting-started guide](docs/getting-started.md). If you are looking for installation commands, there are none yet. We do have two small [public userspace tests](docs/getting-started.md#what-you-can-run-today) that require neither a Mac image nor a kernel module.

The [engineering history through CP612](research/2026-11/history/engineering-history-through-612.md) connects the original port investigation with the shared PC-platform effort, retained evidence and development-tool incidents.

- [Project navigation and responsibilities](docs/project-navigation.md)
- [Developer documentation](docs/README.md)
- [Research journal and chronological monograph](research/README.md) (47 individual historical accounts, a thematic Build15 entry and 1,334 indexed journal records through DP356; [coverage](research/monograph/README.md))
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
