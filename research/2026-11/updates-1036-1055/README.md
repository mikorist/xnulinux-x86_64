# DP037 to DP056 research update

November 29, 2026. Scoped research evidence only; no installable release or source distribution clearance.

## DP037

Actual Broadwell TCG guest exhausted all four FKI sessions; setup returned ENOSPC without publishing a snapshot. After release, ten rollback stages and sixteen Mach-O regression sessions passed; 30 closes and zero active sessions. Real cleanup failure recovery remains open.

Primary evidence SHA256: `63556d2738a5241843bfa43a733ddbdea7c6626757194dc824a20a5078f5a4a2`

## DP038

Sixteen guest retirement/resume cycles after actual loan revocation; controlled EAGAIN before close, EBUSY on premature setup and ENODATA on unpublished reads. No actual provider close failure injected.

Primary evidence SHA256: `66812fae30901f1a7b24ba9ceba8d5a4fdeea75c3d310a64144a00012c065465`

## DP039

Fixed Mach-O LC_UNIXTHREAD entry exercised against source-backed argument vectors in four Linux children: 128 valid and 384 rejected cases. Guarded stack and private return convention, not native Darwin exec or loader.

Primary evidence SHA256: `4b2cca84f6a2745f0d8563ce807c4725e4915cfbee0d25665b8cb7d32f0d45d5`

## DP040

Combined fixed Mach-O entry with sixteen real read-only FKI snapshots: 512 valid entries and 1536 rejects, balanced loans and zero active sessions. No native copyout or live service dispatch.

Primary evidence SHA256: `60a8109da1b95771e76ab51ba921266e60651dc3ac4ad19cef63c57aab198f30`

## DP041

Sixteen child-only loan lifetimes tested; eight normal and eight signaled completions after verified work. Revocation rejected while the child held the mapping; cleanup after reap balanced. Not interruption during Mach-O execution.

Primary evidence SHA256: `7ab2357b3c811ca22c8bce55309eded1640be314a48e2811fd7ba4a325cb7261`

## DP042

Fixed entry used historical restricted live Linux random/wallclock transport: 64 successful sessions, 128 real calls, 852 harness checks. Not current FKI dispatch or native syscalls.

Primary evidence SHA256: `170606c1319efa3eca26421650d60ebb7c5605720bc6aeaa974ea7e894d75b53`

## DP043

Current FKI bounded elapsed diagnostic: 16 sessions, 512 entries and 1024 live samples; 1536 invalid inputs and authorization, exhaustion and retirement controls. Trusted fixed PID1 diagnostic only, no production ABI.

Primary evidence SHA256: `8cb5d5a4f4a9d577a8ee0b4c1a80d46a25b9a5db339b19847ee9fa898126f249`

## DP044

Retained descriptor versus fresh open/read/close measured with 512 samples per path. First trace had 1007/1024 parseable records due to serial interleaving; corrected output scheduling produced complete trace. Median callback 231550/56642 ns; guest-only timing, P99.99 unresolved.

Primary evidence SHA256: `d8dd6144b4232e8f460c8acf65ef738ef519a2bbfed3d8d0fa10ddf77780950f`

## DP045

Actual retained descriptor lifetime and fresh/inherited child rejection tested in sixteen sessions. Offset-zero behavior and retirement checks passed; CLOEXEC flag checked only, not actual exec yet. Cross-session descriptor identity unqualified.

Primary evidence SHA256: `78a7b5bb2ad10a0348273d60fe4a8035b2bcb3b88b63a569ac9eccf8ae9fd493`

## DP046

Eight independent Broadwell TCG boots yielded 8192 timing records. Pooled fresh/reuse median 232859/54758 ns, P99 1074522/381604 ns; reuse P99 lower in all eight. Sparse P99.9 descriptive, P99.99 and physical performance unresolved.

Primary evidence SHA256: `1517968cea2acf890720f3ee787594dae3fe2651bcb42480213c11c49a3743c3`

## DP047

Private typed elapsed consumer passed four strict UBSan runs on two hosts: 256 accepted and 3840 rejected cases, no output mutation on rejection. Initial transfer parsing failed before writes; synthetic callbacks only.

Primary evidence SHA256: `3f1ffc8eada1ac11bb4ef8b720a297936d26f5a27fc5caa37858386aa3d8303a`

## DP048

Typed elapsed replies consumed through actual fixed FKI diagnostic: 512 entries, 1024 calls and 15 prior-reply rejects (epoch and older time not isolated). Initial runner compilation failed and was corrected. No native syscall or production qualification.

Primary evidence SHA256: `a0278073ef0acdea20b2e3a80f6f9e866d1624ff8a5e3810262df84434cafa24`

## DP049

Bounded MIT elapsed text parser replaced scanf conversion. Four UBSan runs: 1028 accepted and 44404 rejected executions; real Broadwell guest regression with unchanged provider/controller/payload passed. Separate CoreEntitlements grant unresolved.

Primary evidence SHA256: `24e51c41e5a85905985e249e68346e069e58af266795d87de7794d1be1cab7a1`

## DP050

Exact HFS converter source excerpt tested explicit reference removal with host adapters: 512 busy, 512 removed, 512 missing lookups across four sanitizer runs. Modeled kext callbacks, not actual hosted teardown or licensing clearance.

Primary evidence SHA256: `e88bdee69aa3d31250d810c7d0746dfb924a31a05e1d27a02895a71e0e0556e0`

## DP051

Two identical historical pthread objects on both hosts each depend on seven CoreEntitlements headers. Selected object symbol, relocation and DWARF markers absent; no proof of safe removal or grant. Output digests retained, not full tool dumps.

Primary evidence SHA256: `b55e00c2b282451910259fad081db9e9872d9c97a1fca34b832369c989222562`

## DP052

Exact DP049 guest diagnostic passed with Milan CPU model: 16 sessions, 512 entries, 1024 calls and zero active. Matching guest image unavailable at checked peer path. Not native AMD timer or physical qualification.

Primary evidence SHA256: `cfb725ba47cf7a0a084cd7c5fe2563d3a863365fb74150247f5a6207cc096777`

## DP053

Actual exec close-on-exec controls passed in Broadwell and Milan guests: 32 closed descriptors, 32 retained controls, 32 fresh denials and 2048 live samples. Initial verifier expected 32 rather than 48 VMA events per guest; corrected accounting without rerun. No general loader.

Primary evidence SHA256: `37dc8b898581f9c579a6df194080f33f1d6514d99462795737c7294930c8a6a7`

## DP054

Private CP912 userspace wait uses fixed monotonic deadline across EINTR. Four strict UBSan runs on both hosts, 400 retries and 28 children reaped with no descriptor imbalance. Not production recovery or kernel integration.

Primary evidence SHA256: `b47b7a83467525784b334c1bf66b4c080ca25a82240b4d7c58cc78734db803d8`

## DP055

Original pinned Monterey Libsyscall MIG recipe regenerated filtered clock_priv.h twice with matching historical header hash. Side-effect C outputs differ and remain unqualified; no consumer compile or installation, peer generator unavailable.

Primary evidence SHA256: `bd2603e1e189ed93b1e3d730af520e05446120c5049b2479742261004f576861`

## DP056

Previously unadmitted Milan worker result reconciled without rerun after DP055 SDK admission. Two guest cycles, 168 stack checks, 56 resume checks, 56 reads and 52 writes, eight map/unmap pairs, four alloc/free pairs and zero active. Not native VM/pmap or physical AMD qualification.

Primary evidence SHA256: `2756bd606708a6d3962540311ee9e9a4dce978deeea71a0b47b3a803a71f4c03`

## Qualification boundary

Historical reconstruction: 1,099 of 1,114 objects; 15 retained. Monterey is the active implementation. Tahoe remains preparation subject to the existing physical hosted Monterey entry gate; Golden Gate is research only. Native AMD ordinary admission and timer delivery, production authorization, native Darwin execution and VM/pmap, HFS teardown and source-license acceptance remain open. No ARM64 change.
