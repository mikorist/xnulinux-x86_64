# Research monograph

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, and retain the shared module layout for the two development paths. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[December 10 shared Monterey build report](../2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

December 10, 2026: the shared Monterey candidate completes an incremental XNU build with 1,118 linked objects and no undefined symbols. Both unsigned modules build and pass strict MODPOST against the actual Liquorix 7.3.5-2 target. The changed kernel reaches the owned Darwin PID 1 in standalone Broadwell-v2 TCG. No module was loaded. Hosted execution, physical Intel/AMD operation, original launchd, clean-source reconstruction and distribution remain unqualified.

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../2026-12/dp361-interim/README.md).

**Adapt XNU to the PC, not the PC to the Mac.**

We started with a question: what would it take to make XNU run on a PC without asking the PC to pretend to be a Mac? The first answers came from a compiler, a linker, and a long list of things that did not work. This is the story of following those failures down to their causes, one experiment at a time.

The point is not to collect green check marks. It is to understand the kernel well enough to change only what needs changing, to keep the software free, and to leave evidence that somebody else can check. A successful link is not a boot, and a boot is not a desktop. We will make those distinctions even when they spoil a perfectly good headline.

The maintainer uses paid Pro-level services from OpenAI (ChatGPT/GPT), Anthropic (Claude), and xAI (Grok). GPT and Claude contribute to assigned engineering and review; Grok is consulted occasionally for independent comparative analysis. The chapter records distinguish the actual participants from the general workflow.

The chapters follow the original journal appearance order, including nonsequential section numbers. Later corrections are marked as such. For the current state of the project rather than this historical narrative, use the [research journal](../README.md) and [qualification matrix](../../docs/qualification-matrix.md).

## Volume I: Recovering the Intel build chain

Before a kernel can run, somebody has to build it. This volume starts with cctools and the original assembly offsets, works through missing Mach and BSD providers, and ends where the C++ and generated interfaces become the next real obstacle.

| Chapter | Source checkpoint | Report |
| --- | ---: | --- |
| 0001 | 23 | [Restoring cctools and assembling the first Intel units](0001-cctools-and-assembly.md) |
| 0002 | 24 | [OSFMK C coverage and the 316/319-input links](0002-osfmk-and-mig.md) |
| 0003 | 25 | [Current-root provider expansion to 794 inputs](0003-root-provider-expansion.md) |
| 0004 | 21 | [The public fork and source-version decision](0004-fork-and-source-pins.md) |
| 0005 | 26 | [Current-root genassym and the 812-input link](0005-current-root-assembly.md) |
| 0006 | 27 | [Rejecting an unproven hibernation provider](0006-hibernate-provider-rejected.md) |
| 0007 | 28 | [Correcting MIG exports and linking 813 inputs](0007-mig-exports-and-hibernate.md) |
| 0008 | 29 | [Historical planning estimate at the 813-input boundary](0008-historical-planning.md) |
| 0009 | 30 | [Component inventory and the 969-symbol audit](0009-component-and-symbol-audit.md) |
| 0010 | 31 | [Reconstructing missing component recipes: 841 inputs](0010-missing-c-batch.md) |
| 0011 | 32 | [BSD syscall generation and the 845-input link](0011-bsd-syscall-generation.md) |
| 0012 | 33 | [Exact-recipe C recheck: 852 inputs](0012-exact-recipe-recheck.md) |
| 0013 | 34 | [Completing configured C and assembly coverage](0013-c-compatibility-track.md) |
| 0014 | 35 | [First complete C++ target audit](0014-cxx-first-pass.md) |

## Volume II: DriverKit generation and C++ provider compatibility

The compiler is now asking harder questions. A generator from a different XNU era can produce plausible C++ that is wrong for Monterey. This volume follows the work from parser setup through message layout, port direction, dispatch and the cross-translation-unit ABI.

| Chapter | Source checkpoint | Report |
| --- | ---: | --- |
| 0015 | 36 | [Recovering the IIG parser environment](0015-iig-parser-environment.md) |
| 0016 | 37 | [Ordinary Monterey RPC adaptation and typed-allocation probes](0016-monterey-rpc-kalloc.md) |
| 0017 | 38 | [Annotated Mach port direction and measured wire layout](0017-port-direction-and-layout.md) |
| 0018 | 39 | [Alignment-safe wire parsing and the first generated implementation](0018-alignment-safe-wire.md) |
| 0019 | 40 | [IOEventLink and IOWorkGroup port families](0019-eventlink-workgroup.md) |
| 0020 | 41 | [One-way action dispatch and inheritance](0020-action-inheritance.md) |
| 0021 | 42 | [Local CheckForWork and InterruptOccurred reply reuse](0021-reply-reuse.md) |
| 0022 | 43 | [Service and state notification families](0022-notification-families.md) |
| 0023 | 44 | [Memory map and buffer descriptor wire families](0023-memory-wire-families.md) |
| 0024 | 45 | [Fixed-array contracts in memory descriptor and DMA methods](0024-memory-dma-arrays.md) |
| 0025 | 46 | [IOUserClient range and asynchronous completion boundaries](0025-userclient-ranges.md) |
| 0026 | 47 | [IOService generated dispatch](0026-ioservice-wire.md) |
| 0027 | 48 | [OSObject base dispatch and qualified vtable calls](0027-osobject-base-wire.md) |
| 0028 | 49 | [Completing the generated IOUserServer unit](0028-userserver-generator.md) |
| 0029 | 50 | [First handwritten IOKit provider repairs](0029-handwritten-format-repairs.md) |
| 0030 | 51 | [Cross-translation-unit vtable consistency](0030-cross-tu-vtable-audit.md) |

## Volume III: Handwritten providers and the first strict executable

The remaining work moves from generated interfaces to handwritten code, callbacks, startup records and final-build machinery. The payoff is a strict executable link with no undefined names. It is a milestone, not the end of the boot story.

| Chapter | Source checkpoint | Report |
| --- | ---: | --- |
| 0031 | 52 | [Independent architecture version targets](0031-architecture-version-decision.md) |
| 0032 | 53 | [Darwin knote layout and five handwritten providers](0032-knote-and-handwritten-probes.md) |
| 0033 | 54 | [Polled I/O and command-gate callback storage](0033-polled-and-commandgate.md) |
| 0034 | 55 | [Typed startup and member callback adapters](0034-typed-startup-and-members.md) |
| 0035 | 56 | [Typed startup, timer storage and filter block lifecycle](0035-startup-timer-and-filter.md) |
| 0036 | 57 | [Statistics startup and NVRAM serializer evidence](0036-statistics-and-nvram.md) |
| 0037 | 58 | [Interrupt event-source and power queue callback contracts](0037-interrupt-and-power-queue.md) |
| 0038 | 59 | [Thread-start and workloop continuation contracts](0038-thread-and-workloop.md) |
| 0039 | 60 | [IOService and controller conditional integration gates](0039-service-controller-gates.md) |
| 0040 | 61 | [Hibernate diagnostics and power-management adapters](0040-hibernate-and-power-management.md) |
| 0041 | 62 | [Complete component coverage and conditional integration](0041-complete-component-coverage.md) |
| 0042 | 63 | [First complete 984-input diagnostic relocatable link](0042-diagnostic-link-984.md) |
| 0043 | 64 | [Original final-build providers and the 988-input link](0043-final-build-providers-988.md) |
| 0044 | 65 | [Correct kernel-mode MIG generation](0044-kernel-mode-mig.md) |
| 0045 | 66 | [Bootstrap lifecycle and original KLD routing](0045-bootstrap-and-kld.md) |
| 0046 | 67 | [External Firehose and historical profiling providers](0046-firehose-and-historical-pgo.md) |
| 0047 | 68 | [First strict Intel XNU executable link](0047-first-strict-executable.md) |

Current coverage (DP356 / CP1355): 47 public individual historical accounts through R0047 (CP68), verified against their original journal records. The indexed source journal contains 1,334 records through CP1355. The next public individual chapter is R0048 (CP69). These counts are not equivalent to independently reproduced experiments or completed individual publication-ledger records (currently zero). The [engineering history](../2026-11/history/engineering-history-through-612.md) and thematic reports cover later milestones without pretending to be individual-record monograph coverage.

Historical inventory snapshots remain valid for their stated boundaries: 659 records at CP680, 734 at CP755, 874 at CP895 and 975 at CP996. Journal order is original appearance order, not a renumbered sequence. Chronological cycle reports are separate from individually authored chapters; the current published chronology is [DP337-DP356](../2026-12/updates-1336-1355/README.md).

The original experiment records and evidence remain in the research archive. These historical accounts do not constitute a complete public reproduction bundle. Historical commands, results and hashes require independent review. No new runtime tests were performed for this series.

The [CP643-755 chronology](../2026-11/updates-643-755/README.md) is a separate scoped research account, not additional monograph chapters or complete individual reproduction bundles.

## Later research: chronological cycle notes

The numbered chapters above are the book. The dated summaries below point to later work while its individual accounts are still being written. They are not additional chapters.

<a id="research-update-dp137-to-dp156"></a>

<a id="research-update-dp157-to-dp176"></a>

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

Previous cycle: [DP177-DP196](../2026-12/updates-1176-1195/README.md).

Previous cycle: [DP157-DP176](../2026-12/updates-1156-1175/README.md).

Previous cycle: [DP137-DP156](../2026-12/updates-1136-1155/README.md).

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](../2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](../2026-12/updates-1196-1215/README.md).

## Research update: DP117 to DP136

[Read the archived research update](../2026-12/updates-1116-1135/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](../2026-11/updates-996-1015/README.md). [Latency charts and data](../2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](../2026-11/updates-1016-1035/README.md).

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](../2026-11/updates-1036-1055/README.md).




## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](../2026-11/updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](../2026-11/updates-1076-1095/README.md).

This is a reviewed chronological cycle synopsis, not a new individually expanded monograph chapter. The historical chapter count and individual-record coverage remain unchanged.

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](../2026-11/updates-1096-1115/README.md).

## DP361: memory ownership and the way back

The 308 MiB allocation and cooperative Linux CPU-context tests passed within their diagnostic scopes; the large-CMA long-term pin did not return. Native XNU entry remains unresolved. The dated report preserves the distinction between an inactive table walk and a real address-space transition. [Results 11-20](../2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-memory-context.md).

This is a reviewed research update, not a newly expanded numbered monograph chapter.

## DP361: the address is not the kernel

The non-CMA diagnostic resolves the scoped pin problem without weakening Linux restrictions. Active RO/NX mappings and offline relocation expose a native address assumption that is not a relocation. The separate XNU address service links into a full candidate and reaches native VM initialization, but PID 1 and hosted entry remain open. The external execmem modpost rejection and IBT compile correction define the next boundary. [Results 21-30](../2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-address-entry.md).

This is a reviewed research update, not a newly expanded numbered monograph chapter.

## DP361: Linux owns the machine

The dedicated Linux image boots to its own PID 1 on both TCG CPU models. The lease, synchronous callback and drain experiments use the original control kernel; the new provider objects compile together but XNU has not entered them. A missing TSC guarantee is now an observed predicate, and a logical nanosecond clock is a separate candidate, not a native TSC substitute. The fixed execmem probe is a compile result. [Results 31-40](../2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-linux-owns-machine.md).

This is a reviewed research update, not a newly expanded numbered monograph chapter.

## DP361: Stop before you free

The dedicated Linux image now tests one private executable allocation without calling it. Offline Mach-O and ELF text agree for three functions; runtime unwind ownership is still missing. On the control kernel, service cancellation, actual execution drain, file references and asynchronous callbacks establish small pieces of the shutdown contract. The network test also found that an unrelated IPv6 frame can confuse absolute packet counts. [Results 41-50](../2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-stop-before-free.md).

This is a reviewed research update, not a new numbered chapter.

## DP361: Code and ownership

A useful distinction emerged once the first original Monterey routines ran through the Linux adapter. The ELF carrier has a real Linux text owner. A separate Mach-O allocation does not acquire that owner by containing identical bytes. A real NMI inside the carrier tested the native unwind path. Later, the dedicated Linux image admitted a private M1 call while refusing production FKI clock admission; the separate Mach-O test mapped bytes but executed none of them. [Results 51-60](../2026-12/dp361-interim/reports/2026-12-05-xnu-fusion-code-and-ownership.md).

This is a reviewed research update, not a new numbered chapter.

## DP361: Toward bootstrap

A working foreign function does not imply a working foreign kernel. The separate Mach-O map now has scoped execution and real NMI unwind evidence. The next image links original clock, startup and master CPU initialization; its new loader binding is still open. On x86, Linux must keep GS and the exception context. The XNU boot CPU precedes the first XNU thread, just as in Monterey. [December 6 development snapshot](../2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-toward-bootstrap.md).

This is an editorial research update, not a new numbered chapter.

## DP361: Building the kernel

The separate Mach-O mapping experiments led to a real Linux logical memory provider, then a coherent hosted XNU link. The byte-exact offline relocation was necessary, but it did not make the image executable. The linked DATA_CONST segment exposed the original late lockdown contract; the compiler exposed a missing return-thunk attribute in generated functions. Both cases are reminders to read the actual code and binary, not merely the flags or the names of sections. The patched compiler passes scoped real C++ regressions; the new kernel has not run. [Results 61-70](../2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-building-the-kernel.md).

This is a reviewed research update, not a new numbered chapter.

## DP361: The bootstrap boundary (December 6, historical snapshot)

At that reporting boundary, DP361 results 71-80: coherent hosted Monterey relinks with corrected compiler-generated returns, native-only code isolated, hosted logging and DF-preserving memory routines, exact-image NX loader metadata, and scoped foreign ORC and startup target analysis. The actual 2,724-record startup table sorts correctly in isolated userspace. The new kernel has not executed; RX admission, complete call/data ownership, panic recovery and live unwind remain open. Linux image 7 and the production clock HOLD are unchanged. BaseSystem First is the next graphical Darwin target after hosted kernel prerequisites. We intend to boot version-matched Monterey Recovery before the full desktop. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified. [Results 71-80](../2026-12/dp361-interim/reports/2026-12-06-xnu-fusion-the-bootstrap-boundary.md).

This is a reviewed research update, not a new numbered chapter.

## DP361: The first bootstrap return

[Read the thematic monograph entry](dp361-the-first-bootstrap-return.md). The historical numbered chapters retain their original order.

## DP361: Shared Monterey Module Integration

[Read the thematic monograph entry](dp361-shared-monterey-module-integration.md). The numbered chapter sequence is unchanged.

### December 10, 2026: The first complete shared Monterey build

[Read the engineering narrative](dp361-first-complete-shared-monterey-build.md) and its [technical report](../2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md). This thematic account preserves the numbered chapter sequence and does not claim a hosted boot.

[Back to research journal](../README.md)

---

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>

<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>
