<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Open source, licensing and source remediation

XNULINUX is a multi-license project. The [root license notice](../LICENSE) and the applicable file-specific license grants and notices govern the code; this document describes the project's engineering and distribution policy. It does not change any existing license or grant additional rights.

## What We Distribute

XNULINUX distributes open-source infrastructure. A release can include XNU built from Apple's published source, x86_64 patches, FKI, the XNU loader, independently licensed Darwin programs, project drivers and interfaces, build and boot tools, tests, documentation and Linux components. Each item needs traceable source, permission for the proposed distribution and the notices that go with it. For firmware and microcode, review the exact vendor file and its redistribution terms before including it. The [download and release plan](../docs/maintainers/distribution-plan.md) distinguishes eligible components from artifacts actually available.

Public builds start from an explicit list of reviewed inputs. Check source revisions and file identities, inspect the members of generated packages, and test the build with private inputs absent. A locally available Recovery volume never becomes a build dependency. SHA256 identifies the bytes. Distribution rights come from the source grant.

## What We Never Distribute

Proprietary Apple software stays out of public Git history, release archives, Fusion ISO and USB images, Hosted packages, firmware bundles, CI artifacts and caches, and the project website. This rule covers files under any name, including members of nested archives, initramfs images, filesystem overlays and disk images.

| Excluded material | Examples |
| --- | --- |
| Installation and recovery media | Apple Recovery images, `BaseSystem.dmg`, IPSWs, macOS installers, installed macOS System and Data volumes |
| Runtime and applications | Proprietary Apple `launchd` and `dyld` binaries, `libSystem`, libraries, frameworks and dyld shared caches from macOS |
| Kernel and policy payloads | Proprietary Apple kernel extensions, Apple's kernelcache, kernel collections containing proprietary members, proprietary AMFI and Sandbox binaries |
| Trust and system assets | Apple trust caches, cryptex contents and other proprietary Apple material extracted from those products |

Open XNU source and a program built from independently licensed Darwin source have their own terms. For example, a helper built from the public launchd source is distinct from Apple's macOS launchd executable. The default public build must never download, bundle or cache a proprietary Apple payload.

## User-Supplied Apple Software

XNULINUX does not include or redistribute macOS. A user who selects a proprietary macOS userspace must supply it independently and establish that the applicable license permits the intended hardware and use. Section 2J of the standard Monterey agreement prohibits installing, using or running the covered Apple Software on a non-Apple-branded computer and enabling others to do so. Supplying a disk personally or accepting responsibility does not change those terms. XNULINUX grants no Apple license. [Apple's macOS Monterey Software License Agreement, section 2J](https://www.apple.com/legal/sla/docs/macOSMonterey.pdf)

The x86_64 project adopts AFK's separation of the open environment from user-supplied macOS. AFK documents an ARM64 PureDarwin system and an optional Apple system. Development of a Monterey-compatible open x86_64 userspace has its own build, license and runtime evidence. See the [upstream README](https://github.com/AFK-surf/xnulinux/blob/583b9a1e08b3af0f697031c3c7078c930d71162a/README.md) and [hosted-service manual, sections 1, 2, 2.5 and 4](https://github.com/AFK-surf/xnulinux/blob/583b9a1e08b3af0f697031c3c7078c930d71162a/docs/hosted-service.md).

## Component Terms

| Component | What to check in the selected source or package |
| --- | --- |
| Linux, Liquorix and FKI | Linux is GPL-2.0-only as a whole. Liquorix patch and package inputs retain their applicable notices. Include corresponding source and build scripts for covered binaries. The FKI UAPI headers marked `GPL-2.0-only WITH Linux-syscall-note` carry that exception at those headers. Check the individual file. |
| XNU, its loader and machine layer | Monterey XNU includes APSL-2.0 and other file-specific grants, including BSD notices. Preserve them. For APSL-covered modifications, record changes and dates. External deployment can trigger source availability obligations, including for a network service. Executable-only deployment has an additional source notice requirement. See [APSL 2.0, sections 1.4 and 2](APSL-2.0.txt). |
| AFK and Beringia | Preserve upstream attribution and exact revisions. AFK's host, XNU and graphics trees use multiple licenses. Beringia distinguishes the GPL host code, APSL loader and XNU patches, and MIT shared interface headers. Apply each imported file's terms. See [AFK's license map](https://github.com/AFK-surf/xnulinux/blob/583b9a1e08b3af0f697031c3c7078c930d71162a/LICENSE) and [Beringia's license map](https://github.com/cxgreat2014/Beringia/blob/39980d4b397360cd65b0adeff35b8fd8b68dacc5/LICENSE). |
| Darwin programs, kexts and graphics | The public launchd support utility `wait4path` carries Apache-2.0. The source license follows that utility. Retained graphics and driver sources include BSD-2-Clause-Patent, MIT, GPL-2.0-only and GPL-2.0-or-later components. Preserve copyright, patent and notice conditions per file. The project’s validator also carries a specific MIT notice. The public replay verifier has MIT markers, but its historical attribution review remains open. See [the validator notice](../tests/hosted/monterey/mach-header-validator/LICENSE), [the verifier record](../tests/README.md) and [launchd source](https://github.com/apple-oss-distributions/launchd/blob/49a9c79b2949192dfca697b1054245cdfb645788/support/wait4path.c) and the [repository license map](../LICENSE). |
| Build tools and generated inputs | The project uses LLVM/Clang under Apache-2.0 with LLVM exceptions. Check bundled libraries, cctools, MIG, IIG, GRUB and generated outputs separately. A compiler's license does not automatically apply to every program it builds. See the [LLVM license](https://llvm.org/LICENSE.txt) and [dependency inventory](../docs/dependencies.md). |
| Firmware and microcode | Preserve the package's copyright file, individual firmware terms and any required notices. A working Linux foundation image or an upstream package checksum alone cannot clear a complete firmware bundle for a public ISO. |
| Project writing, website and artwork | The engineering repository's written license map covers its project documentation. Imported material keeps its own notices. The website has a separate MIT grant for its software and accompanying documentation. The mascot, social artwork, diagrams and third-party marks have separate attribution and use terms. See the [website license](https://github.com/mikorist/xnulinux-website/blob/main/LICENSE) and [artwork notice](https://github.com/mikorist/xnulinux-website/blob/main/ASSETS.md). |

Linux `MODULE_LICENSE` describes a loadable module to the Linux loader. The shared development pair reports `GPL` for FKI and `Proprietary` for the non-GPL-compatible XNU loader. Source grants still come from the corresponding files. Passing MODPOST against stock Liquorix establishes which exported symbols resolve for that pair. Distribution of an assembled GPL/APSL product still requires review of the source, interfaces, linking, notices and the proposed binary package. Do not relabel a module or forward GPL-only exports to make a check pass. [Linux kernel licensing rules](https://docs.kernel.org/process/license-rules.html#module-license)

## Source remediation policy

Maintainer-approved policy, November 28, 2026.

We apply the licensing and provenance discipline expected of established open-source systems. Every required component must have verifiable provenance, appropriate licensing and preserved attribution. A successful build, public availability, or an SPDX identifier alone is not proof of redistribution rights. Our objective is a minimal, legally redistributable open-source platform, not a copy of every historical XNU implementation.

1. **Restore original notices.** When a valid license grant is established but attribution is missing, restore documented original copyright notices and license texts. Do not invent attribution or license grants.
2. **Use a licensed alternative.** Where the grant is unclear or incompatible, seek a suitable open-source replacement and verify its license, dependencies and technical compatibility.
3. **Implement independently.** If no suitable alternative exists and the capability is required, develop a genuinely independent minimal implementation from legitimate specifications and documented requirements, with recorded provenance. Do not disguise copying as independent work.
4. **Remove unnecessary code.** Omit components that the production platform does not need, following dependency, compatibility and regression review. Preserve historical evidence and required functionality, diagnostics and protections.
5. **Keep unresolved components on HOLD.** If an essential capability has no established lawful solution, withhold the affected source and artifacts from redistribution while independent development continues.

This policy applies across all version targets, Intel and AMD, kernel, Darwin runtime, SDK, toolchain, generated inputs and their dependencies. Replacements and removals require technical review and appropriate cross-vendor and version-specific regression tests. No blanket relicensing, invented attribution, disguised copying or proprietary dependency in the required open-source path.

## License texts and further reading

- [GPL-2.0-only](GPL-2.0-only.txt)
- [Linux-syscall-note](Linux-syscall-note.txt) (only where the upstream file explicitly carries the exception)
- [GPL-2.0-or-later](GPL-2.0-or-later.txt)
- [APSL-2.0](APSL-2.0.txt)
- [BSD-2-Clause-Patent](BSD-2-Clause-Patent.txt)
- [MIT](MIT.txt)
- [Project philosophy](../docs/project-philosophy.md)
- [Distribution plan](../docs/maintainers/distribution-plan.md)
- [Public licensing page](https://xnulinux.mikorist.com/licensing/)

## Software freedom and compliance

See the [project-wide compliance policy](../LICENSE-COMPLIANCE.md) for the four freedoms, independent source and distribution gates, contribution sign-off, audit methodology and reporting. Inventory results are not license clearance.
