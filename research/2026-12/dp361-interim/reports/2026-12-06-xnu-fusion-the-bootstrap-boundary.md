# XNU Fusion: The bootstrap boundary

December 6, 2026. DP361 development report, results 71 through 80. Last closed checkpoint CP1359. Baseline: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`. Earlier reports remain in the record.

The linker has done its job. That does not mean Linux can call the kernel.

We have to know what the first XNU function calls, what it reads and writes, and who owns those addresses. Linux must also be able to unwind through the foreign code. It is still Linux's machine.

## Results 71 through 80

| Result | Verified scope |
| --- | --- |
| 71 | 81 affected generated-function owners rebuilt with corrected Clang; one historical object transformation reproduced, 1,038 inputs reused. All 1,119 link inputs verified. All 89 generated C++ direct returns eliminated in the linked scan. Link only. |
| 72 | Native EFI, VMX and stack-switch code isolated from hosted executable intent; copied FIFO code retained in a separate native section, ten descriptors preserved. New offline rebase agrees byte for byte. Linear hosted text scan finds no raw returns or indirect instructions; not a reachability proof. |
| 73 | Three actual entry functions reconstructed in ELF analysis carriers, 1,570 linked bytes and 13 external branch relocations restored independently; 16 ORC rows, including three terminators. Debug-frame alone misses restored epilogue state. |
| 74 | 34 additional intervals, including all 23 early startup callback targets. 8,637 bytes and 228 ORC rows. Three initial failures resolved by correct original noreturn identity. No callback execution. |
| 75 | 38 of the next 39 direct callee intervals pass reconstruction and objtool. Native bzero CLD is rejected; panic noreturn analysis carrier passes on retry. Cumulative 75 functions. Original kprintf reads the native GS-base MSR. |
| 76 | Staged XNU hosted kprintf and private Linux byte sink compile. Host sink keeps output in owner storage, flushes on normal return; no native GS/MSR/serial access in hosted kprintf. Host raw link and objtool pass; XNU compile reports 246 warnings. No live provider binding. |
| 77 | Coherent relink integrates logging and three DF-preserving memory assembly units. All 1,119 inputs checked, 1,115 unchanged. Five extracted memory routines pass objtool and 296,064 isolated libc-reference comparisons, including overlap and DF checks. No kernel execution. |
| 78 | Exact new image tables: 59,747 local abs64 relocations, 14 unchanged native32 fields, 49 header fields, 18 recovery pairs, 10 FIFO descriptors and 35,302 native rel32 edges. Independent whole-image reconstruction agrees. Three Linux components and combined objtool pass. NX preparation only. |
| 79 | 82 exact function intervals reconstructed, 560 ORC rows (378 CALL, 182 undefined). Static lookup checked at every byte of the 21,983,232-byte span: 21,267 accepted, 21,961,965 rejected. No live registration or execution. |
| 80 | Actual startup table and comparator/formatter/dispatcher target provenance examined. All 2,724 records, 88 distinct ENDBR64 callback targets and 23 early ORC targets checked. Actual extracted sort and comparator pass 65 permutations and 177,060 record comparisons; 562 early records retained. No callbacks invoked. |

## Keep native code native

The compiler correction from the previous report was applied to the whole affected group. The original linker accepted the new kernel with no undefined symbols. EFI and VMX instructions, the native continuation and startup stack switches and FIFO copied code belong to different execution contracts. The seven native-only pages are intended to remain RO/NX in the hosted map. The FIFO descriptors still point to the original copied bytes. We do not make those pages executable just because they are in a kernel image.

The same distinction applies to flags. Linux enters ordinary C code with DF clear. The old backwards copy routine used STD and REP; the hosted assembly now walks backwards explicitly. Forward copies retain the original DF-clear convention. Original recovery labels remain. The isolated comparisons cover overlapping and nonoverlapping buffers, not native page-fault recovery, timing or the full kernel.

The current linked candidate is R77, SHA-256 `d165217ce90fa6e6d4dfdf9cb34e89ba96b6aacc2f390ca8640de0db32ff47d7`. This is a link-only image, not DP362. Its loader reconstructs a 21,983,232-byte image offline; bootstrap permission intent is 986 RW/NX pages and 4,381 RO/NX pages; the RW/NX total includes the 139-page original late-const write interval. No live mapping or executable admission of this image has been demonstrated.

## Unwinding the actual instructions

The linked Mach-O has only two native trap FDEs in eh_frame. Most retained objects have debug_frame, but the original entry epilogue restores RBP before its return branch and the available frame description does not express that transition precisely. We reconstructed the exact linked instruction intervals in analysis-only ELF carriers, with external branches represented by relocations. Independent reconstruction verifies the bytes and branch destinations. Linux objtool then derives ORC for those actual intervals.

There are 82 intervals totaling 22,142 bytes. Only 21,267 bytes have accepted CALL state; the remaining in-range bytes are undefined. The static lookup explicitly rejects gaps. A Linux unwinder integration must distinguish a foreign-owned address with no accepted ORC state from an unknown address, rather than silently falling back to a guessed frame pointer. Nothing is registered yet. These carriers are not kernel modules for executing foreign code.

The startup table has 2,724 records, each 24 bytes. We found the actual comparator argument and record width in the bootstrap call, the formatter sink in kprintf and the callback and argument loads in the dispatcher. Local def/use inspection covers 19 qsort and 24 formatter indirect sites; it is not a complete control-flow, alias or dominance proof. The isolated sort harness uses the extracted code and userspace-only thunk shims. It compares against libc, checks the multiset and canaries and preserves every early record. None of the callbacks is executed by that test.

The log sink is deliberately small and private. XNU provides characters, not Linux pointers or a Linux logging context. The provider checks the execution owner and stores bytes until normal return. Overflow and nontext output are reported. Panic and invalid-context loss handling still need their own contract; switching stacks alone does not release the host resources held across an entry.

## BaseSystem First

BaseSystem First is the next graphical Darwin target after hosted kernel prerequisites. We intend to boot version-matched Monterey Recovery before the full desktop. The optional XNU Fusion USB profile will use standard GNU GRUB, Liquorix Linux, FKI and our separate XNU, then a user-supplied BaseSystem image. Generic XNULINUX hosted installations retain the existing AFK-surf prepared-system-disk workflow. No proprietary Recovery image is included; user-supplied Apple software remains subject to applicable license restrictions. Recovery boot, installation, USB layout and physical operation are not yet qualified.

There is no need to write a second graphical installer merely because we have a different boot path. If the version-matched Recovery userspace and original installer can operate correctly and lawfully on the qualified platform, the installer can do its own filesystem work. That remains a research question.

The intended boot sequence is GNU GRUB, Linux/FKI, our XNU, BaseSystem, launchd and the Recovery GUI. Test storage, input, network and graphics separately, then the installer and its subsequent reboot stages. The boot medium would have a documented writable location for user-provided Recovery files; an ISO9660 filesystem by itself is read-only. Actual media construction, kernel collection compatibility, APFS volumes and snapshots, target disk provisioning, rollback and selection of the final root require verification. No OpenCore dependency or conventional VM is intended for the product. The existing generic hosted workflow remains intact.

## What remains

The direct frontier, indirect targets and their data lifetime, actual CPU and boot descriptor ownership, native fault and panic resource handling, complete executable admission and ORC registration, early page stealing/mirroring and final late-const sealing remain open. The last runtime-tested dedicated Linux image is still image 7, SHA-256 `f3e6c2aa4a72bd3bcac6e923c0ad2779c659a1c34faf637d9257d4720c2b15b4`. The production clock gate still refuses. No new Linux boot, physical qualification, distribution clearance or desktop milestone is claimed by these ten results.

All existing HOLDs remain open. The desktop index remains two of eight scoped milestones, not a time estimate.

## Record identities

The following hashes identify the private reviewed result receipts, not distributed binaries or public reproduction kits.

| Result | SHA-256 |
| --- | --- |
| 71 | `4a3a93dbf262e866dfc744e16bef017c139a8baa80432cb0e042512e121900f1` |
| 72 | `bd061b6487a6c1c7052ba312ec5055a6aec5b38675b4cf092301244dea01838c` |
| 73 | `591b44bc8dc2888d3a6cb0c97a39abf6947f6c4dfa37724c1835fba6bc67e9ee` |
| 74 | `0a91d22b40ea72196895ec431fa2dd536c0f72e571646769d541947a941775f2` |
| 75 | `bfffea37c94b42a244e0e65c2f44c8a8fc23abff323ede23570a0da382fbb233` |
| 76 | `c2c19f6bcef8d524f7e86d0252a4d38a70da7cfc701acf2d1a5c20382660ce53` |
| 77 | `061a10851f4fe23cf03ae1e3b900eb22c659f32fa0fb9d7c054b4a745dfdbf82` |
| 78 | `e716d22c1552c9918fa153f0a93705416d5d0445d91475e82e7f50dcffeb74a4` |
| 79 | `401de7f90801bf72904332db81180817976bb6eb3aec83c214d034596813b216` |
| 80 | `c56786135a25f2b93722dca3083d646d5ee11d04b54504ee1c5e2d19372b9d37` |
