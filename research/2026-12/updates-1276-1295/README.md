# Research update: DP277 to DP296

December 4, 2026. Chronological evidence through CP1295.

**Research, not a release.** Monterey XNU 8020.140.41. Isolated Milan TCG UP and exact-image Broadwell-v2 TCG UP owned fixtures.

## A timer can expire without a single interrupt being serviced

The kernel got through machine initialization, set up its clock, and started a new bootstrap thread. It stopped in KDP, not because the timer had failed, but because an optional capability query reached the public CPU admission path. The timer had counted down to zero. Its interrupt request was waiting while interrupts were still disabled. Those are two different problems.

The CPU record tells a similar story. Discovery already produced real AMD data after XSAVE activation. The question was who owned that record, when it could be constructed, and when it could safely become public. Four lines made fresh construction independent of old storage contents. They do not solve public refresh, and they do not admit AMD. We kept the original rejection and tested the new image on both vendor models.

## Chronology

### DP277: Native Milan original lowmem finalization and machine_init return

**PASS SCOPED.** The original lowmem finalizer and machine_init returned on the DP276 image. The sampled text-page size reached 2 MiB and the data PTE count reached 639. Counter changes alone do not establish page ownership or effective memory types.

Primary evidence SHA256: `a676ccf8057d50e58e6962bcf107adbc2ac98664cf06b928bb61b3694c4ee3d3`.

### DP278: Native Milan original thread template return and verified RTC input context rejection

**OBSERVED BLOCKER.** The original thread template returned, changing only its xstate byte in the sampled 192-byte template. The RTC input then rejected the native context before timer selection.

Primary evidence SHA256: `73a9efaad7dcbb7a6d27565a5afe8b38cbff0ba52cae9d68038ef708a9f221b9`.

### DP279: Native Milan RTC capability return and confirmed deferred LAPIC VMM dependency

**PASS SCOPED WITH BLOCKER.** A single changed CPUID object let the native RTC query return with deadline support clear. The deferred LAPIC measurement then reached a public VMM query and the legacy admission rejection. A separate run stopped at the allocator entropy guard.

Primary evidence SHA256: `eaadf53c872a0a9a30d02b3e55898e3221e764e89e8a962caea67ed87fea7998`.

### DP280: Deferred LAPIC VMM eligibility contract and exact early/late clock observations

**OBSERVED CONTRACT.** The deferred LAPIC measurement needs TCG eligibility, not a complete public VMM record. A late observation confirmed the private TSC tuple while bus factors remained zero. An earlier TSC rejection remains unexplained; the two observations were not a same-boot comparison.

Primary evidence SHA256: `1fa9d391e757a056dad5f7913d0f5920ca3754660cf34f7d6c5c001d9ea886f8`.

### DP281: Native deferred LAPIC measured return and exact DP281 regression controls

**PASS SCOPED.** The native LAPIC measurement returned after seven samples, retaining six for a median of 1,000,089,601 Hz. Timer configuration was restored, the original RTC path returned, and the Intel controls passed. The measured frequency is not interrupt delivery.

Primary evidence SHA256: `fa2c616b82d40f8accd28647e54724ffeab68baec7e69914ec8638d0268a1c5b`.

### DP282: Original lowmem reclaim invokes post-SMP zone entropy provider

**OBSERVED BLOCKER.** Lowmem reclaim reached the zone allocator through vm_page_create and hit the post-SMP entropy context rejection. This was a real descriptor allocation, not a return to zone bootstrap or an observed RDRAND fault.

Primary evidence SHA256: `baf4904554a8c888bd10d716637c7432fab304f9a5d0fbd3e1d4e612cf662bc7`.

### DP283: Native post-FPU capability evidence and actual timebase/lock continuation

**OBSERVED STATE.** Two natural post-FPU CPUID observations differed from the saved leaf 1 only in OSXSAVE. RDRAND remained available. The original timebase continuation was reached, with a 10 ms tick interval. The earlier lowmem failure was not reproduced.

Primary evidence SHA256: `1b28db2c668c37bbbed91f9977772c9040e0ce421af6f67416a9e7cb816abd1c`.

### DP284: Native original lock baseline arithmetic and historical timeout contract review

**OBSERVED BLOCKER.** The original lock initialization reached the public CPUID rejection with a 500 ms baseline timeout. Independent arithmetic matched the measured TSC factors; virtualization policy had not yet executed. The equivalent earlier observations were not repeated again.

Primary evidence SHA256: `8b4f2923b1df52cdd4ab7d4c425711566da4682544aa5b0c65f2860fe88da607`.

### DP285: Native original lock timeout policy and clock return with exact regressions and duplicate rejection

**PASS SCOPED.** The original lock policy used the validated native VMM input and returned from clock_init. The existing 64-fold adjustment raised the timeout from 500 ms to 32 seconds. Legacy fallback and Intel owned PID 1 controls passed; a separate duplicate-query fixture rejected as intended.

Primary evidence SHA256: `cb2869de4fb936d9f886a68acd233434e81ba2cb8dc9147460d561a8a1a534fd`.

### DP286: Original post-clock coalition task ledger entropy consumer confirmed

**OBSERVED BLOCKER.** After clock return, coalitions_init reached task ledger allocation and the existing entropy context rejection. This identified a second legitimate allocator consumer, distinct from lowmem reclaim.

Primary evidence SHA256: `85da568d73c536bb76f584f9c4f78902cf9f94f2f4b08c66e8d39be522f50d3d`.

### DP287: Same-boot post-FPU capability and initial thread ownership at late entropy rejection

**OBSERVED STATE.** The same boot showed the OSXSAVE-only transition and the original initial thread still owning the CPU at the late entropy rejection. Startup phase alone does not identify a thread owner.

Primary evidence SHA256: `31a31d571ab7a2a7c5a1ba86ccae1943f7d4b9f660ee8dd8efded00dc0b98aab`.

### DP288: Native late allocator entropy and first bootstrap thread entry with ownership rejection

**PASS SCOPED.** A bounded late entropy path returned for the original initial thread. The allocator object was unchanged. Coalition, task and thread initialization returned, and a separate observation reached the first new bootstrap thread through the original context-loading path. A negative fixture rejected a call from the wrong owner. Intel controls passed; the separate lowmem path was not qualified.

Primary evidence SHA256: `a78ec132d0ffd9e526e2c686960749fc34e04843af4d7ec35802fdfd599d2c12`.

### DP289: Original idle thread and scheduler service initializers return after native handoff

**PASS SCOPED.** Idle-thread creation, scheduler startup and thread daemon initialization returned on the new bootstrap thread. This is not proof of arbitrary thread switching, daemon execution, interrupt delivery or general scheduler behavior.

Primary evidence SHA256: `4103f0716d4371a99d63c6b8b7d6908ef84e9d1820df7d27ce1d056cc734f519`.

### DP290: Native THREAD_CALL and bootstrap services reach original KDP capability dependency

**OBSERVED BLOCKER.** THREAD_CALL and five following bootstrap services returned. KDP then reached public CPUID initialization through an optional ApplePV coredump capability query. The original AMD admission rejection remained in place.

Primary evidence SHA256: `c7bf3bace716d85d134731b8748337f0895f3f13863bea6b6e8dfd84fba2a00d`.

### DP291: Original ApplePV detector local capability reference in phase13 with admission retained

**REFERENCE OBSERVATION.** A separate diagnostic image ran the original ApplePV detector on a local record. VMM presence was real; the ApplePV feature mask was zero for this TCG configuration. Neither public cache was published. The original KDP rejection followed.

Primary evidence SHA256: `344aefdb0e491e726cc62692d7fea732ffb9a2cc470f2a378a8383cc2343a873`.

### DP292: Current native clock and legacy admission mismatch directly observed

**OBSERVED BLOCKER.** The current GRUB EFI64 boot returned FORMAT from the legacy clock preview. The private native TSC arithmetic matched the live factors; InitialTSC and legacy bus fields were absent. Native live time is not a substitute for a historical loader timestamp. The separate public admission rejection remains.

Primary evidence SHA256: `30ee19183d600cd325d3664fc133bbdd0f1d7219f9891a72fbcf38b18750ea1f`.

### DP293: Native LAPIC expiry and pending timer interrupt before unchanged admission rejection

**OBSERVED TIMER EXPIRY.** The one-shot LAPIC timer naturally counted from 1,000 to zero and vector 221 appeared in IRR. ISR remained empty and IF remained clear through the KDP rejection. Neither original timer handler was reached. Pending is not delivered.

Primary evidence SHA256: `1c2ad4ee942f2db83126ecd510e92e29fda504bcd1012428b0d0f3907fffaadd`.

### DP294: Native post-FPU discovery populates unpublished CPU backing record before unchanged rejection

**OBSERVED DISCOVERY RETURN.** The original discovery routine populated the unpublished 512-byte CPU backing record after FPU activation. The XSAVE pointer referred to its own record and the active save size was 832 bytes. Optional pointers were null, Darwin CPUFAMILY_UNKNOWN remained distinct from the detected AMD family, and public CPU/VMM pointers remained null. An initial observer ABI assumption was corrected using the linked code.

Primary evidence SHA256: `7cf4fb528d6979296bc610afcf468417e093be2293e297483808797099e5f436`.

### DP295: Fresh private CPU metadata construction independent of previous storage contents

**REFERENCE OBSERVATION.** A separate image constructed two private CPU records from zeroed and nonzero storage. The records matched after normalizing only the internal XSAVE pointers, which correctly pointed into their respective records. The global backing record stayed untouched during the test. This is fresh construction, not synchronized public refresh.

Primary evidence SHA256: `bf35f8f1ac562001f436ce3112eb76fd46f132ac8834758ba6fce5d0a13681f1`.

### DP296: Fresh unpublished CPU construction integrated with native and legacy/Intel exact-image controls

**PASS SCOPED.** The four-line unpublished construction change was integrated without the test caller. Only one of 1,114 link inputs changed. All 597 warning messages matched after directory normalization. Native discovery and legacy RTC returned, ordinary AMD rejected as expected, and both exact-image Intel owned PID 1 controls passed. The new record matched DP294 except for a relocated static string pointer. Public refresh and admission remain open.

Primary evidence SHA256: `99178a952c6ee66fa330745a03a2f639646341e2bd58e73f3992b601ab1a9930`.

## Remaining scope

All five P0 HOLDs remain open. Historical reconstruction remains 1,099 of 1,114 inputs, including 1,095 independent source-stage results. No full AMD, SMP, physical, hosted, clean-source or release qualification follows from this cycle. The next work is native CPU metadata refresh and clock ownership under the original synchronization contract. Timer delivery must be observed after normal interrupt enable, not induced by changing boot order.

[Previous cycle: DP257-DP276](../updates-1256-1275/README.md).
