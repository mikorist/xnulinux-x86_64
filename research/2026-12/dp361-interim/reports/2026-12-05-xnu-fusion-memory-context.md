# XNU Fusion: memory, ownership and the way back

December 5, 2026. DP361 development report, results 11 through 20. Last closed checkpoint CP1359. The XNU kernel is unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`.

Giving another kernel memory is the easy part. Taking it back without leaving a reference in a driver is a different problem. And letting another kernel use the processor does not mean letting it take over Linux's interrupt handlers.

We started with two pages. We ended this batch with a 308 MiB allocation, a set of inactive page tables, a test of Linux's floating-point context, and a long-term pin that did not return. The last observation matters as much as the others.

## Results 11 through 20

| Result | Evidence and scope |
| --- | --- |
| 11 | Eight isolated Liquorix guest VMA and FOLL_LONGTERM pin lifetime cycles on the small owned allocator, 16 busy retirement rejections, release after unpin. No DMA qualification. |
| 12 | 32 coordinated cross-thread generation retirement cycles, 31 stale-generation groups rejected; no immediate physical address reuse observed. |
| 13 | Eight bounded single-buffer lease cycles, seven stale-cookie groups and 16 busy revoke rejections. Diagnostic wire only, not the production multi-buffer ABI. |
| 14 | Pinned AFK XnuDrm source review found a stale HELD decision between query and lock reacquisition. Original expected-negative and minimal unchanged-wire candidate positive in deterministic source-extracted UBSan tests. Not integrated or runtime-qualified. |
| 15 | Two actual CMA-backed 24 MiB allocations, byte-exact DP361 staging, every page checked, busy retirement and stale/out-of-range rejection, unload and shutdown. |
| 16 | 308 MiB CMA region, exact image at a 1 MiB logical offset, 78,848 physical pages checked, 256 MiB diagnostic workspace touched and read, 29,437,952 bytes headroom. Boot data not populated. |
| 17 | Exact native boot tables cover the first 4 GiB; 14 low operands outside the actual owned guest region. Inert four-level table software walk translated 5,249 image segment pages and rejected 359 holes. No active mapping. |
| 18 | 256 cooperative Linux FPU syscall round trips on four virtual CPUs preserve all 16 user XMM registers and MXCSR, with IRQ/preemption restoration. No foreign world switch. |
| 19 | Four affinity-pinned processes, 512 AVX/YMM, x87 control and single 80-bit value, MXCSR round trips; no-AVX negative control rejects before AVX instructions. No full XSAVE comparison or measured simultaneous critical-section overlap. |
| 20 | Large CMA shared VMA and byte check pass; long-term pin does not return before bounded guest deadline. Initial 45-second timeout and instrumented 18-second timeout retained. No clean teardown or root cause established. |

## Memory is not just the image

The 21,921,792-byte image is not a complete Darwin memory budget. Result 16 reserves the image offset, boot-args and EFI map slots, a source-derived estimate for native early page tables, and a diagnostic 256 MiB working area. The sum is 293,523,456 bytes; at least ten percent headroom and 2 MiB alignment give 322,961,408 bytes (308 MiB). Linux's memory budget is separate. Ramdisk, device tree and framebuffer are absent, the boot slots are empty, and the working-area size is not a verified Darwin minimum.

Original Monterey boot_args is 4,096 bytes and its EFI memory range descriptor is 40 bytes. Several boot addresses are 32-bit fields. The embedded native bootstrap maps the first 4 GiB with 2 MiB leaves. A Linux host already owns much of that memory. The diagnostic alternative was never installed in CR3; its leaves were read-only and NX. The 14 original low references have not been relocated for hosted entry.

## The processor still belongs to Linux

AFK-surf's ARM64 machine layer retains Linux's per-CPU base. On x86, XNU uses GS-relative references in C, context-switch assembly and trap entry. Native vstart and descriptor/syscall initialization also write CPU state Linux owns. Changing a C accessor is not enough. A real hosted machine layer must preserve Linux's per-CPU, entry, interrupt, stack and TLB contracts without pretending that a successful test of the Linux FPU API constitutes an XNU world switch.

The two virtual CPU configurations report xstate masks 0x7 and 0x3, with sizes of 832 and 576 bytes respectively. The positive test deliberately changes AVX, x87 and MXCSR state inside the supported Linux FPU ownership interval, then checks the user registers on return. The negative configuration refuses the AVX operation. No foreign register context was installed.

## The test that did not finish

The larger CMA allocation passed the memory tests, but combining it with the previous foreign VMA and long-term pin path produced a timeout. The instrumented run reached these markers:

```text
XNUL_CMA_PIN_OPEN_BEGIN
XNUL_CMA_PIN_OPEN_END rc=0
XNUL_CMA_PIN_USER_MAPPED
XNUL_CMA_PIN_BEGIN
```

No return marker from pin_user_pages_fast with FOLL_WRITE and FOLL_LONGTERM followed. Both QEMU invocations ended with timeout exit 124. We have localized the observation to that call boundary, not established a deadlock or its cause. The original small-allocator pin result remains valid for its own scope. Neither proves a working GPU DMA path. The next investigation is the pinned Linux GUP and CMA migration implementation, including supported alternatives that preserve stable ownership. Do not bypass long-term pin restrictions.

## Reproduction and boundaries

AFK-surf reference: `c7ae8f629b716f77177ab46d6576bf422a993640`. Liquorix 7.3.5-2 guest image SHA-256: `5e5946ac155d35a2427b05be7f0a58e1e008b2c576e4e1b03d3ebe9076d20040`. Guest tests on diya used QEMU TCG, Broadwell-v2, four vCPUs, no network or disks; larger CMA tests used 1,280 MiB guest RAM and a 384 MiB CMA pool. Context tests used 848 MiB. These are diagnostic choices, not production sizing or latency measurements. TCG did not expose PCID, INVPCID or TSC deadline. No physical host module load, no weakened protections, no released candidate code or binaries.

The source and evidence receipts remain in the development archive. The following SHA-256 values identify reviewed receipts, not public downloadable artifacts.

- Result 11: `76bac12af13089dc274138d5d45b5509d82c00ad37f80321a4f4ce464e6eacd5`
- Result 12: `bc9bc866d2f7b88c6977d65b6ff3421083d862e3e37d566e141ddef5ed71bf43`
- Result 13: `731bc4afd4f6cd9379130682c87659307d668dcd0322f47ff9c32d77b9d65198`
- Result 14: `72d3f7037fd2e07a890325eb1547547794be7b2b2db1125ffafbdb44212af939`
- Result 15: `8bb12fa5660aead1a8b8c94d48c1c2eb5149939f63d85a5aee9692b7787bcd9f`
- Result 16: `e626969e921a57442e574f3af0e35a95fd74e30dd5b41ab8ae6cfd61d20c2d74`
- Result 17: `0a70d220ced34dc6d14f014d1e591b5f84ba6940851a5cc859b617f00d5a1641`
- Result 18: `829331d33b28b512fa42f0099d75ae3b3e670aff02bd5ece63ff262ebd08e0a8`
- Result 19: `dc26947b4f3b7c2a18e993c3ac5d7dcf99c9dcc4142b1510d07ca2388c194aa6`
- Result 20: `5bfdf5d436f80576f244fd63397b42b5421dc5691bd8f4be668ee7f7ca89dc89`

Two of eight scoped desktop milestones remain complete (25%). This is not overall system completion. All technical, physical, clean-source and source/license HOLDs remain open. XNU Fusion is a planned product of XNULINUX, not a qualified installable release. Linux retains the hardware and drivers; GNU GRUB starts the planned Linux/FKI platform, with a separate XNU payload. Attribution and component licenses remain as stated in the [previous report](2026-12-05-xnu-fusion-fki-v5.md).

[DP361 baseline and report index](../README.md).
