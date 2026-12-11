# Monterey: from the first root to the real VM code

December 11, 2026. DP361 development snapshot. Incremental source integration, Mach-O links, Linux component builds and process-level tests. No new hosted Monterey execution, release or qualification closure.

The first root was no longer the only problem. Once Linux could own the execution page tables, the next question was how to let the original Monterey kernel proceed through its own startup without taking ownership of Linux's machine state. A clock, a real pmap, a loader and a shutdown path all have to agree about which instance owns a page. The work belongs to both Hosted and XNU Fusion. It is one kernel adaptation, not a separate port for each CPU or deployment path.

## Three successive candidates

| Candidate | Monterey SHA-256 | Linux tree | Build scope |
| --- | --- | --- | --- |
| bsp-owned | `81d2e90359437c88bdd15e3be1a477891d76974bdc8c7e459cba64b3d4faffd1` | `d987e76187d379d1dfd8217963352f7db8c8038a` | Owned entry and IdlePML4 successor |
| bsp-clock | `06a48f44f1b998d04eafe15a4950f1f59f8f98339e5d3cdf8ad7d21c946087ac` | `d111b5ba72a15ad1dd0d0dc03f126fed19334c89` | Shared Intel/AMD CPU, RAW/TSC clock and restricted PTI provider |
| bsp-vm | `dc586e43a6f6c37a6fdf1cd6f2c99455b7572f196468c5173305cdccb4bb0b22` | `0dbdfb789b21e5e6f62e7b8df8652a5fcfb003e0` | Early VM/pmap, late read-only data and resident loader |

The final Mach-O was linked twice with identical bytes. Seven rebuilt objects and 1,111 inherited objects make up the 1,118-object link. It has 23,340 external names and no undefined symbols. These are incremental links, not a fresh public-source reconstruction. The earlier Linux-owned root TCG tests are retained as a separate execution control. The new Mach-O did not run in them.

## The original startup, not another test kernel

The first package connects an actual assembly entry, physical boot arguments and a checked stack to Apple's original `_vstart`. Linux retains the active descriptor and execution-root ownership. A copied and acknowledged IdlePML4 successor is implemented. The loader recognizes the new image and retains the old stage-only fallback. The public DIRECT request is still refused.

The next package adapts the shared x86 machine layer, with vendor-specific discovery where required. AMD uses the existing 17h/19h decoder and actual topology, cache and XSTATE data; it is no longer restricted to two particular models. Intel retains applicable original CPU-family and stepping checks. There were 4,311 modeled preparation cases; actual unprivileged CPUID/XGETBV observations were taken on the Intel development CPU and on a Ryzen 7 5700X under WSL2. WSL2 is not a physical Linux execution qualification. The five PCs in the existing hardware matrix remain separate future test targets, including hybrid Alder Lake, which is held.

The clock binds a generation to a Linux RAW/TSC snapshot, preserving the original Monterey nanotime and commpage conversion. The process fixture checked 100,000 monotonic pairs at a fixture rate. The production interval initialization was adapted to a restricted PTI profile; active PCID/INVPCID and x2APIC policy, CET/IBT, FRED and five-level paging still require appropriate qualification. No host protection is disabled. A missing Kconfig dependency on `USER_RETURN_NOTIFIER` was exposed by the KVM-free target configuration and corrected; offsets were regenerated from the actual configuration.

## The pmap has a lifetime

The original path from `i386_init()` through `i386_vm_init()` to `pmap_bootstrap()` changes page tables and later releases early page-table storage. The new source connects the early pmap operations and Idle table release to Linux-owned publication and invalidation. Linux still owns live CR3, CR4, PCID and TLB state. This is implementation and modeled verification, not evidence that these functions have executed.

One conflict appeared before VM initialization: Monterey clears relocation metadata after the loader has made the Mach-O header read-only. The write was moved into the loader after applying relocations. Another conflict appeared in late-constant data. On x86, `SECURITY_READ_ONLY_LATE` shares an input section with constants and linker-generated data. Rather than making the whole constant segment writable, the existing linker recipe selects 195 object-qualified symbols and places them in two RW/NX pages in `__XNU_LATE`. The other 5,237 recorded constant entries, including GOT entries, retain their read-only placement. The selection is derived from the actual inputs and writer review, not fixed addresses. The original `machine_lockdown()` path requests sealing; the provider checks every XNU alias, including physmap and overlapping large pages, and requires the matching TLB completion receipt before resumption. Process controls reject stale acknowledgments, outstanding CPUs and later writable overlap. The actual CPU flush, indirect writers, `__KLD` clearing and `LINKEDIT` retirement remain open. No AP startup was added.

## The loader must survive the instance

The resident loader can be built without adding FKI imports. The interval path no longer supplies legacy direct service addresses or persistent RAM aliases to the ordinary dispatcher. The bound network and hostcall requests (decimal 816, 817 and 830) use checked Linux-owned copies, and revocation can veto copyout and resumption even after a Linux side effect. Ordinary file options are still refused on this interval path. The ordinary POSIX test demonstrated partial I/O: a short read and a three-byte write before EFBIG; committed bytes were not undone.

The target configuration has neither MODULE_UNLOAD nor MODVERSIONS. Stop and restart belong to the XNU instance, not to unloading the Linux module. A generation-scoped stop, worker join, reference release and cleanup prevent stale requests from reaching a new instance at the same address. Process tests exercised 13 loader unwind paths with the actual Mach-O and reused the same slot and addresses with different generations. They also covered duplicate and stale stops, parallel start, cancellation and late result commit. The provider, TLB and DIRECT behavior in these tests were modeled. No loadable resident module or Darwin instance ran.

## The build result, including the failure

The final target Linux/FKI components passed W=1, partial link and objtool. The loader's six objects and combined `xnu.o`, and the provider's partial link, reproduced byte for byte. Component MODPOST failed reproducibly. All 32 FKI/BH imports have definitions in the provider components; only five have export records in the selected configuration. Fourteen of the other 27 are reachable in the interval path, including initialization and unwind, and thirteen remain in the ELF from ordinary services. The built-in export policy deliberately withholds these names until lifecycle qualification. An earlier stock-target module pair is a different build and cannot be substituted for this one.

| Artifact | Identity or result |
| --- | --- |
| Monterey Mach-O | `dc586e43a6f6c37a6fdf1cd6f2c99455b7572f196468c5173305cdccb4bb0b22` |
| Resident loader object, not a module | `e2fefd678bba615db7e87a2d05218be6500f1699a76343ee369a22a0c6df4fc9` |
| Final engineering receipt | `5d34ef015c35039831392ba5aea63ffa2ff1fd91f34ca34c9ddbb37ffeb2cfbd` |
| Final manifest digest | `5f5f62efd64446321cb12239a1ae0ad09d8be7e2a606cf50a539bdb70beaa76c` |
| Recorded manifest coverage | 1,947 files; 6,804 replay symlinks checked separately |
| Final Linux image | Not built |
| External module | Not linked; 27 exports held |
| DIRECT | `-EOPNOTSUPP` |
| New Monterey BSP / VM execution | Not observed |

The central integrator independently checked the final kernel and receipt identities, inspected the retained export review and build procedure, and preserved the earlier image identity. The implementation team's full manifests and component receipts are retained privately; complete independent source and runtime review remains open. The counts are evidence of the specific build and process tests, not a claim of clean source reconstruction or physical qualification.

## Next real test

The next owner-run incremental Linux build will record its actual image and Module.symvers separately from full external MODPOST, module link and DIRECT. Rebuilding unchanged code does not release the 27 withheld exports. Actual service, timer delivery, recall, drain and hardware TLB qualification must establish the provider's supported scope first. The boot trace must identify the real entry, IdlePML4 acknowledgment, `i386_init()`, `i386_vm_init()` and `pmap_bootstrap()` if reached. Later Mach, BSD and the owned Darwin PID 1 are not implied by the presence of linked code.

The older standalone Intel and AMD PID 1 observations remain valid for their own kernel. Neither the new Hosted nor Fusion path has yet run the original Monterey BSP. No proprietary Apple material is included in this report or approved for distribution. Existing source, licensing and release gates remain unchanged.

## Engineering method and references

The maintainer assigned the linked implementation work to OpenAI's Codex/Astra implementation role, with parallel agents recorded in the handoff and interactive decisions during development. GPT-6.2 performed a separate central identity and scope review. Claude did not participate in these two implementation packages; earlier AFK-derived and independently reviewed work remains credited. Model agreement and session length do not establish functional correctness. The machine still gets the last word.

Sources: [Apple XNU 8020.140.41](https://github.com/apple-oss-distributions/xnu/tree/27b03b360a988dfd3dfdf34262bb0042026747cc), [AFK-surf](https://github.com/AFK-surf/xnulinux/tree/583b9a1e08b3af0f697031c3c7078c930d71162a), [Beringia](https://github.com/cxgreat2014/Beringia/tree/39980d4b397360cd65b0adeff35b8fd8b68dacc5), [independent x86 reference](https://github.com/surprizeattackxx-dotcom/xnulinux/tree/4ba77c84f90dbe7273de22fe2e470df07664a34c). [Prior root report](2026-12-11-linux-owned-execution-root.md) · [Qualification matrix](../../../../docs/qualification-matrix.md).
