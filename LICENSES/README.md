<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Open source, licensing and source remediation

XNULINUX is a multi-license project. The [root license notice](../LICENSE) and the applicable file-specific license grants and notices govern the code; this document describes the project's engineering and distribution policy. It does not change any existing license or grant additional rights.

## Source remediation policy

Maintainer-approved policy, November 28, 2026.

We apply the licensing and provenance discipline expected of established open-source systems. Every required component must have verifiable provenance, appropriate licensing and preserved attribution. A successful build, public availability, or an SPDX identifier alone is not proof of redistribution rights. Our objective is a minimal, legally redistributable open-source platform, not a copy of every historical XNU implementation.

1. **Restore original notices.** When a valid license grant is established but attribution is missing, restore documented original copyright notices and license texts. Do not invent attribution or license grants.
2. **Use a licensed alternative.** Where the grant is unclear or incompatible, seek a suitable open-source replacement and verify its license, dependencies and technical compatibility.
3. **Implement independently.** If no suitable alternative exists and the capability is required, develop a genuinely independent minimal implementation from legitimate specifications and documented requirements, with recorded provenance. Do not disguise copying as independent work.
4. **Remove unnecessary code.** Omit components that the production platform does not need, following dependency, compatibility and regression review. Preserve historical evidence and required functionality, diagnostics and protections.
5. **Keep unresolved components on HOLD.** If an essential capability has no established lawful solution, withhold the affected source and artifacts from redistribution while independent development continues.

This policy applies across all version targets, Intel and AMD, kernel, Darwin runtime, SDK, toolchain, generated inputs and their dependencies. Replacements and removals require technical review and appropriate cross-vendor and version-specific regression tests. No blanket relicensing, invented attribution, disguised copying or proprietary dependency in the required open-source path.

Maintain the GPL Linux-side and APSL XNU-side licensing and provenance boundaries; their interaction does not itself establish license compatibility. Preserve applicable upstream notices and corresponding-source obligations. A functional replacement is evaluated separately from exact historical reproduction. The source licensing and release gates remain independent of technical test results; this policy does not close any HOLD or authorize distribution.

## License texts and further reading

- [GPL-2.0-only](GPL-2.0-only.txt)
- [Linux-syscall-note](Linux-syscall-note.txt) (only where the upstream file explicitly carries the exception)
- [GPL-2.0-or-later](GPL-2.0-or-later.txt)
- [APSL-2.0](APSL-2.0.txt)
- [BSD-2-Clause-Patent](BSD-2-Clause-Patent.txt)
- [MIT](MIT.txt)
- [Project philosophy](../docs/project-philosophy.md)
- [Distribution plan](../docs/maintainers/distribution-plan.md)
- [Public licensing page](https://xnulinux.mikorist.com/licensing/)

Refer to the actual rights and terms applicable to each file and dependency. Proprietary macOS software is not made open source by XNULINUX.

## Software freedom and compliance

See the [project-wide compliance policy](../LICENSE-COMPLIANCE.md) for the four freedoms, independent source and distribution gates, contribution sign-off, audit methodology and reporting. Inventory results are not license clearance.
