# Project philosophy

**Adapt XNU to the PC, not the PC to the Mac.**

**Your PC. Your kernel. Your freedom.**

Software freedom is an architectural requirement. See [license compliance](../LICENSE-COMPLIANCE.md).

A standard PC already has hardware, firmware and an operating system that know how to work together. We would rather use those contracts than invent Mac hardware to satisfy an assumption in XNU. The long-term goal is to remove the need for traditional Hackintosh setups by using existing Linux hardware infrastructure and adapting XNU to standard x86_64 PCs.

Rather than making a PC pretend to be a Mac, we aim to make XNU work with the PC as it is.

PC is the project identity and x86_64 is the target architecture. Intel and AMD Ryzen development now proceeds in parallel, with Intel as the established reference lane. The goal is broad compatibility with standard Linux PCs, not a restriction to one CPU vendor. Scoped native AMD KVM component replay is qualified at CP460; complete AMD XNU boot and hosted application execution remain unqualified. Native vendor-aware XNU adaptation is one option; a narrowly scoped XNU-facing CPU compatibility layer is another. The implementation will be selected by measured compatibility, correctness and maintainability, while preserving actual host capabilities and Linux ownership. No unsupported CPU instructions or features may be advertised. Linux remains responsible for physical hardware and host resources; the project aims to reuse that infrastructure rather than require Mac hardware emulation. This is an independent, experimental open-source project and is not affiliated with Apple Inc.

See the [target architecture](architecture.md), [hardware qualification](hardware-compatibility.md) and [roadmap](roadmap.md). The goal is not a claim of current PC-wide compatibility, a completed hosted boot, or permission to distribute proprietary macOS components.

The intended platform includes both Intel and AMD x86_64 Linux PCs through a shared implementation and hardware-aware selection, not two independent products. The scope extends from processor discovery and machine-layer semantics through Linux resource ownership and Darwin runtime integration to three application modes. Kernel boot is one milestone within this platform. See [platform scope and evidence](platform-scope.md). See the [cross-vendor test strategy](testing.md#planned-cross-vendor-x86_64-test-strategy).

The same principle applies to XNU versions: adding Tahoe or a later target should extend the platform without discarding Monterey. Share validated infrastructure, not assumed ABI compatibility. See [version targets](version-targets.md).

## A note about the name

GNU's Not Unix. XNU's Not Unix. XNU is not Linux. XNULINUX is what we call the attempt to make two very different kernels cooperate. Linux remains Linux, XNU remains XNU, and nobody has to win an operating-system argument for the project to work.

## The name

GNU's Not Unix. XNU's Not Unix. XNU is not Linux. Hence XNULINUX.

**🐃 Paranoia is a feature.**

The humor ends where the technical distinction begins: Linux remains the host kernel, XNU retains its own semantics, and GNU userspace is neither a requirement nor a target for replacement.

## Physical hardware and engineering goals

The intended product runs on the same physical Intel or AMD CPU as its Linux host, without mandatory conventional VM or instruction emulation. Linux retains hardware ownership. Real GPU acceleration through qualified Linux graphics infrastructure and maximum practical measured performance are goals, not demonstrated capabilities. Desktop may be the primary fullscreen startup session; Headless and Seamless remain separate modes of the shared runtime. Prefer compact maintainable code, mature host services, measured memory and runtime cost, focused defect regressions and preserved negative evidence. Lossless distribution compression is separate from runtime optimization. No fixed performance ratio, universal device support, bug-free claim or new release gate.

Open-source provenance is equally important. Restore verified attribution, replace inadequately licensed components, implement required capabilities independently when no suitable alternative exists, or remove unnecessary code after review. Unresolved rights remain a release blocker. See the [source remediation policy](../LICENSES/README.md#source-remediation-policy).

## Further reading

[Mikorist, XNULINUX: Two Kernels and an Ordinary PC](https://medium.com/@mikorist/xnulinux-two-kernels-and-an-ordinary-pc-03edbc095af9), December 3, 2026. An authored overview of motivation, architecture, software freedom and AI-assisted engineering, not independent technical qualification.

## Project continuity

The maintainer's intention is to publish everything that can legally be redistributed: source code, patches, build recipes, research notes, test results, failed experiments and the reasoning behind engineering decisions. The work should not depend on one person, a particular machine, an AI agent or undocumented knowledge on a private disk. Someone else should be able to continue from the documented state instead of rediscovering it. This is a commitment to continuity, not a claim that every research artifact is already cleared for redistribution.

Free software should outlive its original developers. Otherwise, we're missing half the point.
