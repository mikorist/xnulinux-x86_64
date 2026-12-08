# From research tree to public downloads

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, then integrate the qualified GPL provider directly into the production Linux kernel. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[DP361 development report, results 81-87](../../research/2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md).

DP361 extraordinary update, results 81-87: exact XNU Fusion Build15 completed a checked hosted early bootstrap and returned to Linux in an isolated Broadwell-v2 TCG guest. Both negative controls refused correctly. Original TUNABLES and LOCKS_EARLY and logical pmap are required by the successful entry contract. No scheduler or Darwin userspace ran; independent Build15 terminal readback, AMD hosted, physical operation and release qualification remain open.

BaseSystem First is the next graphical Darwin target after hosted kernel prerequisites. We intend to boot version-matched Monterey Recovery before the full desktop. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified.

## Distribution model (approved December 5, 2026)

Keep one coherent product, not a mirror of the development laboratory. Git holds maintained source, patches, configurations, pinned inputs and build/install recipes. Publish complete corresponding-source archives for each qualified binary release, with durable availability and the actual license obligations; upstream pins alone are not sufficient. Use exact upstream archives or shallow pinned checkouts for reconstruction. Generated binary packages and boot/install images belong in separate release assets or suitable artifact hosting. Keep debug symbols and optional diagnostics separate. Authenticate manifests, verify component compatibility and test updates, recovery and rollback. Reconstruct independently from a clean environment, recording differences rather than claiming reproducibility without evidence.

Retain the Linux/FKI and XNU/Darwin component identities and legal boundaries. No unauthorized proprietary inputs, private laboratory snapshots or generated build trees in public Git. Audit temporary diagnostics and remove product inclusion without deleting original evidence or weakening protections. The actual packaging format, hosting and installed size are decisions for qualified artifacts, not arbitrary targets. This is a distribution strategy, not a release announcement.

## Current desktop baseline

DP361 is the baseline for the hosted desktop. Two of eight scoped functional milestones are complete (25%): the integrated dual-host build and Intel/AMD QEMU PID 1. Current integration targets native hosted XNU entry and FKI memory/CPU ownership; independent userspace diagnostics retain their own scope. This index does not measure time, effort, release readiness or complete OS functionality. Hosted and physical qualification remain separate. [Current evidence and reporting method](../../research/2026-12/dp361-interim/README.md).

Planning decision: November 27, 2026, CP631. The maintainer delegates technical staging to the documentation/integration agent. These are acceptance gates, not a release announcement.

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

## Repository layout

Continue the approved version-target layout incrementally. Monterey and Tahoe descriptors already exist, with Tahoe in active preparation; build and release gates unchanged. Add new qualified sources, target-specific build recipes and tests at their intended paths. Keep the existing shared FKI, loader and Linux interfaces in place. Do not move code merely to make the directory tree look finished.

CP637 is the first scheduled layout and distribution readiness assessment, not a promised release date or permission to skip earlier technical reviews. At subsequent regular reviews, identify small migration candidates, inspect consumers and paths, verify source and license identity, test the actual build and regressions before and after, and publish a separately reviewable move. Shared components remain shared only where compatibility is established. Keep historical evidence and the ARM64 reference intact. Earlier open technical review windows remain open until their own criteria are met.

## Distribution stages

| Stage | Candidate | Acceptance gate |
| --- | --- | --- |
| A: userspace research tools | Existing public Mach-O structural validator and replay verifier tests | Clean public checkout, complete licensed inputs, documented compiler/runtime and dependencies, independent fresh build/test on both development hosts, matching designated artifacts or documented non-reproducibility held for review, test results tied to hashes, unprivileged execution |
| B: standalone research kit | Monterey owned PID 1 fixture and exact QEMU-only kernel/loader/root/initrd bundle | All distributed inputs and corresponding sources cleared; clean build from published or lawfully obtainable pinned source; independent reproduction, exact artifact hashes, documented isolated ordinary boot replay on both hosts, verified failure handling and no host disk/module changes; no claim of AMD runtime support |
| C: hosted technical preview | Qualified version/vendor-specific hosted components and runtime | Actual physical hosted execution and lifecycle, repeatable start/stop and recovery, protection and resource ownership, reviewed source and licenses, tested install/removal instructions and explicit supported configurations |
| D: product release | Qualified headless, desktop or seamless modes | End-to-end mode-specific verification, supported hardware/host matrix, reproducible packaging, recovery and release checklist |

Stage A preparation can begin now; CP637 is the first readiness assessment. Stage A does not depend on clean-source reproduction of the entire XNU kernel or completion of AMD boot, because it distributes only separately qualified userspace tools. Stage B depends on the complete source/provenance and redistribution gates for its own contents. CP627 ordinary standalone completion is valuable evidence but does not itself clear Stage B. CP639 reproduced the full retained link with 28 regenerated and 1,086 retained objects; this is not a clean full-source build. Tahoe preparation continues without changing the hosted implementation entry gate.

## Source remediation and licensing

Apply the [source remediation policy](../../LICENSES/README.md#source-remediation-policy) to all source, generated inputs, dependencies and artifacts in the proposed package. Restore verified notices, use compatible licensed alternatives or genuinely independent implementations where necessary, and remove unnecessary components only after dependency and regression review. Preserve the GPL/APSL boundary and distinguish exact historical reproduction from a functional replacement. Keep affected artifacts on distribution HOLD until rights and applicable technical acceptance criteria are established. The policy does not authorize a release or close an existing HOLD.

## Release packaging

Keep source, small synthetic input fixtures, build recipes, tests, documentation and manifests in Git. Put generated executables, archives and boot images in GitHub Release assets, not repeated binary commits. Use a distinct research prerelease tag such as research/monterey/cpNNN-tools or research/monterey/cpNNN-standalone only when the relevant gates pass and the exact public source commit is verified. No product version is allocated now.

Each release includes a README, scope and known limitations, exact source commit and dependency pins, build environment/instructions, license notices and corresponding source information, SHA256SUMS and a machine-readable artifact manifest, with sanitized test evidence. Verify archive contents and remote downloads against the intended hashes. Use a draft for inspection; publish only after review by the central integrator. Never include proprietary macOS images, frameworks or SDKs without lawful redistribution authorization, private logs or credentials. Do not publish unknown-license code or binaries. Hashes prove identity, not authenticity, safety or successful execution.

## Visual evidence

Add screenshots and short recordings only when they show a real measured result. Keep modest, losslessly readable screenshots under docs/evidence/ by version/checkpoint, with a caption, artifact identity, configuration and link to the actual report. Larger recordings belong in a release or linked evidence archive. Review for personal data and secrets. A console capture must say whether it shows TCG, native component tests or hosted execution. Do not illustrate a planned desktop as a working one. Visual evidence supplements logs and reproduction, never substitutes for them.

## References

- [Version targets](../version-targets.md)
- [Release checklist](release-checklist.md)
- [Versioning](versioning.md)
- [GitHub release guidance](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/)

CP633: the existing public structural validator source test passes with GCC on both hosts and Clang on Ryzen. Intel Clang has a missing UBSan runtime dependency. This advances Stage A source test evidence only; binary packaging, reproducibility and final license review remain open. [CP633](../../research/2026-11/checkpoint-633.md).

CP634-635: physical Intel Clang UBSan dependency restored (isolated MCP dependency remains HOLD), and public Python verifier tests pass on both development environments. Review package source/license closure and reproducibility before CP637. No release authorized.

CP636: identical source-only archive and unpacked tests on both hosts. The Python verifier references a generic MIT template with unfilled copyright attribution. Attribution and binary reproducibility remain HOLD; no archive or executable published. [CP636](../../research/2026-11/checkpoint-636.md).

CP637 readiness assessment completed: four fresh GCC builds pass, byte-identical within each environment but different between GCC 14.2 and 15.2 environments. Stage A remains HOLD for attribution, common pinned binary reproduction, self-contained documentation and separate release approval. No release or tag created. [CP637](../../research/2026-11/checkpoint-637.md).

CP638: identical self-contained private source archives and unpacked tests on both hosts; the Python sources match the retained CP335 manifest. Copyright attribution and common pinned binary build still HOLD. No archive or executable released. [CP638](../../research/2026-11/checkpoint-638.md).

Historical disposition through CP641: the CP637 assessment was complete, Stage A remained HOLD after CP638. The self-contained instructions and source staging passed their scoped checks; final package review, attribution, common pinned binary recipe and separate owner release approval remained required. No source relocation or binary distribution is authorized by the CP641 platform plan.

Historical disposition through CP755: CP742 and CP744 independently reproduce separate source-only packages; CP744 completes the scoped private verifier notice, without public source integration. CP743 verifies the documented synthetic contract, and CP755 reproduces an instrumented object from one shared preprocessed input with 229/229 native checks per host. Independent native preprocessing and final binaries differ. Common sysroot/linker/runtime, final package and public notice review, and separate release approval remain open. Stage A remains HOLD. See [CP643-755 research update](../../research/2026-11/updates-643-755/README.md).

Historical CP775 disposition: CP756-775: original Monterey declaration probes expose 18 missing generated userspace headers; retained-header Stage A preprocessing and object identities match, and source-built UBSan passes 916 unchanged fixture checks plus 24 arithmetic diagnostics. Native executable identity remains HOLD. CP771-775 independently regenerate 26 more kernel inputs (121 regenerated, 993 retained); the complete 1,114-input CP602 image remains byte-identical on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. Stage A distribution remains HOLD. [Research update](../../research/2026-11/updates-756-775/README.md).

Previous CP955 disposition: accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [Research update](../../research/2026-11/updates-936-955/README.md). Portable batch tool source remains HOLD.


## CP975 update

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../../research/2026-11/updates-976-995/README.md).

## Research update: CP996 to DP016

CP996 to DP016: independently verified HFS ancestry and license notice inventory; Linux-owned FKI deadline tests and ABBA tail measurements; corrected i386 timer caller, separate strict link and DP013 ordinary Intel-model PID 1 regression. Milan admission rejection remains expected. DP016 fresh VMM diagnostic objects linked offline; native AMD clock return, timer delivery, hosted scheduler and physical qualification remain HOLD. No new historical object admission or distribution clearance. [Chronology](../../research/2026-11/updates-996-1015/README.md). [Latency charts and data](../../research/2026-11/updates-996-1015/benchmarks/README.md).

## Research update: DP017 to DP036

DP017-DP036: dual-host Milan-model diagnostic clock return PASS_SCOPED; Intel LAPIC timer return observed; AMD timer delivery and ordinary admission HOLD. Separate resident HFS registration candidate reached Intel-model owned PID 1 at 92.08 s; teardown remains open. Isolated Linux guest FKI, private IPC, thread/stack and page lifetime tests progressed to fixed RX Mach-O code using original Libplatform routines, historical hostcalls, and current FKI read-only service snapshots. Ten prepublication cancellations and sixteen normal child regressions passed. No native hosted Darwin process, live syscall dispatch, pmap, physical qualification or distribution clearance. [Chronology](../../research/2026-11/updates-1016-1035/README.md).

The installed product goal is one coherent XNULINUX directory containing necessary qualified kernel and runtime components. Pinned source, exact patches, build tools, commands, hashes and tests are reconstruction recipes. Prefer verified regeneration and reuse over redundant artifacts; no arbitrary installation size or production footprint claim.

## Research update: DP037 to DP056

DP037-DP056: fixed hosted Mach-O entry and current FKI elapsed diagnostics advanced through capacity recovery, loan lifetime, typed replies and bounded parsing. Broadwell and Milan TCG guest diagnostics passed, including actual exec descriptor closure and worker page ownership. Eight guest boots measured retained-descriptor callback overhead; no physical performance claim. Dual-host userspace EINTR deadline reference passed. HFS converter accounting and pthread dependency marker audit remain scoped; the original Monterey Libsyscall clock_priv.h generation matched historical bytes, but consumer qualification remains open. Native Darwin execution, native AMD timer delivery and admission, production recovery, VM/pmap, source-license and distribution gates remain HOLD. [Chronology](../../research/2026-11/updates-1036-1055/README.md).


## Research update: DP057 to DP076

DP057-DP076 advances version-matched Monterey MIG declarations, actual userspace provider objects and flat relocatable linking (140 external definitions, 35 unresolved imports at DP076). Dual-host object identity does not establish execution or distribution rights. DP062 isolated Intel-model Linux guest lifecycle controls passed; native hosted execution and AMD timer/admission remain open. Seven CoreEntitlements inputs remain under source-specific license HOLD. Historical reproduction counts are unchanged. [Chronology](../../research/2026-11/updates-1056-1075/README.md).

## Research update: DP077 to DP096

DP077-DP079 advanced original Monterey SDK providers to a 62-input dual-host relocatable link (177 external definitions, 46 unresolved imports); compatible allocator feature dependencies remain HOLD. DP080-DP096 advanced direct GNU GRUB BIOS/EFI64 standalone diagnostics in Broadwell-v2 TCG UP from loader acceptance to kernel entry, measured early TSC initialization, virtual-memory startup, revision-correct ACPI discovery and standard LAPIC initialization. No timer delivery, GRUB PID 1, physical boot, complete AMD or native hosted qualification is established in this reporting window. Historical reproduction and source/license gates are unchanged. [Chronology](../../research/2026-11/updates-1076-1095/README.md).

## Research update: DP097 to DP116

DP097-DP116: standard GNU GRUB reached actual owned signed Darwin PID 1 on Broadwell-v2 TCG UP (DP108); DP115 reproduced PID 1 write completion at 96.717 s and the original CP627 control at 92.08 s using the DP113 diagnostic kernel. Natural LAPIC interrupt returns were observed in the Intel-model path. Two Milan TCG UP boots yielded 42 accepted ACPI PM-reference TSC samples (medians 2,711,984,541 and 2,711,988,601 Hz; 1.497 ppm between boots), with the original AMD rejection and unpublished clock globals retained. InitialTSC is absent; invariant TSC is not advertised. Native BSP entry timestamp and boot-epoch semantics remain separate research issues. No ordinary AMD boot, physical standalone, native hosted, clean-source or distribution qualification. All five P0 HOLDs remain open. [Chronology](../../research/2026-11/updates-1096-1115/README.md).
