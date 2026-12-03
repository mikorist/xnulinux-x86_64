# Research update: DP257 to DP276

December 3, 2026. Chronological evidence through CP1275.

**Research, not a release.** Monterey XNU 8020.140.41, isolated Milan TCG UP diagnostics and exact-image Intel Broadwell-v2 TCG UP owned fixtures. No ordinary AMD, physical or hosted qualification.

## A capability is not an initialized machine

The kernel made it past logging and Mach IPC, then into machine initialization. Several original calls expected a legacy CPU snapshot that the native route had deliberately not published. We followed the original call and its rejection, then checked the necessary input against the actual machine state. The FPU case made the distinction especially clear: discovery does not activate XSAVE. The PAT case is similar. A read of the old value is not evidence that the update occurred. A matched return and a second snapshot give us a bounded result, not proof of every mapping on the machine.

## Chronology

### DP257: Native Milan OSLOG four callbacks and matched dispatcher return

**PASS SCOPED.** The unchanged DP225 image returned from all four original OSLOG callbacks. Firehose, queue and long-log allocations accounted for 93 distinct real pages. The observer checked 310 cache samples and retained the earlier incomplete observations. No runtime logging workload was qualified.

Primary evidence SHA256: `ac85f9090a893a89aedb8eb709cf3bb393ddf0241591e912f6048e76c31b6038`.

### DP258: Native Milan post-OSLOG bootstrap and matched MACH_IPC dispatcher return

**PASS SCOPED.** Five post-OSLOG returns and all 44 MACH_IPC callbacks matched their linked order. The first observer used the wrong initial waitq count; the corrected run accounted for 512 queues and four wired pages. Mapping-prime entry was reached. Individual IPC allocation attribution remains incomplete.

Primary evidence SHA256: `70c149d16fa6bc71ac6302460489bfb12678904b1c8722c313a9415c92b55ac8`.

### DP259: Native Milan mapping_free_prime matched return and complete PV reserve lists

**PASS SCOPED.** The original mapping_free_prime returned with 10,000 ordinary and 200 kernel reserve elements. All 10,200 ownership/bitmap checks and 120 backing-page permission checks matched. machine_init was reached but not executed in this observation. No global alias audit.

Primary evidence SHA256: `876ce17b2fffe483dbffdaa32ff5756817440bd9bcf6eaa9ce797e570e99aa9a`.

### DP260: Native Milan CPU and debug returns; private AMD display admission blocker verified

**OBSERVED BLOCKER.** CPU data reallocation and debug-log initialization returned; the original CPU identification display rejected the native context at its legacy-only guard. The observation confirmed the rejection rather than assuming it was a display defect. No machine_init return.

Primary evidence SHA256: `58fb22ae5628095b83af204e536e59dad0e87b8f82d51b57b0a95a91f64778f4`.

### DP261: Native private CPUID display returns and exact-image AMD/Intel controls

**PASS SCOPED.** The new CPUID diagnostic object allowed the three private display calls to return with native identity distinct from legacy/public identity. Both Intel owned PID 1 controls passed and ordinary AMD still rejected. A later APIC query rejected the native context.

Primary evidence SHA256: `9822f6184756f404d949c11271210365fce3bfdcf065b7c6d262999a75880e3a`.

### DP262: Native Milan LAPIC probe return and exact-image AMD/Intel regression controls

**PASS SCOPED.** The original LAPIC presence probe returned true on native and legacy Milan. Two diagnostic objects changed; the exact-image Intel controls retained owned PID 1. Controller programming and interrupt delivery remained unqualified.

Primary evidence SHA256: `0e44498cca959735857b115c9c262e18b712652fa7dce391311ab86703292e06`.

### DP263: Native Milan xAPIC initialization return and exact-image AMD/Intel controls

**PASS SCOPED.** Original LAPIC initialization and map returned in the observed xAPIC configuration. Native and legacy identity remained separate. Exact-image Intel CP627 and GRUB owned PID 1 controls passed. No x2APIC, SMP or timer qualification.

Primary evidence SHA256: `9142e1b17b8b124148483c62f90d30ddb0d862d3c9988e17386e74cdd444ddc7`.

### DP264: Native LAPIC configure entry and verified HTT legacy-context blocker

**OBSERVED BLOCKER.** The original LAPIC configure path reached HTT and then rejected the native context in its legacy APIC query. The original HTT result and configure return were not reached. An observer preparation NameError was retained; no guest ran in that attempt.

Primary evidence SHA256: `481d3ed1e15e5d40e83282bed186404817834850e2e944ef606a10db441732f1`.

### DP265: Native and legacy HTT and original LAPIC configure return with exact-image regressions

**PASS SCOPED.** Native and legacy HTT queries returned the validated output zero and original LAPIC configure returned. Exact-image Intel owned PID 1 and expected ordinary AMD rejection remained intact. The observed single-CPU configuration does not qualify interrupts or SMP.

Primary evidence SHA256: `9e0def584dd95bb0c095c2f9de57fde5ecb85aece1004b6d694eae1dea4d664d`.

### DP266: Native i386_smp_init matched return and original CPU thread initialization entry

**PASS SCOPED.** Original i386_smp_init returned true after both original handler registration calls and the real-mode bootstrap installation call returned. CPU thread initialization was reached. No independent bootstrap-page ownership or AP startup proof; no delivered interrupt was observed.

Primary evidence SHA256: `aa7dbf8fc6571c632cc7ad976b595693b5ccdd6d547a84724d81b5ce9b7a895f`.

### DP267: Native CPU topology entry and verified legacy-context rejection

**OBSERVED BLOCKER.** Original CPU thread initialization reached the first topology input, then rejected the native context at a legacy APIC guard. Topology counters stayed zero. Historical legacy allocator results were not substituted for native proof.

Primary evidence SHA256: `4f417b54398bee1543d7730f4b7a3c5f550751abc098044a10608207d561e1c4`.

### DP268: Native and legacy CPU topology and original thread allocator returns with exact-image regressions

**PASS SCOPED.** Four topology input returns matched in native and legacy Milan; original CPU thread allocator and initializer returned. Physical/logical accounting advanced from zero to one. Intel owned PID 1 controls passed. A Ryzen Hyper-V CPUID mismatch prevented a separate KVM test of this exact fixture.

Primary evidence SHA256: `40f51fd85c1affa8d88bc58cfc5301ba132d95dd738f882bb58bff96b99130f9`.

### DP269: Native master CPU call queue initialization and verified VMM legacy-context rejection

**OBSERVED BLOCKER.** Original master CPU call queue initialization returned; 64 free call buffers formed the expected reciprocal list. The VMM query then hit the legacy-context rejection. No actual cross-CPU call was established.

Primary evidence SHA256: `b19a88489bc9443d3b17450cf44da4af8f0a2f5299bccd63ca9318319219ae7a`.

### DP270: Native and legacy VMM capability and original SMP initialization returns with exact-image regressions

**PASS SCOPED.** Native and legacy VMM queries returned true; original smp_init returned with the observed TSC margin changing from 4095 to zero and a 20-element prewarm list. Intel controls passed. The original explicit override path was not separately exercised; no actual multiprocessor execution.

Primary evidence SHA256: `2469255a19f0c75061444de5792a06987b2b3658697ad858e33871cf566dbb3c`.

### DP271: Native normal FPU entry and verified legacy-context rejection before XSAVE activation

**OBSERVED BLOCKER.** Original init_fpu reached its first input with OSXSAVE still clear. The legacy-context rejection occurred before activation. The empty legacy reports demonstrated why a previously activated legacy snapshot could not be assumed on the native route.

Primary evidence SHA256: `5cfde93780d78af0061f98314f8f2c1da4eb5a908cc6428bc6ce3d9a0552c080`.

### DP272: Native and legacy FPU and XSAVE activation return with exact-image regressions

**PASS SCOPED.** Original FPU code activated OSXSAVE; actual XCR0 was 7 and the XSAVE size changed from 576 to 832 bytes. Native and legacy init_fpu returned, reaching clock configuration. Both Intel controls passed. No new save/restore or context-switch round trip was established.

Primary evidence SHA256: `900cdd683873f522100ff42f319543b2b0be492e9afa8119c67096bf4b6770e4`.

### DP273: Original native clock configuration and NTP setup returns with verified MTRR legacy-context rejection

**PASS SCOPED WITH OBSERVED BLOCKER.** Original clock_oldconfig and ntp_init returned; both configuration callbacks were null and the clock-configured flag transitioned before MTRR initialization. The MTRR input rejected the native context. This is not proof of clock accuracy, NTP synchronization or timer delivery.

Primary evidence SHA256: `f44cece01531bd43ca1e9f631138202ea5d3c024fdb8abbad8296da8a897aa0e`.

### DP274: Native and legacy MTRR snapshot and original initialization return with exact-image regressions

**PASS SCOPED.** Native and legacy MTRR initialization returned with matching live capability and register snapshots: 40-bit width, eight variable and eleven fixed records. Original PAT entry was reached. Intel controls passed; no native PAT write or effective mapping was established yet.

Primary evidence SHA256: `68b51e6a8e46f756acf95e8e74078efb9eca4872e3a06f7ad3824c4955ed8188`.

### DP275: Native PAT plan entry and verified legacy-context rejection before original memory-type update

**OBSERVED BLOCKER.** Original pat_init entered but its private plan reached the legacy APIC guard and rejected the native context before the original update. Saved MTRR state remained stable; there was no live PAT readback in this observation.

Primary evidence SHA256: `ac39ef69a0a1a6cc1c74b70a12bff79c7cf56d519dee460a21a2723656b2a61a`.

### DP276: Native and legacy PAT readback and original initialization return with exact-image regressions

**PASS SCOPED.** On the exact DP276 image, both native and legacy Milan returned from original pat_init and reached lowmem entry. The two 648-byte same-boot snapshots differed only at byte 6, from 7 to 1 (PAT PA6 UC-minus to WC). Observed control state and saved MTRRs were stable. Intel CP627 and GRUB reached the owned PID 1 marker at 91.83 and 102.250 seconds, respectively; ordinary AMD still rejected. This is not effective memory-type, SMP, physical, hosted or full boot qualification.

Primary evidence SHA256: `8acd2cd524ec4347cc432d196e51968eeec9906ca44745fea91318da41580b14`.

## Remaining scope

The five P0 HOLDs remain open. Historical object reconstruction is still 1,099 of 1,114 inputs (1,095 independent source-stage results). The next functional boundary is the original lowmem continuation. Effective memory types and alias ownership, timer delivery, ordinary AMD admission, physical execution, Linux-hosted execution and source-license clearance remain separate. Intel owned PID 1 is not full launchd or a finished Darwin system. The Intel VM hole-count variation is still an independent accounting question.

[Previous cycle: DP237-DP256](../updates-1236-1255/README.md).
