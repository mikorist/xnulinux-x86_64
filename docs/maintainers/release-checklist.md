# Release checklist

Use this checklist for an actual public distribution. A documentation-only research export does not imply product readiness.

## Source and integration

- [ ] Target branch, commit and upstream ancestry reviewed.
- [ ] Independent architecture pins and generated header paths verified.
- [ ] No unrelated work, unexplained stubs or hidden test bypasses.
- [ ] Temporary diagnostics inventoried at introduction; reviewed against source, build configuration and linked artifacts, excluded from product unless explicitly required. Native tools and protections retained.
- [ ] All intended patches and dependency manifests available.
- [ ] Appropriate Intel and AMD tests (with explicit evidence boundaries) and shared-code ARM64 regressions recorded.

## Reproduction and qualification

- [ ] Clean build procedure tested against exact revisions.
- [ ] Link and runtime results tied to corresponding artifact hashes.
- [ ] Supported configurations listed with evidence.
- [ ] Host lifecycle, recovery, memory and CPU-state gates tested for hosted releases.
- [ ] Negative tests and unresolved defects recorded.
- [ ] End-user instructions tested for each advertised execution mode.
- [ ] No unsupported modes or architectures marketed as working.

## Licensing and distribution

- [ ] File-level provenance and third-party terms reviewed.
- [ ] Existing license texts, copyright notices and source obligations preserved. Compare every intended public member against [the canonical distribution policy](../../LICENSES/README.md#what-we-distribute).
- [ ] Exclude proprietary Apple software from Git history, release archives, website assets, CI artifacts and caches, Hosted packages and Fusion media, including every nested archive or disk-image member.
- [ ] Build from independently reviewed source and license provenance. Test the default public build with external Apple inputs absent and verify that adding such private inputs cannot change any output.
- [ ] Document the optional, independently user-supplied macOS root and applicable license limits. The project provides no Apple license. The open Darwin userspace has a separate source manifest.
- [ ] No secrets, identifying private data or raw sensitive traces.
- [ ] Artifact checksums and corresponding source information included.
- [ ] Complete corresponding source and required build/install recipes available for every distributed binary; authenticated manifests, separate debug assets and tested update/recovery/rollback.

## Documentation and publication

- [ ] README, changelog, requirements, compatibility matrix and limitations agree.
- [ ] Screenshots show the actual tested configuration and are cleared for publication.
- [ ] Security-reporting route confirmed available.
- [ ] Relative links and rendered diagrams checked.
- [ ] Tag and release target reviewed by maintainer.
- [ ] Remote commit and published contents independently confirmed.

Do not mark these items complete from local notes alone. If a gate is not applicable, record why. An unresolved safety or licensing gate blocks the affected distribution.

## Research-only distributions

Use the scoped stages in [distribution plan](distribution-plan.md). A userspace tool release does not require hosted lifecycle qualification for functionality it does not contain; record non-applicability explicitly. Every distributed artifact still requires clean source, independent verification, licensing and release review. No binary kernel or installable release is implied by a documentation checkpoint.
