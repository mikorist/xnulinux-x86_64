<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Evidence and qualification

Keep the exact conditions behind every technical claim. A source review, successful object compilation, partial link, full link, synthetic fixture, emulator observation, ordinary standalone boot, hosted execution and physical qualification are different evidence classes. A build on an AMD host is not proof of AMD kernel execution. A successful mount is not user-mode completion.

For every significant result record source revision, target version, host and execution class, CPU model where applicable, recipe, exact commands, configuration, artifact hashes, expected acceptance conditions, actual exit and observations, positive and negative controls, and known limitations. Keep local raw logs; publish only reviewed, relevant material that may be redistributed.

Before reporting PASS, check the exact applicable criteria and the actual evidence. PASS_SCOPED describes a narrower verified result. HOLD remains open until its original closure conditions and review are satisfied. INCOMPLETE and UNVERIFIED distinguish missing evidence from a demonstrated failure. Do not invent a result, relax a criterion, or infer physical or hosted success from a TCG test.

Count what was measured. A checksum list records artifact identities. A functional test needs an executed path, an input and an observed outcome. The [component report](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md) gives distinct results for source replay, compiler/linker output, HFS+ file contents and the unexecuted physical interval.

Use the repository's public qualification matrix and current project state. If the required acceptance condition or proof is not public, record that limitation and seek maintainer clarification or independently establish the necessary evidence. Never silently reconstruct unavailable evidence from an old summary.

Use templates/RESULT.md and templates/HANDOFF.md. These are documentation aids, not new gates or a replacement for the established checkpoint and review history.

## DP361 desktop evidence

R94: standalone GRUB/XNU, two TCG models, owned PID 1, independent PTYs and two windows. Saved raw guest records reconstruct fourteen identical-scope frames. R95 is a separate Linux image, not a boot observation. [Report](../research/2026-12/dp361-interim/reports/2026-12-12-darwin-terminal-and-two-window-desktop.md).
