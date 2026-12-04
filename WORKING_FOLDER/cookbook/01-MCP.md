<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Recipe 01: Connect an agent to your own workspace

MCP (Model Context Protocol) gives compatible AI clients access to tools. It does not by itself grant access to your Linux machine. You must first provide and authorize a trusted tool server.

## Choose the right route

- Local terminal agent: no MCP required.
- Local MCP-compatible desktop client: use the client's supported local-server configuration and a trusted workspace-scoped tool provider.
- ChatGPT remote connector: use an authorized MCP provider and the supported HTTPS or Secure MCP Tunnel connection. A private server should not be made publicly accessible merely to connect a chat.
- GitHub connection alone: suitable for inspecting public or authorized repository content; it does not provide access to your Linux terminal or test environment.

## Prepare your tool provider

Use the provider's current installation documentation. Install it from a verified source, check its permissions, and restrict its file access to the dedicated project checkout. Prefer read-only access for initial testing and reviews. Use an unprivileged account, keep authentication outside the repository, and do not grant unrestricted access to your home directory or other systems.

The original laboratory uses two workspace-specific MCP connections and an independent administrative diagnostic connection. These private servers and their deployment details are not distributed by this guide. Tool names and counts may differ in your setup. A separate redistributable server implementation or a tested installation recipe would be required before claiming identical MCP deployment from the repository alone.

Official MCP documentation: https://modelcontextprotocol.io/

## Connect ChatGPT where supported

1. Open ChatGPT's Plugins settings and look for the option to add a custom MCP server.
2. Give the connection a local descriptive name, for example XNU Central Workspace.
3. Select the connection type supported by your provider: its authorized HTTPS endpoint or your own Secure MCP Tunnel.
4. Configure the provider's required authentication through the client. Do not paste secrets into the agent's prompt or tracked files.
5. Inspect the risk notice and discovered tool definitions. Create and install the connection only if you trust it and its permissions match the task.
6. Open a conversation and select the plugin as required by the client. Use [../prompts/00-CHECK-ACCESS.md](../prompts/00-CHECK-ACCESS.md).
7. When tool definitions change, use the connection's refresh option if your client exposes it. Recheck the actual discovered catalog and a harmless read-only action. If refresh is unavailable, follow the provider's documented update procedure. Do not remove a working connection before confirming that replacement is possible.

These controls depend on client version, plan, account and workspace permissions. Official documentation describes availability and different administration routes; this project does not promise that every account can connect a custom server. If your account lacks the capability, use an authorized local agent or another supported MCP client. Never work around a permission denial.

Current setup reference (consulted December 2, 2026): [Connecting custom MCP servers in ChatGPT](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt). Local plugin support and other setup routes may differ; see [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

## Minimum useful capabilities

For review: list the assigned workspace, read relevant text, inspect file metadata and read Git state.

For development: separately authorized editing of assigned files, bounded local build/test execution and retrieval of process results. Inspect the actual tool definitions and their limits. Do not assume that a tool exists because a prompt mentions it.

The original workspace tools support grouped read-only operations. If your provider has a batch read capability, group related small reads and split dense or large documents into bounded sections. Adjust output volume to the actual task; preserve full required source coverage. Never treat truncated output as a completed read.

## Common failures

No tools: check selection, connection state and permissions. Wrong checkout: stop before editing. Stale tool catalog: use the documented refresh workflow and repeat a harmless test. Output too large: use smaller ranges within the permitted capabilities. Permission or scope denial: stop the affected operation; do not switch tools to bypass it. A connector failure is not a kernel failure.

For the actual v2 tool contract, measured transport experiments and bounded-call technique, read [MCP-ENGINEERING.md](../MCP-ENGINEERING.md).
