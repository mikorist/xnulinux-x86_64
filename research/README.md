# Research journal

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, then integrate the qualified GPL provider directly into the production Linux kernel. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[December 10 shared Monterey build report](2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

December 10, 2026: the shared Monterey candidate completes an incremental XNU build with 1,118 linked objects and no undefined symbols. Both unsigned modules build and pass strict MODPOST against the actual Liquorix 7.3.5-2 target. The changed kernel reaches the owned Darwin PID 1 in standalone Broadwell-v2 TCG. No module was loaded. Hosted execution, physical Intel/AMD operation, original launchd, clean-source reconstruction and distribution remain unqualified.

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](2026-12/dp361-interim/README.md).

**Current development: [DP361, the road to a desktop](2026-12/dp361-interim/README.md).** 25% of the milestone index (2 of 8 scoped stages). Dated functional reports continue from this baseline; the earlier numbered research history remains below.

For a quick overview, see the [current status](../README.md#current-status). If this is your first visit, the [getting-started guide](../docs/getting-started.md) is a shorter route into the project. This journal is the engineering record, including things that did not work. The monograph tells the story behind the experiments; the reports and manifests let you check the claims. A failure worth understanding belongs here just as much as a successful run.

For chronological individual experiments, see the [research monograph](monograph/README.md). The monograph contains 47 individual historical accounts through R0047 (CP68); the indexed journal contains 1,334 records through DP356 (CP1355), not 1,334 completed chapters. The next public chapter is R0048 (CP69). The [latest chronology](2026-12/updates-1336-1355/README.md) is independent of the individual monograph. Earlier thematic results are documented through CP612, followed by [chronological CP613-620 outcomes](2026-11/checkpoint-613-620.md) and [CP621](2026-11/checkpoint-621.md), [CP622](2026-11/checkpoint-622.md), [CP623](2026-11/checkpoint-623.md), [CP624](2026-11/checkpoint-624.md), [CP625](2026-11/checkpoint-625.md), [CP626](2026-11/checkpoint-626.md), [CP627](2026-11/checkpoint-627.md), [CP628](2026-11/checkpoint-628.md), [CP629](2026-11/checkpoint-629.md), [CP630](2026-11/checkpoint-630.md), [CP631](2026-11/checkpoint-631.md), [CP632](2026-11/checkpoint-632.md), [CP633](2026-11/checkpoint-633.md), [CP634](2026-11/checkpoint-634.md), [CP635](2026-11/checkpoint-635.md), [CP636](2026-11/checkpoint-636.md), [CP637](2026-11/checkpoint-637.md), [CP638](2026-11/checkpoint-638.md), [CP639](2026-11/checkpoint-639.md), [CP640](2026-11/checkpoint-640.md), [CP641](2026-11/checkpoint-641.md), [CP642](2026-11/checkpoint-642.md), [CP643-755 chronological outcomes](2026-11/updates-643-755/README.md), [CP756-775 chronological outcomes](2026-11/updates-756-775/README.md), [CP776-795 chronological outcomes](2026-11/updates-776-795/README.md), [CP796-815 chronological outcomes](2026-11/updates-796-815/README.md), [CP816-835 chronological outcomes](2026-11/updates-816-835/README.md), [CP836-855 chronological outcomes](2026-11/updates-836-855/README.md), [CP856-875 chronological outcomes](2026-11/updates-856-875/README.md), [CP876-895 chronological outcomes](2026-11/updates-876-895/README.md), [CP896-915 chronological outcomes](2026-11/updates-896-915/README.md), [CP916-935 chronological outcomes](2026-11/updates-916-935/README.md), [CP936-955 chronological outcomes](2026-11/updates-936-955/README.md), and [CP956-975 chronological outcomes](2026-11/updates-956-975/README.md).

Experimental milestones, not product releases. Current development runs in parallel on Intel and AMD Ryzen. Historical reports retain the original CPU, accelerator and test scope. Runtime results listed here concern standalone research unless explicitly stated otherwise.

The [platform scope and evidence overview](../docs/platform-scope.md) connects the individual research tracks to the complete PC-oriented XNU/Darwin platform goal. It does not replace historical reports or broaden their qualification.

<a id="research-update-dp137-to-dp156"></a>

<a id="research-update-dp157-to-dp176"></a>

<a id="research-update-dp177-to-dp196"></a>

<a id="research-update-dp197-to-dp216"></a>

## Research update: DP337 to DP356

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open. [Chronology](2026-12/updates-1336-1355/README.md). [Previous cycle: DP317-DP336](2026-12/updates-1316-1335/README.md).

## Research update: DP317 to DP336

DP317-DP336: validated private CPU/VMM metadata, established direct canonical-reader and pointer-lifetime constraints, and separated absent historical loader epoch from live clock conversion. DP325 retained scoped controls and DP328 observed one natural timer cycle on one host. DP330 rejects the unqualified native AMD construction before canonical writes. DP333 implements a one-owner immutable private bundle; DP334 and DP336 separate selected workaround consumers and lazy versus explicit refresh entry. DP335 verified exact DP334 Intel GRUB/CP627 and AMD legacy/ordinary controls. DP336 is experimental; no public AMD record, actual AMD mitigation or post-publication refresh qualification. DP311 remains active; DP325 private reference; all five P0 HOLDs remain open. [Chronology](2026-12/updates-1316-1335/README.md). [Previous cycle: DP297-DP316](2026-12/updates-1296-1315/README.md).

## Research update: DP297 to DP316

DP297-DP316: native Milan TCG UP reached SYSCTL, project PRNG/crypto/pthread, IOKit and EARLY_BOOT. DP310 observed one complete natural LAPIC timer cycle, EOI and resumed bootstrap with interrupts enabled on one development host; DP311 adopted that exact image with scoped controls. Same-image Intel commpage returned; AMD reached the original public CPU admission rejection. DP315 observed two threads interleaving construction of the same unpublished CPU record. DP316 validated a separate private post-FPU record before original interrupt enable. DP311 remains the active scoped candidate. Public AMD CPU/VMM admission, historical clock epoch, repeated and both-host timer qualification, physical/hosted execution and all five P0 HOLDs remain open. [Chronology](2026-12/updates-1296-1315/README.md). [Previous cycle: DP277-DP296](2026-12/updates-1276-1295/README.md).

## Research update: DP277 to DP296

DP277-DP296: the native Milan TCG UP path returned from lowmem and machine initialization, measured the LAPIC clock, completed original clock initialization, then reached the first bootstrap thread and THREAD_CALL. KDP exposed a public CPU admission dependency. A naturally expired LAPIC timer was pending with IF clear; no handler delivery occurred. DP296 integrates clean construction of unpublished CPU metadata with exact-image native, legacy and Intel controls. Public CPU refresh, ordinary AMD admission and timer delivery remain open, as do all five P0 HOLDs. [Chronology](2026-12/updates-1276-1295/README.md). [Previous cycle: DP257-DP276](2026-12/updates-1256-1275/README.md).

## Research update: DP257 to DP276

DP257-DP276: original OSLOG, MACH_IPC and mapping reserve initialization returned on Milan TCG UP. Native diagnostic CPU display, LAPIC, topology, VMM, FPU/XSAVE, clock configuration, MTRR and PAT boundaries were observed, with actual legacy-context rejections retained. DP276 records native and legacy PAT readback and original return, reaching lowmem entry; exact-image Intel owned PID 1 controls passed and ordinary AMD still rejects. All five P0 HOLDs remain open. [Chronology](2026-12/updates-1256-1275/README.md). [Previous cycle: DP237-DP256](2026-12/updates-1236-1255/README.md).

## Research update: DP237 to DP256

DP237-DP256: the unchanged DP225 diagnostic kernel completed original ZALLOC, VM bootstrap, PERCPU, LOCKS and CODESIGNING initialization on Milan TCG UP. A legal VM map entry free and magazine reuse exposed a wrong observer invariant, not a demonstrated kernel defect. DP256 verifies credential ownership, allocated bitmap state and sampled RO/NX page permissions, reaching OSLOG dispatch. All five P0 HOLDs remain open. [Chronology](2026-12/updates-1236-1255/README.md). [Previous cycle: DP217-DP236](2026-12/updates-1216-1235/README.md).

## Research update: DP217 to DP236

Previous cycle: [DP177-DP196](2026-12/updates-1176-1195/README.md).

Previous cycle: [DP157-DP176](2026-12/updates-1156-1175/README.md).

Previous cycle: [DP137-DP156](2026-12/updates-1136-1155/README.md).

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](2026-12/updates-1196-1215/README.md).

## Research update: DP117 to DP136

[Read the archived research update](2026-12/updates-1116-1135/README.md).

## [November 2026](2026-11/README.md)

| Topic | Report |
| --- | --- |
| Toolchain | [Build and strict executable link](2026-11/toolchain/build-and-link.md) |
| Boot | [Firmware and clock qualification](2026-11/boot/firmware-and-clock.md) |
| Memory | [Mach VM bootstrap](2026-11/memory/mach-vm.md) |
| Memory | [Typed allocator qualification](2026-11/memory/typed-allocation.md) |
| Scheduler | [Scheduler and Mach IPC bootstrap](2026-11/scheduler/bootstrap.md) |
| IOKit | [Platform and BSD initialization](2026-11/iokit/platform-and-bsd.md) |
| Crypto | [Provider qualification](2026-11/crypto/provider-qualification.md) |
| Crypto | [Diagnostic registration checkpoint](2026-11/crypto/registration-checkpoint.md) |
| Filesystem | [First root mount](2026-11/filesystem/first-root-mount.md) |
| Filesystem | [First named file read](2026-11/filesystem/first-file-read.md) |
| Toolchain | [Kernel-mode MIG generation](2026-11/toolchain/mig-kernel-mode.md) |
| IOKit | [IIG compatibility](2026-11/iokit/iig-compatibility.md) |
| Userspace | [Native PID 1 and terminal-only replay](2026-11/boot/pid1-terminal-replay.md) |
| Host integration | [Intel FKI ordinary Linux-context tests](2026-11/hosted/fki-host-services.md) |
| Host integration | [Intel CPU transition mechanisms and negative controls](2026-11/hosted/intel-transition-mechanisms.md) |
| Host integration | [Selected linked XNU code and hostcalls](2026-11/hosted/linked-xnu-and-hostcalls.md) |
| Host integration | [Representative Linux 6.x compatibility matrix](2026-11/hosted/linux-kernel-compatibility.md) |
| Host integration | [First physical Intel ring-0 execution](2026-11/hosted/physical-ring0.md) |
| Host integration | [Split FKI memory service and open-source boundary](2026-11/hosted/split-memory-service.md) |
| Host integration | [Native VM page descriptors and hosted page ownership](2026-11/hosted/vm-page-ownership.md) |
| Host integration | [Multi-session FKI ownership and corrected warning gate](2026-11/hosted/fki-smp-and-warning-regression.md) |
| Host integration | [Linux-backed aliases and concurrent mapping lifetime](2026-11/hosted/mapping-lifetime.md) |
| Host integration | [Source-backed VM objects and resident hashing](2026-11/hosted/vm-object-resident.md) |
| Host integration | [Restricted final reference and process address-space isolation](2026-11/hosted/vm-final-reference-and-address-spaces.md) |
| Host integration | [Actual FKI process mappings and reference tickets](2026-11/hosted/owned-process-memory.md) |
| Host integration | [Inactive root ownership and cancellation](2026-11/hosted/inactive-root-lifecycle.md) |
| Host integration | [Indexed VM and integrated boot metadata](2026-11/hosted/indexed-map-and-boot-metadata.md) |
| Host integration | [Hosted clock, entropy and PRNG lifecycle](2026-11/hosted/hosted-clock-entropy-runtime.md) |
| Host integration | [Hosted startup, scheduler and private IPC](2026-11/hosted/hosted-startup-scheduler-ipc.md) |
| Host integration | [Hosted task ownership and ledger research](2026-11/hosted/hosted-task-ledger.md) |
| Host integration | [Hosted task, thread and IPC resource lifecycle research](2026-11/hosted/hosted-task-thread-ipc.md) |
| Host integration | [Hosted provenance and reproduction research](2026-11/hosted/hosted-provenance-reproduction.md) |
| Project history | [Intel repository separation](2026-11/history/intel-repository-separation.md) |
| Project history | [Public progress update: native Darwin PID 1](2026-11/history/public-progress-update-01.md) |
| Host integration | [Cross-host OSFMK reproduction and AMD KVM qualification](2026-11/hosted/osfmk-cross-host-reproduction.md) |
| Machine layer | [Full executable reproduction and early AMD machine-layer research](2026-11/hosted/amd-machine-layer.md) |
| Machine layer | [Topology, Darwin ABI, extended-state metadata and build reproducibility](2026-11/hosted/topology-state-and-reproducibility.md) |
| Machine layer | [Vendor-aware machine-layer contracts and early runtime validation](2026-11/hosted/amd-machine-layer-followup.md) |
| Hardware qualification | [Native AMD KVM component replay and SRSO qualification](2026-11/hosted/native-amd-kvm.md) |
| Machine layer | [AMD standalone startup (CP498-555)](2026-11/hosted/amd-startup-498-555.md) |
| Machine layer | [Machine lifecycle and image reproduction (CP556-598)](2026-11/hosted/amd-machine-lifecycle-556-598.md) |
| Machine layer | [Commpage and provenance (CP599-612)](2026-11/hosted/commpage-reproduction-599-612.md) |
| Project history | [Engineering history and evidence audit through CP612](2026-11/history/engineering-history-through-612.md) |
| Development tooling | [AI tooling interruption and support escalation](2026-11/history/ai-assisted-tooling-incident-2026-11-26.md) |
| Cross-cutting | [Failed approaches and lessons](2026-11/lessons-learned.md) |

See also the [selected evidence manifest](2026-11/evidence-manifest.md).

Reports are selected thematic summaries. Complete reproduction bundles and individual checkpoint coverage remain under preparation.

The [public metadata validator regression](../tests/hosted/monterey/mach-header-validator/README.md) is independently runnable. Reports remain scoped to their original evidence; individual chapters and historical results have not all been independently replayed.

These records support the [XNU for the PC philosophy](../docs/project-philosophy.md). Historical Intel-specific results retain their original scope.


[CP976-995 research update](2026-11/updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](2026-11/updates-996-1015/README.md). [Latency charts and data](2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](2026-11/updates-1016-1035/README.md).

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](2026-11/updates-1036-1055/README.md).

## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](2026-11/updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](2026-11/updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](2026-11/updates-1096-1115/README.md).

---

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>

<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>
