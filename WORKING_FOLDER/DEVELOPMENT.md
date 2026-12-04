<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Development and integration

## Objective

A genuine, open x86_64 XNU on physical Intel and AMD Linux hosts, with Linux retaining ownership of resources in hosted mode. Monterey XNU 8020.140.41 is the implementation baseline; Tahoe preparation is a separate track with its own entry conditions. Preserve the ARM64 reference. Headless, Desktop and Seamless remain product objectives, not claims of current compatibility.

Use a common versioned FKI interface and Linux backend where applicable. Keep target identities, vendor-specific prerequisites, and qualification scopes distinct. QEMU, TCG and KVM are isolated development and regression environments, not the final production architecture. Do not replace this objective with syscall translation or a conventional virtual machine.

## Engineering doctrine

One kernel. Four execution modes. No custom bootloader required. This is the architectural objective, not a qualification claim.

Preserve original XNU semantics and interfaces wherever possible. Use standard hardware discovery, measured platform parameters and documented interfaces. Do not fabricate identity, frequency or firmware inputs to satisfy assumptions. Do not make XNULINUX-specific bootloader extensions mandatory. Standard GNU GRUB standalone physical research and Linux/FKI hosted work are parallel priorities; preserve Linux ownership in hosted mode. A common compiled core payload is desirable, not a byte-identical-image gate. Qualify all four Intel/AMD standalone/hosted modes separately.

Prefer a coherent distribution with necessary qualified runtime components rather than four divergent products. No arbitrary product-size quota. Measure performance and footprint rather than promising them. Driver work prioritizes a functional reference desktop and existing legally and technically suitable mechanisms; universal driver compatibility is future research.

Documentation is a reconstruction recipe, not simply a narrative. Preserve provenance and applicable free-software licensing, original notices, exact build inputs, negative controls and scoped results. See EVIDENCE.md and PUBLICATION.md.

## Work lanes

A: historical reproduction and clean-source construction of the kernel.

B: functional Monterey on Intel and AMD, including actual clock and timer behavior and ordinary admission.

C: Linux-hosted Monterey and FKI integration.

Eligible B and C work has functional priority according to actual dependencies. Neither waits for the other or for historical byte identity to be complete. Eligible A, licensing, source remediation and independent review remain active. Do not reinterpret historical object reproduction percentages as product completion.

## Working rules

Use exact source pins, relevant original specifications and documented recipes. Prefer the smallest justified change, not the shortest patch that happens to yield a green result. Keep independent tasks in separate worktrees and assign exclusive output locations. Verify resource headroom and process ownership before launching work.

Prefer bounded sessions and coherent tasks over arbitrary quotas. An example from the original workflow is a 175-second new-work cutoff, a 235-second target, a 295-second ceiling, and at most three significant checkpoints per interactive session. These are the original agent-session conventions, not physical hardware limits or a requirement for every contributor's AI product. Longer authorized local work uses a reviewed finite plan, reserved resources, terminal evidence and separate admission.

Retain original and failed experiments, reproducible input identities and the exact scope of each result. No speculative rerun merely for bookkeeping. A verified result in one environment is not automatically applicable to another. A tool outage is not a kernel defect.

See [OPERATIONS.md](OPERATIONS.md) for the complete session and resource contract.
