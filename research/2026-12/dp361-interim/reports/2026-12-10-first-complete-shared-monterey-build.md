# XNULINUX: First complete shared Monterey build

December 10, 2026. DP361 research baseline, Monterey XNU 8020.140.41. Unnumbered candidate build evidence; not a release or a new runtime qualification.

The shared Monterey integration now produces an actual linked XNU kernel and both Linux modules against the installed Liquorix 7.3.5-2 target. The new kernel also reaches the same project-owned Darwin PID 1 used by the earlier R90 standalone control. No Linux module was loaded. The goal remains sustained hosted Darwin execution, not a collection of standalone boot images.

## What was built

The baseline is the retained DP361 standalone build at CP1359, with the P1 host-device integration demonstrated by R90. The project uses one source implementation for Hosted and Fusion, with independent validation of each deployment path and each CPU family.

| Input | Identity |
| --- | --- |
| Monterey XNU | 8020.140.41, `27b03b360a988dfd3dfdf34262bb0042026747cc` |
| AFK-surf/xnulinux reference | `583b9a1e08b3af0f697031c3c7078c930d71162a` |
| Beringia x86 reference | `39980d4b397360cd65b0adeff35b8fd8b68dacc5` |
| Recorded central integration base | `47e046da` |
| Hosted Linux build | Liquorix 7.3.5-2-liquorix-amd64, GCC 14.2.0, GNU ld 2.44 |

The separate implementation candidate prepared by Claude combines the existing ordinary linux64 services with the proposed common execution and machine layer. The candidate includes the adapted 66-patch Monterey hosted series. It is based on the AFK product model and the pinned Beringia x86 reference, not a new diagnostic successor to Build15. The implementer retained the normal protection policy and omitted the identified upstream AMFI/trust-cache and insecure-memory-device relaxations. This is a description of the selected source scope, not a complete security or license audit.

The original DP361 source and binary, the original R90 control and the implementation candidate were preserved. Build fixes were made in a separate integration stage.

## Architecture and reference selection

**XNULINUX Hosted** targets an existing Linux installation. Linux keeps the hardware, drivers and resources; `fki.ko` provides the execution backend and `xnu.ko` loads Monterey XNU. CMA supplies memory and the existing `linux64` ABI 9 provides ordinary host services.

**XNU Fusion** targets a dedicated Liquorix Linux system started through standard GNU GRUB. It uses the same module sources and XNU core, with separate builds and qualification required for its own target. Installation and Recovery are future work.

![Hosted and Fusion candidate startup paths](../../../../docs/assets/shared-deployment-paths.svg)

*Proposed Hosted and Fusion startup paths. The sources are shared; target binaries and runtime qualification are independent.*

### Shared components and upstream provenance

The December 10 candidate follows [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux), with a version-matched Monterey XNU core. The integration uses the reviewed [Beringia](https://github.com/cxgreat2014/Beringia) revision `39980d4b397360cd65b0adeff35b8fd8b68dacc5` for its x86 execution and hosted machine-layer reference. Beringia's `host/cpu.c`, `world.c` and `world_asm.S` (GPL-2.0-only) form the adapted execution backend in `fki.ko`. Its hosted XNU machine layer is ported to DP361 and retargeted to `linux64_x86_call`.

The existing integration retains CMA-backed memory, the `xnu.ko` loader, ordinary `linux64` ABI 9 services and the FKI lifecycle. These are AFK-derived and project-maintained components, not a claim that their upstream authorship belongs to XNULINUX. The candidate uses one common service boundary. The actual target builds resolve all 156 FKI and 51 XNU module imports, with no kallsyms or kprobe imports. The execution and machine-layer code still requires runtime qualification; source licensing and distribution review remain open.

[IHK/McKernel](https://ihkmckernel.readthedocs.io/en/latest/) was studied for its lifecycle model. In the reviewed IHK revision `3114d9e7101ad52030eb3effa849a5c108972a1f`, the source review counted 37 `kallsyms_lookup_name` uses in its x86 execution path, which also relies on rewriting a Linux trampoline. That dependency on unexported Linux internals is why the project did not adopt IHK as its runtime basis. The count refers to that revision and review, not every IHK release. We came close enough to supercomputer research to learn from it, but the target remains an ordinary PC.

![Shared Monterey component provenance](../../../../docs/assets/shared-component-provenance.svg)

*Beringia contributes the x86 execution and machine-layer reference. Existing AFK-derived, XNULINUX-maintained components retain their service boundary. IHK is a lifecycle reference only.*

## Independent compilation

The initial cloud build was useful but incomplete: the two modules compiled against vanilla 7.3.5 with the target configuration and the actual target symbol table, not the actual Liquorix headers. The cloud used GCC 13.3; the target uses GCC 14.2. Its configuration conversion lost Liquorix-specific options, and its module vermagic was not the target vermagic. No XNU compile, link or standalone regression was available there.

The local integrator independently verified the candidate's 163-file manifest, both recorded source diffs, the pinned XNU source and the 80 recorded DP361 variant hashes. All three Monterey host-service patches and the 66 hosted patches applied in their declared order. The first real XNU compilation exposed dependencies that static identifier checks had not established.

The local build retained the recorded DP361 per-unit compiler arguments and original warning policy. The pruned historical header trees were supplemented with original version-matched exports and external headers, rather than invented forwarding headers. The first missing header was present in the pinned source and the complete local export tree; it was absent only from the reduced pmap compile stage.

Six source files required small compatibility corrections:

| File | Actual compile issue and correction |
| --- | --- |
| `osfmk/x86_64/beringia.c` | The Monterey shutdown declaration was BSD-private and unavailable to the Mach unit. Use the original signature at the narrow internal boundary, not a global build definition. |
| `iokit/Kernel/BeringiaPlatform.cpp` | A diagnostic thread's non-returning loop required the existing Monterey noreturn annotation. |
| `osfmk/kern/debug.c` | A declaration already present in Monterey was scoped to the XNUPOST build. Move the declaration outside that conditional for its new caller. |
| `osfmk/i386/trap.c` | Match the Monterey clock interrupt function's declared return type. |
| `iokit/Kernel/IONVRAMCHRPHandler.cpp` | Match the unsigned numeric type in the existing formatting branch. |
| `iokit/Kernel/IONVRAM.cpp` | Preserve null-name handling and the original shared-pointer return form so the configured NRVO diagnostic passes. |

These were compile corrections, not replacements for the chosen machine architecture. Failed attempts and successful retries remain separate evidence. The compiler's warning policy was not disabled. The XNU compilation still produces numerous warnings.

Rebuilding only directly edited translation units would have left old objects that depended on changed shared headers. The retained dependency records identified 179 affected existing DP361 slots, including 37 directly mapped edited slots. The integration also rebuilt the retained P1 device unit and compiled three new translation units. All 183 current-source object receipts were independently rehashed. The actual recorded dependency paths provided 174 checked occurrences of the changed headers, with no mismatch.

The active DP361 configuration does not include the optional monotonic translation unit. It was not represented as an additional linked object or as a tested optional configuration.

## First strict link

The R90 linker recipe was reused with new output paths, hash-verified input list and regenerated Monterey symbolset metadata. The final input set contains 935 retained DP361 objects, 179 replacements and four additions relative to DP361.

All nine symbolsets were generated by the original Monterey metadata scripts. The three expected disk-service symbols were added to the unsupported KPI set; no existing symbolset entry was removed or changed. The aliases were byte-identical to the retained control. Independent inspection of the linked Mach-O confirmed all three new disk exports and all 35 entries in the candidate x86_64 Unsupported export list. The kextsymboltool executable was unavailable, so this does not establish a full independent executable symbolset check.

The strict link exited 0 with no undefined symbols. The two linker warnings were the same as in the retained R90 link. The kernel is 22,860,344 bytes.

## Standalone regression

The same R90 Broadwell-v2 TCG fixture was used: one vCPU, 512 MiB, the same project-owned HFS root and the same GRUB configuration and guest arguments. Only the candidate kernel changed. This was a separate disposable guest, not a change to the host's boot configuration.

At the 100-second scheduled VGA observation, the screen showed the HFS root mount, the load of the project-owned PID 1 and `XNUL_PID1_624_PASS`. The same screen persisted through the 120-second observation. SMEP and SMAP were reported enabled. QEMU exited 0 after the host requested termination of the observation. This was not a Darwin shutdown test, a measured physical boot duration, or evidence that Apple's launchd ran.

Both hosted hooks were independently found to have zero initial values in the linked image. The fixture did not use a hosted loader. No direct live-memory readback of the hooks was performed.

## Actual target module build

The module stage used the existing central shared sources plus the exact candidate overlay. The first attempt revealed a missing parent FKI header in the integrator's reduced staging copy. The corrected stage retained all 47 source inputs and preserved the unsuccessful build receipt.

Both modules then completed ordinary Kbuild and strict MODPOST against the actual running-kernel header tree. The target symbol table hash matches the earlier target input record.

| Check | fki.ko | xnu.ko |
| --- | ---: | ---: |
| Build exit | 0 | 0 |
| Undefined imports | 156 | 51 |
| Imports absent from the respective export tables | 0 | 0 |
| Compiler warnings | 0 | 0 |
| objtool warnings | 4 | 0 |
| Target vermagic | matches | matches |
| Module signature present | no | no |

The four objtool diagnostics concern the existing hand-written context-switch candidate, as reported in its earlier cloud build. They are retained, not dismissed as evidence of runtime correctness. Neither module imports kallsyms or kprobe. The xnu module depends on fki. The module metadata distinguishes Linux's GPL module classification from the non-GPL loader classification; it is not a substitute for actual source-license and interface review.

## Artifact and evidence identities

| Artifact | SHA256 |
| --- | --- |
| Original DP361 control | `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de` |
| Shared Monterey kernel | `5fa7e50f5dbdc2204644f278a788fb9382b7a0d1656010ff604e90b8ad106da5` |
| Target fki.ko | `9e755b4792c06ae5249b9ef512abc4930927c94d4e7bbef389e8dd061eee6cd3` |
| Target xnu.ko | `41021576c75cef4237f00c6f07ab9f2070f9e00914f0dcb35d49d4a8abf763d1` |
| Final standalone screen | `684536a415740b1f79a7bb143ae4259b34dea54f730f5c7b865c29dbae563330` |
| Integrated build evidence receipt | `115e998c18125a06eee1d006c0db3d1a995b44a681ed5b73a110a787a00a916a` |

These identities identify retained evidence, not available downloads. The underlying private build tree, Apple inputs and unreviewed candidate code are not distributed by this report.

## What the result means

The shared source can now be built into an actual XNU kernel and both actual Hosted Linux modules. The new kernel retains the observed R90 standalone behavior. That removes an important compile-and-link uncertainty from the next functional target.

It does not establish sustained hosted execution, the memory and CPU lifecycle, safe teardown, physical Intel or AMD qualification, Fusion runtime, an ordinary Monterey system disk or Apple launchd. The modules are unsigned and were not loaded. Module signing, the existing provider and protection review, and the remaining license obligations must be addressed without changing the established protection policy. No HOLD, result ordinal or release status is changed by this report.

Claude (Anthropic, Opus 5.5) prepared the separate integration candidate and cloud checks. GPT-6.2 (OpenAI) verified the transfer, reconstructed and compiled the local source set, corrected Monterey compile compatibility, linked the kernel, ran the independent standalone control and built the actual target modules. The maintainer selected the direction, authorized candidate work and retains publication and activation authority.

[The preceding shared-module report](2026-12-09-shared-monterey-module-integration.md) | [Engineering narrative](../../../monograph/dp361-first-complete-shared-monterey-build.md) | [DP361 evidence index](../README.md).
