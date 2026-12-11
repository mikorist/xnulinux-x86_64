<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 06: One maintainer, multiple agents

You can work on one Linux machine or several. Multiple AI clients do not imply multiple owners of the same files. One integrator owns the central state; other agents receive separate assignments and return evidence.

## Ingredients

An initialized central agent, an optional compute/development agent with its own authorized worktree, and an optional read-only independent reviewer. Use the AI models available to you; see [AI-AGENTS.md](../AI-AGENTS.md).

## Step 1: Assign a coherent task

Give the helper an exact base commit, candidate identifier, exclusive output location, relevant requirements, expected technical delta and resource budget. Do not give two agents the same writable worktree or output path. Confirm actual available resources and reservations before launch. A second host is a compute environment, not automatically a second central integrator.

Copy [the helper assignment prompt](../prompts/06-ASSIGN-HELPER.md). The helper returns a result and handoff, not an independent change to the central ledger.

## Step 2: Ask for an independent review when warranted

Use a separate read-only session when a difficult mechanism, contradictory evidence, repeated failure or significant consequence warrants another view. The maintainer uses paid Pro-level OpenAI ChatGPT, Anthropic Claude and xAI Grok services. GPT and Claude take assigned implementation or review roles; Grok is an occasional comparative reviewer. Provide an exact question and approved evidence, not a private archive. For the full two-stage process use [the review form](../project-context/XNULINUX-GROK-FORMULAR.md); for a shorter question use [the review prompt](../prompts/03-REVIEW.md).

For the December 11 candidate, separate assignments covered HFS device references, boot-memory planning and firmware packaging. Integration used the exact common Mach-O produced by the HFS change as input to both sets of checks. Running them on the old image would have tested a different product. [Worked example](../../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md)

## Step 3: Reconcile, don't vote

The integrator checks the exact source and evidence behind each recommendation. Two AI models agreeing is not two independent physical tests. A reviewer can be right about a bug and wrong about its cause. Retain contrary findings, negative results and remaining uncertainty. Apply only an authorized, justified change after reviewing its scope.

The maintainer decides integration and publication. Do not let agents automatically synchronize writable worktrees or modify each other's processes, locks or state.
