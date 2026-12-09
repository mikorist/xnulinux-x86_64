# XNULINUX: Shared Monterey Module Integration

December 9, 2026. DP361, extraordinary results 88-90. Monterey XNU 8020.140.41.

The early bootstrap experiment did its job. It returned to Linux. We now have to make the ordinary system run, not turn that experiment into a second operating system.

XNULINUX Hosted and XNU Fusion are two ways of starting the same system. The first uses an existing Linux installation. The second uses standard GNU GRUB and a dedicated Liquorix kernel. Both are intended to use the same two modules, `fki.ko` and `xnu.ko`, and the same version-matched XNU core. Linux owns the PC hardware and resources. Darwin is the operating environment we want to run. The module split also makes development and maintenance less dependent on rebuilding the Linux image.

## Three results, three different scopes

| Result | What actually happened | Limit |
| --- | --- | --- |
| R88 | An independent observation of the exact Build15 Intel-model TCG guest confirmed the finished non-executable terminal state and drained execution owners; the guest exited cleanly. | The logical instance remained; not complete teardown or Darwin userspace. |
| R89 | An owner-built Linux-only test image completed 28 groups of owned data-aperture checks, including 512 base pages, mapping, remapping and retirement. Linux PID 1 and clean poweroff were observed. | No XNU payload was present, and no FKI services were published. |
| R90 | The changed P1 Monterey kernel used 1,108 unchanged DP361 objects, six replacements and one new device unit. On a single-vCPU Broadwell-v2 TCG guest with 512 MiB, original startup reached the HFS root and project-owned Darwin PID 1. The marker was visible at 100.175 seconds and remained visible on subsequent captures. | Standalone regression, not hosted execution or Apple launchd. The host ended QEMU after observation; this was not a Darwin shutdown test. |

The R90 observation time is not a boot benchmark. The original DP361 Intel and AMD standalone baseline remains a separate reference.

## One module implementation

P1 adapts the Monterey host-device interface to the existing linux64 ABI. P2 prepares the version-matched Mach-O payload and ordinary loader and service lifecycle. P3 organizes the x86 sources and build definitions into the two modules while preserving the ARM64 reference.

The reviewed local P3 source builds both modules against installed Liquorix 7.3.5-2-liquorix-amd64. Actual Kbuild and MODPOST complete without warnings. That is a real module build result, not merely a list of symbols that ought to resolve. The separate Fusion configuration has not been qualified by this local build. Neither module was activated.

The P3B candidate extends the data preparation work and studies a possible x86 execution backend. [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux) remains our primary implementation reference. [Beringia](https://github.com/cxgreat2014/Beringia) is an additional x86 reference, reviewed by Claude at revision `39980d4b397360cd65b0adeff35b8fd8b68dacc5`. Its reported Tahoe desktop results concern an Intel WSL2 environment; we have not reproduced them. The candidate's cloud component builds and data-only tests are distinct from local Liquorix qualification. Independent local review has checked payload staging and identified a range-order inconsistency; a separate data-only correction passed five cases with each of two compilers. P3B is not merged. The Monterey boot-data consumer contract, memory ownership, and supported execution and shutdown dependencies remain open. Existing host protections and the normal XNU security policy remain requirements.

## Where we go next

Finish the shared provider dependencies needed to reproduce the existing Darwin PID 1 fixture through the ordinary hosted lifecycle. Then advance that same implementation toward the original Monterey system disk, launchd, shell, applications and desktop. Fusion uses the common sources with its own boot, Linux configuration and Recovery/installation integration. We intend to validate the two paths independently, including Intel and AMD. No complete hosted runtime, physical boot, Recovery installation or release is claimed.

Development is collaborative: Claude (Anthropic, Opus 5.5) prepared the P1/P2/P3/P3B implementation candidates; GPT-6.2 (OpenAI) independently reviewed, implemented corrections and integrated the ordinary P1/P2/P3 changes locally. R88 was independently observed by GPT; R89 used the maintainer's Linux image build, GPT integration and runtime verification, and a reviewed Claude Sonnet 5.5 converter contribution. The maintainer directs the work and controls public publication.

The desktop milestone index remains two of eight scoped milestones. This report covers three numbered results and the associated unnumbered module work; it does not create a new checkpoint, result ordinal, or close any HOLD. The maintainer authorized this early report; the next normal ten-result cycle is R91-R100 after verified publication.

## Record identities

These hashes identify the retained evidence records; the private build trees and proprietary Apple inputs are not distributed.

| Evidence | SHA256 |
| --- | --- |
| R88 | `fd94717d949c3f0c7c2174dd370fcc9fa83c64ff1f7e2f03997fffa0bd82151f` |
| R89 | `6a796985b7bbac04b9b7da6d6f8cae4fda0e543401a558105ba52ad2bf0e1df3` |
| R90 | `6b6740c6f2212e9d90a1821ed305c02665b641d90cac4e6d1d169bc158719bce` |
| P3 module build review | `622303667e947cc6531ca0e6f62c5ed6aea041cb0da6395120d56509005bd65a` |

[Earlier Build15 report](2026-12-08-xnu-fusion-the-first-bootstrap-return.md) | [DP361 evidence and milestone index](../README.md).
