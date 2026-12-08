# Publishing research incrementally

## Current desktop baseline

DP361 is the baseline for the hosted desktop. Two of eight scoped functional milestones are complete (25%): the integrated dual-host build and Intel/AMD QEMU PID 1. Current integration builds on the Build15 checked early hosted return; terminal-state review and the next actual startup and clock-init consumers follow. Independent userspace diagnostics retain their own scope. This index does not measure time, effort, release readiness or complete OS functionality. Hosted and physical qualification remain separate. [Current evidence and reporting method](../../research/2026-12/dp361-interim/README.md).

The research journal is a chronological record, not the entire public repository. Keep canonical reports linked to their source checkpoints and actual evidence.

<details>
<summary>Expand diagram</summary>

```mermaid
flowchart TD
    A[Recorded checkpoint] --> B[Identify scope and changed source]
    B --> C[Prepare English report]
    C --> D[Review evidence and provenance]
    D --> E{Suitable for publication?}
    E -->|No| F[Hold with reason]
    E -->|Yes| G[Review selected changes]
    G --> H[Maintainer approved integration]
    H --> I[Verify remote commit]
    I --> J[Record publication]
```

</details>

## Report content

Describe the question, source pin, configuration, commands, measured result, failed attempts, limitations and reproduction dependencies. Preserve corrections rather than silently replacing historical findings. Cross-link related reports and update the qualification matrix when the evidence changes.

## Review boundaries

A translated summary is not automatically a complete export of all associated source records. Record incomplete coverage separately. Re-review changed source records; do not publish restricted files merely to close a coverage gap.

The local inventory and publication ledger remain private working data. Only an independently verified remote commit establishes publication. A new draft, local commit or successful test is not itself a published record.

## Public communication

Group meaningful findings into reviewed reports. Update upstream discussions after relevant public evidence is available. Do not imply upstream endorsement or product support. Keep historical source versions and explicit standalone/hosted distinctions.

## Development cadence

The maintainer-approved rule after CP620 is chronological publication of every significant reviewed outcome, including PASS, FAIL, HOLD and incomplete experiments. Update the root README, qualification matrix, roadmap and affected indexes together. Ten-checkpoint work series and twenty-checkpoint technical integration reviews remain separate; an open technical review does not delay reviewed documentation. Publish only qualified reusable source and tests; hold unready code with a specific reason. Verify the current [project state manifest](../../PROJECT-STATE.json) against the checkpoint and publication evidence before publishing. Do not infer technical closure or individual-record clearance from a report.

For reader-facing changes, check the entry paths in the root README, getting-started guide, FAQ and documentation index. Keep evidence and current qualification aligned. Preserve historical reports rather than adding jokes or stylistic changes to measured results.

## Reader-facing layout

Keep a compact navigation line and short status summary above the detailed engineering history. Show only the latest verified development phase and dated research update in the default README view. Put earlier CP/DP reports, older DP361 reports and historical engineering accounting in one closed Earlier research disclosure, with original evidence links and stable anchors. Apply the same current-first presentation on the public portal. Editorial updates do not count as development results. Retain stable section headings used by publication updates, fold long historical detail without deleting it, and give diagrams a plain-text alternative. Group documentation by reader task rather than file chronology. Use accessible labels and genuine evidence links; do not add a build or release badge for an unqualified result. Keep [evidence navigation](../evidence/README.md) aligned with reviewed reports.

## Mobile-first presentation

Treat narrow phone screens as a normal reading environment. Keep the first README screen focused on purpose, navigation and current status. Use compact, wrapping text summaries for architecture; place tall or wide diagrams in collapsed details or on linked technical pages. Avoid oversized banners, wide decorative tables, large badge rows and autoplay media. Keep essential results visible without expanding anything. Use responsive images with meaningful alt text and readable captions; do not crop evidence for decoration. Preserve a plain-text alternative. Check the rendered page at desktop and phone widths when browser access is available; otherwise record that rendering was not verified. Maintain this rule for future screenshots and release documentation.

Keep entry-point navigation short and wrapping on narrow screens. The public test index distinguishes runnable reviewed tests from retained reference code. Welcome ordinary project questions separately from bug and hardware evidence reports. Avoid adding new navigation pages when existing ones answer the same question.

## Documentation rendering gate

Before publishing documentation, parse all changed Mermaid blocks with a recorded Mermaid version, and run a full-tree Markdown syntax, local link/anchor, fence, table and details audit when navigation or shared documentation changes. Quote flowchart labels containing punctuation; prefer quoted labels generally. Verify diagram SVG generation and narrow-screen behavior in a browser when available. Syntax and link checks alone do not establish correct visual rendering. Preserve the audit report, tool versions, exact reviewed revision and any limitations. Do not treat a render error as a technical kernel failure, and do not alter experimental results to repair presentation.

## Status ownership and reconciliation

The current project state manifest is the short verified snapshot; the research reports are the evidence, and the roadmap describes future acceptance. Keep the FAQ, evidence index, scope overview, build/reproduction references, changelog and monograph coverage consistent with that snapshot. Historic next steps remain dated history. Count recorded review windows separately from closed reviews. Do not copy a historical snapshot over the live public tree or label a planning decision as a qualification result.

Current DP361 policy: publish after ten significant verified development results, independently of the historical twenty-checkpoint technical review. Advance only the verified public result prefix after owner push.
