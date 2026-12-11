# ADR 0004: Separate standalone and hosted qualification

- Date: 2026-11-25
- Status: Separate execution evidence remains required. The rollout order below records the November plan.

The first physical target is now Fusion on the Core i5-7500T. Hosted shares its kernel and modules. See the [current qualification matrix](../qualification-matrix.md) for the outcome in each environment.

**December 2026 implementation note.** This decision records the original separation of standalone and hosted tests. The later [architecture](../architecture.md) uses a common kernel for Fusion and Hosted. Physical Fusion is the first execution target. The ordering described in the November decision belongs to that earlier plan.

## Context

Standalone tests isolate XNU initialization and provider compatibility. They do not exercise the Linux-hosted kernel boundary.

## Decision

Keep standalone reference tests and hosted FKI tests distinct. QEMU remains an isolated test environment, not a mandatory production dependency. Hosted integration is the product priority; retain isolated XNU tests for diagnostics and regressions. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

## Consequences

Each result must specify its execution environment. A physical hosted claim requires actual physical Linux-hosted evidence; a standalone mount or user program cannot establish it.

See [roadmap](../roadmap.md).
