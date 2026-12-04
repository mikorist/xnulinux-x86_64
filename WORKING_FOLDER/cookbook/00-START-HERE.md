<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 00: From zero to your first agent session

You need a Linux development machine you control, Git, Python 3, access to the public repository, and an AI client if you want AI assistance. Install additional compiler, linker, emulator and SDK dependencies only according to the particular public build recipe. Do not guess version pins or assume a physical machine has already been qualified.

## 1. Get the project

From your own Linux terminal:

```sh
mkdir -p "$HOME/src"
cd "$HOME/src"
git clone https://github.com/mikorist/xnulinux-x86_64.git
cd xnulinux-x86_64
git rev-parse HEAD
git status --short
```

Use an authorized fork for contributions. Record the checked-out commit before choosing a task. Read the root README and PROJECT-STATE.json at that revision. If WORKING_FOLDER is absent, the checkout predates this guide; do not assume an unpublished guide is already available.

## 2. Choose your agent access

For an agent that can already work in your local terminal, select this checkout as its workspace. No MCP connection is necessary.

For an agent in a separate chat or remote client, use [01-MCP.md](01-MCP.md) to connect your own authorized workspace through a compatible tool provider.

For a read-only reviewer, use public sources and the review packet alone. Do not give write or execution access to an agent that only needs to read.

## Optional: assemble your reference library

Follow [Recipe 03: Reference library](03-REFERENCE-LIBRARY.md) to obtain the books and articles from their public or authorized sources. Store local copies under `WORKING_FOLDER/.local/library/`; no book is required just to initialize the agent.

## 3. Give the first prompt

Copy [../prompts/01-INITIALIZE.md](../prompts/01-INITIALIZE.md) into your agent's chat. Fill in the workspace placeholder and select your own connection if the client requires it.

Check the returned commit, state, tool capabilities and missing prerequisites against your terminal. Do not accept a claimed tool connection on the strength of a text response alone.

## 4. Start work

After initialization, copy [../prompts/02-DEVELOP.md](../prompts/02-DEVELOP.md) and specify the task. Use [02-WORK-SESSION.md](02-WORK-SESSION.md) for a complete development session, including review and handoff.

If the available public evidence cannot support the requested test, record the missing dependency and select another eligible task. The private lab is not an assumed dependency.

If you are recovering after losing an existing lab, follow [RECOVERY.md](../RECOVERY.md) before initializing new work.
