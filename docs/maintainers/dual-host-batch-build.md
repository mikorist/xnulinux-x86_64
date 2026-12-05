# Dual-host batch build verification

## Current desktop baseline

DP361 is the baseline for the hosted desktop. Two of eight scoped functional milestones are complete (25%): the integrated dual-host build and Intel/AMD QEMU PID 1. Current integration targets native hosted XNU entry and FKI memory/CPU ownership; independent userspace diagnostics retain their own scope. This index does not measure time, effort, release readiness or complete OS functionality. Hosted and physical qualification remain separate. [Current evidence and reporting method](../../research/2026-12/dp361-interim/README.md).

## Purpose

XNULINUX uses a local batch regeneration workflow to reduce repeated manual build operations. The same reviewed candidate set is compiled independently on Intel and AMD development hosts, using a pinned XNU source tree and qualified historical build inputs. The workflow is designed for reproducibility research, not for installing or running XNU on a host.

<a id="research-update-dp117-to-dp136"></a>

<a id="research-update-dp177-to-dp196"></a>

<a id="research-update-dp197-to-dp216"></a>

## Research update: DP337 to DP356

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1336-1355/README.md). [Previous cycle: DP317-DP336](../../research/2026-12/updates-1316-1335/README.md).

## Research update: DP317 to DP336

DP317-DP336: validated private CPU/VMM metadata, established direct canonical-reader and pointer-lifetime constraints, and separated absent historical loader epoch from live clock conversion. DP325 retained scoped controls and DP328 observed one natural timer cycle on one host. DP330 rejects the unqualified native AMD construction before canonical writes. DP333 implements a one-owner immutable private bundle; DP334 and DP336 separate selected workaround consumers and lazy versus explicit refresh entry. DP335 verified exact DP334 Intel GRUB/CP627 and AMD legacy/ordinary controls. DP336 is experimental; no public AMD record, actual AMD mitigation or post-publication refresh qualification. DP311 remains active; DP325 private reference; all five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1316-1335/README.md). [Previous cycle: DP297-DP316](../../research/2026-12/updates-1296-1315/README.md).

## Research update: DP297 to DP316

DP297-DP316: native Milan TCG UP reached SYSCTL, project PRNG/crypto/pthread, IOKit and EARLY_BOOT. DP310 observed one complete natural LAPIC timer cycle, EOI and resumed bootstrap with interrupts enabled on one development host; DP311 adopted that exact image with scoped controls. Same-image Intel commpage returned; AMD reached the original public CPU admission rejection. DP315 observed two threads interleaving construction of the same unpublished CPU record. DP316 validated a separate private post-FPU record before original interrupt enable. DP311 remains the active scoped candidate. Public AMD CPU/VMM admission, historical clock epoch, repeated and both-host timer qualification, physical/hosted execution and all five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1296-1315/README.md). [Previous cycle: DP277-DP296](../../research/2026-12/updates-1276-1295/README.md).

## Research update: DP277 to DP296

DP277-DP296: the native Milan TCG UP path returned from lowmem and machine initialization, measured the LAPIC clock, completed original clock initialization, then reached the first bootstrap thread and THREAD_CALL. KDP exposed a public CPU admission dependency. A naturally expired LAPIC timer was pending with IF clear; no handler delivery occurred. DP296 integrates clean construction of unpublished CPU metadata with exact-image native, legacy and Intel controls. Public CPU refresh, ordinary AMD admission and timer delivery remain open, as do all five P0 HOLDs. [Chronology](../../research/2026-12/updates-1276-1295/README.md). [Previous cycle: DP257-DP276](../../research/2026-12/updates-1256-1275/README.md).

## Research update: DP257 to DP276

DP257-DP276: original OSLOG, MACH_IPC and mapping reserve initialization returned on Milan TCG UP. Native diagnostic CPU display, LAPIC, topology, VMM, FPU/XSAVE, clock configuration, MTRR and PAT boundaries were observed, with actual legacy-context rejections retained. DP276 records native and legacy PAT readback and original return, reaching lowmem entry; exact-image Intel owned PID 1 controls passed and ordinary AMD still rejects. All five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1256-1275/README.md). [Previous cycle: DP237-DP256](../../research/2026-12/updates-1236-1255/README.md).

## Research update: DP237 to DP256

DP237-DP256: the unchanged DP225 diagnostic kernel completed original ZALLOC, VM bootstrap, PERCPU, LOCKS and CODESIGNING initialization on Milan TCG UP. A legal VM map entry free and magazine reuse exposed a wrong observer invariant, not a demonstrated kernel defect. DP256 verifies credential ownership, allocated bitmap state and sampled RO/NX page permissions, reaching OSLOG dispatch. All five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1236-1255/README.md). [Previous cycle: DP217-DP236](../../research/2026-12/updates-1216-1235/README.md).

## Research update: DP217 to DP236

DP217-DP236: original Milan TCG UP VM iterator exhaustion and pmap_startup/VM bootstrap returns, a rejected zone entropy contract followed by a reviewed correction and exact-image Intel PID 1 controls, then original zone, VM object/map, KMEM and pmap_init returns. DP236 reconciles 1,536 pages as 1,068 PV pages, five page-table pages and 463 local free pages. All five P0 HOLDs remain open. [Chronology](../../research/2026-12/updates-1216-1235/README.md). [Previous cycle: DP197-DP216](../../research/2026-12/updates-1196-1215/README.md).

## Workflow

1. Inventory historical link inputs and identify original-source recipes with verified object identity and source provenance.
2. Freeze a common candidate plan and independently validate each host's inputs.
3. Run separate workers in the existing isolated build environments. Retain successful and failed attempts, verify generated dependencies and compare object hashes and ordered dependency closures.
4. Persist local progress atomically and prevent duplicate workers. A local coordinator can reconnect after a transport interruption; already verified results are reused after integrity checks.
5. When each queue is exhausted, relink the complete reference input set and compare the resulting image against the established reference hash.
6. The central integrator compares the two independent results and admits only mutually verified objects into the project checkpoint journal.

The current laboratory implementation consists of an inventory, a Python worker, a local two-host coordinator, status and result manifests, and optional desktop notifications. The build itself does not require an AI session. A notification indicates queue completion, not acceptance of every candidate.

## Recorded evidence

CP791 recorded 263 newly accepted dual-host object regenerations from a 303-candidate batch. Intel matched 263 and AMD matched 264 locally; 39 candidates were held on both and one was held on Intel only. Both complete retained-input relinks matched CP602. The accepted total increased from 192 to 455 of 1,114 inputs.

CP792 and CP793 subsequently demonstrated exact configuration-header regeneration and source staging for additional platform and OSFMK units. CP793 recorded 467 regenerated and 647 retained inputs. CP794 accepted 119 of 209 further OSFMK candidates, with 90 held on both hosts. CP795 resolved one shared generated dependency and accepted thirteen more units. At CP795 the accounting was 599 regenerated and 515 retained inputs. CP806 completed all 209 Batch 02 candidates. At CP815 the project had accepted 692 regenerated inputs and retained 422. CP824 completed the residual Batch 01 recipe group; CP835 reaches 764 regenerated and 350 retained inputs, including twelve exact historical UIO compatibility objects. CP855 reaches 839 regenerated and 275 retained inputs, including all 64 original CP811 C++ candidates. CP874-875 accept the first two bounded Batch 03 queues (8 and 15 objects) with exact complete retained-link identity. CP875 reaches 920 regenerated and 194 retained inputs. Terminal restart and wrong-plan-hash rejection were checked in the initial queue; CP885 qualifies duplicate-worker rejection, simulated post-group resume and corrupted-object rejection in controlled fixtures; live mid-compile interruption and portable runner qualification remain HOLD. Portable tool source remains HOLD.

## Qualification boundary

A local object match is not dual-host acceptance. A byte-identical retained-input relink does not prove a complete clean-source build, runtime correctness, physical hosted operation, license clearance or release readiness. Failed recipes and unresolved dependencies remain held. The worker does not load modules, execute a kernel, modify host protections, advance checkpoint numbers, or publish to Git.

## Public tool packaging

The current lab implementation is tied to historical input manifests, specific qualified toolchains and a private workspace layout. It is not yet a portable public build utility. A reviewed public package is planned under `tools/batch-runner/`, subject to source provenance, license clearance, explicit input validation, and independent build/negative tests on both hosts.

Use an example configuration with placeholders and keep deployment settings local. Do not distribute authentication material, host identifiers, private paths, transport configuration, raw logs, private plans, workspace snapshots, generated kernel binaries or private dependency manifests. Publish a documented example input set and a reproducible test fixture instead. Public documentation and tool code have separate acceptance gates; no release is implied by this description.

CP895 reaches 1,012 regenerated and 102 retained inputs. See the [CP876-895 report](../../research/2026-11/updates-876-895/README.md).

CP915 reaches 1,050 regenerated and 64 retained inputs. See the [CP896-915 report](../../research/2026-11/updates-896-915/README.md).

CP935 reaches 1,071 regenerated and 43 retained inputs. See the [CP916-935 report](../../research/2026-11/updates-916-935/README.md).

CP955 reaches 1,091 regenerated and 23 retained inputs. See the [CP936-955 report](../../research/2026-11/updates-936-955/README.md).


## CP975 update

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../../research/2026-11/updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](../../research/2026-11/updates-996-1015/README.md). [Latency charts and data](../../research/2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](../../research/2026-11/updates-1016-1035/README.md).

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](../../research/2026-11/updates-1036-1055/README.md).


## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](../../research/2026-11/updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](../../research/2026-11/updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](../../research/2026-11/updates-1096-1115/README.md).
