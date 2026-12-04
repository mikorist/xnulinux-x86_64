<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 02: A complete development session

## Before the first change

Read AGENTS.md and the public repository state. Check the exact Git revision and current qualification scope. Choose one eligible task, identify its expected technical delta, and inspect the relevant original source and acceptance conditions.

Example for a new local contributor worktree, with a clean base and a unique unused branch name:

```sh
git status --short
git rev-parse HEAD
git worktree add -b contributor/task-001 ../xnu-task-001 HEAD
```

Use a separate working directory for another agent. Do not overwrite existing work or reuse an occupied branch/output directory.

## Execute the task

Check available resources, active processes, reservations and applicable host requirements. Use the verified public recipe for the task rather than inventing a build command. Keep exact inputs, versions, commands, exit status and local evidence. Increase research or verification when an unexpected result demands it; group routine work when the mechanism is understood.

If an experiment requires unavailable dependencies, missing evidence, or separate authorization, stop that operation and record the exact re-entry condition. Do not run an unapproved physical module or change host protections.

## Verify and hand off

Review the actual diff and scoped evidence. Use templates/RESULT.md for the result and templates/HANDOFF.md for the next agent. Distinguish static, build, isolated guest, hosted and physical evidence. No new checkpoint is justified by administrative work alone.

For a difficult or disputed result, copy prompts/03-REVIEW.md into an independent review session and supply only the necessary approved evidence. The reviewer does not modify the development workspace.

The maintainer evaluates the evidence and admits changes. Do not automatically push or publish. In a new chat, use prompts/04-RESUME.md and the recorded handoff, not an old conversation as authoritative state.

The original session limits, central journal ownership, backup verification and reconciliation are documented in [OPERATIONS.md](../OPERATIONS.md).
