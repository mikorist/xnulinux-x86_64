# Research update: DP137 to DP156

December 2, 2026. Chronological evidence through CP1155.

**Research, not a release.** The runtime findings concern isolated standalone x86_64 TCG UP guests. The owned Darwin PID 1 fixture is not Apple launchd. Neither the AMD experiments nor Intel regression establish physical or Linux-hosted qualification.

## Clock calibration, private first store and Intel regression

DP137-DP156: A real Intel PM bracket rejection led to a bounded retry experiment, with the original fail-closed behavior and clock contract retained. The exact DP152 image passed ordinary Intel GRUB and CP627 controls and Milan private regression.

## Genuine GRUB boot evidence

![DP154: Intel-model XNU console showing HFS root and owned PID 1 PASS](../../../docs/evidence/screenshots/dp154-grub-pid1.png)

**DP154, DP152 kernel:** ordinary GNU GRUB, Broadwell-v2 TCG UP, 512 MiB, VGA capture at 102.261 s. The console shows HFS root mounted and `XNUL_PID1_624_PASS`. This is the project-owned PID 1 fixture, not Apple launchd, not an AMD or physical boot. The preceding capture at 65.311 s did not contain the marker; final capture is byte-identical. No independent syscall return is established by the screenshot.

Original unmodified PNG SHA256: `0a603ffa300f35a6f1428790e3c876586ea3d6d47d256c463845a02c773a265e`. Original PPM SHA256: `7380449792e53ae0583a07da6f952131fb230eae51091b5e03c4c39584b01f9b`.

## Chronology

### DP137: Observe exact DP135 Intel GRUB regression timeout and retain changed-candidate control HOLD

**INCOMPLETE / HOLD.** An ordinary Intel GRUB observation of the DP135 image timed out. The changed-image control stayed on HOLD; CP627 geometry was reviewed only.

Primary evidence SHA256: `a57db96be7d6a027eadae07e3e92aac25cde430026f519b2fc74e81cb51367ae`.

### DP138: Localize intermittent Intel clock fallback terminal halt and actual return

**OBSERVATION / HOLD.** Two cold observations localized an intermittent fail-closed Intel clock fallback and a separate successful TSC return. Neither alone establishes reliable ordinary boot.

Primary evidence SHA256: `9016f10fa398a2d5ac0e388a973beb1eac18ed2fb48f8b839b6ec1604b1d4e24`.

### DP139: Verify exact DP135 Intel GRUB owned PID1 and rebuild CP627 control geometry

**PASS_SCOPED.** The exact DP135 image reached the owned PID 1 fixture on Intel GRUB. CP627 was rebuilt but not yet run; the intermittent failure remained unresolved.

Primary evidence SHA256: `863c09cc4d1f4b5fdd30d9e296e055e0ed553e211ad30483bb7ca56614edca32`.

### DP140: Verify exact DP135 CP627 ordinary Intel owned console fixture

**PASS_SCOPED.** The regenerated CP627 ordinary Intel console reached the owned PID 1 marker. This is a separate boot-path control.

Primary evidence SHA256: `a60f6735980b33e1f3186c3ea6f2341c1dea63eb154efc379e619725171de279`.

### DP141: Review exact Intel PM calibration failure predicates and offline capture classification

**REVIEW / HOLD.** Reviewed the exact PM fallback predicates, 42 retained successful samples and nine synthetic classifications. No new guest execution.

Primary evidence SHA256: `d659bc35e668caabf4514a65435cfec60c11035821dc980b95011282a383e720`.

### DP142: Review exact native clock initialization boundary and public reader ownership

**REVIEW / HOLD.** Mapped the native clock initializer and public reader ownership using pinned source, linked code and retained observations.

Primary evidence SHA256: `4d6e6d4f92e4bb00a58655d6c4b2e5495faa62eadac2188df558185e789d9e2b`.

### DP143: Test private first nanotime initialization contract with retained Milan observations

**PASS_SCOPED.** An offline first-initialization fixture checked private nanotime semantics against retained Milan samples. Not a live XNU test.

Primary evidence SHA256: `652cd630a2b4007bb2f8a25c3e9fa01894c6d767459adda0d0275c3b4b9e6deb`.

### DP144: Build minimal private public-shaped first-store candidate

**BUILD / RUNTIME HOLD.** Built the isolated private first-store candidate by replacing one object. Runtime remained pending.

Primary evidence SHA256: `3b6e1507acbf8e14765b54bc8a2e4776a721787b18d35ceb9ffaf999a7d3c63f`.

### DP145: Verify actual private public-shaped first nanotime store on Milan TCG UP

**PASS_SCOPED.** The original first-store primitive returned on Milan TCG UP using a private public-shaped tuple, distinct from the real public tuple. Original AMD rejection remained.

Primary evidence SHA256: `e55760a449df7ec262a03636cf6d2c269a2e46faa2eac5b053bdb7d1b3af81d6`.

### DP146: Verify exact DP144 Intel GRUB owned PID1 and regenerate CP627 control

**PASS_SCOPED.** Exact DP144 Intel GRUB reached the owned PID 1 write return at 96.784 s. The separate CP627 control was rebuilt only.

Primary evidence SHA256: `c658d5522de35c29c891007015f79360560287e5c6620a6b8371563ad64f02bf`.

### DP147: Verify exact DP144 regenerated CP627 ordinary Intel owned PID1 console

**PASS_SCOPED.** Exact DP144 ordinary CP627 boot reached the owned PID 1 console marker; original loader checks and root mount were observed.

Primary evidence SHA256: `5bcf3bef5ad034907b0f008041ada4eab03b0b2e964c8b41cf6b9f21df0710a6`.

### DP148: Localize actual Intel PM bracket rejection before public nanotime reference

**FAIL-CLOSED / HOLD.** An actual Intel GRUB PM bracket rejection halted before the public initializer. The negative observation is retained, not counted as a successful clock run.

Primary evidence SHA256: `e215c73277f8cf9bb59ed090bbb53fb1c0b2f132078844186a8a9617df91ce7c`.

### DP149: Reinspect DP148 and observe native public nanotime and commpage via CP627

**PASS_SCOPED.** Reinspection on the legacy CP627 path observed the original public first store and commpage lifecycle with nonzero loader epoch; this does not resolve the GRUB PM rejection.

Primary evidence SHA256: `73424089529863b44f111ceb4043824d53f39590536966df49c09793c3133f61`.

### DP150: Verify bounded Intel PM retry model and absent historical epoch semantics

**PASS_SCOPED.** Offline model allowed one extra attempt for a bracket-width rejection while preserving original rate limits. The missing historical epoch was not fabricated.

Primary evidence SHA256: `ef0295e68c84a8cbde1d768242c846855629c04c7ace416a5ac535191dfcfe13`.

### DP151: Review external clock calibration references and compile isolated Intel retry candidate

**PASS_SCOPED.** Linux and FreeBSD reference review informed an isolated compile-only Intel retry candidate. No code was imported; the candidate was not runtime-qualified.

Primary evidence SHA256: `4fe06fc934bb7a6fa54b611b2caa0cf8b9004cd9899bcd3193aba6ec575c827b`.

### DP152: Verify linked Intel retry candidate and remap cold-observation contract

**PASS_SCOPED.** Linked the retry candidate with all 1,114 ordered inputs checked and only one replaced. Segment protection and entry stayed unchanged.

Primary evidence SHA256: `a396ce24fce5a9cd70b2386254828d4499b9153ceaeda2b0678d0ac981a10b05`.

### DP153: Observe natural Intel GRUB PM retry and original public clock lifecycle

**PASS_SCOPED.** Natural Intel GRUB rejection and bounded retry were observed, followed by the original public clock and commpage lifecycle.

Primary evidence SHA256: `bf24ceca00c94f3fbaf17f3ebddd30f7a435d8d573d2efe1326b99450fb55b24`.

### DP154: Verify ordinary Intel GRUB owned PID1 with corrected VGA observation

**PASS_SCOPED.** Corrected the ordinary console observer to use VGA rather than assuming serial output. Exact DP152 GRUB reached the owned PID 1 marker; earlier serial-only result stays unknown.

Primary evidence SHA256: `16736d07fd0144e536d3d2d369c8c012fa04f31c3bfc40bbbeefc80686a607b7`.

### DP155: Verify exact changed-kernel Milan private regression and inactive Intel retry

**PASS_SCOPED.** Exact DP152 Milan private regression passed with Intel retry records inactive and original AMD rejection intact.

Primary evidence SHA256: `e2177f5d44752a868a5dda4188f47134493a437e18857355c7a42943cc1e8806`.

### DP156: Reconstruct exact DP152 CP627 reference and verify ordinary Intel owned PID1

**PASS_SCOPED.** Regenerated CP627 segment hashes and loader for the exact DP152 image; ordinary Intel owned PID 1 completed. No physical CPU qualification.

Primary evidence SHA256: `2c8bfc85f5cd9ca52bab7ec9a31b9aa5e0a94a3926d94285c3d7b2bfbc00cfeb`.

## Remaining work

The next question is raw legacy epoch provenance and separation of private discovery from native clock ownership. Preserve AMD admission and all original protection gates.

All five P0 HOLDs remain open. Historical source reproduction stays at 1,099 regenerated and 15 retained inputs of 1,114. Source licensing, clean public rebuild, full AMD boot and hosted execution remain unqualified. No new kernel source or binaries are exported in this documentation increment. These summaries are not a complete reproduction bundle or individual-record ledger clearance.

[Previous cycle](../../2026-12/updates-1116-1135/README.md) | [Research index](../../README.md) | [Qualification matrix](../../../docs/qualification-matrix.md)
