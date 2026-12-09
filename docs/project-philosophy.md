# Project philosophy

> **Project architecture:** XNULINUX follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. XNULINUX Hosted targets an existing Linux installation; XNU Fusion is a possible dedicated GNU GRUB package with Linux, FKI and XNU. Both share the XNU core and host-service architecture. Earlier XNU-only QEMU boots remain diagnostic evidence, not an installation route or required runtime layer. Full hosted execution and distribution remain unqualified; component licensing and distribution rights require review. See the [product plan](architecture.md#product-plan-hosted-first-dedicated-grub-boot-next).

**Adapt XNU to the PC, not the PC to the Mac.**

**Your PC. Your kernel. Your freedom.**

Software freedom is an architectural requirement. See [license compliance](../LICENSE-COMPLIANCE.md).

A standard PC already has hardware, firmware and an operating system that know how to work together. We would rather use those contracts than invent Mac hardware to satisfy an assumption in XNU. The long-term goal is to remove the need for traditional Hackintosh setups by using existing Linux hardware infrastructure and adapting XNU to standard x86_64 PCs.

Rather than making a PC pretend to be a Mac, we aim to make XNU work with the PC as it is.

PC is the project identity and x86_64 is the target architecture. Intel and AMD Ryzen development now proceeds in parallel, with Intel as the established reference lane. The goal is broad compatibility with standard Linux PCs, not a restriction to one CPU vendor. Scoped native AMD KVM component replay is qualified at CP460; complete AMD XNU boot and hosted application execution remain unqualified. Native vendor-aware XNU adaptation is one option; a narrowly scoped XNU-facing CPU compatibility layer is another. The implementation will be selected by measured compatibility, correctness and maintainability, while preserving actual host capabilities and Linux ownership. No unsupported CPU instructions or features may be advertised. Linux remains responsible for physical hardware and host resources; the project aims to reuse that infrastructure rather than require Mac hardware emulation. This is an independent, experimental open-source project and is not affiliated with Apple Inc.

See the [target architecture](architecture.md), [hardware qualification](hardware-compatibility.md) and [roadmap](roadmap.md). The goal is not a claim of current PC-wide compatibility, a completed hosted boot, or permission to distribute proprietary macOS components.

The intended platform includes both Intel and AMD x86_64 Linux PCs through a shared implementation and hardware-aware selection, not two independent products. The scope extends from processor discovery and machine-layer semantics through Linux resource ownership and Darwin runtime integration to three application modes. Kernel boot is one milestone within this platform. See [platform scope and evidence](platform-scope.md). See the [cross-vendor test strategy](testing.md#planned-cross-vendor-x86_64-test-strategy).

The same principle applies to XNU versions: adding Tahoe or a later target should extend the platform without discarding Monterey. Share validated infrastructure, not assumed ABI compatibility. See [version targets](version-targets.md).

## A note from Mikorist

I'm an old Unix guy from Zemun. I'm building this for myself. For years I've wanted to turn on a regular PC and have macOS come up. That's the whole idea. No startup pitch, no race, no need to impress anybody. I'm doing it because I damn well feel like it.

I'm not on an AI company's payroll, and nobody is sponsoring me or handing me a rack of GPUs. I pay for the hardware, the AI subscriptions and the rest of the work out of my own pocket. I work with what I can afford. If somebody wants to chip in, donations made to support XNULINUX go right back into the project.

If somebody else gets there first, good for them. If they've already solved a problem, I'd rather share what we know and use good free software than do the same job twice. I'm too old to race anybody. It'll take as long as it takes.

*Mikorist*

## A note about the name

GNU's Not Unix. XNU's Not Unix. XNU is not Linux. XNULINUX is what we call the attempt to make two very different kernels cooperate. Linux remains Linux, XNU remains XNU, and nobody has to win an operating-system argument for the project to work.

## The name

GNU's Not Unix. XNU's Not Unix. XNU is not Linux. Hence XNULINUX.

**🐃 Paranoia is a feature.**

The humor ends where the technical distinction begins: Linux remains the host kernel, XNU retains its own semantics, and GNU userspace is neither a requirement nor a target for replacement.

## Physical hardware and engineering goals

The intended product runs on the same physical Intel or AMD CPU as its Linux host, without mandatory conventional VM or instruction emulation. Linux retains hardware ownership. Real GPU acceleration through qualified Linux graphics infrastructure and maximum practical measured performance are goals, not demonstrated capabilities. Desktop may be the primary fullscreen startup session; Headless and Seamless remain separate modes of the shared runtime. Prefer compact maintainable code, mature host services, measured memory and runtime cost, focused defect regressions and preserved negative evidence. Lossless distribution compression is separate from runtime optimization. No fixed performance ratio, universal device support, bug-free claim or new release gate.

Open-source provenance is equally important. Restore verified attribution, replace inadequately licensed components, implement required capabilities independently when no suitable alternative exists, or remove unnecessary code after review. Unresolved rights remain a release blocker. See the [source remediation policy](../LICENSES/README.md#source-remediation-policy).

## A boot marker is not a kernel port

If all we wanted was a screen saying that PID 1 had started, we could have stopped a long time ago. We already have a scoped Intel-model result. That does not tell us whether the AMD machine layer is correct, whether the kernel will survive a machine check, or whether it can keep time and handle interrupts reliably.

To work on AMD support, we put the processor manuals into a local technical library where our AI agents can actually consult them. The AMD64 Architecture Programmer's Manual, Volume 2 (publication 24593, revision 3.44), is 845 PDF pages. Volume 3 (24594, revision 3.37) is another 712. There are separate CPUID specifications and processor programming references for specific CPU models. An AI agent is not automatically equipped with those exact documents. We obtain the relevant references, check their revisions, read the applicable sections and compare them with the source and the machine's behavior. A plausible answer from a language model is not a processor specification.

We are working on CPU initialization, memory types, interrupt delivery, clocks, machine checks, power management and security mitigations. These are not cosmetic details. A wrong assumption here can hang a machine, corrupt data or put hardware and its protections at risk. A processor is not something to experiment on by guessing register values. We do not want somebody to find out on their own PC whether we got it wrong.

That is why a successful compile, a test under QEMU and a test on physical hardware are different results. We retain failed experiments as well as successful ones. We do not remove a protection to get a boot marker, advertise CPU features we have not established, or call an unqualified machine supported. The present research is not a promise of safe production use.

The objective is not to get XNU to print something. It is to make XNU work correctly on the PC it is running on. If that takes reading another manual, we read another manual.

## Further reading

[Mikorist, XNULINUX: Two Kernels and an Ordinary PC](https://medium.com/@mikorist/xnulinux-two-kernels-and-an-ordinary-pc-03edbc095af9), December 3, 2026. An authored overview of motivation, architecture, software freedom and AI-assisted engineering, not independent technical qualification.

## Project continuity

The maintainer's intention is to publish everything that can legally be redistributed: source code, patches, build recipes, research notes, test results, failed experiments and the reasoning behind engineering decisions. The work should not depend on one person, a particular machine, an AI agent or undocumented knowledge on a private disk. Someone else should be able to continue from the documented state instead of rediscovering it. This is a commitment to continuity, not a claim that every research artifact is already cleared for redistribution.

Free software should outlive its original developers. Otherwise, we're missing half the point.
