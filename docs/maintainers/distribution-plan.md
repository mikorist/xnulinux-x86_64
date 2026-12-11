# From research tree to public downloads

## Public source and downloads

This repository carries reviewed source, build recipes, tests and engineering records. The shared Monterey kernel and Linux module pair have offline build evidence. The physical Fusion path and the Hosted path still need a qualified execution and return mechanism. The project has no installable x86_64 Fusion ISO, Hosted desktop package or macOS download. See [current engineering status](../../README.md#current-status).

### What We Distribute

Eligible releases consist of reviewed source-built components and their corresponding sources, applicable notices and build instructions. The staged release must match its own public manifest. [Canonical distribution policy](../../LICENSES/README.md#what-we-distribute)

### What We Never Distribute

Proprietary Apple software is excluded from all release forms, including content nested inside an otherwise approved firmware archive or disk image. [Full exclusions](../../LICENSES/README.md#what-we-never-distribute)

### User-Supplied Apple Software

Users supply any Apple root independently under the terms applicable to their hardware and use. The public build takes no dependency on such a root. [Monterey license and user-supplied inputs](../../LICENSES/README.md#user-supplied-apple-software)

## Distribution model (approved December 5, 2026)

Keep one coherent product, not a mirror of the development laboratory. Git holds maintained source, patches, configurations, pinned inputs and build/install recipes. Publish complete corresponding-source archives for each qualified binary release, with durable availability and the actual license obligations; upstream pins alone are not sufficient. Use exact upstream archives or shallow pinned checkouts for reconstruction. Generated binary packages and boot/install images belong in separate release assets or suitable artifact hosting. Keep debug symbols and optional diagnostics separate. Authenticate manifests, verify component compatibility and test updates, recovery and rollback. Reconstruct independently from a clean environment, recording differences rather than claiming reproducibility without evidence.

Retain the Linux/FKI and XNU/Darwin component identities and legal boundaries. Keep proprietary Apple inputs, private laboratory snapshots and generated build trees out of public Git. Audit temporary diagnostics and remove product inclusion without deleting original evidence or weakening protections. The actual packaging format, hosting and installed size are decisions for qualified artifacts, not arbitrary targets. This is a distribution strategy, not a release announcement.

## Historical desktop baseline

DP361 counted the dual-host build and Intel/AMD QEMU PID 1 toward its own desktop milestones. Its index applies to that checkpoint only. [DP361 record](../../research/2026-12/dp361-interim/README.md)

Planning decision: November 27, 2026, CP631. The maintainer delegates technical staging to the documentation/integration agent. These are acceptance gates, not a release announcement.

<a id="research-update-dp117-to-dp136"></a><a id="research-update-dp177-to-dp196"></a><a id="research-update-dp197-to-dp216"></a><a id="research-update-dp337-to-dp356"></a><a id="research-update-dp317-to-dp336"></a><a id="research-update-dp297-to-dp316"></a><a id="research-update-dp277-to-dp296"></a><a id="research-update-dp257-to-dp276"></a><a id="research-update-dp237-to-dp256"></a><a id="research-update-dp217-to-dp236"></a><a id="research-update-cp996-to-dp016"></a><a id="research-update-dp017-to-dp036"></a><a id="research-update-dp037-to-dp056"></a><a id="research-update-dp057-to-dp076"></a><a id="research-update-dp077-to-dp096"></a><a id="research-update-dp097-to-dp116"></a>

The [cycle index](../../research/README.md#cycle-reports) gives the dated kernel results. The release decisions below apply to their named packages and revisions.

## Repository layout

Continue the approved version-target layout incrementally. Monterey and Tahoe descriptors already exist, with Tahoe in active preparation; build and release gates unchanged. Add new qualified sources, target-specific build recipes and tests at their intended paths. Keep the existing shared FKI, loader and Linux interfaces in place. Do not move code merely to make the directory tree look finished.

CP637 was the first scheduled layout and distribution readiness assessment. At subsequent regular reviews, identify small migration candidates, inspect consumers and paths, verify source and license identity, test the actual build and regressions before and after, and publish a separately reviewable move. Shared components remain shared only where compatibility is established. Keep historical evidence and the ARM64 reference intact. Earlier open technical review windows remain open until their own criteria are met.

The installed product goal is one coherent XNULINUX directory containing necessary qualified kernel and runtime components. Pinned source, exact patches, build tools, commands, hashes and tests are reconstruction recipes. Prefer verified regeneration and reuse over redundant artifacts; no arbitrary installation size or production footprint claim.

## Distribution stages

| Stage | Candidate | Acceptance gate |
| --- | --- | --- |
| A: userspace research tools | Existing public Mach-O structural validator and replay verifier tests | Clean public checkout, complete licensed inputs, documented compiler/runtime and dependencies, independent fresh build/test on both development hosts, matching designated artifacts or documented non-reproducibility held for review, test results tied to hashes, unprivileged execution |
| B: standalone research kit | Monterey owned PID 1 fixture and exact QEMU-only kernel/loader/root/initrd bundle | All distributed inputs and corresponding sources cleared; clean build from published or lawfully obtainable pinned source; independent reproduction, exact artifact hashes, documented isolated ordinary boot replay on both hosts, verified failure handling and no host disk/module changes; no claim of AMD runtime support |
| C: hosted technical preview | Qualified version/vendor-specific hosted components and runtime | Actual physical hosted execution and lifecycle, repeatable start/stop and recovery, protection and resource ownership, reviewed source and licenses, tested install/removal instructions and explicit supported configurations |
| D: product release | Qualified headless, desktop or seamless modes | End-to-end mode-specific verification, supported hardware/host matrix, reproducible packaging, recovery and release checklist |

The first Stage A readiness assessment took place at CP637. Its results appear below. Stage A does not depend on clean-source reproduction of the entire XNU kernel or completion of AMD boot, because it distributes only separately qualified userspace tools. Stage B depends on the complete source/provenance and redistribution gates for its own contents. CP627 ordinary standalone completion is valuable evidence but does not itself clear Stage B. CP639 reproduced the full retained link with 28 regenerated and 1,086 retained objects; this is not a clean full-source build. Tahoe preparation continues without changing the hosted implementation entry gate.

## Source remediation and licensing

Apply the [source remediation policy](../../LICENSES/README.md#source-remediation-policy) to all source, generated inputs, dependencies and artifacts in the proposed package. Restore verified notices, use compatible licensed alternatives or genuinely independent implementations where necessary, and remove unnecessary components only after dependency and regression review. Preserve the GPL/APSL boundary and distinguish exact historical reproduction from a functional replacement. Keep affected artifacts on distribution HOLD until rights and applicable technical acceptance criteria are established. The policy does not authorize a release or close an existing HOLD.

## Release packaging

Keep source, small synthetic input fixtures, build recipes, tests, documentation and manifests in Git. Put generated executables, archives and boot images in GitHub Release assets, not repeated binary commits. Use a distinct research prerelease tag such as research/monterey/cpNNN-tools or research/monterey/cpNNN-standalone only when the relevant gates pass and the exact public source commit is verified. No product version is allocated now.

Each release includes a README, scope and known limitations, exact source commit and dependency pins, build environment/instructions, license notices and corresponding source information, SHA256SUMS and a machine-readable artifact manifest, with sanitized test evidence. Verify archive contents and remote downloads against the intended hashes. Use a draft for inspection; publish only after owner approval. Apply the [public exclusions](../../LICENSES/README.md#what-we-never-distribute) to the complete archive and all nested members. Keep private logs and credentials out of every release. Do not publish unknown-license code or binaries. Hashes prove identity, not authenticity, safety or successful execution.

## Visual evidence

Add screenshots and short recordings only when they show a real measured result. Keep modest, losslessly readable screenshots under docs/evidence/ by version/checkpoint, with a caption, artifact identity, configuration and link to the actual report. Larger recordings belong in a release or linked evidence archive. Review for personal data and secrets. A console capture must say whether it shows TCG, native component tests or hosted execution. Do not illustrate a planned desktop as a working one. Visual evidence supplements logs and reproduction, never substitutes for them.

## References

- [Version targets](../version-targets.md)
- [Release checklist](release-checklist.md)
- [Versioning](versioning.md)
- [GitHub release guidance](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)
- [Reproducible Builds definition](https://reproducible-builds.org/docs/definition/)

CP633: the existing public structural validator source test passes with GCC on both hosts and Clang on Ryzen. Intel Clang has a missing UBSan runtime dependency. This advances Stage A source test evidence only; binary packaging, reproducibility and final license review remain open. [CP633](../../research/2026-11/checkpoint-633.md).

CP634-635: physical Intel Clang UBSan dependency restored (isolated MCP dependency remains HOLD), and public Python verifier tests pass on both development environments. Review package source/license closure and reproducibility before CP637. No release authorized.

CP636: identical source-only archive and unpacked tests on both hosts. The Python verifier references a generic MIT template with unfilled copyright attribution. Attribution and binary reproducibility remain HOLD; no archive or executable published. [CP636](../../research/2026-11/checkpoint-636.md).

CP637 readiness assessment completed: four fresh GCC builds pass, byte-identical within each environment but different between GCC 14.2 and 15.2 environments. Stage A remains HOLD for attribution, common pinned binary reproduction, self-contained documentation and separate release approval. No release or tag created. [CP637](../../research/2026-11/checkpoint-637.md).

CP638: identical self-contained private source archives and unpacked tests on both hosts; the Python sources match the retained CP335 manifest. Copyright attribution and common pinned binary build still HOLD. No archive or executable released. [CP638](../../research/2026-11/checkpoint-638.md).

Historical disposition through CP641: the CP637 assessment was complete, Stage A remained HOLD after CP638. The self-contained instructions and source staging passed their scoped checks; final package review, attribution, common pinned binary recipe and separate owner release approval remained required. No source relocation or binary distribution is authorized by the CP641 platform plan.

Historical disposition through CP755: CP742 and CP744 independently reproduce separate source-only packages; CP744 completes the scoped private verifier notice, without public source integration. CP743 verifies the documented synthetic contract, and CP755 reproduces an instrumented object from one shared preprocessed input with 229/229 native checks per host. Independent native preprocessing and final binaries differ. Common sysroot/linker/runtime, final package and public notice review, and separate release approval remain open. Stage A remains HOLD. See [CP643-755 research update](../../research/2026-11/updates-643-755/README.md).

Historical CP775 disposition: CP756-775: original Monterey declaration probes expose 18 missing generated userspace headers; retained-header Stage A preprocessing and object identities match, and source-built UBSan passes 916 unchanged fixture checks plus 24 arithmetic diagnostics. Native executable identity remains HOLD. CP771-775 independently regenerate 26 more kernel inputs (121 regenerated, 993 retained); the complete 1,114-input CP602 image remains byte-identical on both hosts. No new boot, full clean-source build, runtime, licensing or release qualification. Stage A distribution remains HOLD. [Research update](../../research/2026-11/updates-756-775/README.md).

Previous CP955 disposition: accepted regenerated inputs increased from 1,071 to 1,091 of 1,114 (97.94%); 23 remain retained. Of the 1,091 regenerated inputs, 1,087 have independent source-stage evidence. All 17 raw IIG implementation inputs match; ten final IIG objects were independently reproduced. Complete retained-input links match CP602 on both hosts. No new boot or runtime qualification. AMD clock return and timer delivery, clean-source build, native hosted execution, source licensing and release remain HOLD. [Research update](../../research/2026-11/updates-936-955/README.md). Portable batch tool source remains HOLD.


## CP975 update

CP956-975: historical reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%); 1,093 have independent source-stage evidence and 17 remain retained. Both retained-input links match CP602. A separate experimental pthread registration replacement passed dual-host compile/link, 144 synthetic cases and CP974 ordinary Broadwell-v2 TCG UP owned PID 1 console completion (92.09 and 91.61 seconds). CP975 inventories 255 compile inputs; license wording is not grant clearance. Actual provider/lifecycle and psynch regressions, native AMD admission, hosted execution, clean-source qualification and distribution remain HOLD. [CP956-975 research update](../../research/2026-11/updates-956-975/README.md).

CP976-995: historical reproduction increased to 1,099/1,114 inputs (98.65%); 1,095 independently reconstructed source-stage inputs, 15 retained. CP985 reproduced both provider objects and the exact CP602 link on both hosts. CP982 reached owned diagnostic PID 1 in ordinary Broadwell-v2 TCG UP on both hosts with the separate standard integer header candidate (92.35 and 91.61 seconds). CP986 ordered-dependency HOLD and CP987 failed trace assertions remain recorded; CP988/989 explain the trace omission and verify scoped layouts. CP995 confirms pinned LLVM header and license-text provenance, not distribution clearance. Actual provider/lifecycle and psynch, AMD admission, native hosted, clean-source and distribution gates remain HOLD. [CP976-995 research update](../../research/2026-11/updates-976-995/README.md).
