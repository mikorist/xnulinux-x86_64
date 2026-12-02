<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 07: Handoff, resume and contribute

A useful engineering result survives the conversation that produced it. The next agent should need the exact revision, scope, evidence and next safe action, not a transcript of every chat.

## Step 1: Preserve a result

Fill in [RESULT.md](../templates/RESULT.md) and [HANDOFF.md](../templates/HANDOFF.md). Record the exact inputs, output identities, test conditions, failed attempts and remaining uncertainty. Keep private logs and machine details local. Distinguish the published base from your new local observations.

For one significant result, submit one coherent evidence packet. Do not advance the upstream checkpoint number yourself. Use a local task ID until the maintainer admits the result.

## Step 2: Resume from actual state

In a new conversation use [the resume prompt](../prompts/04-RESUME.md) and the saved handoff. Verify revision, candidate identity, running jobs and reservations before replaying any operation. A previous tool timeout does not prove that nothing happened.

## Step 3: Review the contribution

Run from your own repository root:

```sh
git status --short
git diff --stat
git diff --check
git diff --cached --stat
git diff --cached --check
git ls-files -- WORKING_FOLDER/.local/
```

Inspect the actual diff and staged paths. The last command should return no private library or local files. These commands do not prove absence of secrets. Apply [PUBLICATION.md](../PUBLICATION.md) and the repository's contribution, license and maintainer procedures. Use [the publication review prompt](../prompts/05-PUBLICATION-REVIEW.md).

Submit a reviewed contribution via the project's authorized contribution route. The human maintainer admits official results and controls publication. Do not automatically push or claim that a local result changes the public project state.

## Expected outcome

A reviewer can identify the exact change, recreate the relevant test if the required public inputs exist, understand why the result is scoped, and continue the next eligible task. If a required input is absent, disclose it rather than claiming reproducibility.
