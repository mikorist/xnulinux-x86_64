<!-- SPDX-License-Identifier: GPL-2.0-only -->

# How the local MCP workflow was refined

MCP is a tool interface, not a kernel build system. The development machine executes the commands. ChatGPT coordinates bounded operations and receives the results. The private lab uses two workspace-scoped MCP v2 servers, a central Linux workspace and a separate compute workspace, plus an independently authorized administrative diagnostic route. The observed transport was OpenAI Secure MCP Tunnel (`tunnel-client`), not Cloudflare's tunnel executable. The service exposes health and readiness locally, not on the public Internet. The exact deployment, addresses, credentials and private server code are not distributed here. An authorized local terminal agent can use the same engineering workflow without MCP.

## Tool contract

The December 2026 reference session exposed 13 operations: `xnu_project_status`, `xnu_git_review`, `xnu_read_file`, `xnu_list_directory`, `xnu_write_file`, `xnu_create_directory`, `xnu_delete_path`, `xnu_run_command`, `xnu_start_process`, `xnu_process_output`, `xnu_process_list`, `xnu_stop_process`, and `xnu_batch_read`. The names are not a permission grant. Inspect the actual tool definitions. The shell runs in an isolated environment with the assigned workspace writable and host runtime trees read-only; home and unrelated disks are hidden. Use separate, least-privilege administrative access only where explicitly authorized, never to evade a refusal.

The v2 batch extension added one read-only operation to twelve existing tools on each host. It accepts 1-50 ordered read_file, list_directory and stat operations, with a 300 KiB per-file read limit and 512 KiB serialized result cap. No shell or Git execution is hidden inside the batch. Invalid schema rejects the request; per-item OUTPUT_LIMIT requires a smaller range. The same path helpers and isolation remain. Example request to the discovered batch tool:

```json
{"operations":[{"type":"read_file","path":"AGENTS.md","start_line":1,"max_lines":80},{"type":"stat","path":"PROJECT-STATE.json","include":["size","isFile"]},{"type":"list_directory","path":".","max_entries":40}]}
```

Use it for compatible reads. Return exact relevant lines and compact metadata; split a large required document into ranges (initially 50-100 lines). An output limit on the server is not a promise that the complete result reaches the model. In measured runs the client truncated outputs of about 43,000 and 19,000 tokens despite successful reads. Target 4,000-6,000 emitted tokens as an adaptive starting point, not a quota; track full required coverage across calls. Do not increase server limits to fix client truncation. Refresh the client catalog after a separately reviewed schema change and verify the discovered tools and harmless read-only operations.

## Measure the real bottleneck

The December 1, 2026 investigation measured client wall time for trivial operations, not local shell CPU time or a kernel build.

| Workload | Separate calls | Grouped | Observed improvement |
| --- | ---: | ---: | --- |
| Five trivial operations, central | 14.054 s | 2.749 s | about 80% less time |
| Five trivial operations, compute | 13.784 s | 2.669 s | about 81% less time |
| Three trivial commands and three first-line reads, central | 15.298 s | 2.953 s | 80.7% less, 5.18x |

These are small samples, not general latency guarantees or a claim of faster tunnel protocol. The last comparison uses different API shapes; it measures a practical client workflow, not a controlled transport benchmark. No keepalive, DNS, MTU, congestion-control, TTL or polling parameter change produced these improvements. The active tunnel had no queue pressure in the inspected snapshot. Do not tune a working transport based on unrelated software or a single latency sample.

The useful optimization was to do related work locally in one bounded call: check prerequisites, run a coherent recipe, capture logs and hashes on disk, return a compact result. Use finite process handles for longer work, inspect terminal outcomes, avoid repeated tiny polls. The observed hosted deadline was 120 seconds including queue time (December 2026 documentation; verify current provider limits). A longer local command timeout does not extend it. Never blindly repeat a timed-out write. Distinguish transport failure, local execution failure and actual kernel behavior. A missing response is UNKNOWN until reconciled.

For diagnostics measure client RTT separately from local execution, tunnel queue, polling age, health/readiness and TLS. Historical success is not present readiness. Keep logs and admin endpoints local. For a justified tuning experiment change one supported variable at a time with rollback, enough repetitions and p50/p95 plus failure counts. Do not expose private listeners, duplicate tunnel clients to increase quota, disable authentication or alter protections. An independently authorized fallback after repeated genuine availability failures must preserve workspace scope and reconcile uncertain mutations before continuing; a permission denial is not an availability failure.

References: [MCP specification](https://modelcontextprotocol.io/), [Secure MCP Tunnel guide](https://developers.openai.com/api/docs/guides/secure-mcp-tunnels), [provider status](https://status.openai.com/). Use current official installation instructions for your own account and service. This is an operational description of the measured project workflow, not a downloadable or independently reproduced implementation of the private MCP server.
