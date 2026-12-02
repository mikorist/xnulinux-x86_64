# Research update: DP197 to DP216

December 2, 2026. Chronological evidence through CP1215.

**Research, not a release.** Isolated standalone x86_64 TCG UP guests, Monterey XNU 8020.140.41. The owned Darwin PID 1 fixture is not Apple launchd. No complete AMD boot, physical or hosted qualification.

## Native VM startup

The allocator is not just a counter. Original VM bookkeeping, page-table ownership and queue links have to agree before later bootstrap can be trusted. DP215 observed 115,031 releases; the remaining fragment and final iterator return are still questions for the Milan diagnostic. The +153 discrepancy is the original accounting formula, not a newly introduced repair.

## Genuine GRUB boot evidence

![DP216: Intel-model XNU console showing VM bootstrap, HFS root and owned PID 1 PASS](../../../docs/evidence/screenshots/dp216-grub-pid1.png)

**DP216, DP215 kernel:** standard GNU GRUB, Broadwell-v2 TCG UP, 512 MiB. VGA capture at host 102.278 s shows 121,033 free and 9,910 wired pages, zero delayed pages, SMEP/SMAP, HFS root and `XNUL_PID1_624_PASS`. Final capture at 123.222 s has identical bytes. CP627 observed the marker at host 92.08 s. These are observation times, not native boot times or a loader-speed comparison.

Original PNG SHA256: `3f950a323078d01b7887949c6595385ff23ba40aa12a64555cedc8951a8befd7`. Original PPM SHA256: `765833d2b6485b80afc7111f44285b808ad7aa03c3ec275087f18b3d1efb1460`.

## Chronology

### DP197: Exact VM resident source reproduction and bounded pre-PMAP_STEAL candidate ISO

**BUILT SCOPED NATIVE VM PAGE PRE STEAL RUNTIME PENDING.** Exact source reproduction and diagnostic candidate build; no runtime yet. Reproduced the historical VM resident object byte-for-byte using 381 ordered dependencies; two objects changed for the diagnostic image.

Primary evidence SHA256: `f69a1ffcc929b641c7d169d7e6460db933e6c62e885ecd64f1ccfce16433321b`.

### DP198: Exact DP197 native Milan initial VM page bookkeeping before PMAP_STEAL

**PASS SCOPED MILAN NATIVE VM PAGE PRE STEAL.** Original pre-PMAP_STEAL bookkeeping observed: three mutex initializations, 146 packed queue heads, 32 colors, clump size four and 33 static allocation sites plus ANY255. Initial observer used the wrong packed-pointer base; corrected observation reused the exact image.

Primary evidence SHA256: `da5a675eb1cf7202362ef445b76cb6d44869e0628c94a010782583ce269325e5`.

### DP199: Exact DP197 ordinary Intel controls and original PMAP_STEAL callback review

**PASS SCOPED EXACT DP197 INTEL CONTROLS STATIC PHASE5 REVIEW.** Exact DP197 Intel CP627 and GRUB owned PID 1 controls passed. Static review identified three phase-five callbacks; no Milan phase-five return observed yet.

Primary evidence SHA256: `e9a9be8255a8258b884fad8ea286831bbf002595c969acfbbede2eacb7615b8c`.

### DP200: Native Milan original PMAP_STEAL phase returns without new physical allocation

**PASS SCOPED MILAN NATIVE PMAP STEAL PHASE5 RETURN.** Original Milan phase-five callbacks returned in observed order; 28 KiB used from the existing 64 KiB static pool, with no new physical allocation.

Primary evidence SHA256: `8d1e19695373d3f9dcd0c34b034b70b96c2fa0238891f76bc635d6fcdc06a163`.

### DP201: Exact DP200 ordinary Intel controls pass; native physical allocation prerequisites mapped

**PASS SCOPED EXACT DP200 INTEL CONTROLS STATIC ALLOCATION REVIEW.** Exact DP200 Intel controls passed. Static review predicted 128 bucket pages and 16 lock pages; actual allocation and backing were not yet observed.

Primary evidence SHA256: `d612255a6b730f29e11a425888becac3ab0a228e777d17c4b867997f710a0bdd`.

### DP202: Native Milan preallocation ownership snapshot and original available-count discrepancy

**PASS SCOPED NATIVE PREALLOCATION SNAPSHOT WITH ACCOUNTING DISCREPANCY.** Live preallocation snapshot: 122,988 reported versus 122,835 eligible pages. Original count formula charges 155 already occupied low pages and omits one page for each of two inclusive active regions. The split occupied range is not charged. No exhaustion safety claim.

Primary evidence SHA256: `fdf4a2bda52da7d03fde6faab112844f65dfd6f019c9fb5862c8bd8b77a2a2f8`.

### DP203: Native Milan first original VM hash bucket physical allocation returns with exact mapping accounting

**PASS SCOPED NATIVE FIRST BUCKET ALLOCATION.** Original bucket allocation returned with 128 distinct data PFNs; 482 page-table PFNs recorded for deferred release, not immediately freed. First observer rearmed incorrectly; corrected observation used the same image.

Primary evidence SHA256: `e95920415ba11c8ff2bca8e3dd285ab449dc85a04197a48be07d523a9af03e58`.

### DP204: Exact DP203 ordinary Intel controls pass; original bucket lock initialization reviewed

**PASS SCOPED EXACT DP203 INTEL CONTROLS STATIC BUCKET LOCK REVIEW.** Exact DP203 Intel controls reconciled from existing logs, no rerun. Outer MCP runner receipts could not be independently recovered. Static bucket lock review only.

Primary evidence SHA256: `6cc4fca891e7245b701538928c145ae2c35185ab4ae1714af09da415dd3eb2af`.

### DP205: Native Milan original VM bucket lock allocation and initialization returns

**PASS SCOPED NATIVE BUCKET LOCK INIT RETURN.** Original bucket and lock allocation returned; 131,072 packed NULL bucket words and 8,192 unlocked spin words verified; 144 stolen/wired pages. Not a contended or SMP lock test.

Primary evidence SHA256: `31b8180cb41065bedb4902e7f7c56359e7e69d381149bc92e05d857a81f1b718`.

### DP206: Exact DP205 Intel controls and original VM tag and page-array review

**PASS SCOPED EXACT DP205 INTEL CONTROLS STATIC TAG PMAP REVIEW.** Exact DP205 Intel controls passed. Initial static segment assertion included empty segments; corrected before copy. Static tag and descriptor sizing review.

Primary evidence SHA256: `621fbf6d4d3fb69ae1c712307386b2571603dba36793eb5d1356c0841f6d96ff`.

### DP207: Native Milan original VM tag initialization before pmap_startup

**PASS SCOPED ORIGINAL VM TAG INIT RETURN.** Original tag initialization observed: 222 free-tag bits set; bucket and lock state and captured page tables unchanged. No tag reuse test.

Primary evidence SHA256: `5762333ced7736a185d8369ea70b3225154afa172324fde4576441ad06d4d2b1`.

### DP208: Exact DP207 Intel controls and conditional native VM page-array allocation model

**PASS SCOPED EXACT DP207 INTEL CONTROLS STATIC PAGE ARRAY MODEL.** Exact DP207 Intel controls passed. Conditional model predicted 121,187 descriptors of 56 bytes, three 2 MiB extents, 121 tail data pages and one page-table page.

Primary evidence SHA256: `91f7cff3209902dbbace9333ed1d5d674e9e4177f7764058bfdfc56880fff823`.

### DP209: Native Milan original VM page-array allocation and high-page accounting

**PASS SCOPED ORIGINAL VM PAGE ARRAY ALLOCATION.** Original page-array allocation observed, matching the predicted extents and tail mapping; 1,658 pages consumed, 1,801 stolen/wired total. Reused prepared image after power interruption; initial compile warning retained and corrected. Reported 121,186 versus eligible 121,033.

Primary evidence SHA256: `cc3e6f2b06497fb17b88ca626a55c451f8f4d955a423ef7c3b866cb766155491`.

### DP210: Exact DP209 Intel controls and original VM frame initialization review

**PASS SCOPED EXACT DP209 INTEL CONTROLS STATIC FRAME REVIEW.** Exact DP209 Intel controls passed. Source and linked review predicted three increasing PFN ranges, 154 unused descriptors, and residual 153 on complete iteration; no frame release observed on Milan yet.

Primary evidence SHA256: `ad62d42b775bae1f78c3236ff89140afd664c4a4b759d241320af21d9cc10765`.

### DP211: Native Milan original first VM frame initialization and startup release

**PASS SCOPED ORIGINAL FIRST FRAME RELEASE.** Original first frame PFN 8201 initialized and released, packed links verified; next descriptor untouched. Initial warning and incorrect observer rearm retained and corrected; exact runtime image reused.

Primary evidence SHA256: `2b3f58018490c18a44ec1425f2c6a91d0fd1904de9d6fd89e5c601e5c695f6a3`.

### DP212: Exact DP211 Intel controls and original VM clump promotion model

**PASS SCOPED EXACT DP211 INTEL CONTROLS STATIC CLUMP REVIEW.** Exact DP211 Intel controls passed. Conditional clump model predicted promotion at PFN 8331 and later region/fragment boundaries; no promotion runtime yet.

Primary evidence SHA256: `5effd406a9499034deb28340b2be47ec69c3b7f52766158b1bfcd5186bb32789`.

### DP213: Native Milan first 131 original frame releases and clump promotion

**PASS SCOPED ORIGINAL CLUMP PROMOTION.** First 131 original Milan releases observed; actual threshold four and full queue traversal at selected boundaries confirmed promotion. First observer used stale allocation-register assertion; corrected observation reused exact image.

Primary evidence SHA256: `4d8478648d7dece03727218deab00b6bd5fce51e3cfe3b66b64056852ec22b24`.

### DP214: Exact DP213 Intel controls and upstream-verified VM region transition model

**PASS SCOPED EXACT DP213 INTEL CONTROLS STATIC REGION REVIEW.** Exact DP213 Intel controls passed. Pinned upstream source identities verified; modeled region 2 to 3 and first complete new-region clump, reproducing observed descriptor and queue hashes.

Primary evidence SHA256: `8a4b37236382203ed1858f8b7e104c94b6d8fbb04c1b75edc3d5410cb6ba515d`.

### DP215: Native Milan original VM region transition and first complete new-region clump

**PASS SCOPED ORIGINAL REGION TRANSITION.** Original Milan region 2 to 3 transition observed: PFN 123227 to 123232, full new clump at PFN 123235 and count 115,031. All 32 active queues traversed at three selected boundaries; all 259,072 captured hierarchy entries unchanged except five A/D changes. First observer failed on a JSON key; corrected same-image run passed. Only three linked text bytes changed at the diagnostic comparison.

Primary evidence SHA256: `8d5054ce2e026813bbfad8b6c287676a214be4510efe64488351ef22ea30d0ae`.

### DP216: Exact DP215 ordinary Intel controls and remaining native VM fragment model

**PASS SCOPED EXACT INTEL CONTROLS FRAGMENT MODEL.** Exact DP215 Intel CP627 and standard GRUB controls passed. Static fragment model reproduced starting hashes and predicts 120,823 releases at first complete fragment clump, 121,033 at exhaustion and residual +153. No Milan fragment or exhaustion runtime yet.

Primary evidence SHA256: `c705336642eb6c518aee2cba236892d7115105c294c4157d68bf16e3d71b9f20`.

## Remaining scope

AMD ordinary admission and timer delivery, physical/hosted qualification, clean source reproduction, licensing and the open technical review backlog remain HOLD. No direct permission-fault, effective-encryption, full SMP or general platform claim follows from these captures. Next: Observe the main-to-fragment transition within region 3 on Milan, then verify iterator exhaustion and the original pmap_startup return. Preserve AMD admission and all original protection gates.
