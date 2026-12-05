<!-- SPDX-License-Identifier: GPL-2.0-only -->

# XNULINUX library: start here

**Local library setup:** [Recipe 03: sources, downloads and local filenames](../cookbook/03-REFERENCE-LIBRARY.md). Store optional copies under `WORKING_FOLDER/.local/library/`, outside tracked files.

Read by task, not by volume. This guide is a public adaptation of the original library navigation.

| Task | Read first | Read as needed |
|---|---|---|
| Development and integration | ../AGENTS.md, ../DEVELOPMENT.md, repository-root PROJECT-STATE.json | Exact source pins, applicable public requirements, current reports and evidence |
| Independent review | Supplied claim and scope, ../EVIDENCE.md | XNULINUX-RESEARCH-GUIDE.md and applicable original evidence |
| Monograph and public prose | XNULINUX-AUTHORIAL-VOICE.md | Writing and Unix references, published chapters and actual history |
| Technical or licensing question | Actual source, specifications, notices, public decisions | OS engineering and GNU references, prior reviews as leads |

## Authority and boundaries

A historical attachment is not a live handoff. An old PASS or HOLD is not automatically current. A report, a publication, a matching checksum, and an independently reproduced result are distinct. A textbook or another project's success does not qualify XNULINUX.

Use separate qualification scopes for Intel/AMD hosted through Linux/FKI and XNU-only VM diagnostics. The latter is not a separate product target. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified. Preserve Linux ownership and protection and license criteria. Do not promote emulator success to physical qualification or object reproduction to product completion.

Apply Adaptive Engineering Mode. Read the relevant primary material fully enough for the decision, not the entire library by default. Independent reviewers and editorial contributors remain within their assigned permissions.

The public reading list is in [README.md](README.md). External books are not bundled. Obtain legitimate copies from their publishers or authorized sources. No automatic import of third-party text or implementation code.
