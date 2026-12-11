# Security policy

## Project status

The x86_64 compatibility platform is experimental. No production-supported x86_64 release or security-maintenance lifetime is asserted by this policy. Research checkpoints, local diagnostic images and proposed product versions are not supported release lines.

Kernel hosting involves privileged execution and shared host resources. Experimental builds may crash or corrupt state. Use isolated development systems, recoverable test environments and reviewed test inputs.

## Reporting a potential vulnerability

Use the repository's private vulnerability reporting feature if available under its Security tab. If private reporting is unavailable, request a private maintainer contact through a minimal public issue without revealing the vulnerability, sensitive logs or reproduction details.

Include privately, where applicable:

- Affected commit, architecture, host kernel and configuration.
- The affected path (standalone, Hosted or Fusion) and where it was observed (host process, isolated guest or physical machine).
- Expected and observed behavior, impact and relevant sanitized evidence.
- Any safe reproduction constraints and affected versions you have actually tested.

Do not publish credentials, raw entropy, private memory/register contents, personal information or proprietary binaries. Do not test against systems you do not own or have authorization to assess.

## Triage and disclosure

The maintainer should distinguish a functional defect, research limitation and credible security issue, then coordinate a fix and disclosure with affected upstream projects as appropriate. No guaranteed response or remediation timeframe is specified.

Production cryptographic assurance, guest isolation and full host lifecycle qualification remain separate release gates. Passing known-answer tests does not establish production security or certification.

For ordinary non-sensitive build and compatibility failures, use the normal issue process described in [CONTRIBUTING.md](CONTRIBUTING.md).

## Software freedom and provenance reports

See [software freedom and license compliance](LICENSE-COMPLIANCE.md) and [source remediation](LICENSES/README.md). For accidentally staged Apple software, identify the path, commit and build step without uploading a copy. Review [the excluded inputs](LICENSES/README.md#what-we-never-distribute). Report suspected licensing or provenance issues through [Discussions](https://github.com/mikorist/xnulinux-x86_64/discussions). Request private contact for sensitive reports without disclosing restricted material. Source clearance and security qualification are independent release gates.
