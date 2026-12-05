# XNU Fusion: the address is not the kernel

December 5, 2026. DP361 development report, results 21 through 30. Last closed checkpoint CP1359. The active XNU baseline remains unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`.

The previous report ended with a long-term memory pin that never returned. We could have changed the timeout. That would not have changed the memory.

This time we followed the Linux source, changed the allocation backend and tested the actual pages. Then we ran into a more fundamental problem. XNU has an address in mind. Linux has an address space of its own.

## Results 21 through 30

| Result | What was established |
| --- | --- |
| 21 | Pinned Zen GUP/CMA source explains the rejection of long-term CMA pins and a possible non-LRU retry mechanism. Actual short CMA pin and long non-CMA pin passed separately. The internal retry loop was not traced. |
| 22 | Actual 308 MiB non-CMA allocation; full 21,921,792-byte DP361 image staged byte-exactly, 78,848 page identities checked, 28 long-term pins across three ranges, protected bytes retained, clean release. No DMA or entry. |
| 23 | Three independent diagnostic leases, 4/8/16 pages; vector snapshot, overlap rejection, partial export reference unwind, independent revoke and regrant. No production ABI. |
| 24 | Actual partial GUP returned one page, then unwound with all four original reference counts unchanged. Old VMA retained ownership after fd close and unpin. Two generations reused the same guest physical base; stale requests rejected. Threaded map/revoke test does not prove timed overlap. |
| 25 | Linux vmap mapped all 5,352 image pages including gaps, read-only and NX, exact PTE/PFN and byte checks. Original XNU address range appeared unoccupied but was not reserved. |
| 26 | Offline downward rebase to the previously observed Linux alias: all 59,754 64-bit fixups byte-exact; 14 native low operands unchanged. Four invalid destinations rejected without modifying image. Fixed native address literal and Mach-O metadata remain. |
| 27 | Three actual RO/NX Linux spans, four pages, forward/reverse checked translation, 14 negative checks, busy retirement and borrower drain. No concurrent lifetime proof; one missing module description warning. |
| 28 | Separate x86 XNU address service candidate: 27 exact-source Linux userspace checks with UBSan, Mach-O object without unresolved imports, full retained-object link with 1,115 objects. Two preexisting linker warnings. No hosted execution. |
| 29 | Actual candidate native VM-only execution reached VM bootstrap, MAC initialization and machine idle on Broadwell-v2 TCG. PID 1 not confirmed; no equivalent native baseline comparator. |
| 30 | Actual external module modpost rejects unexported execmem allocation/free symbols. Three candidate entry points lack ENDBR64; recompiling their source with branch protection emits all three. No executable map or actual IBT test. |

## The pages have an owner

The original CMA timeout was not erased. The pinned Linux source gives a plausible explanation, and the non-CMA experiment provides a working alternative within its measured scope. There is no evidence that a large contiguous allocation will always succeed. There is also no evidence of a working GPU DMA path.

The partial GUP test is particularly useful: the kernel actually returned one page before hitting an inaccessible page. The cleanup released that exact page. The original four reference counts were 3, 2, 2, 2 and remained so. Revocation is an admission change, not an instruction to invalidate every existing VMA. A surviving VMA still owns a reference; the region must wait.

## An address is not an allocation

The Linux-managed alias was read-only and non-executable. All 5,352 pages were checked. The original XNU image address had no present entries in this guest, but absence of a mapping does not grant ownership of that virtual range.

We applied the recorded 64-bit relocations offline to the alias address observed in that guest. The old native helper still contains a literal base, 0xffffff8000000000, which is not a relocation site. The Mach-O load commands and native thread entry also remain unchanged. Relocating the pointers is not the same as adapting the machine layer.

A small XNU-side address service was written separately from the Linux diagnostic. It validates a declared immutable span, generation, extent and alignment in both directions. The caller still owns the mapping lifetime. The original standalone helpers were not replaced. The complete candidate was linked using the retained baseline objects, not a new clean build. Its SHA-256 is `4457fe6986b5ff6e3aeddc873ce239b2199a5b0bcbdc561358b3669d168ba886`.

The candidate ran in a native QEMU diagnostic. The VGA console showed Darwin 21.6.0, SMEP and SMAP enabled, VM bootstrap done and MAC Framework initialized. Three samples over 35 seconds placed the processor in machine idle, just after HLT. No PID 1 marker was recorded. The screen also reported that RAMDisk was not a kext; its relationship to the incomplete boot is not established. The earlier baseline has only serial output, not equivalent VGA/register observations. No full native regression or hosted entry has been proved.

## The next call belongs to Linux

The module build reached modpost and failed on execmem_alloc_rw and execmem_free. The installed Liquorix configuration retains strict kernel and module RWX, IBT, RETHUNK and SLS. The solution is not to turn those off.

The linked candidate's three external entry points lack ENDBR64. Compiling the same new source with branch protection produces those landing instructions in a separate Mach-O object. That is a compile result, not execution under CET. The object has not been relinked into the kernel. Five pinned Zen source files were retained; the execmem implementation fetch was rate limited during result 30. A reviewed built-in development path is the next technical step, with explicit executable-memory ownership, W^X, entry/return and lifetime contracts. No arbitrary executable alias or native register takeover.

## Reproduction and limits

AFK-surf reference: `c7ae8f629b716f77177ab46d6576bf422a993640`. Zen reference: `093781a37fe2de7f455949068c46dfa4105c9222`. Liquorix 7.3.5-2 control image SHA-256: `5e5946ac155d35a2427b05be7f0a58e1e008b2c576e4e1b03d3ebe9076d20040`. Memory diagnostics use isolated Broadwell-v2 QEMU TCG guests; the native candidate observation uses one vCPU and 512 MiB. No physical or AMD hosted qualification. No candidate code or binaries are released here. The SHA-256 values below identify local evidence receipts, not public downloads.

- Result 21: `8ec2c8283cff2a667afed860d64778129e345dae5df03ced6d27ce20bad8f225`
- Result 22: `e28c994f94195cacd3df099e4ca36c8eb164b75fd7902368dba3c377c137faec`
- Result 23: `8ca73c7f7637fd6a5c23573a77fe9ef52dc402701635e7f52a27473c279b6437`
- Result 24: `c36ea14a3df86d07ef9057de3ab5544a729003c983a51ba8b6850a34ad448951`
- Result 25: `a78b7738c91367b9cccc744a838f39d68f90d6f0d20bc429fb5ee7e95850f39b`
- Result 26: `2d8c1591ff78529ad514adbc4cb847ab6659057ebacf23861a55b8d0fde644be`
- Result 27: `1f7c5a11198b4ced77dcf23c5bcc59e4e45a1911817f96e0f59d9e1edb1db152`
- Result 28: `ddf2cea4df209858e49e547fbd240169b64588f07a8a87930eada7af09f30be0`
- Result 29: `051af5d5b2de9a290fcd76ee3f23b4acffa1586dec63e20783f0c88769bd90a9`
- Result 30: `c3b4931c026b65d419b21271fe4e596a20cb663d989840637ec31776193a27be`

Two of eight scoped desktop milestones remain complete (25%). All five P0 HOLDs remain open. DP362 is not promoted. This report closes the editorial batch, not the technical work. The later Linux baseline result belongs to the next reporting cycle.

[DP361 baseline and report index](../README.md).
