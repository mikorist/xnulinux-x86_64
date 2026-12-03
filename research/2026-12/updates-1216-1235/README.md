# Research update: DP217 to DP236

December 3, 2026. Chronological evidence through CP1235.

**Research, not a release.** Monterey XNU 8020.140.41; isolated standalone x86_64 TCG UP observations. Intel owned Darwin PID 1 fixtures are not Apple launchd. No complete AMD boot, physical or hosted qualification.

## Why accounting matters

The original iterator reached exhaustion while retaining its +153 reported-versus-eligible residual. A later zone entropy rejection exposed a stale readiness contract. The reviewed diagnostic candidate restored the intended native capability contract without promoting ordinary admission. Subsequent observations carried original VM startup through the matched pmap_init return.

The allocator accounts for more than the requested extent. In DP236 the 4,374,528-byte PV extent consumes 1,068 pages, five additional table pages are recorded in their own VM objects, and 463 pages remain on the local free list. The global free decrease of 1,536 and wired increase of 1,073 reconcile exactly in that run. This is bounded accounting, not a full physical mapping audit.

## Chronology

### DP217: Native Milan original VM main-to-fragment transition and first complete fragment clump

**PASS SCOPED ORIGINAL FRAGMENT TRANSITION.** Original main-to-fragment transition and first complete fragment clump observed at 120,823 releases; all 32 active queues traversed at three boundaries, 96 inactive empty. Five hierarchy changes were A/D-only. Two static audit mistakes corrected before runtime; no exhaustion yet.

Primary evidence SHA256: `cae7c9d450ce34a2d10f1717d4239aa4179d8bbc4d371ccbff322374d32adc45`.

### DP218: Exact DP217 ordinary Intel controls and original iterator exhaustion review

**PASS SCOPED EXACT INTEL CONTROLS EXHAUSTION REVIEW.** Exact DP217 Intel-model CP627 and GNU GRUB owned PID 1 controls passed. Static exhaustion model predicts 121,033 releases, region index four, residual +153 and 154 unused descriptors. No Milan exhaustion observation yet.

Primary evidence SHA256: `08d354fd79c12aaff4ef1daeeb498ef23edd1d1f32525f42d8e5b8c18f5332e4`.

### DP219: Native Milan original iterator exhaustion and pmap_startup return to vm_page_bootstrap

**PASS SCOPED ORIGINAL ITERATOR EXHAUSTION PMAP RETURN.** Original iterator returns false at 121,033 releases and pmap_startup returns to its caller. All 32 queues traversed; 154 unused descriptors unchanged, not assumed zero. Residual +153 retained; seven A/D-only hierarchy changes. One object rebuilt for a bounded diagnostic, not an allocator repair.

Primary evidence SHA256: `1e791fe543eed8a7b6a86b673b79fab2f49c08e19f6f6d626893b05adec6f786`.

### DP220: Exact DP219 ordinary Intel controls pass; original VM wire accounting and caller boundary reviewed

**PASS SCOPED EXACT INTEL CONTROLS WIRE REVIEW.** Exact DP219 Intel-model controls passed; prior terminal receipts recovered, not rerun. Original caller accounting predicts 9,910 wired pages if low-free count is zero; Milan caller return not yet observed.

Primary evidence SHA256: `af2bd79057698e5d176152f9939860cb75019ca9cf5573d9082bec020d18a6a9`.

### DP221: Native Milan original vm_page_bootstrap return and measured wire accounting

**PASS SCOPED ORIGINAL VM BOOTSTRAP RETURN.** Original vm_page_bootstrap returns with 121,033 free and 9,910 wired/initial wired pages, low-free zero. Descriptor bytes match prior independently traversed capture. Incorrect initial offline comparison baseline corrected without rerun.

Primary evidence SHA256: `b9c12bf4045cbf27a7b6d450dbae41cf53dfd076aced41ab138f18c9c3554d91`.

### DP222: Native Milan enters linked zone_bootstrap; existing private entropy context rejects

**FAIL SCOPED ZONE ENTROPY CONTEXT REJECTED.** FAIL: original zone_bootstrap reaches private entropy-provider rejection. Report 649/0/0; no zone return. Actual panic retained, no protection change.

Primary evidence SHA256: `9604efce6bb275c02666050b6faff8a1f83770718b84b710725eb9057a3e05f6`.

### DP223: Native Milan first zone entropy provider rejects obsolete legacy readiness contract

**VERIFIED NATIVE LEGACY ENTROPY CONTRACT MISMATCH.** Targeted observation identifies obsolete legacy readiness requirement in the private provider, before fresh capability check or entropy instruction. Native diagnostic identity present, legacy identity absent. Earlier failure retained; no repair or runtime promotion.

Primary evidence SHA256: `8b36ca7e49f19a7c85e3581eb51a30185813280ca15a98ab5b0d82121b157b69`.

### DP224: Native zone entropy capability source candidate, guarded hardware provenance

**REVIEWED SOURCE ONLY NATIVE ZONE ENTROPY CAPABILITY CANDIDATE.** Source-only native entropy capability candidate reviewed: 28 synthetic predicate cases, original legacy body unchanged. No C execution, compile, link or fresh hardware measurement.

Primary evidence SHA256: `0cd6616bc422451bd33f8a318f46a56d89f07aa1827f78b6ceb928620cdbe4ee`.

### DP225: Native zone entropy candidate object525 compile, relink and diagnostic ISO

**VERIFIED SCOPED OBJECT525 COMPILE LINK ISO RUNTIME PENDING.** One object regenerated, relinked and diagnostic ISO verified (358/358 manifest files). Initial compile excluded for different header selection; corrected ordered dependencies and hashes. Runtime and changed-image Intel regression pending.

Primary evidence SHA256: `1da5ec96b9a66d6fc2b1fbce4be6aa7f38dd824b60ca61af19a936b2d33ccd48`.

### DP226: Native Milan fresh entropy capability and original zone bootstrap entropy loop complete

**PASS SCOPED NATIVE ZONE ENTROPY LOOP INTEL REGRESSION PENDING.** Exact changed diagnostic image completes original entropy loop, 649/649, with observed carry-success boundary and matched caller return. Entropy values not captured; no entropy-quality or full zone return claim. Initial shell quoting error corrected before launch; Intel regression pending.

Primary evidence SHA256: `8c08af8f853abe42159d09f397576b19ed619baa83b8797ccaffb15a2d93b84e`.

### DP227: Exact DP225 Intel CP627 and GRUB owned PID1 regressions pass

**PASS SCOPED EXACT CHANGED IMAGE INTEL CONTROLS.** Exact DP225 Intel-model CP627 and standard GNU GRUB owned PID 1 regressions pass. Final GRUB map-hole count 119 versus prior 118 remains unexplained, so no full equivalence claim. No physical or ordinary AMD qualification.

Primary evidence SHA256: `5d17f6999757ccec07b8a0dc041b4e9dc0a6ce48da76df581ef1c5ac7556184a`.

### DP228: Native Milan complete zone bootstrap caller return and VM object bootstrap entry

**PASS SCOPED NATIVE ZONE BOOTSTRAP RETURN VM OBJECT ENTRY.** Original zone_bootstrap completes and enters vm_object_bootstrap, with both callout identities verified and sampled VM/protection/entropy state preserved. No complete VM object return yet.

Primary evidence SHA256: `0a4face2cebe96d5f3f9df3bc268c1a07c7dbd7d7a22797b233fb78aaf1d98e1`.

### DP229: Native Milan VM object and retire complete returns, VM map init entry

**PASS SCOPED NATIVE VM OBJECT RETIRE RETURN MAP ENTRY.** Original VM object and retire routines return, then vm_map_init entry. Object zone and queues verified; linked x86 retire routine is a no-op in this case.

Primary evidence SHA256: `d0e10092585cc4fef0e0ee92f26277640554da8b0223b7539410340ac12d9edc`.

### DP230: Native Milan VM map initialization returns and kmem_init entry

**PASS SCOPED NATIVE VM MAP RETURN KMEM ENTRY.** Original vm_map_init returns, kmem_init entry reached. Four zones checked; seven-page accounting transfer changes stolen/initial wire but not current wire or free.

Primary evidence SHA256: `7a217248ef0ed0dfa30ed9018ee55e7957f54ccde1503328e8776b0f6811f31d`.

### DP231: Native Milan original kmem_init return and initial kernel map reservation

**PASS SCOPED NATIVE KMEM RETURN.** Original kmem_init returns with one fixed null-object VM_PROT_NONE virtual reservation (2,192,019,456 bytes), reciprocal map links and original limits. No later KMEM group completion yet.

Primary evidence SHA256: `aa7feb6f899023c81c1a6c52a23d979a67b7817206923b13599462c0634f681c`.

### DP232: Native Milan KMEM rank FIRST compressor and zone sizing complete returns

**PASS SCOPED NATIVE KMEM RANK FIRST RETURNS.** Original two rank FIRST callbacks return with source-derived compressor and zone sizing; no new physical allocation. Cross-boot entry pointer assumption corrected by semantic comparison; phase publication not yet reached.

Primary evidence SHA256: `f3698d063d394536fa9bd977f081ee50f2a83eb6404add1bcefebfa196550c38`.

### DP233: Native Milan KMEM rank SECOND complete registration returns

**PASS SCOPED NATIVE KMEM RANK SECOND RETURNS.** All 13 rank SECOND registration returns observed, 12 nonzero claims. Initial mbuf initialization assumption corrected from original source and observation. No rank THIRD or VA placement claim.

Primary evidence SHA256: `94daac26bfed6f048a722ad8d16bbad74ba798ad58b38344c8473f5d3eed1764`.

### DP234: Native Milan KMEM rank THIRD claim ownership and virtual reservation return

**PASS SCOPED NATIVE KMEM RANK THIRD RETURN.** Rank THIRD returns with 12 backed reservations and three no-entry ranges, 15 unique owners. Two incomplete observations retained; corrected original kernel-object encoding and no-entry checks pass 23 synthetic cases. Individual fields checked live but not persisted for independent replay.

Primary evidence SHA256: `2a6bb7811e94a8dc989fceeacbfab1852b63b81b7e9b031e71decb7dd7c96369`.

### DP235: Native Milan KMEM dispatcher completion and original pmap_init entry

**PASS SCOPED KMEM DISPATCH COMPLETION PMAP ENTRY.** Original KMEM dispatcher returns, advances cursor to next ZALLOC row and publishes phase 6; matched pmap_init entry reached. Map and claims unchanged from rank THIRD return; pmap body not yet executed.

Primary evidence SHA256: `d74bb9d92b8cf25b4dad23c485d72bed58f86ba1b4c50aa2253800442c7ce975`.

### DP236: Native Milan original pmap_init return with reconciled PV and zone accounting

**PASS SCOPED ORIGINAL PMAP INIT RETURN.** Original pmap_init returns to matched caller, four zones verified, sampled protections and original claims preserved. Earlier incorrect exact-wire-equality assertion retained. PV extent 1,068 pages plus five page-table pages and 463 local free pages reconcile 1,536 global free-page decrease. Full PV fixup traversal and physical aliases not audited; no ordinary AMD admission or physical/hosted qualification.

Primary evidence SHA256: `6022ea1428c5df8620f6530d293b6c82b929a7a7756595829bd4c987bba01969`.

## Remaining scope

Review the original vm_fault_init continuation and throttle/compressor dependencies, then observe its bounded return or an earlier blocker. Preserve original VM ownership, protection and entropy contracts; ordinary AMD admission and physical/hosted qualification remain HOLD.

The source/license, clean kernel, hosted Monterey and technical review backlog gates remain open. The historical object regeneration count remains 1,099/1,114 with 15 retained and 1,095 independently source-staged. All 20 primary manifest hashes were rechecked for this chronological report; this is not a full independent replay or completed individual-record ledger. No raw logs, binary artifacts or private source are included.
