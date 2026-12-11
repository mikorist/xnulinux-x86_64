<!-- SPDX-License-Identifier: GPL-2.0-only -->

# Software freedom and license compliance

**Software freedom is an architectural requirement.**

The compiler may ignore copyright. We don't.

If we cannot free it, we replace it. If we cannot replace it, we rewrite it. If we cannot justify it, we do not ship it.

Any replacement or independent implementation must satisfy the actual licensing, provenance and technical review gates below.

XNULINUX aims to preserve the freedom to run the software for any purpose, study and modify it using its preferred source form, redistribute copies, and distribute modified versions under the applicable license terms. Free means freedom, not price. This policy does not change existing grants or imply FSF endorsement or certification.

## Release gates

- Every mandatory platform component, runtime, SDK, build tool, generated input and dependency must have verifiable lawful provenance and appropriate free software licensing. No mandatory proprietary blobs, SDKs, services or binary-only dependencies.
- Preserve actual copyright and license notices, corresponding-source obligations, exact upstream pins and build recipes. Compilation, public availability, SPDX markers, AI suggestions and matching hashes alone do not establish redistribution rights.
- Review actual linking, interfaces and distribution boundaries. The FSF considers APSL 2.0 free software but GPL-incompatible. Preserve the GPL-2.0-only Linux FKI and APSL-2.0 XNU boundaries; separate modules alone do not establish compatibility.
- Apply the [source remediation policy](LICENSES/README.md#source-remediation-policy): restore verified notices, select a compatible free alternative, independently implement a required capability, or remove unnecessary code with regression evidence. Withhold affected distribution when rights remain unresolved. No false module licensing or GPL-only export circumvention.
- The [distribution policy](LICENSES/README.md#what-we-never-distribute) excludes proprietary Apple software from every public output. Users supply any such input independently under the rights applicable to them. The open Darwin path has its own source and license review.

## Audit and evidence

Run `python3 tools/license_inventory.py` from the Git checkout for a machine-readable inventory of tracked paths, SPDX marker clues, copyright clues and SHA-256 hashes. This is triage, not a license parser, SBOM or clearance. Missing markers need investigation; present markers do not prove rights.

Target [REUSE](https://reuse.software/spec/) metadata using verified notices and applicable license texts. Use [ScanCode Toolkit](https://github.com/aboutcode-org/scancode-toolkit) for additional license clues and prepare a reviewed SPDX SBOM covering direct/transitive dependencies, build tools and generated inputs. Record exact revisions, tool versions, findings and dispositions. Full REUSE and ScanCode review and the transitive SBOM remain outstanding. Never invent metadata to satisfy a linter. CI inventory completion is not compliance or release approval.

## Contributions and reporting

New contributions require [Developer Certificate of Origin 1.1](https://developercertificate.org/) sign-off (`git commit -s`), actual provenance and preserved notices. Disclose material third-party and AI assistance. Sign-off is not legal clearance; never retroactively sign another person's work.

Report suspected license or provenance problems via [Discussions](https://github.com/mikorist/xnulinux-x86_64/discussions), citing path, commit, upstream and concern. If restricted code or sensitive details are involved, request private contact without posting them; see [SECURITY.md](SECURITY.md). Investigate credible reports and withhold affected redistribution pending resolution.

See [LICENSE](LICENSE), [license texts](LICENSES/README.md), [dependencies](docs/dependencies.md), [contributing](CONTRIBUTING.md), [distribution plan](docs/maintainers/distribution-plan.md) and [GNU license guidance](https://www.gnu.org/licenses/license-list.html).
