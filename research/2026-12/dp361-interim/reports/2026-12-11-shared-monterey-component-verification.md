# Shared Monterey kernel, loader and open Darwin component media

December 11, 2026. This unnumbered DP361 update describes a development candidate. The firmware package, kernel modules and HFS+ volume measured here are not release downloads.

## What changed in the kernel and loader

The resident HFS mount path now checks that it obtained a reference to its device vnode before publishing it. In the failure test, the earlier code dropped a borrowed reference after `vnode_ref()` returned `ENOENT`. The corrected code returns through the existing cleanup path. Project Clang 24 rebuilt that HFS translation unit. The linker reused 1,117 checked objects and produced the same 22,849,056 bytes twice. All 23,339 external names survived. The linked Mach-O has no undefined symbols.

The loader previously accepted an EFI memory total of 41,947,136 bytes when its actual list of grants contained 41,943,040. It now checks all ranges, placement, sizes and totals before writing the boot arguments or EFI records. A Linux process test fed ten invalid layouts to the real serializer. It rejected each one and left the output buffer and entry state intact.

The proposed memory plan includes two staging regions and eighteen early XNU regions tied to an explicit grant ledger. An independent C reader checked three layouts for the selected Mach-O and rejected 25 malformed encodings plus substituted image, grant and EFI inputs. The actual bootstrap mappings still extend beyond the grants. No CPU page tables were installed during these tests.

| Selected component | Recorded result |
| --- | --- |
| Shared Fusion and Hosted XNU | Monterey 8020.140.41; 1,118 link inputs; one HFS object rebuilt |
| FKI Linux module | Accepted FKI binary reused; all 158 Linux imports resolved against the target exports |
| XNU loader Linux module | Rebuilt with stock Liquorix `7.3.5-2-liquorix-amd64` headers, `W=1` and MODPOST. All ten Linux and 44 FKI imports resolved |
| Service interfaces | FKI ABI 5 and Linux64 wire ABI 9. Generic cross-kernel callbacks remain refused |
| Firmware packaging | Two directories and one source-built kernel in a 22,850,048-byte cpio. Minimal builds with synthetic Recovery absent, present or changed produced identical bytes |

The firmware builder admits a pinned source-built image and checks the contents of the generated archive. The private component-media and external-root checks use separate inputs. A hash identifies the bytes that passed a test. The [distribution policy](../../../../LICENSES/README.md) covers the additional license and source obligations.

## What ran in a normal process

The project built the open `wait4path` utility from the launchd source. It now handles interrupted registration and terminal event errors. Eleven host-process cases ran against the original code and eleven against the correction. Two x86_64 Mach-O links reproduced the same executable. It was written to a 16 MiB HFS+ volume alongside its license, extracted with mode 0755 and compared byte for byte. The read-only filesystem check passed. The same build compiled both sides of launchd's internal MIG request. Four host-process cases tested the generated server's handling of normal and malformed messages. No live Mach IPC or Darwin process ran.

The volume holds a real program with dynamic imports. Starting it on Darwin still requires a compatible `dyld`, `libSystem` and an actual execution environment. Running open launchd as PID 1 also requires service dependencies and writable runtime state. The separately licensed original Apple userspace remains an external option subject to the user's rights. Neither PID 1 path ran on this candidate.

## What ran on a CPU

Five physical PCs booted stock Linux from the same foundation USB. The first Fusion target is the Core i5-7500T. Its Linux boot used legacy BIOS with PTI active. All five machines reported zero CMA reserved on those boots. An offline model can size the first contiguous loan at 40 MiB and require 2 MiB alignment. It cannot grant the memory. The actual reservation, aligned allocation and return have yet to be measured. The [hardware matrix](../../../../docs/hardware-compatibility.md) lists the other processors and the drivers Linux initialized.

The [December 10 shared build](2026-12-10-first-complete-shared-monterey-build.md) reached the project's signed PID 1 fixture on standalone Broadwell-v2 TCG. An earlier DP361 image reached that fixture on both Broadwell-v2 and EPYC-Milan-v1 under single-vCPU QEMU TCG. Earlier [Build15](2026-12-08-xnu-fusion-the-first-bootstrap-return.md) exercised a bounded early XNU return inside an isolated Linux guest. The kernel in this report has never executed. No physical machine or Linux guest loaded this module pair.

## What blocks the first Fusion boot

For the first CPU, Linux must retain ownership of descriptors and exception stacks while preserving write protection and PTI. Linux and XNU must agree on address-space and TLB lifetimes. Linux must be able to recall the CPU and receive acknowledgment before either side returns loaned resources. The present backend has a descriptor path that conflicts with continuous write protection. No co-kernel PTI run has established a PTI-specific defect or compatibility. Future work must confine the actual early mappings to the checked grants under a supported execution contract.

There are independent limits. Loading a real root needs an admitted I/O exit and a safe return to Linux task context. All fifteen inspected IOStorageFamily RPC views require 32 bytes where Monterey passes a 24-byte carrier. The built-in md0 root path does not use that storage family. The Alder Lake IBT experiment instrumented 220 function entries in an isolated build. It did not qualify a new kernel or pause the Kaby Lake work.

## Build identities

| Artifact or evidence receipt | SHA256 |
| --- | --- |
| Shared Monterey kernel | `c67273d3f440f694325d169fde828a424895ece599ea8faff4b908f41293365a` |
| FKI module | `df635d5d2f354d5186270e65c2383387abb077b1a8c279d24d172ec300b33d86` |
| XNU loader module | `9bdf4e0493b243d96359f2ed4aab132bdfeba0ab3a49cea2d81d484d77d3c779` |
| Source-built firmware cpio | `bc952d23d0c18703de05905fa3688cded5770c696ce309a3bcd99753241ded4e` |
| Darwin wait4path | `246e3d5258dca7ec7562abd86482db1920f86335f0fd6029ac41b2e559585b01` |
| Development result receipt | `de089e5676208759e395742157f7ad7a4d795ff0d6406766fe1e525e7d397ffd` |

Nine integration patches reproduced 26 files. The candidate's checksum list covered 224 entries; the previous candidate's list covered 232. These counts describe artifact integrity. They do not count functional tests. A full clean-source reconstruction and rights clearance for a complete distribution remain open.

Source references: [Apple XNU](https://github.com/apple-oss-distributions/xnu/tree/27b03b360a988dfd3dfdf34262bb0042026747cc), [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux/tree/583b9a1e08b3af0f697031c3c7078c930d71162a), [Beringia x86](https://github.com/cxgreat2014/Beringia/tree/39980d4b397360cd65b0adeff35b8fd8b68dacc5) and the [open launchd source](https://github.com/apple-oss-distributions/launchd/tree/49a9c79b2949192dfca697b1054245cdfb645788).
