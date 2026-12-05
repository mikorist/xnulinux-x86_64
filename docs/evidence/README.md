# Evidence and demonstrations

## DP361 interim update (December 5, 2026)

DP361 is our kernel baseline for the hosted desktop; QEMU provides isolated kernel and userspace diagnostics. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification. [Evidence and screenshots](../../research/2026-12/dp361-interim/README.md).

Measured results belong here. Planned functionality belongs in the roadmap. A screenshot is useful when it tells us what actually ran.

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

## Where to start

| Evidence | Report | What it establishes |
| --- | --- | --- |
| Ordinary standalone Monterey PID 1 | [CP627](../../research/2026-11/checkpoint-627.md) | Broadwell TCG UP console completion without debugger on both development hosts |
| Retained executable reproduction | [CP700](../../research/2026-11/updates-643-755/checkpoint-681-700.md) | Matching CP602 executable with 95 regenerated and 1,019 retained inputs |
| Native Ryzen Linux KVM components | [CP460](../../research/2026-11/hosted/native-amd-kvm.md) | Scoped component replay, not full hosted XNU |
| Public userspace tests | [CP633](../../research/2026-11/checkpoint-633.md), [CP634](../../research/2026-11/checkpoint-634.md), [CP635](../../research/2026-11/checkpoint-635.md) | Structural validator and synthetic replay verifier results |
| Source-only tools archives | [CP742-755](../../research/2026-11/updates-643-755/checkpoint-742-755.md) | Scoped source archives and identical shared-input object; release HOLD |
| Platform reuse inventory | [CP641](../../research/2026-11/checkpoint-641.md) | 113 retained GPU/kext file identities; no graphics execution or license clearance |

These are linked reports, not downloadable kernel artifacts. Consult the [current state](../../PROJECT-STATE.json) and [qualification matrix](../qualification-matrix.md) for the latest evidence and limits.

## Screenshots and recordings

- [DP216 console capture](screenshots/dp216-grub-pid1.png) and [chronological report](../../research/2026-12/updates-1196-1215/README.md).
- [DP196 console capture](screenshots/dp196-grub-pid1.png) and [chronological report](../../research/2026-12/updates-1176-1195/README.md).

- [DP165 console capture](screenshots/dp165-grub-pid1.png) and [chronological report](../../research/2026-12/updates-1156-1175/README.md).

- [DP154 console capture](screenshots/dp154-grub-pid1.png) and [chronological report](../../research/2026-12/updates-1136-1155/README.md).

The following captures are from ordinary Intel-model GNU GRUB research runs, not physical hardware or a released product. Add genuine captures under a version/checkpoint directory when available, with meaningful alt text and a caption stating the exact artifact, test environment, observation, limitations and related report. Do not publish identifying host data, secrets, proprietary material without permission, or mockups as evidence. Large recordings belong in a reviewed release or evidence archive. See the [distribution plan](../maintainers/distribution-plan.md).

CP642: [synthetic framebuffer conversion](../../research/2026-11/checkpoint-642.md), identical PNG output across both x86 development environments. No live display or GPU execution.


- [CP643-755 research update](../../research/2026-11/updates-643-755/README.md): 113 individually identified outcomes with primary evidence SHA256 values; retained evidence records are not downloadable here.
- [CP754-755](../../research/2026-11/updates-643-755/checkpoint-742-755.md): partial SDK declarations and shared-input object reproduction, not runtime or release qualification.

- [CP776-795 research update](../../research/2026-11/updates-776-795/README.md): 20 reviewed outcomes and primary hashes; no new boot or full replay bundle.
- [CP756-775 research update](../../research/2026-11/updates-756-775/README.md): 20 reviewed outcomes and primary hashes; no new boot or full replay bundle.

- [CP796-815 research update](../../research/2026-11/updates-796-815/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP816-835 research update](../../research/2026-11/updates-816-835/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP836-855 research update](../../research/2026-11/updates-836-855/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP856-875 research update](../../research/2026-11/updates-856-875/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP876-895 research update](../../research/2026-11/updates-876-895/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP896-915 research update](../../research/2026-11/updates-896-915/README.md): 20 reviewed outcomes and primary hashes; no new native boot or complete replay bundle.

- [CP916-935 research update](../../research/2026-11/updates-916-935/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP936-955 research update](../../research/2026-11/updates-936-955/README.md): 20 reviewed outcomes and primary hashes; no new boot or complete replay bundle.

- [CP956-975 research update](../../research/2026-11/updates-956-975/README.md): 20 verified primary evidence identities; experimental replacement TCG startup only, not a complete replay bundle.
- [CP976-995 research update](../../research/2026-11/updates-976-995/README.md). 20 verified primary identities; scoped results, not a replay bundle.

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

[Project home](../../README.md) · [Research journal](../../research/README.md) · [Documentation](../README.md)

---

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>

<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>
