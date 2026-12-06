# XNU Fusion: Building the kernel

December 6, 2026. DP361 development report, results 61 through 70. Last closed checkpoint CP1359. The DP361 baseline remains unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`. This report supersedes the earlier editorial snapshot as the current account of progress. The earlier snapshot remains part of the record.

We have a newly linked hosted Monterey kernel. We also have a Linux memory provider that has run on both reference processor models. What we do not have yet is a boot of that kernel under Linux.

The small experiments were necessary. The next job is to put their results to work in the same kernel.

## Results 61 through 70

| Result | Verified scope |
| --- | --- |
| 61 | Dedicated Linux image 5: actual separate Mach-O map and effective page/alias permission checks, native return finalization, scoped text and ORC lookup. Two TCG models. No foreign entry. |
| 62 | Image 6: original Monterey strlen and CRC32, fixed Linux callback, actual NMI in the CRC body, 12 ORC frames on each reference TCG model, continued execution and controlled return. Six guest exits zero. Production FKI init returns -95. |
| 63 | Original qsort and startup comparator sort 2,724 real records in private Linux userspace. Complete record multiset and code preserved. No callbacks invoked. |
| 64 | Original PAL and simple-lock initialization, 39 checked pointer relocations and 28 initializations across two private userspace observation runs. No acquisition or phase advance. |
| 65 | Image 7: native Linux logical RAM provider, PMD physmap and 128 GiB sparse VA reservation, actual last-page bidirectional alias and cleanup; disabled and 32/64 MiB capped runs on both reference TCG models. Production FKI still refuses admission. |
| 66 | Coherent hosted XNU build: 163 newly compiled units, 956 exact reused objects, 1,119-input Mach-O link, no undefined symbols. Link only. |
| 67 | Exact new image loaded and rebased offline; independent full byte reconstruction agrees. 59,747 local 64-bit relocations, 14 native 32-bit operands unchanged, 35,212 decoded native thunk references. Numeric target address, not a live Linux mapping. |
| 68 | Actual linked startup writes conflict with an early read-only seal of DATA_CONST. Staged phase-aware NX loader and provider compile, link and pass host objtool; final lockdown handoff and foreign unwind remain open. |
| 69 | Pinned Clang source and actual generated IR identify a missing per-function return-thunk attribute. Corrected copied IR produces the native return branch and retains ENDBR64. Patch applicability checked. |
| 70 | A separate incrementally rebuilt Clang compiles four real Monterey C++ units. Selected generated functions contain no raw RET; eight return-thunk relocations and ten ENDBR64 observations. Explicit keep/extern and ordinary on/off controls pass. Not a complete kernel rebuild. |

## Memory belongs to the machine

Linux owns the physical pages, the actual virtual reservations and the hardware. XNU still needs its own page inventory, page tables, zones and virtual memory accounting. We keep that distinction rather than pretending that the addresses in a Mac linker script describe a Linux machine.

The seventh dedicated Linux development image exercised the logical RAM provider on Broadwell-v2 and EPYC-Milan-v1 under QEMU TCG. With 2 GiB guest RAM and CMA disabled, the explicit 32 and 64 MiB caps returned those amounts of memory. The 128 GiB window was a sparse virtual reservation, not 128 GiB of committed physical RAM. Actual PMD coverage was observed for the small pool; no 1 GiB mapping or 4 KiB fallback was demonstrated. Bounds, stale generation, duplicate alias and incompatible lease checks rejected invalid requests. The alias could be read and written in both directions, then removed. The guest shut down normally.

Image 7 SHA-256: `f3e6c2aa4a72bd3bcac6e923c0ad2779c659a1c34faf637d9257d4720c2b15b4`. Seven distinct locally runtime-tested dedicated Linux image identities are retained. The caps are test inputs, not a product RAM budget. Linux remains the owner; a logical XNU physical address is not a DMA address or permission to program a device. The strict production clock gate still returns -95. No physical or full hosted qualification follows from these tests.

We're not two guys from the local computer club hacking this together for kicks. The RAM budget comes from the machine, not from a number we pulled out of a hat.

The XNU-side integration adapts pointer packing to disjoint image and heap ranges, prepares zone metadata and kernel_map for owned virtual space, and prepares a software PML4 root without installing XNU's CR3 on Linux. The staged entry carries CPU and memory context through the existing execution adapter. Actual early page stealing, Linux mapping synchronization, KEXT address ownership and the VM startup path still need work. The memory lifetime binding is one-way for the initial candidate; full-instance teardown is not yet admitted.

## A whole kernel, not a pile of objects

The owner ran the coherent XNU build. All 163 affected compilations completed and the linker accepted 1,119 inputs. Independent checks covered 1,119 link input hashes and 495 batch hashes. The four hosted entry, CPUID, packing and pmap bootstrap symbols are present. The image has no undefined symbols. Two linker warnings remain, and two unchanged helper objects have incomplete independent transitive dependency evidence.

New hosted candidate SHA-256: `925adc733f4ac2f87e4a827073fac56f8aeaa4ca56a29cf0a959014528a5d9cc`. This is not a promoted DP362 and not the original DP361 booted image.

The offline loader reproduced every byte of the 21,979,136-byte mapped image at a numerical target address. Its new relocation and native call-site tables belong to that exact hash. An NX-only firmware loader candidate checks the exact image digest and size, copies the segments, rebases local pointers at the allocated base and slides 47 Mach-O header address fields. Those Linux-side components compile and link; the new loader has not allocated or executed this image in a guest.

The original XNU boot order exposed a mistake in our earlier protection plan. The linker puts startup_phase and packing metadata in DATA_CONST, but XNU writes them during initialization. Monterey calls machine_lockdown after its final bootstrap writes. Our candidate therefore preserves the exact 139-page late-const range as RW/NX during preparation while sealing other nonwritable ranges RO/NX. No page becomes executable at this stage. The eventual host seal must occur at the original boundary, with the appropriate quiescence and checks. It is not implemented yet. We will not make the whole segment permanently writable to get past the first fault.

## The compiler has a say

The linked image still contained 98 direct returns and four indirect instructions in the inspected text. Eighty-one returns were in generated C++ constructors and eight in block helpers. The remaining instructions include FIFO assembly, EFI, VMX and continuation/startup code. A linear disassembly is not a reachability proof.

The compiler commands already had the return-thunk and branch-protection flags. Reading the pinned Clang 24 source and generating IR from the actual OSMetaClass.cpp unit exposed the reason: the return-thunk attribute was guarded by the presence of an AST declaration. The compiler-generated constructor had no such declaration. The module flag was there, but the function attribute was missing.

We changed the condition in an isolated copy of the source. A copied actual IR test first established the backend effect. Then an incremental compiler build replaced one CodeGen object in a copied archive and linked a separate compiler. The original installed compiler remained unchanged. The actual OSMetaClass, OSObject, OSArray and OSKext translation units compiled with that frontend. In the selected generated functions the direct returns disappeared, the expected branch relocations appeared, and ENDBR64 was retained. Explicit per-function keep and extern policies and ordinary flag-on/flag-off controls passed.

This is a real compiler correction with a bounded regression, not proof that every affected function or the whole kernel is ready. We still need the grouped rebuild, native assembly decisions, fresh image metadata and real foreign ORC coverage. Host objtool does not certify the unwind behavior of unrelated Mach-O text.

## Evidence and next work

The following hashes identify retained result receipts, not public binary downloads.

- Result 61: `248afa7ffac14ff267b574f26a6bc318c43c888d07ef6f210dad8a85db67559b`
- Result 62: `2c43b368dccb767d237aab68eb7ae9b0fff15ed2ec15650b40037c824d208b0e`
- Result 63: `0cae959b477fb55050f4d34a59cdc2f34e7f7e0aca82cc09914e3115d15bcf09`
- Result 64: `c9b0f34af0822dcf5af75fb896aa46a0774baccd068aee550d933f745529ced0`
- Result 65: `295afaeb9e453accae2af812c99fa8435e92e2fc887cbf975f352dd95ed714da`
- Result 66: `479283a16e47569af8d68d4486fad660099bc37b52edf64b7087ad96a82b3507`
- Result 67: `23f21567fbf7836b8c87aa824f2400bfa94f0119a3f861dd97dbf3d29e3b98cb`
- Result 68: `08e71c34eaf3ea7af1c6dc74305569a21af4349ef4af7b47f41a1a8145bfcf68`
- Result 69: `f24a7d7a43c49691501770ed1b12d00160459aefbd7dfcdbe2dc97935ec9e552`
- Result 70: `ca7e9df981ec7777d2adec2c9f1ed5b492159717d530003edba8570a82bb3cb4`

The desktop milestone index remains two of eight (25%). All five P0 HOLDs remain open. The immediate target is a real bounded hosted entry through the software PML4 bootstrap, followed by VM initialization, Mach, BSD and the first controlled Darwin program. Linux keeps hardware ownership and its protections. Native standalone GNU GRUB remains a separate diagnostic and qualification path; the intended XNU Fusion product uses the dedicated Linux/FKI package. No installable release, full hosted desktop, physical performance or distribution clearance is claimed.

[DP361 baseline and report index](../README.md).
