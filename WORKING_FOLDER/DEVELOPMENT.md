<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Development and integration

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, and retain the shared module layout for the two development paths. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[December 10 shared Monterey build report](../research/2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

December 10, 2026: the shared Monterey candidate completes an incremental XNU build with 1,118 linked objects and no undefined symbols. Both unsigned modules build and pass strict MODPOST against the actual Liquorix 7.3.5-2 target. The changed kernel reaches the owned Darwin PID 1 in standalone Broadwell-v2 TCG. No module was loaded. Hosted execution, physical Intel/AMD operation, original launchd, clean-source reconstruction and distribution remain unqualified.

Hosted and XNU Fusion are developed in parallel from one Monterey implementation. Hosted uses an existing Linux installation; Fusion adds standard GNU GRUB, dedicated Liquorix and Recovery/installation provisioning. The intended shared module layout is fki.ko and xnu.ko. Hosted component validation comes first where practical, but Fusion development does not wait for a finished Hosted system.

For Fusion, version-matched user-supplied Monterey BaseSystem/Recovery is the planned first serious graphical stage. Generic Hosted uses a prepared ordinary system disk; Recovery is optional. No proprietary Apple image is included, and Recovery, installation and physical operation remain unqualified.

## Objective

A genuine, open x86_64 XNU on physical Intel and AMD Linux hosts, with Linux retaining ownership of resources in hosted mode. Monterey XNU 8020.140.41 is the implementation baseline; Tahoe preparation is a separate track with its own entry conditions. Preserve the ARM64 reference. Headless, Desktop and Seamless remain product objectives, not claims of current compatibility.

Use a common versioned FKI interface and Linux backend where applicable. Keep target identities, vendor-specific prerequisites, and qualification scopes distinct. QEMU, TCG and KVM are isolated development and regression environments, not the final production architecture. Do not replace this objective with syscall translation or a conventional virtual machine.

## Engineering doctrine

One shared XNU core. Two cooperating kernels, Linux and XNU. Independent Intel and AMD hosted qualification. No custom bootloader required. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

Preserve original XNU semantics and interfaces wherever possible. Use standard hardware discovery, measured platform parameters and documented interfaces. Do not fabricate identity, frequency or firmware inputs to satisfy assumptions. Do not make XNULINUX-specific bootloader extensions mandatory. The Linux/FKI hosted product is the priority; retain XNU-only VM diagnostics, and preserve Linux ownership. A common compiled core payload is desirable, not a byte-identical-image gate. Qualify Intel and AMD hosted independently; do not promote VM-only results to physical qualification.

Prefer a coherent distribution with necessary qualified runtime components rather than divergent products. No arbitrary product-size quota. Measure performance and footprint rather than promising them. Driver work prioritizes a functional reference desktop and existing legally and technically suitable mechanisms; universal driver compatibility is future research.

Documentation is a reconstruction recipe, not simply a narrative. Preserve provenance and applicable free-software licensing, original notices, exact build inputs, negative controls and scoped results. See EVIDENCE.md and PUBLICATION.md.

## Work lanes

A: historical reproduction and clean-source construction of the kernel.

B: functional Monterey VM diagnostics on Intel and AMD, including actual clock and timer behavior and ordinary admission; not a separate physical product.

C: Linux-hosted Monterey and FKI integration.

C is the product priority. Eligible B diagnostics and independent provider work proceed according to actual dependencies without waiting for historical byte identity. Eligible A, licensing, source remediation and independent review remain active. Do not reinterpret historical object reproduction percentages as product completion.

## Working rules

Use exact source pins, relevant original specifications and documented recipes. Prefer the smallest justified change, not the shortest patch that happens to yield a green result. Keep independent tasks in separate worktrees and assign exclusive output locations. Verify resource headroom and process ownership before launching work.

Prefer bounded sessions and coherent tasks over arbitrary quotas. An example from the original workflow is a 175-second new-work cutoff, a 235-second target, a 295-second ceiling, and at most three significant checkpoints per interactive session. These are the original agent-session conventions, not physical hardware limits or a requirement for every contributor's AI product. Longer authorized local work uses a reviewed finite plan, reserved resources, terminal evidence and separate admission.

Retain original and failed experiments, reproducible input identities and the exact scope of each result. No speculative rerun merely for bookkeeping. A verified result in one environment is not automatically applicable to another. A tool outage is not a kernel defect.

See [OPERATIONS.md](OPERATIONS.md) for the complete session and resource contract.
