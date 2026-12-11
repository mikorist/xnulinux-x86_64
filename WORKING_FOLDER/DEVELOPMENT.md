<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Development and integration

## Objective

Adapt XNU to the PC. Linux owns the physical drivers and resources. XNU supplies Mach, BSD and Darwin semantics. Fusion targets physical PCs starting with stock Liquorix and the Core i5-7500T. Hosted integrates the same Monterey kernel and FKI with an existing Linux installation. The standalone track keeps its own test kernels, disk inputs and runtime observations. [Architecture](../docs/architecture.md) · [Current Status](../README.md#current-status)

## Engineering doctrine

Keep machine discovery, memory ownership, write protection and Linux entry/return behavior intact. A proposed mapping describes what a future provider must establish. Until an owner grants the range and the CPU actually uses it, the plan supplies offline evidence. Compare the ordinary loader, build and process tests with each physical claim before accepting it.

Both deployment paths can develop an open Darwin userspace. Any proprietary Apple root stays an independently supplied user input subject to its applicable license. [Distribution policy](../LICENSES/README.md)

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
