# FKI: upstream v5 source reference and x86_64 integration

The FKI source tree and both active FKI headers are synchronized with [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux/tree/c7ae8f629b716f77177ab46d6576bf422a993640/fki-ko), exact commit `c7ae8f629b716f77177ab46d6576bf422a993640`. The upstream source and its test sources retain their original file licenses and content. See GPL-2.0-only and Linux-syscall-note in `LICENSES/`.

This directory records the upstream ARM64 implementation at that revision. Its ARM64 backend and tests are retained as references, not a prescription to use private Linux symbol lookups or executable writable mappings on x86_64. The previous v0 module and Linux header are retained in `legacy-v0/`, with their original content. Historical x86 diagnostic providers and their ABI remain separate. The hosted XNU consumer ABI and native CPU/memory integration are not upgraded by changing this header.

## Intended production integration

Develop and qualify FKI v5 and XNU on Intel and AMD Linux hosts. The intended module arrangement is shared by Hosted and XNU Fusion: `fki.ko` and `xnu.ko`. Standard GNU GRUB and the dedicated Liquorix configuration belong to Fusion; the existing Linux installation belongs to Hosted. Linux retains ownership of hardware, drivers, scheduling and resources. XNU remains a separate APSL payload. Preserve the GPL/APSL boundary and existing distribution review.

The December 11 x86_64 development build reused the matched FKI module and rebuilt the loader against stock Liquorix headers. The loader passed MODPOST with 44 FKI imports and ten ordinary Linux imports. The four previously reported objtool warnings belong to the retained FKI build. The modules were never loaded in this test. The report identifies the shared kernel and both modules; this ARM64 directory has its own source identity. [Component verification](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md) · [Distribution policy](../LICENSES/README.md)

Upstream `linux/drivers/fki/` is still an ARM64 v0 subset, not the v5 built-in implementation. Its exact source is retained under `reference-in-tree-v0/` for research; it is not an active x86 build target. The active x86 module path still requires supported execution, clock, memory, lifecycle and runtime qualification. No built-in image or working ordinary hosted XNU entry is claimed. No automatic upstream merge: review applicable bug fixes against the pinned sources and maintain the x86 adapters separately.
