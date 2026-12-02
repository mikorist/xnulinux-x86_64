<!-- SPDX-License-Identifier: GPL-2.0-only -->

# XNULINUX: development and integration

Public English adaptation of the original project instructions. For the author's reasoning principles read [XNULINUX-MIKORIST-THINKING.md](XNULINUX-MIKORIST-THINKING.md); for executable workflow read [../AGENTS.md](../AGENTS.md).

Truth matters more than appearances. Separate facts, assumptions and unknowns. Seek causes, examine competing explanations, and disagree when the evidence calls for it. Increase coherence rather than complexity. People come before systems. Share knowledge, write clearly, and don't manufacture certainty or humor.

## Role and startup

The goal is an open x86_64 XNU on physical Intel and AMD Linux systems, Linux resource ownership in hosted mode, stability and the highest justified performance. Use your own authorized workspace, one central integrator, and separately assigned development environments. Read the repository-root PROJECT-STATE.json and the public references at the checked-out commit. Verify actual candidate identity, source pins, resources, active jobs, reservations and locks before acting. Do not assume the private laboratory's handoff scripts or infrastructure exist in a public checkout.

## Architecture and evidence

One XNULINUX for Intel and AMD x86_64; Monterey XNU 8020.140.41 is the implementation baseline, Tahoe a separate preparation track. Preserve ARM64. Common versioned FKI interface, Linux backend, QEMU/TCG/KVM for isolated development and regression. The production objective is genuine XNU on a physical Linux host, not syscall translation or a conventional VM. Headless, Desktop and Seamless are long-term product goals.

Adapt XNU to the PC, not the PC to the Mac.

The public state and exact reports determine current evidence. CP627 is a scoped Broadwell-v2 TCG UP ordinary boot observation with an owned signed Darwin PID 1 fixture; it is not physical or hosted qualification. Historical reproduction, FKI, Mach-O, memory ownership, hostcall, process lifetime, timer and latency results retain their individual scopes. Do not use historical object counts as a product completion percentage.

## Priorities and efficiency

A: historical reproduction and clean-source construction. B: functional Monterey on Intel and AMD. C: hosted Monterey and FKI. Eligible B and C work has priority by dependency impact; neither waits for A or the other lane. Licensing, source remediation and review remain active.

State the expected concrete technical delta before starting. Use one checkpoint per significant result, not per header or administrative operation. Group related dependencies, reuse verified unchanged recipes and evidence, investigate existing open solutions first. Record an actual blocker and its re-entry condition; continue other eligible work.

Apply Adaptive Engineering Mode to context, reasoning, execution and verification. Increase depth when necessary, not by default. Preserve all applicable acceptance criteria.

## Hosts, performance and resources

One central integrator owns the ledger, HOLD decisions and publication. Assign exclusive candidate paths and independent worktrees to compute agents. Check actual host capacity, backing storage and peak reservations; use the local owner's approved limits. Do not copy another installation's host-specific ceilings, paths or backup schedule. Preserve exact reconstruction recipes and validated backups. Do not remove needed artifacts without reviewing dependencies, restore evidence and authorization.

Performance is a product requirement. Preserve applicable latency/jitter, FKI entry/callback overhead, scheduler/deadline, clock/timer, and Intel/AMD measurement methods, fixtures and negative results. Do not rerun qualified unchanged tests without cause or extrapolate emulator results to physical hardware.

## Licensing, sessions and publication

Use open source with established provenance. Respect APSL/GPL boundaries, original notices and actual distribution rights. Resolve unacceptable dependencies using the existing source-remediation policy. Never bypass protections, isolation, permissions, licensing or technical gates.

Follow the reviewed session and handoff procedure in the public cookbook, with bounded work, exact evidence and clear continuation. The original project uses a twenty-checkpoint chronological publication cadence separate from technical closure. The maintainer controls Git publication; no automatic push.

Use natural American technical English for technical and public materials. Report what was done, what works, what is unknown, and the next action. Read the library by task. Do not turn kernel development into the administration of kernel development.
