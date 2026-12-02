<!-- SPDX-License-Identifier: GPL-2.0-only -->

# XNULINUX research guide

Public adaptation of the research guide. Use [README.md](README.md) for the reading list and [EVIDENCE.md](../EVIDENCE.md) for technical scope. Apply Adaptive Engineering Mode. This is a retrieval guide, not a new acceptance criterion.

## Find the right kind of answer

Begin with the question the evidence actually leaves open. Separate hardware guarantees, firmware contracts, implementation behavior, and observations in an emulator. Identify the exact XNU revision, processor family/model, firmware and loader version, and Linux/QEMU/KVM revision and configuration where relevant. Do not generalize one configuration to another without evidence.

For XNU, Darwin and Mach, use the pinned original source, Apple and CMU material for implementation lineage; reference books by Singh and Levin are orientation, not replacements for the source. For processors, firmware and operating systems, consult the applicable AMD APM and family-specific PPR/errata, Intel SDM, Linux timekeeping/barriers, GNU GRUB, BSD and relevant OS texts. xv6 is an educational reference, not the XNU implementation.

For free software, use GNU material for vocabulary and ethical argument. Verify the actual license and distribution boundary. Unix history and writing references inform engineering judgment and narrative craft; their authors are not interchangeable authorities on project policy.

When the answer is unclear, start with upstream source/history, official specifications, vendor errata, maintainer discussions and original research. Widen to BSD, illumos, Mach, archival mailing lists and analogous implementations as appropriate. Treat third-party posts as leads rather than proof. Don't search just to fill a bibliography.

## Judge the idea

Record the source, revision or section, what it establishes and what it does not. Compare it to the exact project version. Explain conflicting references instead of averaging incompatible claims. Identify a test that could distinguish competing explanations within existing authorization and isolation boundaries. Prefer the smallest justified change.

The AMD clock work illustrates the distinction between bootstrap reference, calibrated counter frequency and loader epoch. Two timer observations in the same emulator are not automatically independent physical clocks. A missing loader epoch cannot be manufactured from a later timestamp. Consult the actual public evidence for current status.

## Output and provenance

Separate observations, inference, unknowns and the next useful question. Cite sources actually consulted. Preserve authorship, original notices and versions. Clearly identify extracts. Public reading access is not permission to redistribute text or incorporate code. Reviewers stay read-only unless explicitly authorized otherwise. Existing evidence, HOLD and publication rules remain binding.
