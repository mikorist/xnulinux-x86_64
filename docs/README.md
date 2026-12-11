# Documentation

Start with [Current Status](../README.md#current-status) for the selected shared kernel and [the qualification matrix](qualification-matrix.md) for its measured limits. The [research journal](../research/README.md) keeps the original checkpoint reports.

## Developer documentation

### Start using the documentation

| Document | Purpose |
| --- | --- |
| [Getting started](getting-started.md) | macOS, Hackintosh, Linux and developer starting points |
| [AI kernel engineering cookbook](../WORKING_FOLDER/README.md) | Practical agent setup, tests, evidence and handoff |
| [FAQ](faq.md) | Project scope and common questions |
| [Hardware compatibility](hardware-compatibility.md) | Observed and target CPU environments |
| [Glossary](glossary.md) | Technical terminology |
| [Roadmap](roadmap.md) | Development stages and acceptance criteria |

### Understand the design

| Document | Purpose |
| --- | --- |
| [Platform scope](platform-scope.md) | Complete PC platform goal and reviewed evidence |
| [Architecture](architecture.md) | Fusion, Hosted and standalone execution boundaries |
| [Version targets](version-targets.md) | Monterey, Tahoe and extensible target layout |
| [Subsystem reference](subsystems/README.md) | Boot, Mach, scheduler, IOKit, BSD and FKI |
| [Source map](source-map.md) | Pinned XNU source layout |
| [Architecture decisions](adr/README.md) | Accepted project decisions |

### Build, test and reproduce

| Document | Purpose |
| --- | --- |
| [Build reference](build.md) | Recorded toolchain and source revisions |
| [Dependencies](dependencies.md) | Provenance and publication gates |
| [Public tests](../tests/README.md) | Runnable userspace tests and scope |
| [Testing](testing.md) | Evidence classes and verification requirements |
| [Reproduction](reproduction.md) | Evidence and replay requirements |
| [Qualification matrix](qualification-matrix.md) | Confirmed results and remaining tests |

### Research and contribution

| Document | Purpose |
| --- | --- |
| [Research journal](../research/README.md) | Experimental results and limitations |
| [Kernel history](kernel-history.md) | Experimental images 1–25 |
| [Contributing](../CONTRIBUTING.md) | Contribution and review rules |
| [Maintainer handbook](maintainers/README.md) | Review, triage, publication and releases |
| [AI methodology](../AI-METHODOLOGY.md) | Parallel research and evidence policy |
| [Wiki plan](wiki-plan.md) | Proposed documentation navigation |

### Evidence and downloads

| Document | Purpose |
| --- | --- |
| [Evidence index](evidence/README.md) | Measured results and original console captures |
| [Distribution plan](maintainers/distribution-plan.md) | Release stages, prerequisites and packaging rules |

## Retained reference components

| Directory | Reason for retention |
| --- | --- |
| `fki-ko/`, `linux/include/linux/` | Existing interface and host-service sources for individual compatibility and license review; not the qualified Intel FKI. |
| `xnu-ko/` | Mach-O parsing, flattened device-tree and freestanding helpers; candidate reuse only. |
| `xnu-patches/` | Existing shared interface and crypto-provider reference sources; version-specific review required before reuse. |
| `kexts/` | Device and open provider code for later ABI review. |
| `gpu/` | Original Metal, Vulkan, Mesa, Venus and DRM code retained in full; no Intel, AMD or NVIDIA GPU support claim. |
| `scripts/`, `tools/`, `tests/` | Selected generic or potentially reusable tooling; inherited references to retired ARM scripts are historical and do not constitute supported instructions. |
| `LICENSE`, `LICENSES/` | Original licenses and attribution preserved. |

GPU acceleration is deferred until the shared x86_64 runtime reaches the required graphics interfaces. Retained graphics scripts may assume ARM64 or Apple Silicon; do not assume they apply to x86_64. The x86_64 source and tested build entry points will be integrated separately after review. See the [project README](../README.md) for the current research status.

[Project navigation](project-navigation.md) · [Project philosophy](project-philosophy.md) · [Post-kernel device and runtime plan](post-kernel-platform.md) · [What We Distribute](../LICENSES/README.md#what-we-distribute)

---

<p align="center">
  <sub>Support the maintainer via the existing <a href="https://diyaudio.rs/">diyAudio.rs</a> donation button. Thank you!</sub>
</p>

<p align="center">
  <a href="https://www.paypal.com/cgi-bin/webscr?cmd=_s-xclick&amp;hosted_button_id=AEXH39XRNHZQ2&amp;currency_code=EUR"><img src="https://img.shields.io/badge/PayPal-donate-0070BA?logo=paypal&amp;logoColor=white" alt="Donate via PayPal"></a>
</p>
