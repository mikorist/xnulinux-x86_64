# Project navigation and responsibilities

Start with the [root README](../README.md) and [project state manifest](../PROJECT-STATE.json) for the current checkpoint, qualified scope, blockers and next step. The [qualification matrix](qualification-matrix.md) separates evidence classes; the [roadmap](roadmap.md) gives the acceptance order. The [research journal](../research/README.md) preserves history. The [architecture](architecture.md) describes the intended design, and the [source map](source-map.md) describes the pinned upstream tree.

## Choose your starting point

The [getting-started guide](getting-started.md) is for new readers. Use this page for the repository map and engineering workflow. The [monograph](../research/monograph/README.md) is the authored engineering history; the [qualification matrix](qualification-matrix.md) tells you what the evidence actually supports. You do not need to read the whole book before filing a documentation issue.

## Repository map

| Path | Purpose |
| --- | --- |
| fki-ko/ | Linux host interface and retained provider sources |
| xnu-ko/ | XNU loader and adapter sources |
| xnu-patches/ | Version-specific patch and reference material |
| linux/ | Linux-side interface material |
| scripts/, tools/ | Build and research tooling |
| tests/ | [Public test index](../tests/README.md), reviewed fixtures and regression tests |
| gpu/, kexts/ | Retained components for later qualification |
| targets/ | Version descriptors; Monterey identity validated, Tahoe preparation active; Golden Gate research only |
| docs/ | Current design, build, testing and maintenance reference |
| docs/evidence/ | Verified report links and future genuine screenshots/recordings |
| research/ | Chronological and thematic experimental reports |
| CHANGELOG.md | Reviewed changes and research milestones |
| LICENSE, LICENSES/ | Preserved licensing and attribution |

Directory presence does not establish runtime support. Some material is retained for review; no supported x86_64 release is available.

## Workflow and ownership

1. Development agents record significant results with evidence, test scope and unresolved questions. Intel and AMD share the same source baseline; compute and regression lanes remain distinct.
2. Documentation maintainers review each checkpoint in chronological order, including failed and incomplete outcomes. They reconcile the root README, qualification matrix, roadmap and relevant indexes with verified results.
3. The central integrator reviews source provenance, licensing, build and regression gates and publishes explicit reviewed changes. Documentation can be published independently of code qualification.
4. The next agent verifies the current state and continues the first unfinished eligible task.

Public main and x86_64-port normally contain the same reviewed increments. The arm64-reference branch preserves the original ARM64 implementation. Experimental candidates remain separate from the qualified baseline. During current DP361 development, reviewed publication follows ten distinct significant verified results. The historical twenty-checkpoint technical review remains separate and does not delay reviewed publication.

The technical sequence is shared hosted machine layer, hosted Darwin userspace and open headless runtime, then display and graphics integration with separate desktop and seamless acceptance, followed by dedicated GRUB packaging on the qualified Intel and AMD hosted base. Independent host-only GPU work may proceed earlier. Reproducibility and source review apply throughout; see [post-kernel platform](post-kernel-platform.md). See the roadmap for the actual acceptance gates. VM diagnostic evidence remains separate from full hosted boot, which remains open.

Version targets share one repository and central chronology. Monterey is the active baseline; Tahoe source preparation is separate. Track evidence and qualification per version and CPU vendor. See [architecture](architecture.md) and [CP628 comparison](../research/2026-11/checkpoint-628.md).

For the version-target extension principle, logical layout and Tahoe entry gates, see [version-target entry plan](version-targets.md).
