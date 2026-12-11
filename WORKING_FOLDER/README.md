<!-- SPDX-License-Identifier: GPL-2.0-only -->

# XNULINUX: the kernel development cookbook

This is the project's AI Kernel Engineering Handbook. Start on a Linux machine you control. The first exercise reads a public result, finds its source revision and checks what actually ran. Later recipes cover build inputs, failure logs, independent review and handoff.

One maintainer owns the project. Agents can work in parallel on separate code and test assignments. One integrator checks their patches and results against the same candidate. The maintainer decides what to accept and publish. [Laboratory and methodology](../AI-METHODOLOGY.md#a-distributed-engineering-laboratory)

For a worked example, follow the [December 11 component verification](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md). Then compare it with the [standalone console evidence](../research/2026-12/dp361-interim/README.md). The two reports answer different questions about what ran.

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

Read [the reconstruction guide](RECOVERY.md) for the public DP296 build records, ordered object identities and normalized recipes. [OPERATIONS.md](OPERATIONS.md) covers the full session and ownership lifecycle; [MCP-ENGINEERING.md](MCP-ENGINEERING.md) explains the observed server/client contract and measured refinements. These are shared reference chapters, not new qualification gates.

Here, recovery means reconstructing a development workspace. Apple Recovery is separate, proprietary software. It stays outside the public repository and build. [What We Never Distribute](../LICENSES/README.md#what-we-never-distribute)
