# Qualification matrix

## XNULINUX development paths

XNULINUX is an independent x86_64 XNU and Darwin project following AFK-surf. It explores two development paths: XNULINUX Hosted targets XNU through FKI on an existing Linux installation; XNU Fusion is a possible dedicated system combining Liquorix Linux, FKI and XNU. Both use Linux-owned hardware and drivers, a separate XNU payload and a version-matched Darwin user environment. Neither a complete hosted desktop nor an installable Fusion release has been qualified.

[December 10 shared Monterey build report](../research/2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

The active Hosted target is an ordinary Monterey system disk, original launchd and a normal Darwin user environment. Monterey Recovery remains an optional diagnostic input, not a required milestone. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified.

December 10, 2026: the shared Monterey candidate completes an incremental XNU build with 1,118 linked objects and no undefined symbols. Both unsigned modules build and pass strict MODPOST against the actual Liquorix 7.3.5-2 target. The changed kernel reaches the owned Darwin PID 1 in standalone Broadwell-v2 TCG. No module was loaded. Hosted execution, physical Intel/AMD operation, original launchd, clean-source reconstruction and distribution remain unqualified.

Hosted and XNU Fusion are developed in parallel from one Monterey implementation. Hosted uses an existing Linux installation; Fusion adds standard GNU GRUB, dedicated Liquorix and Recovery/installation provisioning. The intended shared module layout is fki.ko and xnu.ko. Hosted component validation comes first where practical, but Fusion development does not wait for a finished Hosted system.

> **Project architecture:** XNULINUX follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. XNULINUX Hosted targets an existing Linux installation; XNU Fusion is a possible dedicated GNU GRUB package with Linux, FKI and XNU. Both share the XNU core and host-service architecture. Earlier XNU-only QEMU boots remain diagnostic evidence, not an installation route or required runtime layer. Full hosted execution and distribution remain unqualified; component licensing and distribution rights require review. See the [product plan](architecture.md#product-plan-hosted-first-dedicated-grub-boot-next).

## December 10 candidate build scope

| Area | Recorded status | Remaining qualification |
| --- | --- | --- |
| Shared Monterey XNU build | PASS_SCOPED: 183 affected/new units, 1,118 linked inputs, zero undefined symbols | Independent clean-source reconstruction, optional configurations, full symbolset tool qualification |
| Standalone regression of the changed image | PASS_SCOPED: Broadwell-v2 TCG UP, owned Darwin PID 1, observed SMEP/SMAP enabled | No direct live hook readback, no new AMD regression, no physical or hosted boot |
| Actual Hosted module build | PASS_SCOPED: both modules built against Liquorix 7.3.5-2; 156 and 51 imports resolved | Unsigned modules, four retained FKI objtool warnings, provider and protection review, runtime and Fusion qualification |
| Sustained hosted Darwin, original launchd, desktop and distribution | HOLD | Separate runtime, resource ownership, lifecycle, physical and license evidence |

The retained DP361 reference is not replaced by this candidate. No HOLD is closed. [Full build evidence](../research/2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../research/2026-12/dp361-interim/README.md).

Snapshot: open DP361, 2026-12-05; closed checkpoint CP1359. Last closed regular integration review: CP497. Historical component results retain their original scope. Results apply to the stated scope only. Parallel Intel/Ryzen development is active.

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

| Area | Recorded status | Remaining qualification |
| --- | --- | --- |
| Canonical backing and timer (DP353-DP356) | Both development hosts, Milan TCG UP; 78/86 explicit host/model combinations completed at least once | Public CPU/VMM publication, stable calibration, physical/SMP/hosted and applied mitigation remain open |
| Private metadata ownership and scoped consumers (DP317-DP336) | DP325 private reference; DP328 one natural timer return on one host; DP335 exact DP334 controls; DP336 experimental | Public admission, synchronized refresh, actual AMD mitigation, both-host timer, physical/hosted and source clearance open |
| Original startup through natural timer return (DP297-DP316) | Scoped single Milan TCG UP timer cycle on one host; DP311 exact-image controls; Intel commpage return; DP316 private record reference only | Both-host timer HOLD, public CPU/VMM admission, epoch, physical/hosted and source clearance remain open |
| Original lowmem through THREAD_CALL and CPU construction (DP277-DP296) | Scoped Milan TCG UP; pending LAPIC IRQ, no delivery; native/legacy and Intel exact-image controls | Public CPU refresh, ordinary AMD admission, actual timer delivery, physical/hosted and source clearance HOLD |
| Original OSLOG through PAT (DP257-DP276) | Scoped Milan TCG UP; native/legacy PAT return; exact-image Intel owned PID 1 controls | Effective memory, actual SMP, AMD timer/admission, physical/hosted and source clearance HOLD |
| Original ZALLOC through CODESIGNING (DP237-DP256) | Scoped Milan TCG UP; [chronology](../research/2026-12/updates-1236-1255/README.md) | OSLOG, ordinary AMD admission, physical/hosted qualification and source clearance HOLD |
| Native VM bootstrap and pmap_init return (DP217-DP236) | Scoped Milan TCG UP; exact DP225 Intel-model controls; [chronology](../research/2026-12/updates-1216-1235/README.md) | Full AMD admission, timer delivery, physical/hosted execution and source clearance HOLD |
| Native VM allocation and frame release (DP197-DP216) | Scoped standalone observations and Intel controls; [chronology](../research/2026-12/updates-1196-1215/README.md) | Full AMD admission, physical/hosted execution and source clearance remain HOLD |
| Strict executable link | Confirmed | Clean public reproduction |
| Legacy clock | Standalone confirmed | Hardware and hosted timers |
| UEFI | Firmware probe only | XNU handoff and execution |
| Mach VM | Standalone bootstrap confirmed | Hosted memory, SMP |
| Scheduler | UP round trip confirmed | SMP and hosted execution |
| Mach IPC | Startup confirmed | User message exchange |
| IOKit | Core initialization confirmed | Complete live transport/drivers |
| PRNG | Diagnostic registration | Entropy and reseed qualification |
| Crypto | Diagnostic 40-slot registration | Full production security/ABI review |
| pthread | Static initialization | User synchronization ABI |
| HFS+ | Restricted read-only fixture mount/read, tested negative paths | General media, writable HFS and journal support |
| PID 1 / ring 3 | CP602: six strict Broadwell TCG UP standalone passes, owned signed Darwin test program | General userspace including launchd, full boot stability, hosted replay |
| FKI ordinary Linux services | Guest runtime and physical bounded CPL0 adapter confirmed | Cross-context integration |
| Original linked XNU PE instructions | Selected Mach-O bytes executed in Linux userspace on physical Intel | Privileged original Mach-O entry |
| Original XNU PE source components | Recompiled ELF subset executed in physical CPL0 | Complete XNU machine layer, pmap and scheduler |
| Intel transition mechanisms | Freestanding protected mapping and cooperative Linux tests | Full Linux-to-XNU world switch and exceptional paths |
| Linux host versions | Historical representative 6.0–6.19 suites; two-kernel private Git replay through 337 and component regression through 357 | Full hosted runtime, additional configurations and physical coverage |
| Split FKI memory service | Isolated guest and physical pair; bounded allocation/copy/cleanup | Fault injection and complete VM integration |
| XNU page ownership and primitives | Restricted original source and hosted zero/copy adapters pass physical CPL0 | Full native pmap and vm_page_copy semantics |
| FKI multi-session and alias lifetime | Physical four-CPU race tests and corrected warning gate | Independent XNU mappings, hardware TLB and fault injection |
| VM objects and resident hash | Restricted original source subsets pass physical CPL0 | General pager, ledger, native locks and concurrent kernel lookup |
| Empty-object final reference | Physical metadata allocation/free and selected original transitions | General deallocation/reaper and concurrent kernel references |
| Native object tickets/process isolation | Native userspace fixture and real FKI-backed process mappings in Linux guests | Production authorization, arbitrary mapping lifetime and independent XNU root |
| Inactive root and map ownership | Opaque hierarchy, source-backed reference and indexed map gates | Active hardware translations and complete native pmap |
| Boot metadata and PE | Actual linked header, original accessors, boot layout/seed on two kernels | Real native firmware/CPU boot handoff |
| Hosted clock/entropy | Negotiated live services, private PRNG and reload lifecycle | Native registration and production qualification |
| Startup and CPU/thread | Exact-layout records, private scalar/counter callbacks, stack geometry, zone record count and BSD argument data; four phase-1 records unbound | Native phase completion, task creation |
| Scheduler and timers | Original queue operations, joined cooperative workers, private runtime and transactional result tests | Native context switching, dispatch, IRQ integration |
| Hosted private IPC (earlier baseline) | Private shared metadata owner, 63-name capacity, unchanged exhaustion output, stale name rejection and drain | Real Mach ports, task adapter and native messaging |
| Hosted private task and ledger | Two-kernel component qualification through 357: reference-owned tasks, exclusive IPC metadata binding, ledger template and schema, constructor rollback | Native task, real IPC ports, active pmap and native scheduler remain open |
| Hosted private task/thread/IPC resources | Checkpoint 377: typed Linux caches, private reference and rollback checks, IPC geometry and metadata lifetime; two-kernel private Git replay | Native zones, task/thread creation, active pmap, real Mach IPC and dispatch remain open |
| Reference build reproduction | Checkpoint 397: 496-input isolated closure, 15 byte-identical Mach-O objects; 258/174-input dual-kernel private replay | Full source/toolchain rebuild, redistribution review and native execution remain open |
| Ryzen development environment | Independent dual-kernel builds, 94 strict marker groups under Broadwell-v2 TCG; actual Ryzen nested KVM component tests | Native AMD qualification and full hosted boot |
| AMD nested KVM component replay | Actual Ryzen nested KVM: 94/94 functional marker groups on both kernels; strict HOLD on SRSO warning | Hyper-V-specific clean strict replay |
| Native AMD Linux KVM component replay | CP460 strict 94/94 on both guests; SRSO Safe RET on host and guests | Guest TSA and CPU feature dependency; complete native AMD XNU runtime |
| Ryzen source toolchain | Independently rebuilt custom Clang 24; byte-identical 1,114-input executable using retained inputs | Clean full-source build and public reproduction |
| Cross-host OSFMK C reproduction | 290 original, four historical compatibility, three new strict reference objects match; byte-identical 297-object relocatable after canonical paths and input timestamps | Integrated MIG ABI, other subsystems and complete kernel link/runtime |
| Cross-compiler IPC/reference objects | Historical stock compiler limits superseded for the 15-unit custom Clang 24 closure; selected IPC layouts remain static evidence | Executable ABI and native runtime |
| Cross-host full executable | 1,089 exact selected inputs, identical strict Mach-O and Broadwell standalone PID 1 on both hosts | Independent regeneration of retained text inputs and public source review |
| AMD-aware early machine layer | Actual Milan TCG pre-admission discovery on both hosts; 1,092-input links, 35 matching sections; Intel full PID 1 regression | AMD admission and downstream machine services |
| AMD downstream machine metadata | CP495-v2: 1,109-input strict links, actual Milan TCG pre-admission on both hosts; full same-candidate Intel PID 1 CP497 | Actual AMD admission, FPU activation, MCA handling, memory-type ownership, timer activation and hosted runtime |
| Cross-host section reproducibility | CP495-v2: matching sections and symbols; CP562 and CP602 later achieve complete executable byte identity on both hosts | Clean public retained-input regeneration |
| AMD APIC/LLC and Darwin ABI | Linux guest membership masks and actual UP XNU previews; generic ARCH1 grading helper passes | Numeric legacy cache ID HOLD, XNU SMP, actual AMD exec |
| AMD startup lifecycle | Milan TCG UP: normal MCA, VM/bootstrap, UP CPU and FPU initialization, memory-type initialization and machine_init return observed | Complete clock lifecycle, CPU admission, AMD PID 1, SMP and hosted ownership |
| Native AMD SMCA inventory | CP525 native Linux: 16 logical CPUs, 448 sysfs attributes, 114 readable and 334 ENODEV | Physical XNU SMCA handling; attribute count is not hardware bank count |
| AMD RTC and timeout boundary | CP593/602 Milan TCG RTC and downstream feature-query boundary; CP611/612 isolated arithmetic tests pass | Full clock return and timer delivery; observation boundary is not proof of failed timeout routine |
| Commpage lifecycle | CP602-604: six strict Broadwell TCG UP passes after scoped initialization correction; original mapping API reports data R/R and text RX/RX | General stability, effective hardware permissions, SMP and AMD full boot |
| CP602 dependency provenance | CP607-610: 402 unique paths, 328 upstream content matches, 44 generated outputs matched, 27 inherited headers matched to predecessor | Original local authorship/licensing and clean full-source regeneration |
| CP616-620 build closure | Three independently compiled objects; exact 1,114-input relink with 1,111 retained inputs; compiler inputs and linker metadata verified; 1,069 exact CP444 object matches | Full clean-source regeneration and source/license clearance |
| Ordinary standalone boot observation | CP627: Broadwell TCG UP owned PID 1 marker PASS on diya (92.08s) and Ryzen (91.35s), identical artifacts, no prior devfs error or panic | Independent CPL measurement, Apple launchd, AMD-model admission, native and hosted boot remain HOLD |
| Direct GNU GRUB standalone (DP115) | PASS_SCOPED: Intel-model TCG UP owned signed PID 1 and CP627 control; DP101 natural interrupt returns | Full EFI runtime, clock epoch, physical and AMD qualification |
| Milan standard GRUB TSC (DP113-DP116) | PASS_SCOPED: 42 accepted samples, original AMD rejection retained; static epoch review | Invariant/stable TSC, native-entry timestamp, LAPIC ownership, timer delivery, ordinary AMD PID 1 |
| Milan private native accounting (DP136) | PASS_SCOPED: actual original timer primitives, 12 events, 24 snapshots, six negative cases and valid control | Actual scheduler ownership and entry accounting, public clock, timer delivery, AMD admission, physical/hosted; exact DP135 Intel controls pending |
| Complete Linux-hosted XNU | Not demonstrated | Actual hosted boot and userspace |
| Headless / desktop / seamless | Goals | End-to-end implementation |

The latest research checkpoint must be consulted before using this snapshot for a public status announcement.

The [project state manifest](../PROJECT-STATE.json) records the distinct current research, regular review, monograph and ordinary-boot boundaries. Its review_backlog fields give the verified evidence coverage for the stated publication boundary. Verified evidence hashes are not equivalent to technical closure.

## Version target boundary

| Target | Current evidence | Open qualification |
| --- | --- | --- |
| Monterey 8020.140.41 | CP627 scoped Intel-model ordinary PID 1 PASS | AMD admission, native/hosted execution, clean-source build |
| Tahoe 12377 (active preparation; implementation gated) | CP631 descriptor; CP652 release mapping for 13 dependencies | Qualified target build, ABI, Intel/AMD runtime, native/hosted execution |
| Golden Gate 27 (research only) | No verified source pin or x86_64 build | Source availability, architecture and userspace feasibility; all qualification HOLD |

CP629: Monterey descriptor identity validation PASS on both hosts; no new build or runtime qualification.

CP630: 19 newly regenerated objects per host, 22 regenerated inputs in each exact 1,114-input relink; retained headers/toolchain and 1,092 other objects. Clean-source build and runtime qualification remain open.

CP632 verifies 13 Tahoe candidate source tag identities, but authoritative release association and tool compatibility remain HOLD; no Tahoe build or runtime.

CP633: clean public source structural validator regression PASS with GCC on both hosts and Clang on Ryzen; Intel Clang runtime dependency HOLD. No distribution qualification.

CP634: physical Intel Clang runtime repair and unmodified validator PASS; isolated MCP dependency HOLD. CP635: public Python verifier synthetic unit tests PASS on both development hosts. Distribution remains HOLD.

CP636: private source archive reproduction and unpacked tests PASS on both development environments; Python verifier copyright attribution and binary distribution HOLD.

CP637: four strict GCC builds pass 916 synthetic checks; each environment reproduces its own executable, cross-environment identity and Stage A release remain HOLD. Seven recorded review windows remain technically open.

CP638: self-contained source staging and historical CP335 Python source identity PASS; attribution and common pinned binary build HOLD.

CP639: six additional libkern source objects regenerated per host, 28 regenerated inputs in each exact relink; CP640: scoped Tahoe source/dependency comparison only. No runtime qualification change.

CP641: ARM post-kernel source inventory PASS; retained GPU/kext identity does not qualify x86 graphics, desktop, headless, or seamless execution. Component and transitive license closure remains open. See [platform reuse](post-kernel-platform.md).

CP641 plan approval is a documentation decision, not an additional technical result. Open runtime, software display, CPU Metal, host GPU backend, hosted GPU, desktop and seamless have independent future qualification. No new PASS is inferred from approval.

CP642: retained framebuffer helper passes six synthetic packed BGRA conversions and six truncated-input controls per host, with identical output hashes. Live display, stride support and GPU execution remain unqualified.

## CP643-755: scoped research results

- CP700: exact retained link on both hosts, 95 regenerated and 1,019 retained inputs; CP699: 91 independently staged units and 896 paths. Full clean-source reproduction and clearance remain HOLD.
- CP652-654: official release maps and selected device-header comparisons; source associations do not qualify a Tahoe build.
- CP644, CP661-689: synthetic framebuffer stride and numerical graphics checks; complete frameworks, licensing, live display and acceleration remain HOLD.
- CP745-747: scoped compiler frontend, ten code generation fixtures and original Blocks replay across both hosts; eight external imports remain in the Blocks group.
- CP739: six generic string objects linked with no unresolved imports, not a dynamic library. CP753: UUID relocatable group has four external imports. CP754: 249-header declaration stage; full SDK, dynamic linking and runtime remain HOLD.
- CP742-744: source-only archives reproduced; component-local verifier notice completed privately, scoped synthetic verifier contract passed. Public notice integration and release remain separate.
- CP755: shared preprocessed input produced byte-identical instrumented ELF objects; 229/229 native checks on each host. Independent preprocessing and final binaries differ; full common environment and Stage A release remain HOLD.

See [CP643-755 research update](../research/2026-11/updates-643-755/README.md). No new boot qualification or closed technical review is implied.

## CP756-775 scoped results

CP756-775: original Monterey declaration probes expose 18 missing generated userspace headers; retained-header Stage A preprocessing and object identities match, and source-built UBSan passes 916 unchanged fixture checks plus 24 arithmetic diagnostics. Native executable identity remains HOLD. CP771-775 independently regenerate 26 more kernel inputs (121 regenerated, 993 retained); the complete 1,114-input CP602 image remains byte-identical on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-756-775/README.md).

## CP776-795 scoped results

CP776-795: independent source regeneration and two local batch runs increased accepted regenerated inputs from 121 to 599 of 1,114; 515 remain retained. Both complete retained-input links match CP602. Shared generated-header blockers were resolved for selected groups; unresolved recipes and dependencies remain HOLD. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-776-795/README.md).

## CP796-815 scoped results

CP796-815: accepted regenerated inputs increased from 599 to 692 of 1,114; 422 remain retained. Batch 02 completed all 209 candidates. Original C++ and assembly source staging advanced; derived-header provenance and historical assembler byte identity remain HOLD. Complete retained-input links match CP602 on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-796-815/README.md).

## CP816-835 scoped results

CP816-835: accepted regenerated inputs increased from 692 to 764 of 1,114; 350 remain retained. Historical assembler identities and residual Batch 01 recipes are resolved within their tested scope. Twelve historical UIO compatibility objects now match, while 17 distinct derived C++ dependency paths remain HOLD. Complete retained-input links match CP602 on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-816-835/README.md).

## CP836-855 scoped results

CP836-855: accepted regenerated inputs increased from 764 to 839 of 1,114; 275 remain retained. Historical IIG declarations and compatibility-header prerequisites are qualified within their tested scope, and all 64 CP811 original C++ candidates now match. Final build metadata and additional BSD objects also match. Complete retained-input links match CP602 on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-836-855/README.md).

## CP856-875 scoped results

CP856-875: accepted regenerated inputs increased from 839 to 920 of 1,114; 194 remain retained. Thirty-seven of forty HFS inputs match, and the first two bounded Batch 03 queues accept 23 original-source or existing project-authored objects. All complete retained-input links match CP602 on both hosts. Synthetic clock arithmetic passes; actual AMD clock return and timer delivery remain HOLD. No new boot, full clean-source build, runtime, licensing or release qualification. [Research update](../research/2026-11/updates-856-875/README.md).

## CP876-895 scoped results

CP876-895: accepted regenerated inputs increased from 920 to 1,012 of 1,114 (90.84%); 102 remain retained. All 38 historical MIG C source prerequisites match, with 35 corresponding objects admitted and three declaration compile failures held. Additional IOKit, CPU contract, libdispatch, compiler-rt, Mbed TLS and BearSSL objects match within their recorded scope. Complete retained-input links match CP602 on both hosts. Actual AMD clock return and timer delivery, full clean-source build, hosted runtime, source licensing and release remain HOLD. [Research update](../research/2026-11/updates-876-895/README.md).

## CP896-915 scoped results

CP896-915: accepted regenerated inputs increased from 1,012 to 1,050 of 1,114 (94.25%); 64 remain retained. Of the 1,050 regenerated inputs, 1,046 have independent source-stage evidence. Complete retained-input links match CP602 on both hosts. Scoped hosted userspace component and recovery regressions do not establish native XNU execution. AMD clock return and timer delivery, full clean-source build, hosted runtime, source licensing and release remain HOLD. [Research update](../research/2026-11/updates-896-915/README.md).

## CP916-935 scoped results

CP916-935: accepted regenerated inputs increased from 1,050 to 1,071 of 1,114 (96.14%); 43 remain retained. Of the 1,071 regenerated inputs, 1,067 have independent source-stage evidence. Complete retained-input links match CP602 on both hosts. All 20 checkpoints advance historical reproduction; no new boot or runtime qualification. AMD clock return and timer delivery, full clean-source build, native hosted execution, source licensing and release remain HOLD. [Research update](../research/2026-11/updates-916-935/README.md).

## CP936-955 scoped results

CP936-955: accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [Research update](../research/2026-11/updates-936-955/README.md).

## CP956-975 scoped results

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../research/2026-11/updates-976-995/README.md).

## Historical functional priorities through DP356

The following records the earlier review. The current AFK-first direction and DP361 evidence are described at the top of this page.

**A: Historical reproduction.** 1,099/1,114 regenerated inputs; 15 retained. This is CP602 byte identity, not product completion.

**B: Functional Monterey.** DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open.

**C: Linux-hosted Monterey.** Primary architecture objective: bounded hosted kernel execution and dependable lifecycle/recovery, then a controlled project-owned Darwin program in that hosted context. DP027-DP056 establish isolated Linux guest FKI resource lifetime, private IPC/thread/stack ownership, fixed Mach-O entry with actual snapshots and bounded typed elapsed callbacks, including Broadwell and Milan guest controls. Native Darwin startup and native syscall dispatch remain HOLD. No execution architecture has been selected; A need not finish before eligible B/C work.

The public FKI reference is synchronized with AFK-surf v5; x86 integration and qualification remain open. The dedicated GRUB package targets built-in GPL FKI in Linux, with XNU as a separate payload. Compare hosted execution models using compatibility, failure containment, maintainability, host ownership and existing evidence before choosing one; the historical shadow-CR3 proposal is a hypothesis. A versioned semantic host-service contract and version/vendor adapters are intended, not an implemented production interface.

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
