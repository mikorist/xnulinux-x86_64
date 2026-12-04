<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Reproduction on your own infrastructure

Use the public repository at an exact revision. Public sources, recipes, tests, notices, patches and reports are the starting point; the private laboratory is not a dependency that a contributor is assumed to have.

Record your Linux distribution and kernel, compiler and toolchain versions, relevant source revisions and test environment. Choose resources appropriate to the task; do not copy host-specific storage paths, quotas, backup schedules or authentication details from another installation. Use relative workspace paths or explicitly configured local paths. Keep private configuration outside tracked files.

Inspect the public README, CONTRIBUTING.md, LICENSE-COMPLIANCE.md and referenced qualification and build documents. Obtain pinned third-party sources through their authorized upstream distribution channels, with exact revision and applicable license. Do not distribute retained binaries, proprietary SDK contents, private books, or artifacts without confirmed redistribution rights. Preserve attribution, original license texts and code semantics.

Prepare isolated candidates and finite test plans. Record the exact commands, inputs, environment, expected results, exit status and evidence hashes. Avoid unapproved physical module loads or host policy changes. Do not treat emulator, nested virtualization, and physical hardware as interchangeable.

When an artifact or original recipe is absent from the public revision, identify the precise missing dependency and whether it can be reconstructed from public sources. Report what can actually be reproduced; do not promise that every historical experiment can run from the repository alone until a clean-clone test establishes that fact.

The [recovery inventory](RECOVERY.md) now carries the exact ordered DP296 input identities and normalized command vectors. This does not remove the clean-source and license HOLDs.
