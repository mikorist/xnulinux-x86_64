# Research update: DP097 to DP116

> **Scope update (December 5, 2026):** The objectives below describe the plan at the time of this report. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

November 30 to December 1, 2026. CP1096-1115 chronological evidence snapshot.

**Research, not a release.** All standalone runtime results in this cycle concern isolated x86_64 TCG guests. The Intel owned signed fixture is not Apple launchd. AMD measurement does not establish ordinary boot, invariant TSC or physical hardware qualification. Hosted Linux retains hardware ownership.

**Adapt XNU to the PC, not the PC to the Mac.** One kernel. Four execution modes. No custom bootloader required. This is the architectural objective, not four qualified products.

## Chronology

### DP097: Measure deferred LAPIC rate using native backend and return from rtc_timer_init

**PASS_SCOPED**. Seven actual local APIC timer samples; median 1,000,024,774 Hz. Timer state restored and rtc_timer_init returned. Local conversion factors, not a fabricated bus frequency.

Primary evidence SHA256: `b8f13f44b7270c42f47438fb8b274b653352c287ab6ce5f00b239cf224682b37`.

### DP098: Observe complete rtclock return and natural timer delivery, retain PRNG bootstrap blocker

**PASS_SCOPED / HOLD**. Normal rtclock_init return and natural timer interrupt entry observed. Earlier PRNG bootstrap rejection remains a separate dependency.

Primary evidence SHA256: `3fcd49c7fad289232f6f91bbb1d53ac3aa73ead4d2761f443bd824d85bc3ec57`.

### DP099: Verify GRUB bootstrap seed, native RDSEED and early DRBG; localize historical EFI guard

**PASS_SCOPED / HOLD**. Bootstrap seed, native RDSEED and early DRBG initialization observed. Historical EFI mode guard remains the identified blocker.

Primary evidence SHA256: `07bac6c4d04360a2310e60238cfb63c46056486480311fcf6897c8efa4b75957`.

### DP100: Qualify scoped EFI64 PRNG lifecycle and ordinary CP627 regression on Ryzen

**PASS_SCOPED**. Scoped EFI64 PRNG lifecycle correction retained existing checks; first random consumer returned. Original CP627 fixture passed on the second development host. Full production entropy qualification remains open.

Primary evidence SHA256: `acfd2e025882bea1f58dd26d5d7c6d64a80489b99cf3bddea1ca3ccc0dda817b`.

### DP101: Observe three natural GRUB LAPIC timer context returns and monotonic nanotime

**PASS_SCOPED**. Three natural LAPIC interrupt context returns with matching saved frames and increasing observed nanotime. Debugger-assisted observation; not a timer accuracy or latency claim.

Primary evidence SHA256: `9f5e58b81fe6ce3cb80caa038204781bafbe816444ddc1b5cfd0321bf701e55a`.

### DP102: Reach Mach bootstrap and IOKit return under standard GRUB; localize platform matching panic

**PASS_SCOPED / HOLD**. Mach bootstrap and IOKit initialization return observed. Platform matching panic remains.

Primary evidence SHA256: `6f237e94b725c89719ec09febe1db82d6b2c6936cb15d4f3e19890437c64489a`.

### DP103: Identify actual GRUB ACPI platform matching rejection by legacy EFI admission

**OBSERVED REJECTION / HOLD**. Actual ACPI platform catalogue and provider observed. Legacy platform expert rejected the EFI64 context; fallback panic retained.

Primary evidence SHA256: `1a1380dfce63309f08e6fa42550082d3890e0e931b06f16dc0e7cb30da2f07dc`.

### DP104: Review original platform expert contract and observe distinct PE bus, TSC and LAPIC clock domains

**REVIEW / HOLD**. Distinct PE bus metadata, measured TSC and measured LAPIC domains reviewed. Original platform expert consumer contracts identified; no new platform admission.

Primary evidence SHA256: `598ef1db8e58cb7c01bfb826178fc249ea27080c23e821bd9e9de5357315da75`.

### DP105: Admit scoped EFI64 ACPI UP platform through original CPUID interface and preserve CP627 legacy boot

**PASS_SCOPED**. Scoped EFI64 ACPI UP platform expert change; actual configure/start and CPU capacity initialization returned. BSD entry and CP627 regression observed. No physical platform qualification.

Primary evidence SHA256: `901b317681197f6f27c9c50f5c8d4f9597f55c6dc091db70110a6977257fef3d`.

### DP106: Observe natural BSD initialization through root discovery and localize pre-HFS RAMDisk probe panic

**PASS_SCOPED / HOLD**. BSD startup, root discovery and mountroot entry observed. RAMDisk read probe rejected before HFS mount.

Primary evidence SHA256: `3c7f84a3fab4b7e4bac26cfa130142b45d15872a54bba6b03f6e4e79e46f4d2b`.

### DP107: Identify live GRUB RAMDisk descriptor mismatch and zero-size pre-I/O rejection

**OBSERVED REJECTION / HOLD**. GRUB RAMDisk descriptor is a packed 8-byte pair rather than the historical 16-byte pair. Registration produced zero size; actual probe returned ENODEV before I/O.

Primary evidence SHA256: `baa28c5325b269e43a9523955a4d4a55bf955f0a4da08f1017aca7720172464b`.

### DP108: Boot standard GNU GRUB to actual owned Darwin PID 1 with validated RAMDisk descriptor consumers

**PASS_SCOPED**. Length-aware descriptor consumers and boot-memory ownership checks. Standard GNU GRUB reached actual owned signed Darwin PID 1 write completion on Broadwell TCG UP. HFS and original CP627 control also verified; not Apple launchd.

Primary evidence SHA256: `6b681210b577caaf920985075c07a713463f485849825bde8e84d9cbcb51dff3`.

### DP109: Localize actual standard GRUB AMD early clock preview rejection to EFI64 mode mismatch

**OBSERVED REJECTION / HOLD**. Same DP108 kernel on Milan TCG UP rejected legacy clock preview because EFI64 is not the legacy mode. No timer failure demonstrated.

Primary evidence SHA256: `562c2e304126fc617b841604cd7de8a8d337a4735be8c711b0df8549f2997841`.

### DP110: Verify AMD EFI64 pre-admission clock dependency and uninitialized measured-clock state

**OBSERVED REJECTION / HOLD**. Actual early ordering proves CPU discovery requires a complete clock plan before measurement. All nine clock globals and public CPU pointer remain uninitialized.

Primary evidence SHA256: `753cc49d6e8f4c13fcdece46e8ed121139b1bc2f67fee2e6a1086e622a2f0868`.

### DP111: Review independent PM reference, TSC, epoch and later LAPIC dependencies without changing AMD admission

**REVIEW / HOLD**. Existing PM measurement is statically independent of public CPU identity. Separate TSC evidence, boot epoch and later LAPIC ownership; preserve complete legacy clock contract.

Primary evidence SHA256: `dfdfede6e65d9c7bca91882594138354f258fcb667c40cc2de3379d2648dfc28`.

### DP112: Observe actual Milan EFI64 ACPI PM reference and raw TSC capability before admission

**PASS_SCOPED / HOLD**. Actual Milan ACPI reference table checksums and fixture PM device mapping verified. InitialTSC absent and invariant TSC not advertised. No rate measurement in this checkpoint.

Primary evidence SHA256: `21739de2f306c8ec892835871806729952d6b85b238bc9414610f9584274edfd`.

### DP113: Measure bounded early Milan TSC against ACPI PM reference while preserving original admission rejection

**PASS_SCOPED / HOLD**. One TSC object changed. Two Milan boots with 42 accepted PM-reference samples, median rates 2,711,984,541 and 2,711,988,601 Hz. Original admission rejection and unpublished globals retained.

Primary evidence SHA256: `fa76b57effa82a5fcad9a3eb0b6c4624d37883309057c69ab4cbcb76f9f4f44f`.

### DP114: Distinguish native kernel entry, boot epoch and nanotime zero; verify actual RELEASE clock preconditions

**REVIEW / HOLD**. Boot epoch, kernel entry and nanotime zero are separate. RELEASE clock code requires explicit valid nonzero input; measured-rate arithmetic checked without publishing values.

Primary evidence SHA256: `d3f9afbd02f3d5a9ecf6cb108bdfa68dc98de1aed43b561470fc6a73edb989d0`.

### DP115: Verify DP113 changed-candidate Intel GRUB clock and owned PID1 plus original CP627 regression

**PASS_SCOPED**. Same DP113 kernel: standard GRUB on Broadwell reached actual owned PID 1 write completion at 96.717 seconds; measured TSC and LAPIC rates retained. Original CP627 control passed at 92.08 seconds with no panic or failure marker.

Primary evidence SHA256: `98e9ec958a631456f8eeb3eeb3b1a3c97e97302344d97913c89995b86a95508e`.

### DP116: Review BSP entry timestamp lifetime and measured TSC sample ordering without changing boot epoch

**REVIEW / HOLD**. Prospective BSP vstart capture boundary and record lifetime reviewed. Both retained Milan sample sequences have 20 ordered inter-sample boundaries, spanning about 0.980 seconds each by measured-rate conversion. No new capture, invariant TSC claim or clock admission.

Primary evidence SHA256: `45925bdaa4ad190d73f0b38ca7988ca40535b39a350314bf378efeb7b364d147`.

## Qualification boundary

The same DP113 diagnostic kernel retains Intel standard GRUB and legacy CP627 owned PID 1 results, while the AMD GRUB path measures TSC and preserves its original rejection. No production boot epoch, AMD timer delivery, ordinary AMD boot, physical execution, native hosted boot, clean source build, release or distribution qualification is claimed. All five P0 parent HOLDs remain open.

The next technical step is a separately reviewed BSP entry timestamp observation and independent stability evidence, without changing legacy epoch semantics or admission protections.
