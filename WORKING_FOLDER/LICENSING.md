<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Licensing and provenance

WORKING_FOLDER is the portable operational and development minimum of XNULINUX, not merely an educational supplement. It follows the same provenance, licensing and distribution policy as the rest of the project. Preserve each component's actual license grant, original copyright and notices, applicable license text, attribution and corresponding-source obligations. Project-authored documentation and tools already marked GPL-2.0-only keep that license; this is not a blanket grant for material imported later. APSL-2.0 XNU-side code, GPL Linux-side code, and other dependencies or examples retain their own verified terms. Do not combine incompatible material into a single work or assume that placing it in a separate directory resolves compatibility. Review the actual interfaces, linking and distribution. Include required additional license texts when a reviewed component needs them. Withhold anything whose rights or provenance remain unresolved. No automatic relicensing, fabricated notices, or license clearance by checksum. The repository's LICENSE, LICENSE-COMPLIANCE.md and LICENSES/ are authoritative alongside file-specific grants.

## Applicable terms

| Material | Treatment |
| --- | --- |
| Existing project-authored Markdown, prompts, recipes and checker | GPL-2.0-only where already granted; retain SPDX markers |
| Current project-authored recovery JSON metadata | Existing GPL-2.0-only directory default for files without comment syntax; no grant for referenced objects |
| XNU source, patches and derived code | Actual upstream grant, typically APSL-2.0; preserve notices and review compatibility |
| Linux and FKI code | Actual GPL terms and applicable source obligations |
| Third-party tools, examples and libraries | Their verified licenses (including permissive or other copyleft terms); record origin and exact revision |
| Generated files and build dependencies | Review input provenance, generator and output terms; generation alone does not establish a grant |
| Proprietary Apple software | Exclude from all public outputs, including Git history and nested packages. See [What We Never Distribute](../LICENSES/README.md#what-we-never-distribute). |
| Other material with unclear rights or confidential content | Withhold from publication until rights and disclosure are established. |

## Before adding a component

Record its source, revision, original notices, actual SPDX expression if established, applicable license text, modifications, dependency and distribution obligations. Review the exact staged diff and its relationship to other components. Use [the project compliance policy](../LICENSE-COMPLIANCE.md) and [license texts](../LICENSES/README.md). Preserve existing grants and do not invent SPDX metadata. The current directory default is not permission to relicense imported work. The recovery inventory is not an SBOM or proof of clearance.

Use the existing license inventory tool for triage. Review REUSE metadata, dependencies and transitive obligations when applicable. Keep licensing and technical qualification separate. The open source-license HOLD is unchanged.
