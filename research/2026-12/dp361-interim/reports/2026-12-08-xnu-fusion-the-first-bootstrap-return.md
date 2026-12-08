# XNU Fusion: The first bootstrap return

December 8, 2026. Extraordinary DP361 development report, results 81 through 87. Last closed checkpoint CP1359. The DP361 XNU research baseline and earlier reports remain unchanged.

The interesting line in today's log is not the one from the compiler. It is the line from Linux after the XNU entry returned.

## From the last report to Build15

Results 81 through 86 established the ownership and failure-handling prerequisites. They did not establish that the hosted XNU kernel could execute. The intervening clock integration and diagnostic cleanup were recorded separately while result counting was paused.

| Result | Verified scope |
| --- | --- |
| 81 | Exact CPU relocation and bootstrap ownership validation; malformed inputs refused in component tests. No live entry. |
| 82 | Loader-owned sealed-image and root lifetime, one-shot claim contract and component tests. No executable transition. |
| 83 | Host-owned boot descriptor, command lifetime and logical generation; bounded component tests. No live entry. |
| 84 | Expanded direct execution and unwind frontier; unresolved dependencies kept explicit. |
| 85 | Original hosted panic boundary and Linux owner-side recording component; link and component checks, not live recovery. |
| 86 | Isolated native exception fixture and before/after controls on an earlier Linux image. No XNU entry; parent HOLD remains open. |
| 87 | Exact Build15 checked early startup and logical pmap return to Linux in isolated TCG, two negative controls and one positive observation. |

Build10 booted Linux through the production FKI raw-clock admission path. Build11 prepared and sealed the hosted image without executing it. Build12 incorporated the diagnostic cleanup and passed pinned-image NX preparation on two emulated CPU models. Build13 refused its attempted entry before the world switch. Build14 corrected the containing-page claim, returned from its checked preparation prefix and subsequently passed scoped terminal-state/owner readback. These were real advances, not seven ways to describe a successful link.

## What changed in Build15

We retained the original Monterey startup dispatcher and the AFK-surf hosted ownership model. The checked entry now continues through packing preparation, the original startup callbacks, and logical pmap preparation. Linux retains control of the machine and the backing memory.

The first static traversal produced a 4,288-atom overapproximation. Claude's subsequent conditional analysis reduced that to 94 atoms with documented assumptions and generated the corresponding execution and unwind metadata. A feared early SMR allocator dependency did not require a replacement allocator in the scoped configuration: the original pre-VM path was retained. The analysis is conditional, not a claim that all possible failure branches have been dynamically exercised.

GPT independently checked the staged inputs, prepared the guarded owner build, and compared the linked metadata against the retained baseline. The project owner ran the incremental Linux build and the isolated test batch. The build completed without a reported compiler error or warning. The linked foreign unwind table matched the 606 generated rows; normalized ORC coverage for 65 previously reviewed native functions matched Build14. Those are scoped static results, not blanket exception or runtime qualification.

## What the machine did

One disposable, sequential QEMU TCG batch on the Intel development host, Broadwell-v2, two virtual CPUs and 2 GiB guest RAM, no persistent guest disk or network. Three clean Linux shutdowns:

| Case | Observed result |
| --- | --- |
| Missing preparation | Refused with -EINVAL before NX seal; no checked return |
| Invalid RAM request | NX preparation completed, then request refused with -EINVAL; no checked return |
| Valid early entry | Checked return success, no recorded fault or rollback alert; Linux PID 1 and clean poweroff |

The positive run reported:

```text
[3.024439] fki: pinned hosted image sealed NX; no foreign entry
[3.278176] fki: early XNU preparation returned successfully; image NX, instance retained; no scheduler or Darwin boot
XNUL65_PID1
[3.775157] reboot: Power down
```

The checked entry can return success only after the original startup dispatcher reaches LOCKS_EARLY and the logical pmap preparation succeeds. That is why the observed return matters. The log is Linux's report of the checked call and internal mapping verification, not a direct trace of every XNU callback or independent enumeration of page tables. The entire batch took about 22 seconds of wall time; this is not a performance benchmark.

Exact identities (private retained artifacts, not distributed downloads):

- XNU link-only payload: `61c0e07cccc3d6c91ef0fdd0960444754f36449a9f66e85a8f7a9c1509c353c2`.
- Build15 Linux bzImage: `c5d057d13b7646a2837a5a2bd8735a25ac68ad2e66a84e48fe499a09b321a2dc`.
- Build15 vmlinux: `58edb516117d77de0b21fca1de65aa8acce046520403b31ee777a4bc1a1748b6`.
- Linux configuration SHA256 unchanged from Build14: `b13b7ba331efd92de60a42713a6993f81f62073e3ce739b3c048237ce19aac2e`.
- Reviewed result receipt: `62f12f364b993093ff5e09d1e1249492ce697a84264715dc1bf31a0b171840a7`.

## Where we are now

This is early hosted execution, not a completed XNU boot. Linux PID 1 is not Darwin PID 1. The XNU scheduler, Mach/BSD userspace, launchd, Monterey Recovery and the desktop have not been demonstrated by this test. Independent terminal-state readback for Build15, expanded failure-path and exception behavior, AMD hosted runtime and physical qualification remain open. The earlier Build14 readback is not silently transferred to Build15.

Next: verify the distinct terminal owner state as needed, then follow the actual next startup and clock-init consumers. Keep the original initialization order and Linux ownership. BaseSystem First remains the intended first graphical Darwin target after its prerequisites.

The desktop milestone index remains 2 of 8 scoped milestones. All existing HOLDs and release/license gates remain. This extraordinary report closes the publication pause, not a technical HOLD. Subsequent reporting resumes every ten significant verified results; historical ordinals remain intact.

## Record identities

Hashes identify retained private result records. No proprietary payload or private build tree is included.

| Result | SHA256 |
| --- | --- |
| 81 | `6e0b24a7a70510ee7548f8e00273bfbb22f34f92ae0dbae825654c813be008f6` |
| 82 | `ef2d188386e13422a2224ad4771cef6064ada7e133782fc549a018e4cb8f3f90` |
| 83 | `0405d68b77b07b3f8fa48a23fb0953d530f41a32a8276a647272e23a09a95faf` |
| 84 | `6ccb734f61b7c39d7d142ab06f2360e6ea44b88f9014703a44ad1c4e6b1fe3a5` |
| 85 | `136e83ec9b46a2ac7ab72bf6a5cd3e7da6105173dd84e0ffbef9ca111bd79360` |
| 86 | `ee32dd0a399f4eb455c82233ebfdf654510d9f393406a23734a82a2367462fbb` |
| 87 | `62f12f364b993093ff5e09d1e1249492ce697a84264715dc1bf31a0b171840a7` |
