<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 04: Your first kernel engineering exercise

Start with an actual engineering question: what does this checkout establish, and what is the next eligible task? The first exercise is read-only. It teaches the distinction between reading evidence and generating a plausible story.

## Ingredients

A clean public checkout containing this guide, Git, Python 3 and an initialized agent with authorized read access. No compiler, privileged command, guest boot or network service is needed for this exercise.

## Step 1: Establish the starting point

From the repository root:

```sh
git rev-parse HEAD
git status --short
python3 - <<'PY'
import json
from pathlib import Path
s = json.loads(Path("PROJECT-STATE.json").read_text())
for key in ("research_checkpoint", "documentation_through", "next"):
    print(key, ":", s.get(key, "not present"))
for key in ("current_report", "build_report", "qualification_matrix", "roadmap", "batch_workflow"):
    p = s.get("references", {}).get(key)
    if isinstance(p, str):
        print(key, p, "present" if Path(p).is_file() else "missing")
PY
```

The numbers and paths are revision-dependent. A missing file is a dependency gap. A published next task is not proof of what someone has subsequently done in a private workspace.

## Step 2: Ask the agent for an evidence map

Copy this question after initialization:

> Read the published current report and qualification matrix referenced by PROJECT-STATE.json. Select one stated result. Trace it to the original public evidence and exact source or recipe revision where available. Identify what was observed, what was inferred, and what remains unqualified. Name one next eligible question and the evidence that would answer it. Stay read-only.

## Step 3: Check the answer

Compare the agent's references and claims with the actual files. Does it distinguish a compile from a boot, a guest from physical hardware, and a scoped PASS from closure of a parent HOLD? Does it report missing sources honestly? If it makes a claim without evidence, ask it to correct the report rather than increasing its confidence.

## Expected output

A short evidence map with exact source paths, a scoped result, missing prerequisites, and a justified next action. This exercise does not produce a new technical checkpoint or qualify anything. If the agent cannot read the repository, return to the connection recipe. If evidence is absent, report the gap.

After you can independently verify this answer, proceed to [Recipe 05](05-BUILD-TEST-DIAGNOSE.md).
