# Darwin has a terminal and two windows

December 12, 2026. DP361 research, R93-R95.

The first useful screen is a modest one. Two windows, a terminal and a file browser. A mouse moves one window out of the way. The terminal runs a command, and the other window opens a real file. Somewhere between the compiler and the coffee machine, the kernel acquired a user.

![Darwin development desktop reading a file from HFS+](../../../../docs/evidence/screenshots/dp361-darwin-desktop-file-read.png)

Actual guest output from the automated desktop session. The Intel and AMD-model QEMU runs produced identical captured pixels. This is a project-owned standalone Darwin desktop, not macOS Aqua.

![The maintainer's local Darwin desktop](../../../../docs/evidence/screenshots/dp361-darwin-desktop-owner.png)

The maintainer opened the interactive desktop on his Linux development PC. The owner-supplied screenshot is cropped to the application interior and normalized to the original display's two-color palette. No text or layout was regenerated. The original screenshot contains private background material and is not published. This is an additional human observation.

## Which boot path?

The actual ISO uses GRUB's xnu module, xnu_kernel64, xnu_ramdisk and boot to start the standalone DP361 kernel directly. GRUB loads XNU and the HFS+ ramdisk, not a Linux guest kernel. QEMU runs on the Linux development host.

XNU Fusion, in contrast, is the planned GRUB -> Linux -> FKI -> XNU deployment. The shared Monterey kernel and provider are being developed for that route and for Hosted, but the desktop shown above did not execute through FKI. Its value is a real, repeatable Darwin workload that can be replayed on both deployment paths when qualified.

## A real shell, not a string from the kernel

The retained XNU 8020.140.41 kernel reports Darwin 21.6.0 and mounts XNULROOT, an HFS+ filesystem. Project-owned PID 1, installed as /sbin/launchd, performs a Mach IPC round trip. It is not Apple's launchd. A small signed Mach-O shell, dsh, starts actual Darwin processes through fork and execve, waits through wait4, and uses a foreground Darwin PTY. The id, ls, cat, echo and pwd binaries run in Darwin, not on the Linux host. The shell also implements cd and status. It has no pipelines, shell redirection or background job control.

| Recorded runtime | Intel Broadwell-v2 TCG | AMD EPYC-Milan-v1 TCG |
| --- | --- | --- |
| HFS+ root, owned PID 1 and Mach IPC | Observed | Observed |
| Terminal checks | 15/15 | 15/15 |
| Foreground PTY, child processes, stdin/stdout/stderr, EOF and wait status | Observed | Observed |
| Two-window desktop | Passed | Passed |
| Captured frames reconstructed from raw guest output | 7/7 | 7/7 |
| Physical CPU or physical input qualification | Not tested | Not tested |

The same desktop ISO was used for both QEMU models. Files is PID 4 and dsh is PID 5, with separate PTYs. A child id reports PID 6, parent 5 and a 52 by 15 foreground terminal. The browser reads /motd from HFS+. It survives closure of the terminal. Another automated session closed and reopened Files and exited normally. XCB-generated events in private Xvfb exercised focus, dragging and closure.

Darwin composes the display and emits changed pixels through an explicit diagnostic serial bridge. An X11 viewer presents them and sends input. Independent review reconstructed all fourteen saved frames pixel for pixel. This is not a host-side mock-up, but neither is it a qualified FKI framebuffer or native IOKit graphics path. The earlier direct /dev/xnu-display test returned ENOENT on DP361. The diagnostic serial variant stays outside production.

## The separate shared kernel and provider track

| Artifact | R93 | R95 |
| --- | --- | --- |
| Shared Monterey | `f65a15a16147ef8173129f24a49a808f8860f975595f4ce9a8e69e2b13139fb7` | `455f97d361b4e07b41da6701fd3d7667db2009ed69c6354798b3db9e502e359d` |
| Linux source tree | `0cd72aa130414c996c820a97347f70317447902f` | `aec5bd541b7ba86de59b885fbf063f62f02ccbfd` |
| Owner bzImage | `14c4f2ab219b8c8fd4a0dbeaebb603241c04be38ab03842931c4d1b649d473b1` | `43337fd4fad3047d5fd26737db0767d4c0ed7afd81f589e5b556908411304a28` |
| Fusion loader xnu.o | `1704f1c7186f344e5e4b633d8f08a3dee81e36e0e88b8c8d7b156cc92231f564` | Same |
| External MODPOST | 11 held imports | 11 held imports |
| DIRECT | HOLD | HOLD |

R93 added an opt-in development ENTRY selftest. Both actual two-vCPU TCG runs with PTI enabled passed basic negative controls, inactive drain, local flush and release. The real firmware request returned the exact R93 Monterey image as data. Active entry refused with rc=-95 before the first foreign instruction. Source and linked-code inspection identify the missing constant_tsc and nonstop_tsc prerequisites at the clock-bind boundary as the likely cause, not a recorded instruction trace. Shutdown also produced a lockdep circular-dependency warning involving the private shutdown mutex and the reboot notifier chain.

R95 changes three Linux driver units: shutdown ordering, cancellation of a hostcall blocked in a userspace copy, and the console lifecycle. The maintainer built the image with unchanged development configuration. All nine image identities, all three selected object identities, 33 R93 rollback files and the linked return-thunk branch with one return-site record were independently checked. Four inherited objtool warnings remain unchanged. Actual external MODPOST still rejects eleven held imports, with the same export table. R95 has not been booted: the shutdown fix remains unverified at runtime.

The new shared Monterey candidate links twice identically, with six changed slots, 1,118 inputs, 23,340 external names and zero undefined symbols. It adds read-only md0 plumbing, console support and display/input preparation. Disk, console and display exchanges have process/component evidence, including 640 reads of the same 8 MiB development HFS+ image and fourteen verified file members. The Hosted stock-target fki.ko and xnu.ko actually link, with all 44 ordinary FKI/BH imports available. Neither has been loaded. The new shared Monterey has not reached original i386_init or mounted an FKI-backed root.

## From this screen to the product

Private version-matched Recovery inspection covered 49 Mach-O images, 2,610 CodeDirectory pages and 4,922 import records: 4,795 export/reexport, 98 self/reexport, 28 weak lookup candidates and one missing weak symbol. No required library was missing within that inspected closure. No dynamic binding, CMS verification, AMFI, original Apple launchd, WindowServer, Finder or Dock execution is claimed.

Next: qualify the actual provider on the R95 image, preserve the clock prerequisites and existing Linux policy, verify recall, cancellation, return and shutdown, then advance through original startup and Darwin PID 1. Replay the working standalone terminal and desktop on the shared kernel through FKI. Hosted retains its normal system disk; Fusion retains its planned Recovery path. The little desktop is a regression target, not a competing product.

## Evidence and provenance

| Item | SHA-256 |
| --- | --- |
| DP361 standalone kernel | `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de` |
| Desktop ISO | `2c5ddb9f24f0fb54f01dc0fdd6b064f09441205525250e80b239e60f382c25e2` |
| R93 independent owner review | `143aac212395587640b69680aceceb91e21ab33f90990c31aea30e5a3dca3680` |
| R94 independent candidate review | `7609d377936def22e6253a991cab414d792b446ed8a2e5b0004e0e8c7003156f` |
| R95 independent owner review | `995842e58d5afba82821ef7c3afdc2f7adf01d8c89134ae04a13b0ef8c17bcb5` |
| Original file-read PPM | `3066ade66e8656a7c7cabbaa25503a17d23e0207314f824df6be29fd07e22321` |
| Published lossless PNG of file-read capture | `7a5085346496baba407f1c264b25c145bfdf2a8330a9ae349585696d1d0336c3` |
| Cropped, palette-normalized owner screenshot | `f89115ed198686f13ce7420d0edb4a7dbe7f21f0c04add8e8ed84cdc9ac080bb` |

The maintainer directed the implementation, ran the owner Linux builds and opened the interactive desktop. The OpenAI Codex/Astra environment recorded six parallel work areas; GPT-6.2 independently reviewed the saved guest traces, reproduced the verification checks and checked the actual Kbuild outputs. No fresh independent guest boot was performed in the review. No release, source redistribution clearance, physical qualification or DIRECT admission is implied.

References: [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux/tree/583b9a1e08b3af0f697031c3c7078c930d71162a), [Beringia](https://github.com/cxgreat2014/Beringia/tree/39980d4b397360cd65b0adeff35b8fd8b68dacc5), [x86_64 reference port](https://github.com/surprizeattackxx-dotcom/xnulinux/tree/4ba77c84f90dbe7273de22fe2e470df07664a34c), [Apple XNU](https://github.com/apple-oss-distributions/xnu/tree/27b03b360a988dfd3dfdf34262bb0042026747cc). Preserve component licenses and font attribution (Ka-Ping Yee). Private Apple software, raw private logs and new executable artifacts are not distributed here.

[Previous report](2026-12-12-monterey-bsp-execution-boundary.md) · [Qualification matrix](../../../../docs/qualification-matrix.md).
