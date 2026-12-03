# Research update: DP237 to DP256

December 3, 2026. Chronological evidence through CP1255.

**Research, not a release.** Monterey XNU 8020.140.41, unchanged DP225 diagnostic image, isolated Milan EFI64 TCG UP. Not ordinary AMD boot, physical hardware or hosted qualification.

## When the test is wrong

The global caching flag was still -1 when a magazine changed. The initial observer assumed the flag made every cache immutable. The free path told a different story. The original VM map simplification routine released an entry into a local cache. The linked store, counter, owner and backing bitmap established why it changed. A later observation followed the same object through the pop and reuse. The observer now predicts the legal changes and still compares all other bytes. A passing run without a free is not evidence that frees cannot occur.

The same principle applies to memory accounting: compare the same run, use the appropriate zone range, distinguish reserved virtual space from wired pages, and retain the failed assumptions.

## Chronology

### DP237: Native Milan original vm_fault_init return and compressor configuration

**PASS SCOPED ORIGINAL VM FAULT INIT RETURN.** Original vm_fault_init returned. Throttle threshold 187,720,960 bytes (35 percent of 536,345,600); compressor mode 4 and configuration verified. Cross-boot equality failed; current run reconciled 1,068 PV pages, four table pages and 464 local free pages. No actual compression or swap workload.

Primary evidence SHA256: `b372641dc99ea4f60117d784eca063c9cdfeaaee91642e3ff1bb5b3ea81f5e99`.

### DP238: Native Milan original ZALLOC rank FIRST zone_init return with relocated VM maps and statistics

**PASS SCOPED ZALLOC FIRST ZONE INIT RETURN.** Original zone_init returned. Eight submaps span 128 GiB of VA; eleven relocated map owners, 38 entries and ten holes checked. Permanent zones and copied statistics verified. Earlier KC_NO_ENTRY and cross-boot equality failures retained. No full RB or alias audit.

Primary evidence SHA256: `4572e508842731d911d2c10dc7682c3f5e8756434232a8098f0a0d00dd484b31`.

### DP239: Native Milan original ZALLOC rank SECOND group matched returns

**PASS SCOPED ZALLOC RANK SECOND GROUP RETURN.** Three rank SECOND callbacks returned in observed order. VM page zone, leak thresholds and 128-byte callout verified; no additional physical pages. Leak tracking itself not exercised.

Primary evidence SHA256: `480426250b4ac5aba979a7a3bdfc05fa5ee746ca51fe87b9c5b29cf5191b5a73`.

### DP240: Native Milan original ZALLOC rank THIRD kalloc_init return with verified heap classes

**PASS SCOPED ZALLOC RANK THIRD KALLOC RETURN.** Default 27 and data 20 size classes, 256 DLUT entries and fallback indices checked. 47 distinct statistics slots consumed 1,128 bytes; no additional physical pages. Initial fixed submap assumption corrected to compare the actual randomized slot.

Primary evidence SHA256: `bf313634e05b23a89d65fd9657b86d789b26cb122a2eacc1da4e525e51ab154f`.

### DP241: Native Milan typed-view scratch accounting and fixed standalone predicate acceptance

**PASS SCOPED TYPED FIXED PREDICATE COPY ENTRY.** 256 KiB scratch allocation, standalone predicate true and fixed copy entry. Exact 87,936 linked bytes, 1,374 records; 64 data and two table pages reconciled. Earlier parent-map assertion failed; invalid observer timing excluded. Copy not yet executed.

Primary evidence SHA256: `abea1dfc6baaf845721b4d17e086bdf8d1cf44ca50849ed9a84151ab0d6ab9c2`.

### DP242: Native Milan original fixed typed-view copy and matched parser return

**PASS SCOPED TYPED FIXED PARSE RETURN.** All 1,374 fixed records processed, 272 data redirects, 1,102 eligible pointers, five private statistics records. Exact linked traversal and record mutations checked. No sorting or assignment claim yet.

Primary evidence SHA256: `a69af15b9b488eb6611a2efb680b680fc8b9f44825726871a295c4985d6e8c60`.

### DP243: Native Milan fixed typed-view sorting and original iterator return

**PASS SCOPED TYPED FIXED ITERATOR RETURN.** Exact 1,102-pointer permutation, 259 groups in 22 classes and all iterator skip entries verified. Modeled 200-zone policy budget; actual policy execution pending.

Primary evidence SHA256: `3a26e3f009199af42baab340fe256b16c72db348a12133a351729ffb77030819`.

### DP244: Native Milan fixed typed policy return and first size-class assignment

**PASS SCOPED TYPED FIXED POLICY RETURN FIRST CLASS ASSIGNMENT OBSERVED.** Actual policy matches all 27 modeled outputs, budget 200, waste zero. First 16-byte class: two zones, three groups, 84 records. First-class graph and backing details still open at this point.

Primary evidence SHA256: `06334fa4beed0fa2345cbb91f5201f57bc8f956a431d1dec630ef984e748ed0d`.

### DP245: Native Milan complete fixed typed-zone initialization return

**PASS SCOPED TYPED FIXED INIT RETURN.** All 22 class permutations, 200 new zones, 259 groups and 1,102 assignments verified; 272 data redirects retained. Earlier observer PC ambiguity resolved. Names and statistics accounted for, first-class graph reconciled.

Primary evidence SHA256: `45d42a5188e7adbde013197ff41889968ab819ca715371126e629601173cf288`.

### DP246: Native Milan variable typed heap creation and original parser entry

**PASS SCOPED TYPED VAR HEAPS PARSE ENTRY.** Fixed assignments retained, scratch zeroed. Three variable heaps, 60 zones and 20 sizes per heap, total 341 slots. Names and statistics accounted for; variable parser entry reached, not completed.

Primary evidence SHA256: `45153672915751eda790624e224a04cb0f4cf79dc0b4e71afadf2d914bf30c27`.

### DP247: Native Milan grouped variable typed parsing and assignment return

**PASS SCOPED TYPED VAR INIT RETURN.** All 368 variable records processed, 17 data redirects, 244 pointer redirects and 107 flexible records; 351 hash results and 25 sort groups checked. One private flexible statistics record was observed after correcting an erroneous zero-private-stat assumption. Fixed assignments retained. No scratch release yet.

Primary evidence SHA256: `2ea3cd22c607857575a1586b2358e1fb673c5b9dfdf2d17ffdaa21fa31a15fd7`.

### DP248: Native Milan complete typed allocator return and remaining ZALLOC inventory

**PASS SCOPED TYPED INIT RETURN ZALLOC GROUP INVENTORY.** Matched typed allocator return; 256 KiB scratch released, all 64 sampled page starts inaccessible. Live remaining 200 rows match linked permutation: 153 MIDDLE, 47 LAST. No full physical alias audit.

Primary evidence SHA256: `d7a0d12c729a11cad646153299bc3bd1562001376b89941c45308602b9c9f234`.

### DP249: Native Milan grouped ZALLOC MIDDLE pre-cache initialization

**PASS SCOPED ZALLOC MIDDLE PRECACHE GROUP.** First 110 MIDDLE callbacks returned, 109 ordinary specs and thread zone. Exact sizes, identities, stats and security checked, 436 slots. Early cache stride corrected from 128 to 48 bytes; no cache bootstrap execution yet.

Primary evidence SHA256: `bf4f7e03e636131c1c3d9f68345783cf38ef330f274818b6341ceacf309d8f52`.

### DP250: Native Milan ZALLOC cache bootstrap and magazine ownership

**PASS SCOPED ZALLOC CACHE BOOTSTRAP RETURN.** 43 permanent 48-byte caches and 86 distinct 80-byte magazines verified. Magazine zone 436, 102 available elements, 16 free. Three additional kernel-object pages reconciled. No cache workload qualification.

Primary evidence SHA256: `2161ce91c4c968f905f5018973ede6f2922d381b4d6c65a5901b6f73137569c7`.

### DP251: Native Milan grouped ZALLOC MIDDLE completion

**PASS SCOPED ZALLOC MIDDLE COMPLETE.** All 153 MIDDLE callbacks returned, including fault recorder and compressor slots. 479 slots; prior typed assignments and cache bytes preserved. Initial observer process-handle collision prevented result persistence; corrected rerun retained.

Primary evidence SHA256: `8960ef02ffd4b78dd7a020a7e31fca023b801ae216ddff71cf6d08ee309b5ee6`.

### DP252: Native Milan grouped ZALLOC LAST tag heap view and paging initialization

**PASS SCOPED ZALLOC LAST FIRST GROUP.** First 32 LAST callbacks returned: 25 tags, three heaps, three views and paging. 256 KiB VA-only reservation and 64 inaccessible page starts. Initial bool-array size error corrected. Cache bytes unchanged in this run; no general immutability claim.

Primary evidence SHA256: `93e051f57eda11d2edcc758c7e0df8b47d527348d55bdac1b8db0f7634a3687f`.

### DP253: Native Milan ZALLOC dispatcher completion with verified magazine lifecycle

**PASS SCOPED ZALLOC DISPATCHER RETURN.** All 47 LAST callbacks and matched ZALLOC dispatcher return. A reproduced mismatch traced to original VM map simplification freeing an 80-byte entry into a magazine; later same object popped and reused. Local cached elements remain allocated in backing bitmap. Exact legal stores modeled, other bytes checked; prior swap-intermediate and SMR initializer assumptions corrected. Backtrace, early SMR migration and devzerobuf verified. No global alias audit.

Primary evidence SHA256: `fe2e6f87114cf2fc45b8210d2491c01bca4f964b218ed62e1524c901d0b1a3d9`.

### DP254: Native Milan post-ZALLOC VM bootstrap and complete PERCPU initialization

**PASS SCOPED VM MEM BOOTSTRAP PERCPU COMPLETE.** Delayed-work zone 479: 520-byte elements, 39 free, five pages. Original VM bootstrap and ATM return. All 48 PERCPU callbacks; 46 counters migrated (368 bytes), nine nonzero values retained; hazard count eight. No additional physical pages during PERCPU. Stop before LOCKS.

Primary evidence SHA256: `ed4bff4ae8960ba9e396160e5982cf034e954211964f167fb26c91a776ff2c54`.

### DP255: Native Milan static LOCKS mutex initialization and group accounting

**PASS SCOPED STATIC MUTEX INITIALIZERS.** 160 static mutex initializers including one range wrapper; 122 groups, 260-member queue preserved, exact +160 mutex count. No allocation or physical delta during group. No contention or SMP test. Last credential callback pending.

Primary evidence SHA256: `a54530da71db1c26f45374108ef11595a3f48cab5103b180cbb098918508b795`.

### DP256: Native Milan credential ownership, RO page permissions and LOCKS/CODESIGNING completion

**PASS SCOPED LOCKS CREDENTIAL CS INIT.** Original credential initialization: 144-byte credential, 64-byte MAC label and 32-byte writable sidecar, exact ownership and allocated bitmap bits, Jenkins bucket 46. Four-level page-table walk confirms supervisor RO/NX credential and label, RW/NX sidecar. Four kernel-object pages accounted for in aggregate; one page not individually attributed. Earlier incorrect VM-submap bounds failure retained. All 161 LOCKS and one CODESIGNING callback returned; code-signing defaults unchanged, not a signature validation workload. Stop at OSLOG dispatch.

Primary evidence SHA256: `b6dd7aeb797c9f3b4c86aaa1ff884f43b6d0378b28d0474bd5ea52100c8a3afd`.

## Remaining scope

Review the four original OSLOG callbacks and their allocation, mapping, queue and firehose contracts. Preserve credential, code-signing configuration, lock, counter, cache, typed allocator and protection evidence; ordinary AMD admission and physical/hosted qualification remain HOLD.

Historical reproduction: 1,099/1,114 regenerated inputs, 15 retained, 1,095 independently source-staged. No new kernel object or guest writes in this cycle. The diagnostic image includes earlier adaptations; original callback observations do not imply an unmodified upstream kernel. NX, SMEP and SMAP remained active at the final sampled boundary. Full bitmap, RB-tree and physical alias audits, allocator workloads and SMP remain open. The exact DP225 Intel controls remain the recorded regression baseline; no fresh Intel boot was run in this cycle. Observation durations are not native boot benchmarks. All 20 primary manifest hashes were rechecked; not independent technical closure, a full replay, or completed individual-record ledger. Raw private evidence, binary artifacts and uncleared source are not included.
