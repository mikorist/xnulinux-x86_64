# Research update: DP297 to DP316

December 4, 2026. Chronological evidence through CP1315. Monterey XNU 8020.140.41. Research, not a release.

## The interrupt finally came back

In the previous cycle we had a timer that expired and an interrupt that waited. We could see the request in IRR. The kernel could not yet accept it. This time the kernel returned from IOKit and EARLY_BOOT and reached its own interrupt-enable call. Vector 221 moved into ISR. The timer callback returned, EOI cleared ISR, and the interrupted code resumed with IF set. We did not tell the processor when to deliver the interrupt.

There was another problem waiting on the other side. The same kernel completed commpage initialization on the Intel model. On Milan, two kernel threads entered the CPU discovery routine against the same unpublished storage. One processor is quite enough for this kind of trouble. The first thread returned from discovery; another entered it, and the backing record was zero when the first reached the admission panic. A separate private record now validates before interrupt enable. That is evidence for a possible ownership boundary, not permission to publish the record.

## Chronology

### DP297: Persistent private CPU record survives original FPU transition and matches later discovery

**REFERENCE OBSERVATION.** A persistent private CPU record survived the original FPU transition. OSXSAVE and the enabled XSAVE size changed from 576 to 832 bytes. Its internal pointer remained valid; the normalized record matched later discovery. No public refresh occurred.

Primary evidence SHA256: `bb741d6ea35abec611225b2d5f1e0c5f0e20e950eb164bab9e24081e4f39946f`.

### DP298: Original KDP machine initialization returns after scoped ApplePV capability discovery; core allocator reaches public admission

**REFERENCE WITH BLOCKER.** The original ApplePV detector found no debug capability in the actual TCG configuration. KDP machine initialization returned; core lock-group allocation reached the original public CPU rejection.

Primary evidence SHA256: `4e3d8739424154d6aa352c8d099464f71780140f1d2ff286fbd3dd2cf5105928`.

### DP299: Scoped KDP core lock group allocation returns with actual RDRAND and explicit owner release

**REFERENCE OBSERVATION.** A one-shot owner-bound entropy scope let the original KDP lock-group allocation return using the actual RDRAND capability. The scope closed; the original allocator fallback was retained. A recipe error before compilation was corrected.

Primary evidence SHA256: `d9b7eaeb0650d9b357e3f492230c429d101a23c69416d82f910c814b693f3d19`.

### DP300: Original KDP core and KDP init return after closed scoped allocator capability

**OBSERVED RETURN.** The same reference image returned from disk mutex allocation, KDP core and full KDP initialization with the temporary scope closed.

Primary evidence SHA256: `43cb1ae61644a4de8acab633b9605f6d2628476c4b2dc009db0fe4cd915a3eac`.

### DP301: Scoped native KDP initialization integrated with exact-image Intel and legacy regressions and lifecycle rejection controls

**PASS SCOPED.** DP301 integrated the KDP result with exact-image Intel PID 1 and legacy controls and separate lifecycle rejection fixtures. No public AMD CPU record was published.

Primary evidence SHA256: `8edaa3854cf5b09787743b3c5bc09bd989458c4951e9c4c7a607830419bbc46c`.

### DP302: Exact DP301 reaches earlier mapping stack guard allocation admission rejection in independent native boot

**OBSERVED BLOCKER.** An independent exact DP301 boot stopped earlier in mapping_adjust, on a guard-page allocation reaching public CPU initialization. The outcome was not an observed RDRAND fault. The earlier KDP return remains valid in its observed scope.

Primary evidence SHA256: `d29c87517661712272b3a96712711e808e2cc0f324dfbde8bd39e8b7773555a0`.

### DP303: Natural bootstrap thread ownership spans allocator demands and retires before SYSCTL; KDP KPC HV return

**REFERENCE OBSERVATION.** Ownership was attached to the actual new bootstrap thread, not to ApplePV availability. KDP, KPC and HV initialization returned; the context retired before SYSCTL.

Primary evidence SHA256: `c8a491d00825aa236c84c8e6122da1585e1a1960393e0600ee7081febd339e29`.

### DP304: New bootstrap owner serves natural phase12 allocation and exact Intel/AMD controls

**REFERENCE WITH CONTROLS.** DP304 reached real THREAD_CALL allocation demand before phase 13; mapping, KDP, KPC and HV returned. An initial build-recipe error was corrected before compilation. Five exact-image controls completed. The particular earlier DP302 guard stack was not separately isolated; lifecycle negatives remained pending.

Primary evidence SHA256: `d8c4665fd23f2d0deb0ee7cf2fe6889e53c8d0dbd79a27c1ef9b51d6dbd5b000`.

### DP305: Bootstrap allocator ownership integrated with lifecycle rejection and retirement fallback

**PASS SCOPED.** DP305 adopted the unchanged DP304 image. Separate duplicate-handoff and retired-query fixtures behaved as intended. GCC and Clang UBSan each passed 12 synthetic owner-contract cases; the wrong-owner kernel case was not directly exercised.

Primary evidence SHA256: `18f78ba6374e294b18ae8f66a224ad15f75aa93d053be15c77a962d9b455ab9c`.

### DP306: Original SYSCTL startup returns on adopted image after private bootstrap owner retirement

**OBSERVED RETURN.** Original SYSCTL startup returned in phase 14 after retirement. The private query counter stayed fixed and both public pointers stayed null.

Primary evidence SHA256: `2032c9912dc3b5ef4f21f58636f1f1365070a71c8f4ff4b6daff5a21b247b52e`.

### DP307: PRNG bootstrap, crypto POST and wrapper KAT, pthread registration return after SYSCTL

**OBSERVED RETURN.** Project PRNG and crypto bootstrap returned; POST returned its expected 1,558 count, wrapper KAT returned six, and pthread registration returned success. This is not cryptographic certification or Apple corecrypto qualification.

Primary evidence SHA256: `40da44f2c09be6b8c3200b856ca1d0653f4883accdd2556d772ea8346140721e`.

### DP308: Natural IOKit console allocation reaches original public CPU admission after private owner retirement

**OBSERVED BLOCKER.** IOKit console allocation reached the original public CPU admission rejection after retirement. Extending a startup phase or reopening a retired owner would not resolve the underlying capability dependency.

Primary evidence SHA256: `d08ebb31fbe29aedced069b6c1f4ad359fffa306893a4ef7c81283bdc3e4e3ae`.

### DP309: Independent live allocator capability permits IOKit and natural LAPIC timer handler entry

**REFERENCE OBSERVATION.** A separate allocator-only live RDRAND query on the validated UP context allowed IOKit and EARLY_BOOT to return. The original interrupt-enable path accepted pending LAPIC vector 221. RDRAND carry was set. The observation stopped at rtclock_intr entry.

Primary evidence SHA256: `1a4203538e645dcc26a3c3a2100db191d051aa8d97f665faeea278f883d44516`.

### DP310: Natural LAPIC timer callback returns, EOI clears ISR and bootstrap resumes with IF enabled

**OBSERVED COMPLETE SINGLE CYCLE.** On the same reference image the original timer callback returned, EOI cleared ISR, and execution resumed at the saved interrupted RIP with IF restored. Two earlier observer errors are retained; the corrected observer followed the nested callback correctly. No IRQ, IF or EOI was injected. This is one natural cycle on one development host, not repeated or dual-host timer qualification.

Primary evidence SHA256: `9c58c551a76b983d93d3346e5918398cee6ae35e20f2a74fa7a8f161acada5c3`.

### DP311: Live allocator capability scoped integration with exact-image regressions and negative fallback controls

**PASS SCOPED.** DP311 adopted the exact DP309 image after four Intel/AMD/legacy controls and separate NULL-output and IF-enabled fallback tests. GCC and Clang each passed 17 synthetic helper cases. Six linked CPUID instructions per successful query imply 6,438 and 7,842 instructions in two observed boots; latency was not measured. IF clear is not a general lifetime boundary.

Primary evidence SHA256: `c1b0f41a02f565367d1fcc30477a8d5adb8e5b79991d4147bcadac63abd6eeb0`.

### DP312: Same-image Broadwell commpage completion contrasted with Milan post-IRQ allocator admission rejection

**OBSERVED COMPARISON.** The identical kernel and GRUB image returned from Intel commpage data and text initialization. Milan returned from screen initialization but reached public CPU admission through VM map allocation and a later mapping_replenish stack. CP602 commpage object identity was preserved. No AMD alias fault or commpage completion was observed.

Primary evidence SHA256: `276a266236b4a6fb2ef00d78e704bd5c5179ababab7f25b05a0e688031f641df`.

### DP313: Same-image early clock comparison and AMD primary documentation establish Intel publication before TSC

**OBSERVED COMPARISON.** Both models returned from early TSC setup with measured conversion factors. Intel already had a public CPU record before tsc_init; AMD did not. Six other clock globals, including the historical loader timestamp, were zero at the sampled returns. AMD APM and Milan PPR distinguish feature enumeration, enabled state and guest TSC scaling; physical PPR values do not substitute for guest observations.

Primary evidence SHA256: `8c0adfe59e4428b22aac6f102c86ad372b2ea60009550aa17f66147632cd7028`.

### DP314: First Intel CPU construction and publication observed in original early entropy caller

**OBSERVED FIRST PUBLICATION.** The actual Intel first publisher was cpuid_leaf7_features, called by bootseed_init from early_random. The backing record was populated before the pointer store, with IF clear and all nine sampled clock globals zero.

Primary evidence SHA256: `e4f11748c01700b4ea613009f1dfa0bb90c7c0b231ead396a14fd348b4361517`.

### DP315: Two kernel threads interleave unpublished CPU discovery and shared backing record resets on UP

**OBSERVED INTERLEAVING.** Two distinct kernel threads on one CPU entered discovery against the same unpublished backing record. The first returned with a populated record, the second entered discovery, and the first later reached the original clock-preview panic with the record zero again. The linked constructor calls bzero; the exact clearing instruction was not directly observed. An initial observer rearm mistake was retained and corrected. No successful public publication or exploitation was observed.

Primary evidence SHA256: `d67ada3a041e30001899d7bcab922d149d754a57ea53fb485149813a4d716c88`.

### DP316: Final private CPU metadata validates on bound bootstrap thread before original interrupt enable

**REFERENCE OBSERVATION.** DP316 constructed a persistent private post-FPU record on the bound bootstrap thread before original interrupt enable. XCR0 was seven, active XSAVE size 832, and the record matched DP297 and DP315 after pointer normalization. Public CPU/VMM pointers and all 512 public backing bytes stayed zero. The new reference stopped at enable entry, not timer return. ABI, refresh, VMM, admission and regression qualification remain open.

Primary evidence SHA256: `5a39d437d48a542a6a13a9c97b64f0a73fe32e2ee83989778ce468d670fb1d14`.

## Remaining scope

The original AMD admission rejection remains. The timer HOLD requires both development hosts; a single cycle does not qualify recurring delivery, latency or jitter. No physical AMD, SMP, full hosted runtime, clean-source or distribution qualification follows. The next work is validating actual consumer ABI, mitigations, refresh, VMM and clock readiness before any public CPU publication. Historical regeneration remains 1,099 of 1,114 inputs, including 1,095 independent source-stage results. All five P0 HOLDs and the technical review closure at CP497 are unchanged.

[Previous cycle: DP277-DP296](../updates-1276-1295/README.md).
