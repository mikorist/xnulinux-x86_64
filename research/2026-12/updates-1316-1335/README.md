# Research update: DP317 to DP336

December 4, 2026. Chronological evidence through CP1335. Monterey XNU 8020.140.41. Research, not a release.

## Who owns the CPU record?

A pointer is not the whole story. We found hundreds of direct references to the CPU backing record in the linked kernel. Some consumers never follow the public pointer. A copy also has an XSAVE pointer into itself. So redirecting the pointer or copying the bytes is not enough.

We have separated private construction from public admission, and put the private CPU, VMM and policy records under one owner. A reader can see a complete immutable bundle or nothing. It does not wait for an interrupted constructor. The original AMD admission remains closed. The processor manuals distinguish a capability from an applied mitigation; our record does too.

## Chronology

### DP317: Original VMM discovery on validated private CPU metadata before interrupt enable

**REFERENCE OBSERVATION.** The original VMM detector accepted a private CPU input. On Milan TCG UP it identified TCG, unknown hypervisor family, zero frequency fields and no ApplePV feature. CPU and VMM public backing and pointers stayed empty.

Primary evidence SHA256: `88471415f0b90117af7963d479c6ec5f1ce24e203085fe80f66179d77a7e6690`.

### DP318: Private CPU and VMM readiness rejects duplicate and premature construction

**PASS SCOPED.** Separate premature and duplicate private construction fixtures were rejected. GCC and Clang UBSan each passed 19 synthetic contract cases. The individual CPU and VMM reports are not an atomic public pair.

Primary evidence SHA256: `6db47df4406c9cf48f5f677acc34a8c1955ff6877d25dd539f64e1a35da3222e`.

### DP319: Exact DP317 private CPU/VMM reference preserves Intel PID1 and legacy admission controls

**PASS SCOPED.** The exact DP317 reference retained Intel GRUB and CP627 owned PID 1 and ordinary/legacy AMD controls. CP627 geometry was corrected against the actual image. No admission or promotion.

Primary evidence SHA256: `552aecc1cace13ca9fa413c384524674c0a048d2340c5c5d2de8ec8281c67070`.

### DP320: Actual private CPU consumer grading and bounded AMD mitigation enumeration before interrupt enable

**REFERENCE OBSERVATION.** Private consumer grading returned generic x86_64 grade 2, x86_64h grade 0 and ERMS present. Extended leaf 0x80000021 was absent, not read. Three diagnostic warnings retained; no userspace execution or mitigation activation.

Primary evidence SHA256: `cd6795c2c7e73a7635d2b2e3d736855f4190112abce21f900df7dd0d85134ccb`.

### DP321: Linked direct CPU backing references and recorded XSAVE self-pointer establish publication storage constraint

**OBSERVED STORAGE CONSTRAINT.** Linked audit found 323 annotated direct CPU backing references in 30 symbols. Offline relocation rebased the XSAVE self-pointer, leaving the actual backing untouched. Redirecting the public pointer alone cannot satisfy all readers.

Primary evidence SHA256: `cd1c85c7e845f5216e15da1c78f2abc020997a33b34e5b2769c0cd3d9994c38c`.

### DP322: Historical Intel clock contract corroborated by actual same-image AMD and Intel timer consumer arguments

**OBSERVED COMPARISON.** Identical DP311 Intel and Milan images returned from early clock setup and reached live timer conversion with separately calibrated factors. Historical loader TSC was zero on both; zero-origin conversion is not measured boot duration.

Primary evidence SHA256: `f209896e948c63979cc79b77e560ce2824bb031dac1ff47f619d15c922d574d5`.

### DP323: Original Intel and AMD boot tracing returns with absent historical loader epoch and unchanged sysctl storage

**OBSERVED RETURN.** With trace=4096 both models returned from original boot tracing and its timestamp sentinel call. Static sysctl backing and numeric ABI remained unchanged; no external trace reader or user sysctl request was exercised.

Primary evidence SHA256: `8414104a0552239379b6a840f302e0b16f8a4a186047335fd65e21d8136b324b`.

### DP324: Same-image FPU override distinguishes Intel canonical feature mutation and existing AMD scope rejection

**OBSERVED POLICY BOUNDARY.** The original _fpu=sse override cleared SSE2 on Intel; the AMD reference rejected the override before FPU queries. Six actual refresh call sites were identified, separate from lazy construction.

Primary evidence SHA256: `6ecc34f3fd7c2c646be94f19c336f92246d5d74060259dbef4272ae743802b0f`.

### DP325: Private AMD extended metadata agrees with committed discovery and existing projection before interrupt enable

**REFERENCE OBSERVATION.** Private metadata matched committed discovery and the existing extended-feature projection, memory widths, NX and topology. Unknown microcode remained zero; no invented values. Standard GNU GRUB retained.

Primary evidence SHA256: `b1ee724c539eb836a8a3a490380411c5496c617c192cff2348feeb5e6dd694b8`.

### DP326: Private metadata rejects inconsistent provenance and preserves unpublished canonical storage

**PASS SCOPED.** Test-only microcode byte change triggered the existing validation rejection. GCC and Clang UBSan each passed 26 synthetic predicate cases. No firmware or MSR operation.

Primary evidence SHA256: `b65169c9fb2675148fb1e584c3e16b63f615e023282a3293dfef3f22b2724ba7`.

### DP327: Exact DP325 reference preserves standard GRUB Intel PID1 and AMD legacy admission controls

**PASS SCOPED.** Exact DP325 reference retained four Intel and AMD controls. Linked microcode user-update VMM guard returns ENODEV before request handling; wake and secondary paths remain separate. No actual AMD sysctl update.

Primary evidence SHA256: `169bc998e419a343d5e1fc3db44decd55f89e032d7243cdfcc2542baee27bc59`.

### DP328: Exact validated private metadata survives complete natural timer return; original Intel classifier replay bounds TCG policy

**OBSERVED COMPLETE SINGLE CYCLE.** Exact DP325 Milan TCG UP followed natural interrupt acceptance, nested timer callback, EOI and interrupted RIP resumption. Private records remained stable. Original Intel classifier replay covered four override configurations with five selectors each; not AMD mitigation evidence or both-host timer qualification.

Primary evidence SHA256: `d9c8043b6d032ffb012dc3a42284e14448d575cf1977830a7475a7bd370cadab`.

### DP329: Private CPU/VMM staging executes with relocated XSAVE and five rejection controls; canonical storage remains unpublished

**PASS SCOPED.** Private CPU and VMM staging executed with XSAVE pointer rebased; five negative controls rejected. Canonical storage and pointers remained empty. No atomic publication.

Primary evidence SHA256: `c752d88a1b395a478b9c60a679cfb2fc2453bc3a87b4735d801c64277f3dd1b1`.

### DP330: Native rejected CPU path preserves canonical storage before terminal panic; VMM accessors retain static preconstruction guard

**PASS SCOPED.** Existing native AMD CPU admission rejection now precedes destructive canonical construction; actual lazy call and panic observed with both public records zero. VMM guard linked only, not executed separately. Observer format mismatch corrected offline.

Primary evidence SHA256: `65dd205541e17aeaeb8f5a6c857b27fc1ff6dc62391ce12ffd9eafe2ff17502e`.

### DP331: Exact DP330 image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD negative controls

**PASS SCOPED.** Exact DP330 image retained Intel standard GRUB and CP627 owned marker, ordinary AMD admission rejection and legacy RTC/lock fallback. No candidate promotion.

Primary evidence SHA256: `dc1aa9ce5036052bb31f9149834828c7e897a7837b46306d22943e907d57505d`.

### DP332: AMD capability record distinguishes absent leaves and advertised mitigation bits; natural late comparison preserves unpublished canonical state

**PASS SCOPED.** AMD capability enumeration records leaf validity separately from advertised and applied bits. Milan leaf 0x80000008.EBX was 0x204 and 0x80000021 absent; late comparison matched. No applied mitigation attestation.

Primary evidence SHA256: `e53f4bb0477bfc1efdcff368a61b982e94deafe875cfbc5c0d23c6ae49f40933`.

### DP333: Atomic one-owner private CPU/VMM/policy bundle and natural later reader preserve immutable snapshot

**PASS SCOPED.** Atomic private bundle has one owner, release READY and nonwaiting acquire reader. Sequential negative claims and actual later reader passed; no concurrent writer or NMI/SMP stress. Initial observer requested an optimized-out symbol; corrected without rebuild.

Primary evidence SHA256: `e0807a853598e17cd74fdb1d979cf8081e6ac5ea36aeb2b297d919c76070034b`.

### DP334: Explicit CWA record consumer and scoped native AMD Intel-only selector separation

**PASS SCOPED.** Intel workaround classifier now accepts an explicit record. Three Intel-only selectors scoped to validated AMD bundle; SEGCHK and RSBST retained. Two prior warnings removed. No forced override runtime test or mitigation qualification.

Primary evidence SHA256: `de21187ef2918115b2ab5547a5a4545f4f0e8f9f85f5475a0d1b31dd1bf28eb5`.

### DP335: Exact DP334 image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD controls

**PASS SCOPED.** Exact DP334 image retained four changed-image controls. CP627 LINKEDIT grew one page compared with DP330; actual geometry checks updated. Intel protections and owned marker observed, AMD original rejection retained.

Primary evidence SHA256: `c589e3ef16395b0bdc44c4eb14e02245d416c7228a45d944982336ec469c0c2b`.

### DP336: Separate lazy CPU construction from explicit refresh entry; scoped RSBST and SEGCHK consume immutable record

**PASS SCOPED.** Lazy construction and explicit refresh entry separated without changing public ABI. Scoped RSBST/SEGCHK read immutable record with original classifier/override precedence. Actual lazy entry observed; explicit post-publication refresh and actual AMD mitigations remain unqualified. DP336 changed-image regressions pending.

Primary evidence SHA256: `4bc33c8d9b8dc903a8082ffbf2865b6b476495f31c9d2815a8a3b952bf2e4aa2`.

## Remaining scope

DP311 is still the active scoped candidate. DP325 is a private qualified reference; DP336 is experimental. Public CPU/VMM admission, actual AMD SRSO/TSA protection, synchronized post-publication refresh, both-host timer qualification, historical clock provenance, physical/SMP/hosted and source/license clearance remain open. Historical regeneration is 1,099 of 1,114 inputs, including 1,095 independent source-stage results. All five P0 HOLDs and the technical review closure at CP497 are unchanged.

[Previous cycle: DP297-DP316](../updates-1296-1315/README.md).
