# Research update: DP337 to DP356

December 4, 2026. Chronological evidence through CP1355. Monterey XNU 8020.140.41. Research, not a release.

## A timer can work while admission remains closed

The native AMD path now constructs the canonical CPU and VMM backing records before interrupts are enabled. That is not permission to publish them. We observed the timer return on both development hosts while the ordinary public admission refusal remained intact.

Testing the same image across installed machine models also exposed a narrower clock problem: ten rejected measurements exceeded the existing TSC bracket-width bound. The other checked predicates passed. A serial retry succeeded on eight of nine previously rejected model combinations. The next experiment should preserve the validator, not widen its tolerance.

## Chronology

### DP337: Exact DP336 image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD controls

**PASS SCOPED.** Exact DP336 image retained Intel GRUB and CP627 owned PID 1, ordinary AMD admission refusal and legacy RTC/lock fallback.

Primary evidence SHA256: `05be05a9fd9a7c416d35c9bc7c0e2eb7d503bca7153aa8bc9bd88faa46e0dcd0`.

### DP338: Natural Intel FPU refresh of published CPU record preserves canonical and XSAVE pointer lifetime

**OBSERVED REFRESH.** Original Intel FPU path executed XSETBV and explicit CPU refresh. Canonical address and embedded XSAVE pointer stayed stable; only OSXSAVE and active XSAVE size changed. No concurrent stress.

Primary evidence SHA256: `4636fb72b314a9f643e498100ec3dffd0d3561db4afce82c61b42f55a0e6d6ea`.

### DP339: Native AMD FPU consumer uses immutable predecessor and atomic successor with independent final record match

**PASS SCOPED.** Private immutable AMD FPU generations use a release/acquire transition and nonwaiting reader. Actual successor matched independent discovery after self-pointer normalization. Two observer failures retained; public pointers stayed null.

Primary evidence SHA256: `7173937dcfcfaae4fea37e378744ad00de01d3678acaeda49d70947afddfbb4b`.

### DP340: Exact DP339 image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD controls

**PASS SCOPED.** Exact DP339 image retained all four Intel and AMD controls.

Primary evidence SHA256: `62f431b90934e2c6511b51a442d74e9fc0380059f2ed21359d972d03352dc7ef`.

### DP341: Private CPU/VMM bundle shares validated immutable FPU successor and removes redundant metadata storage

**PASS SCOPED.** Private CPU/VMM bundle now points at validated immutable successor, removing 1,084 bytes of named metadata storage, not a measured total kernel footprint. Actual FPU transitions and original admission refusal retained.

Primary evidence SHA256: `3093b20042232705040f31f9bf5058b9eeb5762e15d92eba7185ffedcec60611`.

### DP342: Exact DP341 image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD controls

**PASS SCOPED.** Exact DP341 image retained all four Intel and AMD controls.

Primary evidence SHA256: `5f83c7651b8e1a51b94ca5800d0f7b5c2c873eb01fbec88869717db1fd434467`.

### DP343: Separate AMD vendor workaround and Intel microcode dispatch before canonical CPU construction

**PASS SCOPED.** Vendor routing separates AMD workaround path from Intel microcode operations. Scoped diagnostic calls confirmed refusal of Intel update interface on AMD. No actual wake, secondary CPU or mitigation application established.

Primary evidence SHA256: `dc62fa8f7eda6a70c5a268bf27fd56be1fde8d63a6c8efd92b5f357dac33ef40`.

### DP344: Exact DP343 vendor-routing image retains Intel standard GRUB and CP627 owned PID1, ordinary and legacy AMD controls

**PASS SCOPED.** Exact DP343 image retained all four Intel and AMD controls.

Primary evidence SHA256: `3f3eac986510f425ac992cf4106c5d1f807e49217ea146f51312c4fa0845c77f`.

### DP345: Exact DP343 AMD image naturally delivers LAPIC timer, EOI and architectural return on the Intel development host

**OBSERVED TIMER RETURN.** Exact DP343 Milan TCG UP completed natural LAPIC delivery, callback, EOI, IRET and interrupted RIP resumption on one host. Peer transfer preflight incomplete.

Primary evidence SHA256: `b24dc25818ea652ea5a5e607e7c72887a5c3e7458287153c478cd0ba4f82446f`.

### DP346: Exact DP343 Ryzen execution exposes earlier bootseed panic before timer delivery

**NEGATIVE OBSERVATION.** Independent exact DP343 Ryzen boot stopped in early_random at the bootseed initialization boundary, before timer delivery. Exact panic text initially unavailable.

Primary evidence SHA256: `7ca372eb5de8e02e1eb236b85aa19f26837c7954f41c2f7f0d375cd1d6b3d062`.

### DP347: Identical ISO and GRUB verified; Ryzen entropy and TSC rejection boundaries observed

**NEGATIVE OBSERVATION.** All 300 ISO file hashes matched. Ryzen observations distinguished all-null seed rejection from a later TSC discovery rejection. QEMU and firmware differed; model causality not established.

Primary evidence SHA256: `a7938f0ddc513a2c2f5dc50c5415461160b963c6be8bc76f0d876ebe9454a873`.

### DP348: Ryzen i440fx 10.x matrix identifies recurring zero seed rejection and actual fixed RSDP address mismatch before PM measurement

**FAIL SCOPED.** Nine peer attempts yielded eight seed rejections and one TSC rejection. Actual valid ACPI RSDP differed from fixed fixture address; no PM measurements occurred. GRUB generator versus handoff cause remained unknown.

Primary evidence SHA256: `46b03c9ad975ac99e3e47c2ae9fe43c1065cff8943eb2a2e7ce5bce6dbbd7e56`.

### DP349: Remove ACPI fixture address restrictions; changed DP349 image retains all21 PM samples and complete timer return on the Intel development host

**PASS SCOPED / PEER BLOCKED.** Removed four fixed ACPI address comparisons, preserving checksums, bounds and measurement predicates. One host completed 21 PM samples and natural timer return; peer seed rejections and observer timeout retained.

Primary evidence SHA256: `03f4a5ae3eee239be336524d978607dd40d4ccceb6856aaa8a846377476eb565`.

### DP350: DP350 native RDSEED bootstrap fallback executes on Ryzen; accepted PM discovery reaches RTC calibration rejection

**PASS SCOPED / RTC REJECTION.** Native RDSEED fallback executed on Ryzen (four successful 64-bit reads). Accepted all 21 PM samples on one explicit model; RTC rejection occurred before timer delivery. Exact rejected predicate unknown.

Primary evidence SHA256: `8a7205b37ff416395238ee71bb8cedfbf9c804deeb16852994a6d29bffe36c1a`.

### DP351: Exact DP350 image completes RTC calibration and natural timer return across Ryzen i440fx 10.x; absent RDSEED fails closed

**PASS SCOPED.** Exact DP350 on Ryzen completed three full seven-sample RTC calibration observations and three subsequent complete natural timer returns across explicit i440fx 10.0/10.1/10.2. Absent RDSEED failed closed. Earlier intermittent RTC rejection not reproduced or explained.

Primary evidence SHA256: `6b986b861c290ae623696a885e576c2634c0231e06a84965fe406f2b71fe7cc9`.

### DP352: DP350 exact changed image passes Intel standard GRUB and CP627 PID1 and AMD legacy/admission regression controls

**PASS SCOPED.** Exact DP350 retained Intel GRUB and CP627 owned PID 1 and ordinary/legacy AMD controls.

Primary evidence SHA256: `8bb81926b12e20e4f028ba916bc08ed72575288390ba9b7b28bf9aa7e96b7dea`.

### DP353: DP353 canonical CPU/VMM backing constructed before IRQ enable with timer return and unchanged public admission refusal

**PASS SCOPED.** DP353 constructed canonical CPU/VMM backing from immutable source before IRQ enable; public pointers remained null and original admission refusal intact. First run rejected TSC discovery; second completed timer return. No public refresh or asynchronous exception qualification.

Primary evidence SHA256: `7f609f3ef6d75eb60a557fb52a6e5a90d0ad1339da1b13cbf4dcfe080bfd35d1`.

### DP354: DP353 canonical construction image passes Intel GRUB and CP627 PID1 and AMD legacy/admission regression controls

**PASS SCOPED.** Exact DP353 retained four Intel/AMD regression controls. Static exception-reader audit does not establish actual exception delivery during construction.

Primary evidence SHA256: `8a2e2321147db82cdb44152f9f41d78a839821aca2a8981436ffb82c09cc364b`.

### DP355: DP353 exact image confirms canonical construction and timer on independent Ryzen; public admission retained

**PASS SCOPED.** Independent Ryzen exact DP353 observed stable canonical backing, natural timer return and original public admission refusal. Earlier observer timeout retained. No public CPU/VMM record publication.

Primary evidence SHA256: `6b3ea1240f37f1c1750e3d0bc75fa00188341d7f173feef674cdb60c40b68a9f`.

### DP356: All installed i440fx models screened on both hosts; ten PM/TSC rejections isolated to bracket width and eight serial retests pass

**MIXED SCOPED RESULTS.** All 86 installed explicit i440fx host/model combinations screened: 70 complete initially; eight more passed serial retests, for 78 distinct combinations. Ten rejected PM/TSC measurements independently isolated to combined bracket width above 1% of midpoint. Older CPU and clock preview failures remain separate. No threshold change or deterministic scheduler cause established.

Primary evidence SHA256: `e96902d214525e52347b1f20ccbde50497b58c981b9f6e4a2e19bcd6bf6c2cd0`.

## Remaining scope

DP337-DP356: actual Intel FPU refresh and immutable AMD FPU generations established scoped ownership behavior. DP343 separates vendor microcode routing. DP349 removes fixed ACPI fixture addresses; DP350 adds a scoped native RDSEED fallback and DP351 observes timer return across explicit Ryzen i440fx 10.x models, with absent RDSEED failing closed. DP353 constructs canonical CPU/VMM backing before interrupts; DP354 retains Intel and AMD controls and DP355 independently observes canonical construction and timer return on Ryzen. Public pointers stay null and original AMD admission remains closed. DP356 screens 86 installed explicit host/model combinations: 78 complete at least once across 95 attempts, with ten width-only TSC rejections isolated. Older CPU and clock preview failures remain separate. DP311 remains the active scoped candidate; DP353 is an experimental reference, not a promoted kernel. No physical, SMP, hosted, public AMD refresh or applied mitigation qualification; all five P0 HOLDs remain open.

Reuse the existing bounded DP151 width-only retry in native Milan PM/TSC calibration without changing acceptance predicates. Preserve rejected samples and test actual retry and negative behavior; distinguish older CPU and clock preview failures. Public CPU/VMM lifecycle remains open. Historical regeneration remains 1,099 of 1,114, including 1,095 independent source-stage results. The technical review closure remains CP497.

[Previous cycle: DP317-DP336](../updates-1316-1335/README.md).
