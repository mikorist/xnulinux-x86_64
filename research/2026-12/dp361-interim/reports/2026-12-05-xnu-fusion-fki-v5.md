# XNU Fusion: two kernels, one system

December 5, 2026. DP361 development report, results 1 through 10. Last closed checkpoint CP1359. The XNU kernel is unchanged (`574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`).

We have a name for the system we are trying to build: XNU Fusion. XNULINUX remains the project. A PC does not need two sets of drivers merely because two kernels run on it. Linux already knows the hardware. Let it do that job, and let XNU do its own.

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, then integrate the qualified GPL provider directly into the production Linux kernel. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

Liquorix is the owner-selected primary development and production Linux candidate, not a qualified final binary. The existing 7.3.5-2 reference maps to package tag 7.3-7 and Zen tag v7.3.5-lqx2. Keep the integration patch set small, retain broad driver coverage and host protections, review applicable upstream updates, and compare against independent Linux controls. The final configuration and performance must be measured on Intel and AMD.

Project and integration: XNULINUX / Mikorist. Linux platform: Liquorix / damentz (Steven Barrett) and Linux contributors. FKI and hosted reference: AFK-surf. Darwin kernel: Apple XNU and its contributors. Preserve original component names, notices and licenses; attribution is not endorsement. Product name clearance and distribution rights remain open.

## Ten verified results

| Result | What the test actually established |
| --- | --- |
| 1 | Original Mach traps, commpage CPU identity and timebase execution in owned CPL3 PID 1 fixtures on Intel Broadwell-v2 and AMD EPYC-Milan-v1 QEMU TCG models, both on one development host. Not physical or hosted execution. |
| 2 | Original Mach RPC providers linked; static zero-import IPC executable linked. IPC runtime not yet demonstrated. Duplicate Mach VM entry provider excluded. |
| 3 | Actual DP361 Mach-O staged in writable userspace: ten segments, 21,921,792 bytes, checked against an independent byte oracle. No executable mapping. |
| 4 | Offline relocation decoder: 59,754 64-bit local rebases at deltas zero and 2 MiB; 14 low 32-bit boot operands retained. Not a bootable relocated image. |
| 5 | Reused upstream bounded symbol/permission checks. Native x86 vstart and i386_init are present; ARM hosted entry symbols are absent. Entry contract remains open. |
| 6 | Actual AFK FKI v5 common, hostcall and channel objects compile and relocatably link against Liquorix 7.3.5-2 and Debian 6.12.118 headers. One Linux I/O header fixes the Debian declaration. Eight internal backend hooks missing. |
| 7 | Candidate ordered TSC and Linux-calibrated frequency provider, overflow-safe deadline arithmetic: 100,252 synthetic cases under UBSan. Six common backend hooks remain. No live clock qualification. |
| 8 | Candidate owned Linux page allocation and reference provider, hostcall range and re-read checks. Both header targets link partially; four common hooks remain. |
| 9 | Review corrections for signed file I/O offsets, XLATE address wrap and version metadata. 100,049 synthetic arithmetic cases match a 128-bit oracle. Both targets compile and partially link. Review incomplete. |
| 10 | Actual isolated Liquorix guest test of the new bounded memory provider: 32 allocations and frees, 64 references and 64 expected busy-retirement rejections; module unload and clean poweroff. |

## The first memory lifetime test

The same Liquorix 7.3.5-2 guest kernel identity as the earlier DP062 experiment was used: `5e5946ac155d35a2427b05be7f0a58e1e008b2c576e4e1b03d3ebe9076d20040`. Broadwell-v2, QEMU TCG, four vCPUs, 768 MiB, no network or disks. A separate GPL diagnostic module used the actual candidate provider, not a mock FKI backend. The module passed modpost and ran inside the guest. It verified page alignment, zero initialization, bounds, reference counts, rejection of new loans during retirement, refusal to free a busy region, final release, unload and guest shutdown.

```text
XNUL_FKI_LIFETIME_PASS rounds=32 busy=64 refs=64 allocs=32 frees=32
XNUL_FKI_LIFETIME_EXIT
XNUL_LIFETIME_INIT_PASS
reboot: Power down
```

Sequential test only. No VMA or driver pin lifetime, concurrency, stale request after address reuse, large region, native XNU entry or complete FKI module qualification. The diagnostic module had a missing description warning; TCG did not expose PCID, INVPCID or TSC deadline. No physical host module load or protection change. Debian 6.12 is a supplemental compile target, not a substitute for the earlier qualified Liquorix 6.19 target. No production performance claims.

## Source and evidence identities

AFK-surf reference: `c7ae8f629b716f77177ab46d6576bf422a993640`. Exact v5 source sync in our public fork: `775a4450b2c6f15953151ea63cd461ec4b766e40`. Preserve the old v0 reference, upstream licenses and architecture-specific differences. The upstream in-tree ARM64 v0 driver is not a v5 implementation. No unqualified x86 module or candidate patch is released by this report.

The following are SHA-256 identities of the reviewed local evidence receipts, not downloadable binary artifacts. The receipts and raw logs remain in the development archive.

- Result 1: `40df0eb3636311e4debe276413b0cb016f22c71ed6b18f5ae7a7276a3938ed00`
- Result 2: `5ee17de039a2af97cd496ec1273efd0e7c3e840258f956acff2deb21a966d7c1`
- Result 3: `db60410bf9e35056b65d32d808c3149631576ec9757fcb95f2e6b3b3250fd543`
- Result 4: `71014f76204f0beebfd46566eb6e8840b669d1db86e0a2f3cad791b00bc89971`
- Result 5: `8d6e57ba00887f0bda9572f83b2ecd7b486c02f1e936b163147cacf07799a3a6`
- Result 6: `71e3b2c9477c7736ec48b247e3835c8d58bc1aa54f45d738b399c264359463cb`
- Result 7: `eb7912cc7f48785f920fb63e80fd257cf0bb5eea656213e4861b75d1a029e2c8`
- Result 8: `19205b42c6f92815b3dd88657d832e44cb504efd026a1c64a3f23d57a47135d2`
- Result 9: `438e910237c7d52b8fae5bbb4f0188859f0364b246edcc0e9b473739ebe03559`
- Result 10: `d6f08546984cef5b7813b58b7a81153f5dbf8bed064e853963f29537a4f6b076`

## Next

Review the remaining FKI paths and qualify actual VMA/driver pin lifetime, stale request and reuse behavior, larger owned regions, CPU admission, hotplug, context and FPU/XSAVE before native XNU entry. Do not replace missing hooks with stubs. Keep the common XNU baseline. Two of eight scoped desktop milestones remain complete (25%); this is not OS completion or a time estimate. All technical, source, license and physical qualification HOLDs remain open.

[DP361 baseline and milestone index](../README.md).
