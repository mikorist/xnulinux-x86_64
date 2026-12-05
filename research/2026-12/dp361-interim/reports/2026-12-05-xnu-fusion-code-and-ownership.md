# XNU Fusion: Code and ownership

December 5, 2026. DP361 development report, results 51 through 60. Last closed checkpoint CP1359. The XNU baseline remains unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`.

We can now run two original Monterey routines through our x86 FKI execution adapter. We can also put bytes from the linked Mach-O kernel into their own Linux kernel memory. These are two different experiments. The second cannot yet execute the code it holds.

## Results 51 through 60

| Result | What was established |
| --- | --- |
| 51 | Staged common provider splits prepare, publish, quiesce and release. A pending hostcall is canceled, new workers are refused, an outstanding handle prevents release, and the existing owner joins before final release. Both reference TCG guests pass. |
| 52 | Separate execution admission close from drain. Actual pending CSD and a drain waiter are observed, and the callback completes before release. Both guests pass. No claim that the waiter was forced to sleep. |
| 53 | Original 132-byte Monterey Mach-O CRC32 body and its 1024-byte table enter a genuine Linux ELF carrier with two translated PC-relative relocations, ENDBR and native return handling. Original code, a Linux callback and resumed code run through the x86 adapter. |
| 54 | An actual NMI catches the original CRC loop at body offset 0x50. Native ORC recovers ten kernel frames on each reference guest. This qualifies the native carrier path only. |
| 55 | A separate private non-GPL module runs the original Mach-O-derived strlen and CRC32 on exact Monterey version bytes. Length 121, CRC 0x472dcfbb, ordinary imports only. No FKI call in this result. |
| 56 | Owner-run incremental image 3 integrates reviewed common/channel/hostcall and lifecycle components as built-in code. Configuration unchanged. Both guests boot Linux and shut down, but actual fki_init returns -95. |
| 57 | Native boot-time probes observe the reason: TSC exists and is calibrated, but CONSTANT_TSC and NONSTOP_TSC are absent on both TCG models. The first failed predicate is CONSTANT_TSC. Service preparation and xstate entry are not reached. |
| 58 | Owner-run image 4 and a separate private non-GPL M1 module execute original strlen, a fixed provider-owned Linux callback, then original CRC32. Wrong writable data region is refused; without explicit boot opt-in the call is refused. Both guests unload and shut down. |
| 59 | Map the actual linked Monterey candidate at two distinct RW/NX userspace addresses. Apply 59,754 of 59,768 local relocations per map; leave 14 unsupported 32-bit HIB records unresolved. Entry is rejected. |
| 60 | On unchanged image 4, load the exact Mach-O as inert module data and copy four original M1 text/data ranges into a separate 10 MiB kernel data allocation. Check bytes, relative targets and Linux reference CRC; unload and shut down. No XNU instruction runs from that allocation. |

## Close the door before waiting

The earlier common service tests left a question about admission. If a release waits for an outstanding worker, another entry must not slip in while the owner waits. The revised common provider separates closing the execution gate from waiting for active execution to finish. The diagnostic sees a pending remote callback and a waiter before allowing that callback to complete. It does not prove every possible stop sequence. A worker that needs another entry in order to exit will need an explicit cooperative contract. We will settle that when the actual XNU consumer needs it.

## An ordinary function

AFK's M1 calls XNU's strlen and crc32 on the kernel version string. Those routines have a useful property: they do not need a clock, scheduler, GS-relative CPU state or native machine bootstrap. The independent technical review pointed us toward the native Linux module loader for the first limited execution experiment.

We took the retained Monterey Mach-O object, checked its source and two relocations, and kept the original instructions apart from the precise changes required for a Linux-owned text object. The Linux loader handles native ELF relocations, objtool supplies unwind and mitigation metadata, and the loader applies the processor-specific finalization. This is not a new Mach-O loader. It is the first proof that the particular foreign instruction sequence can run under a legitimate Linux text owner.

A controlled NMI caught the CRC loop on both reference CPU models. The interrupted instruction pointer was in the original body, interrupts were disabled, and the native unwinder recovered the caller chain. This is stronger evidence than a guest that merely survives an NMI. It does not establish active CET on physical hardware or unwind support for an arbitrary Mach-O region.

We then kept the XNU-side diagnostic separate from the GPL provider. The non-GPL native module uses ordinary exports and declares its actual non-GPL status, with the resulting kernel taint. This is a private experiment, not a declaration that the combined work can be distributed.

## The clock still says no

The third dedicated Linux image links the common provider. The configuration is unchanged. Boot reaches Linux PID 1 on the two TCG models, but the production FKI initcall refuses admission. Boot-time kprobes showed the real inputs to the clock check. The processors exposed TSC and Linux had a nonzero calibration; neither exposed the required constant and nonstop capability bits. There was no reason to force those flags or to pretend that a Linux logical nanosecond clock is a physical XNU TSC.

The fourth image adds a private boot-opt-in M1 diagnostic. The provider checks the module's own text and read-only data ranges, retains a module reference and serializes the bounded interval against production lifecycle. Module name and address membership are not authentication or proof of arbitrary code safety. The fixed provider callback is not a general Linux API proxy. On both guests the original strlen returns 121, the callback runs through the actual x86 adapter, and the original CRC32 returns 0x472dcfbb. Without the opt-in, module initialization fails as expected. The production gate remains closed.

Image 3 SHA-256: `19851b3dfec66bc00f4c5003c31e6015939852d6921079948f84932239d52d8d`.

Image 4 SHA-256: `99919440f4566eb3e456f9476e98a797c98052965ad8fd1b001dddddbf5b70a0`.

Both are development images, not releases. PDS, driver configuration and Linux protections remain unchanged. No kernel is installed on the host. Four distinct locally tested dedicated image identities are retained; the owner replaced the initial working-set cap with rolling ten-version retention subject to the global resource and verified rollback rules.

## A different address

The AFK ARM64 threaded rebase handles a different format from the local relocation table in our x86 Monterey candidate. We inspected the actual linked candidate, SHA-256 `4457fe6986b5ff6e3aeddc873ce239b2199a5b0bcbdc561358b3669d168ba886`, and mapped its segments as data twice at different userspace addresses. The 59,754 supported 64-bit local pointer rebases land in actual mapped segments. The fourteen 32-bit HIB records need separate bootstrap semantics; they were not patched. The CRC table's two RIP-relative references still resolve. This is a hash-specific diagnostic, not a general loader for arbitrary input.

The last test carries that same Mach-O image in non-executable ELF rodata. Inside Linux we allocate a separate 10 MiB data region and copy only the original strlen, CRC32, its table and version string, retaining their original image-relative positions. The checks use Linux reference functions. Both guests report successful map, load and unload with `no_entry=1`. PAGE_KERNEL gives the allocation its ordinary data permission contract; we did not independently measure the page table and direct-map aliases in this run.

Ten actual objtool rows from the native control object correspond to the two functions after the specified entry and return transformations, including the end-of-range records. They remain offline. Linux needs both valid unwind lookup and legitimate recognition of the foreign text address. The final runtime address, return-site mitigation, memory permissions, lifetime and NMI behavior still have to agree. We will not register an invented module to make the unwinder find the address.

## Evidence and next work

These SHA-256 values identify retained result receipts, not public binary downloads.

- Result 51: `bd0d7d239fea01497d5a8e1fd0a6354e448e3e816b9478c4330326ae63c6c9b3`
- Result 52: `a4112051ff39cb37302ad5447b045b68a40b699dfa3ce0dc87f250af568b4310`
- Result 53: `cb7f7a6ba26f815e86094a6a9a9369f561d9408127e61471db6c39467af16117`
- Result 54: `04c7bbfe462405a6aba168113e2abdd6ec10774a2dee59c4f1dca345a8e5957b`
- Result 55: `b838e8346221c89936a746af7c372e55b3b790659901dbe39720295ca9231e09`
- Result 56: `1b92a966c72cb97a5c8e7fff32919a8ff6f49d8ab0324ea4244874c49abd32ee`
- Result 57: `4096a59ed6afe40ddd2f86f2fabdaf7152ec7fd3d522a331f7fc9e96b860b5ec`
- Result 58: `e19e2e9d0b4cfc0c26bbd981635a14d93865e9ad8eff1d98101d2cdd4c74da93`
- Result 59: `a81ed640bdfda25ef25b9cc21c5ae1712ca22dc121c83754d84e3da5c8aa1713`
- Result 60: `2d45c2903ee435c23a461da50347fc86e125d98cd77e8b6f3f5f77674ff46204`

The two scoped desktop milestones remain complete (25%); all five P0 HOLDs remain open and DP362 is not promoted. The earlier ELF-carrier execution does not qualify separate Mach-O execution. The next task is legitimate foreign-text ownership with native mitigation and ORC handling, effective permissions and actual NMI evidence. Keep the original strict clock gate and Linux resource ownership. No physical qualification, full hosted XNU startup, installable release or distribution clearance.

[DP361 baseline and report index](../README.md).
