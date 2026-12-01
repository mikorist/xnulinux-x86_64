# Research update: DP117 to DP136

December 1, 2026. CP1116-1135 chronological evidence snapshot.

**Research, not a release.** Standalone runtime observations concern isolated x86_64 TCG guests. The Intel owned signed Darwin PID 1 fixture is not Apple launchd. AMD private timer primitives are not native scheduler admission, physical CPU qualification, or hosted Darwin execution.

**Adapt XNU to the PC, not the PC to the Mac.** The objective is one shared kernel and qualified execution modes, not a claim of supported products.

## From a timestamp to accounting

A frequency alone is insufficient to initialize the XNU clock. The BSP timestamp, historical loader epoch and live nanotime tuple have different lifetimes and consumers. The work in this cycle first separated those obligations, then checked original reader and accounting semantics before executing private timer primitives in the actual kernel.

The important correction was object identity: two pointers may address the same timer accumulator. An offline split ledger can conserve elapsed time yet misattribute it. The original timer functions were preserved, and the private experiment checked their actual before-and-after state, including same-pointer switches and equal timestamps.

## Chronology

### DP117: Observe private BSP vstart TSC record across actual Milan page-table transition

**PASS_SCOPED**. A private BSP timestamp survived the actual early page-table transition in one Milan TCG UP boot. Twenty-one PM-reference samples were validated. The anchor belongs to the kernel, not to an invented loader epoch; original AMD rejection remained.

Primary evidence SHA256: `01d67fb396009de54760a5d53804fe534917d52932cff2654d2de44f69396538`.

### DP118: Preserve Intel GRUB and CP627 owned PID1 controls after BSP anchor change

**PASS_SCOPED**. The changed BSP-anchor kernel passed the Broadwell TCG UP standard GRUB owned PID 1 write/return control and the separate ordinary CP627 console control. No new natural interrupt qualification.

Primary evidence SHA256: `0fc664f45cb4ac40ec5f3a4681038af3df61e28657b03864020eeece77b4189e`.

### DP119: Cross-check Milan TSC with longer ACPI PM and HPET reference intervals

**PASS_SCOPED / LIMIT**. Separate Linux Milan TCG UP guests provided 18 PM/HPET reference measurements over 0.5, 1 and 2 seconds. Both references share emulator timing; this does not qualify an independent physical oscillator or early AMD LFENCE ordering.

Primary evidence SHA256: `a57cfba36019220bb1b2b655bca9758ecf29ae3a2f94c73a9201716749e68f5c`.

### DP120: Demonstrate serialized private AMD clock discovery before original admission rejection

**PASS_SCOPED**. The corrected kernel captured serialized private TSC discovery and 21 PM-reference samples in the same boot before original rejection. Public clock globals and CPU pointer remained zero at the sampled completion point. Loader epoch absent.

Primary evidence SHA256: `e0d77f933dd6d1a122525f70549da039a3423f5ad76adbc2cf98142b77bf79b6`.

### DP121: Preserve Intel ordinary boot after serialized AMD clock discovery correction

**PASS_SCOPED**. The DP120-v2 candidate passed the standard GRUB owned Intel-model PID 1 write/return and separate ordinary CP627 console controls. The private AMD records remained initial at observed GRUB points.

Primary evidence SHA256: `eab78055275b1fef7d9a9b23802b7ec3e457c250a2a5de859625dd38765a57d4`.

### DP122: Separate loader epoch provenance from native nanotime activation and rebase contracts

**REVIEW / HOLD**. Separate historical loader epoch from live nanotime initialization, rebase and external trace semantics. Static linked-code and source review only; no AMD clock activation.

Primary evidence SHA256: `6b1bdf2714c25b39eb9f80f7d35dffd21deb32e43aeadfb063609e4564ac8d50`.

### DP123: Establish native TSC ordering and original Darwin clock ABI constraints

**REVIEW / HOLD**. Establish the distinct ordering requirements of kernel reader and Darwin userspace ABI. The original userspace wrapper does not select a kernel reader mode; physical AMD ordering remains open.

Primary evidence SHA256: `6e81ee7935f3f5f399296c1f7ec6165eb1c3dd85918c79677aaf47ab69cef911`.

### DP124: Compare private nanotime reader behavior and cost within Milan TCG

**PASS_SCOPED MODEL**. A Linux Milan TCG private immutable-tuple model exercised 512 interleaved bracketed samples and 16 rotated 128-read batches per mode. Not execution of XNU accounting or live commpage state.

Primary evidence SHA256: `6b7757d20d7684cd8784a892c9618e0e7dd5a88636fd2b610153b8744d668195`.

### DP125: Execute original XNU nanotime primitives on a private AMD tuple and preserve rebase continuity

**PASS_SCOPED**. Original XNU private nanotime primitives ran on a Milan model: 21 PM samples, 32 private reads and rebase continuity. Median 2,711,988,751 Hz. Original legacy rejection and absent loader epoch retained; no public nanotime publication.

Primary evidence SHA256: `21bd738244eecc500507c3d7c1ac075b07093be8fbd6fcda092f5acc277fee1e`.

### DP126: Preserve DP125 Intel controls and separate native clock activation from timer readiness

**PASS_SCOPED / REVIEW**. The exact DP125 kernel retained the standard Intel-model GRUB and CP627 controls. Native clock activation, timer readiness and subsequent interrupt delivery remain separate obligations.

Primary evidence SHA256: `6d59463c11a0ba52982fe4a4132c53b2748da37e1ed16d6ac60379fedadb6bd9`.

### DP127: Resolve linked clock dispatch and repeated native AMD admission dependencies

**REVIEW / HOLD**. The exact linked kernel exposes lazy CPU admission dependencies from public capability queries, and separate later LAPIC and timer dependencies. Review, not a runtime fix.

Primary evidence SHA256: `390e1c62687916b7781242fb4288942708faba6ead5f1a2cdee16b2a82487bb3`.

### DP128: Replay private native clock discovery evidence with independent negative cases

**PASS_SCOPED OFFLINE**. Replay of retained clock observations validated 21 measurements, 32 private reads and 18 negative cases. Ownership, same-boot and phase labels in the offline model are not runtime attestation.

Primary evidence SHA256: `f1df506a5c927a837f5864537da62571e3aa37f53e8143f5cf3e8f60aa181781`.

### DP129: Audit offline native discovery contract scope against linked XNU prerequisites

**REVIEW / HOLD**. Independent review retained absent epoch, verified bounded arithmetic and distinguished historical evidence from live writer, reader and timer prerequisites. No new guest.

Primary evidence SHA256: `a3e73128f3fce9e869a7c1bfb4d424cf24704072d959a8ab028613c8f277c237`.

### DP130: Verify exact linked nanotime reader and nine entry accounting expansions

**REVIEW / HOLD**. Nine linked entry-accounting expansions match the public native reader sequence, with 16 instructions and 48 bytes each. The surveyed no-barrier macro has no active expansion. No actual entry accounting execution established.

Primary evidence SHA256: `9fbc75ff7a3acda10753aaa0722f47775299a825b5f2f3057236390695ddaba7`.

### DP131: Replay original native entry accounting arithmetic on retained private clock observations

**PASS_SCOPED OFFLINE**. All 32 retained timestamps, seven synthetic accounting schedules and ten negative tests passed. Original unsigned elapsed subtraction requires ordered timestamps; diagnostic rejection is not a production XNU check.

Primary evidence SHA256: `38e888077934cc835d8d42da62fd937ba1ac40426dc706fee852a7835ab6776d`.

### DP132: Review accounting timer alias and original timestamp initialization dependencies

**REVIEW / HOLD**. Original load_context initializes thread and processor timestamps from one reading; thread_timer and kernel_timer can alias one system_timer object. Seven independent alias-merged ledgers agree. No new runtime.

Primary evidence SHA256: `673387881030e3a27cafb31c946b5b53c071ba5082c808ba2ecf44b23f4d6033`.

### DP133: Define bounded same-boot private timer primitive diagnostic and verify original linked leaves

**DESIGN REVIEW**. Define a private primitive experiment using original timer functions, same-boot observations and separate object identities. No fabricated scheduler, interrupt handler or published clock.

Primary evidence SHA256: `b41a7b6c3a61084515684bc1d303b5aa5124a105eaa18fc97ffe53684edf0dc3`.

### DP134: Build isolated single-object private accounting candidate; retain runtime review hold

**BUILD PASS / RUNTIME HOLD**. One replacement object, 1,114 verified inputs, successful compile/link. Original timer leaves retained. Negative fixture partly constant-folded by the compiler; no execution admitted.

Primary evidence SHA256: `c5a32f5e47f3e62662c3777324e95fe366207727a029e67517ec8404ec03c3a7`.

### DP135: Correct private accounting negative fixture and preserve original timer leaves; runtime HOLD

**BUILD PASS / RUNTIME HOLD**. Correct the negative fixture: seven volatile input reads, separate non-inlined validator and before/after snapshots. One replacement object, original timer leaves retained. Runtime observer and mapping review still needed.

Primary evidence SHA256: `435d188abea311dfd309dce2a39bb01c05e846898fd2f503a6ce467b98e266df`.

### DP136: Observe actual private native accounting primitives on cold Milan TCG UP

**PASS_SCOPED RUNTIME**. One cold Milan TCG UP boot of the corrected DP135 executable: 21 PM samples, 32 private clock reads, 12 accounting events, 24 accounting snapshots, six negative outcomes plus valid control, and 14 unchanged validation snapshots. Original AMD rejection observed; public tuple and clock globals unchanged at sampled points. No natural scheduler entry or timer delivery, physical qualification, or changed-candidate Intel regressions within this reporting boundary.

Primary evidence SHA256: `645ea468507f850c8066d1697d438ee0f3ddb553e3ddc81d2dc9e3c8703030f4`.

## DP136 measured private accounting

| Observation | Result |
| --- | ---: |
| TSC frequency | 2,711,987,021 Hz |
| Fixed-point scale | 1,583,697,585 |
| User elapsed | 178,206 ns |
| System elapsed | 397,880 ns |
| Idle elapsed, separate scenario | 102,370 ns |
| Accounting events | 12/12 |
| Negative cases and valid control | 7/7 |

The thread and processor ledgers agree in the private mixed scenario. The original `timer_stop()` was retained but not exercised. Negative active/alias labels and event schedules are synthetic; actual ownership, natural entry handlers, SMP, physical ordering and the Darwin userspace ABI are not established. The original AMD clock preview rejection was observed after the experiment. No loader epoch was fabricated and no admission mechanism or protection was weakened.

## Qualification and next work

The exact DP135 diagnostic candidate still requires the changed-candidate Intel GRUB and CP627 regressions at this boundary. AMD timer delivery and ordinary AMD PID 1, native hosted Monterey, clean source reproduction and source/license clearance remain HOLD. All five P0 parent HOLDs remain open. Historical reproduction remains 1,099/1,114 regenerated inputs, 15 retained, 1,095 independently source-staged; no new historical object count is claimed. The 638 verified primary evidence hashes, 31 complete evidence windows and 18 partial-window records are not technical review closure (CP497).

This chronological report is not a complete source export or individual monograph. Source packages, binary redistribution, original execution paths and wider qualification remain subject to their existing review gates.

[Previous cycle](../../2026-11/updates-1096-1115/README.md) | [Research index](../../README.md) | [Qualification matrix](../../../docs/qualification-matrix.md)
