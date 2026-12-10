<!-- SPDX-License-Identifier: GPL-2.0-only -->

# XNULINUX: the kernel development cookbook

## XNU Fusion (December 5, 2026)

XNU Fusion is the planned integrated product of the XNULINUX project. Two kernels. One system. Liquorix is the primary Linux candidate, with a small XNULINUX integration patch set. Linux retains the PC hardware and drivers. Review and improve AFK-surf FKI v5, qualify the development fki.ko on Intel and AMD, and retain the shared module layout for the two development paths. Standard GNU GRUB starts Linux, which prepares and starts the separate XNU payload when its dependencies are ready. Darwin is the user environment. No complete hosted desktop or installable XNU Fusion release has been qualified.

[December 10 shared Monterey build report](../research/2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md).

December 10, 2026: the shared Monterey candidate completes an incremental XNU build with 1,118 linked objects and no undefined symbols. Both unsigned modules build and pass strict MODPOST against the actual Liquorix 7.3.5-2 target. The changed kernel reaches the owned Darwin PID 1 in standalone Broadwell-v2 TCG. No module was loaded. Hosted execution, physical Intel/AMD operation, original launchd, clean-source reconstruction and distribution remain unqualified.

Hosted and XNU Fusion are developed in parallel from one Monterey implementation. Hosted uses an existing Linux installation; Fusion adds standard GNU GRUB, dedicated Liquorix and Recovery/installation provisioning. The intended shared module layout is fki.ko and xnu.ko. Hosted component validation comes first where practical, but Fusion development does not wait for a finished Hosted system.

For Fusion, version-matched user-supplied Monterey BaseSystem/Recovery is the planned first serious graphical stage. Generic Hosted uses a prepared ordinary system disk; Recovery is optional. No proprietary Apple image is included, and Recovery, installation and physical operation remain unqualified.

**The future of AI-assisted systems engineering is not a demo. It's a working method.**

XNULINUX is an open engineering project and a practical guide to developing a kernel with AI. The goal is to make the software, engineering knowledge, working method, and reasoning portable. Clone the project, connect an agent to your own machine, give it the right context, and learn to produce results that another human or agent can independently check.

One human maintainer, three paid Pro-level AI services (OpenAI ChatGPT/GPT, Anthropic Claude and xAI Grok), and a distributed engineering lab: local Intel and AMD machines, remote servers, networked tools and Borg backups. GPT and Claude handle assigned engineering and review; Grok provides occasional independent comparisons. The maintainer directs the work and controls builds and publication. [Laboratory and methodology](../AI-METHODOLOGY.md#a-distributed-engineering-laboratory).

AI-assisted kernel development is already happening. We believe it will become a normal part of systems engineering. The point is not to replace technical judgment with generated answers. The point is to make good engineering judgment explicit, transferable, and testable.

Adapt XNU to the PC, not the PC to the Mac.

## Cook from the beginning

| Recipe | What you learn |
|---|---|
| [00: Start here](cookbook/00-START-HERE.md) | Get the repository and initialize a workspace. |
| [01: MCP](cookbook/01-MCP.md) | Connect an authorized tool provider or use a local agent. |
| [02: A development session](cookbook/02-WORK-SESSION.md) | Select, execute, verify and hand off one task. |
| [03: Reference library](cookbook/03-REFERENCE-LIBRARY.md) | Obtain the books and articles and tell the agent where they live. |
| [04: Your first kernel engineering exercise](cookbook/04-FIRST-EXERCISE.md) | Learn to read state, source and evidence before changing anything. |
| [05: Build, test and diagnose](cookbook/05-BUILD-TEST-DIAGNOSE.md) | Find an exact recipe, define acceptance, and interpret results. |
| [06: Work with multiple agents](cookbook/06-MULTIPLE-AGENTS.md) | Assign isolated tasks and review independent findings. |
| [07: Handoff and contribution](cookbook/07-HANDOFF-AND-CONTRIBUTION.md) | Preserve work, resume later and prepare a reviewed contribution. |

The [prompt index](prompts/README.md) tells you exactly what to copy into your AI client. Start with read-only access testing, then initialization, then an assigned development task.

## The project's mind

[project-context/README.md](project-context/README.md) is the canonical context index. The [author's reasoning principles](project-context/XNULINUX-MIKORIST-THINKING.md), [research guide](project-context/XNULINUX-RESEARCH-GUIDE.md), [authorial voice](project-context/XNULINUX-AUTHORIAL-VOICE.md), and review form describe how the project thinks and works. Read relevant originals, not a pile of duplicated summaries.

## What you can reproduce today

The first exercise uses public project state and evidence. Recipe 05 also includes two reviewed userspace tests that can be run without root or a guest image. The full private kernel candidate, complete clean-source build and exact original MCP deployment are not currently supplied by this repository. The cookbook teaches the engineering method; it is not an export of the private workspace or a promise of complete build reproduction.

## The operating rules

[AGENTS.md](AGENTS.md) is the agent entry point. [DEVELOPMENT.md](DEVELOPMENT.md) defines the architecture and work lanes; [EVIDENCE.md](EVIDENCE.md) defines evidence discipline; [REPRODUCIBILITY.md](REPRODUCIBILITY.md) explains dependencies; [PUBLICATION.md](PUBLICATION.md) defines the disclosure boundary. [AI-AGENTS.md](AI-AGENTS.md) explains model-independent roles.

Always use the repository's [published project state](../PROJECT-STATE.json) and [AI methodology](../AI-METHODOLOGY.md) at your checked-out revision. No specific paid AI subscription or original private laboratory is required to understand the method. Some historical build inputs or exact server recipes may not yet be publicly reproducible; check availability before claiming that they are. A missing dependency is a finding, not a reason to invent one.

This guide teaches the workflow. It is not a claim that XNULINUX has completed all kernel, physical hardware, hosted or desktop qualification.

## The portable operational and development minimum

WORKING_FOLDER is not merely an educational supplement. It is the compact, transferable operating and development baseline of XNULINUX. Read [Licensing and provenance](LICENSING.md) before adding material.

## Recovery and actual lab operation

Read [RECOVERY.md](RECOVERY.md) for the public reconstruction baseline, ordered object identities and normalized recipes. [OPERATIONS.md](OPERATIONS.md) covers the full session and ownership lifecycle; [MCP-ENGINEERING.md](MCP-ENGINEERING.md) explains the observed server/client contract and measured refinements. These are shared reference chapters, not new qualification gates.
