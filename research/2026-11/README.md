# November 2026 research index

Reports cover the recorded November 2026 research; their scope and limits are stated in each report. The [monograph](../monograph/README.md) preserves original journal order. The current 1,334-record inventory (DP356 / CP1355) and 47 public individual accounts through CP68 are separate from the [current chronological cycle](../2026-12/updates-1336-1355/README.md).

<a id="research-update-dp117-to-dp136"></a>

<a id="research-update-dp177-to-dp196"></a>

<a id="research-update-dp197-to-dp216"></a>

## Research update: DP337 to DP356

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open. [Chronology](../2026-12/updates-1336-1355/README.md). [Previous cycle: DP317-DP336](../2026-12/updates-1316-1335/README.md).

## Research update: DP317 to DP336

DP317-DP336: validated private CPU/VMM metadata, established direct canonical-reader and pointer-lifetime constraints, and separated absent historical loader epoch from live clock conversion. DP325 retained scoped controls and DP328 observed one natural timer cycle on one host. DP330 rejects the unqualified native AMD construction before canonical writes. DP333 implements a one-owner immutable private bundle; DP334 and DP336 separate selected workaround consumers and lazy versus explicit refresh entry. DP335 verified exact DP334 Intel GRUB/CP627 and AMD legacy/ordinary controls. DP336 is experimental; no public AMD record, actual AMD mitigation or post-publication refresh qualification. DP311 remains active; DP325 private reference; all five P0 HOLDs remain open. [Chronology](../2026-12/updates-1316-1335/README.md). [Previous cycle: DP297-DP316](../2026-12/updates-1296-1315/README.md).

## Research update: DP297 to DP316

DP297-DP316: native Milan TCG UP reached SYSCTL, project PRNG/crypto/pthread, IOKit and EARLY_BOOT. DP310 observed one complete natural LAPIC timer cycle, EOI and resumed bootstrap with interrupts enabled on one development host; DP311 adopted that exact image with scoped controls. Same-image Intel commpage returned; AMD reached the original public CPU admission rejection. DP315 observed two threads interleaving construction of the same unpublished CPU record. DP316 validated a separate private post-FPU record before original interrupt enable. DP311 remains the active scoped candidate. Public AMD CPU/VMM admission, historical clock epoch, repeated and both-host timer qualification, physical/hosted execution and all five P0 HOLDs remain open. [Chronology](../2026-12/updates-1296-1315/README.md). [Previous cycle: DP277-DP296](../2026-12/updates-1276-1295/README.md).

## Research update: DP277 to DP296

DP277-DP296: the native Milan TCG UP path returned from lowmem and machine initialization, measured the LAPIC clock, completed original clock initialization, then reached the first bootstrap thread and THREAD_CALL. KDP exposed a public CPU admission dependency. A naturally expired LAPIC timer was pending with IF clear; no handler delivery occurred. DP296 integrates clean construction of unpublished CPU metadata with exact-image native, legacy and Intel controls. Public CPU refresh, ordinary AMD admission and timer delivery remain open, as do all five P0 HOLDs. [Chronology](../2026-12/updates-1276-1295/README.md). [Previous cycle: DP257-DP276](../2026-12/updates-1256-1275/README.md).

## Research update: DP257 to DP276

DP257-DP276: original OSLOG, MACH_IPC and mapping reserve initialization returned on Milan TCG UP. Native diagnostic CPU display, LAPIC, topology, VMM, FPU/XSAVE, clock configuration, MTRR and PAT boundaries were observed, with actual legacy-context rejections retained. DP276 records native and legacy PAT readback and original return, reaching lowmem entry; exact-image Intel owned PID 1 controls passed and ordinary AMD still rejects. All five P0 HOLDs remain open. [Chronology](../2026-12/updates-1256-1275/README.md). [Previous cycle: DP237-DP256](../2026-12/updates-1236-1255/README.md).

## Research update: DP237 to DP256

DP237-DP256: the unchanged DP225 diagnostic kernel completed original ZALLOC, VM bootstrap, PERCPU, LOCKS and CODESIGNING initialization on Milan TCG UP. A legal VM map entry free and magazine reuse exposed a wrong observer invariant, not a demonstrated kernel defect. DP256 verifies credential ownership, allocated bitmap state and sampled RO/NX page permissions, reaching OSLOG dispatch. All five P0 HOLDs remain open. [Chronology](../2026-12/updates-1236-1255/README.md). [Previous cycle: DP217-DP236](../2026-12/updates-1216-1235/README.md).

## Research update: DP217 to DP236

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](../2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](../2026-12/updates-1196-1215/README.md).

| Report | Topic |
| --- | --- |
| [Standalone firmware and clock qualification](boot/firmware-and-clock.md) | boot |
| [Standalone PID 1 and independent terminal-only replay](boot/pid1-terminal-replay.md) | boot |
| [Open-source PRNG and cryptographic provider research](crypto/provider-qualification.md) | crypto |
| [Diagnostic crypto registration checkpoint](crypto/registration-checkpoint.md) | crypto |
| [Selected evidence manifest](evidence-manifest.md) | General |
| [First named file read through XNU VFS](filesystem/first-file-read.md) | filesystem |
| [First successful standalone XNU root filesystem mount on x86_64](filesystem/first-root-mount.md) | filesystem |
| [Intel FKI ordinary Linux-context qualification](hosted/fki-host-services.md) | hosted |
| [IIG and Monterey IORPC compatibility](iokit/iig-compatibility.md) | iokit |
| [IOKit initialization and the path to BSD](iokit/platform-and-bsd.md) | iokit |
| [Failed approaches and diagnostic lessons](lessons-learned.md) | General |
| [Mach virtual memory bootstrap](memory/mach-vm.md) | memory |
| [Standalone typed allocator qualification](memory/typed-allocation.md) | memory |
| [Scheduler and Mach IPC bootstrap](scheduler/bootstrap.md) | scheduler |
| [From Intel assembly to a strict XNU executable](toolchain/build-and-link.md) | toolchain |
| [Kernel-mode MIG generation](toolchain/mig-kernel-mode.md) | toolchain |
| [Public progress update: native Darwin PID 1](history/public-progress-update-01.md) | history |
| [Intel CPU transition mechanisms and negative controls](hosted/intel-transition-mechanisms.md) | hosted |
| [Selected linked XNU code and hostcalls](hosted/linked-xnu-and-hostcalls.md) | hosted |
| [Representative Linux 6.x compatibility matrix](hosted/linux-kernel-compatibility.md) | hosted |
| [First physical Intel ring-0 execution](hosted/physical-ring0.md) | hosted |
| [Split FKI memory service and open-source boundary](hosted/split-memory-service.md) | hosted |
| [Native VM page descriptors and hosted page ownership](hosted/vm-page-ownership.md) | hosted |
| [Multi-session FKI ownership and corrected warning gate](hosted/fki-smp-and-warning-regression.md) | hosted |
| [Linux-backed aliases and concurrent mapping lifetime](hosted/mapping-lifetime.md) | hosted |
| [Source-backed VM objects and resident hashing](hosted/vm-object-resident.md) | hosted |
| [Restricted final reference and process address-space isolation](hosted/vm-final-reference-and-address-spaces.md) | hosted |
| [Actual FKI process mappings and reference tickets](hosted/owned-process-memory.md) | hosted |
| [Inactive root ownership and cancellation](hosted/inactive-root-lifecycle.md) | hosted |
| [Indexed VM and integrated boot metadata](hosted/indexed-map-and-boot-metadata.md) | hosted |
| [Hosted clock, entropy and PRNG lifecycle](hosted/hosted-clock-entropy-runtime.md) | hosted |
| [Hosted startup, scheduler and private IPC](hosted/hosted-startup-scheduler-ipc.md) | hosted |
| [Intel repository separation](history/intel-repository-separation.md) | history |
| [Hosted component integration and canonical Git replay](hosted/hosted-bootstrap-replay.md) | hosted |
| [Hosted task ownership and ledger research](hosted/hosted-task-ledger.md) | hosted |
| [Hosted task, thread and IPC resource lifecycle research](hosted/hosted-task-thread-ipc.md) | hosted |
| [Hosted provenance and reproduction research](hosted/hosted-provenance-reproduction.md) | hosted |
| [Parallel Intel and Ryzen development: checkpoints 398-417](hosted/parallel-intel-ryzen.md) | hosted |
| [Cross-host OSFMK reproduction and AMD KVM component qualification](hosted/osfmk-cross-host-reproduction.md) | hosted |
| [Full executable reproduction and early AMD machine-layer research](hosted/amd-machine-layer.md) | machine layer |
| [Topology, Darwin ABI, extended-state metadata and build reproducibility](hosted/topology-state-and-reproducibility.md) | machine layer |
| [Vendor-aware machine-layer contracts and early runtime validation](hosted/amd-machine-layer-followup.md) | machine layer |
| [Native AMD KVM component replay and SRSO qualification](hosted/native-amd-kvm.md) | Hardware qualification |
| [AMD standalone startup: early CPU state to machine initialization (CP498-555)](hosted/amd-startup-498-555.md) | machine layer |
| [Reproducible image and AMD machine lifecycle (CP556-598)](hosted/amd-machine-lifecycle-556-598.md) | machine layer |
| [Commpage initialization, regressions and build provenance (CP599-612)](hosted/commpage-reproduction-599-612.md) | machine layer |
| [Engineering history and evidence audit through CP612](history/engineering-history-through-612.md) | history |
| [AI-assisted tooling interruption and support escalation](history/ai-assisted-tooling-incident-2026-11-26.md) | development tooling |

## Chronological development log

- [CP613-620: all recorded outcomes](checkpoint-613-620.md)
- [CP621: observer-free standalone smoke (HOLD)](checkpoint-621.md)
- [CP622: ordinary serial console and AMD admission rejection (HOLD)](checkpoint-622.md)
- [CP623: serial-only observation and silent PID 1 fixture (HOLD)](checkpoint-623.md)
- [CP624: separate PID 1 console fixture (build PASS, runtime HOLD)](checkpoint-624.md)
- [CP625: ordinary root mount and init load attempt (scoped PASS, PID 1 HOLD)](checkpoint-625.md)
- [CP626: ordinary Intel-model PID 1 completion (scoped PASS)](checkpoint-626.md)
- [CP627: cross-host ordinary Intel-model PID 1 completion (scoped PASS)](checkpoint-627.md)
- [CP628: Monterey/Tahoe source comparison (source-only PASS)](checkpoint-628.md)
- [CP629: Monterey descriptor (offline PASS)](checkpoint-629.md)
- [CP630: utility source regeneration and exact relink (scoped PASS)](checkpoint-630.md)
- [CP631: Tahoe source and build-input inventory (source-only PASS)](checkpoint-631.md)
- [CP632: Tahoe dependency references (tag PASS, release mapping HOLD)](checkpoint-632.md)
- [CP633: public structural validator replay (GCC PASS, Intel Clang dependency HOLD)](checkpoint-633.md)
- [CP634: physical host Clang runtime repair (host PASS, MCP HOLD)](checkpoint-634.md)
- [CP635: public Python verifier replay (synthetic PASS)](checkpoint-635.md)
- [CP636: reproducible source package (source PASS, attribution HOLD)](checkpoint-636.md)
- [CP637: first research distribution readiness assessment (release HOLD)](checkpoint-637.md)
- [CP638: portable source staging and Python source lineage (release HOLD)](checkpoint-638.md)
- [CP639: additional Monterey source regeneration and exact relink](checkpoint-639.md)
- [CP640: Tahoe utility dependency comparison (source-only PASS)](checkpoint-640.md)
- [CP641: ARM post-kernel platform reuse audit](checkpoint-641.md)

- [CP642: synthetic framebuffer conversion replay](checkpoint-642.md)

- [CP643-755: chronological research update (113 outcomes)](updates-643-755/README.md)

[CP756-775 chronological research update](updates-756-775/README.md).

[CP776-795 chronological research update](updates-776-795/README.md).

[CP796-815 chronological research update](updates-796-815/README.md).

[CP816-835 chronological research update](updates-816-835/README.md).

[CP836-855 chronological research update](updates-836-855/README.md).

[CP856-875 chronological research update](updates-856-875/README.md).

[CP876-895 chronological research update](updates-876-895/README.md).

[CP896-915 chronological research update](updates-896-915/README.md).

[CP916-935 chronological research update](updates-916-935/README.md).

[CP936-955 chronological research update](updates-936-955/README.md).

[CP956-975 chronological research update](updates-956-975/README.md).

[CP976-995 research update](updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](updates-996-1015/README.md). [Latency charts and data](updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](updates-1016-1035/README.md).

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](updates-1036-1055/README.md).


## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](updates-1096-1115/README.md).
