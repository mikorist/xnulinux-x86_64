# Research update: DP177 to DP196

December 2, 2026. Chronological evidence through CP1195.

**Research, not a release.** Isolated standalone x86_64 TCG UP guests. Owned Darwin PID 1 is not Apple launchd. No complete AMD boot, physical or hosted qualification.

## Native pmap, VM and kernel bootstrap

DP177-DP196: native Milan pmap/VM, SMEP/SMAP activation, framebuffer console, PM/lock and processor/thread bootstrap advanced to kernel_bootstrap before vm_mem_bootstrap. Exact changed-image Intel GRUB and CP627 controls passed where recorded.

## Genuine GRUB boot evidence

![DP196: Intel-model XNU console showing VM bootstrap, HFS root and owned PID 1 PASS](../../../docs/evidence/screenshots/dp196-grub-pid1.png)

**DP196, DP194 kernel:** ordinary GNU GRUB, Broadwell-v2 TCG UP, 512 MiB. VGA capture at 102.266 s shows VM bootstrap, HFS root and `XNUL_PID1_624_PASS`; final capture is byte-identical. Owned PID 1 fixture, not Apple launchd, not AMD or physical boot. Console evidence alone is not an independent page inventory, protection fault test or syscall-return measurement.

Original PNG SHA256: `9e0cdb22bda42c970f65e64be7d7cb8f61b4b118a46e05cf7c8d1de1fe368b20`. Original PPM SHA256: `2e1214ad050b82dfe8729e98bdba330f6b0024f91055f4ff800da0766d5524f1`.

## Chronology

### DP177: Three native memory capability warnings corrected; changed-image NX return verified

**PASS SCOPED MILAN WARNING CORRECTED NATIVE NX RETURN.** Three memory capability warnings corrected without diagnostic suppression; Milan NX return verified.

Primary evidence SHA256: `f11a0b6a2aa39f5c2f938406ad0fb851748f32a2451c249c425ddf64dec2b48f`.

### DP178: DP177 exact-image ordinary Intel GRUB and CP627 controls pass

**PASS SCOPED DP177 EXACT INTEL ORDINARY CONTROLS.** Exact DP177 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `571548760b4681deb5374214afbddf4ec31d296e74124e71560201b10c05b009`.

### DP179: Native pmap capability preflight linked; LINKEDIT geometry change blocks runtime

**BUILT SCOPED NATIVE PMAP PREFLIGHT LINKEDIT GEOMETRY REVIEW REQUIRED.** Native pmap preflight linked; LINKEDIT geometry required review before runtime.

Primary evidence SHA256: `9541d6685cd2fccbf467a71cd6521b73f1c8b951b60136448341988b1c429e49`.

### DP180: DP179 extent validated; Milan native pmap capability preflight returns before VM

**PASS SCOPED DP179 LAYOUT MILAN NATIVE PMAP PREFLIGHT RETURN.** DP179 image extent validated; native pmap preflight returned before VM.

Primary evidence SHA256: `13208a7bc915d913471b62b9cf7f4f94a2fa874fe4a9e72adae3bc9901408a06`.

### DP181: Exact DP179 ordinary Intel GRUB and shifted CP627 layout controls pass

**PASS SCOPED DP179 EXACT INTEL ORDINARY SHIFTED LAYOUT CONTROLS.** Exact DP179 ordinary Intel GRUB and shifted-layout CP627 controls passed.

Primary evidence SHA256: `7e92d5a01a5a0cecde551e99d51815fc90176d8ab8fadf935307bffbd9b8862a`.

### DP182: Native pmap consumer routing linked; runtime VM observation pending

**BUILT SCOPED NATIVE PMAP CONSUMER ROUTING RUNTIME PENDING.** Native pmap consumer routing linked; runtime pending.

Primary evidence SHA256: `841816cd1659ff1c809c922e40431abb0e5b3a4be860ebe8800cd325480080bb`.

### DP183: Exact DP182 Milan native VM/pmap return and SMEP/SMAP control-register activation

**PASS SCOPED MILAN NATIVE VM PMAP RETURN SMEP SMAP ACTIVE.** Exact DP182 native VM/pmap return and SMEP/SMAP control-register activation observed; direct fault tests remain open.

Primary evidence SHA256: `48f52089171982f0fdd30b7152770f7e7822818f204149ce2a7873125dcc346c`.

### DP184: Exact DP182 ordinary Intel GRUB and CP627 VM controls pass

**PASS SCOPED DP182 EXACT INTEL ORDINARY VM CONTROLS.** Exact DP182 ordinary Intel GRUB and CP627 VM controls passed.

Primary evidence SHA256: `9d6aa3f1fafaed58a9b974da582a249592158cb6cd6295d9f33d2d321bd3fe63`.

### DP185: Native Milan post-VM platform and original framebuffer console return

**PASS SCOPED MILAN NATIVE POSTVM CONSOLE RETURN.** Original post-VM platform and framebuffer console returned.

Primary evidence SHA256: `756e7189923eccff55987d60fbee8ef9a241234c55d3ac11ab5dea3a462c4551`.

### DP186: Exact DP185 ordinary Intel GRUB and CP627 console controls pass

**PASS SCOPED DP185 EXACT INTEL ORDINARY CONSOLE CONTROLS.** Exact DP185 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `5caf4596e757d4b6b8dc6f9b14ad8f6fe27e245b0a7d28dde37aa794f9b9c250`.

### DP187: Native Milan original PM null-dispatch and XCPM lock bootstrap return

**PASS SCOPED MILAN NATIVE PM XCPM LOCK RETURN.** Original PM null-dispatch and XCPM lock bootstrap returned.

Primary evidence SHA256: `97e0df3bf9fccc37a3dd640f6c581457d192e9282962278657ec2d91082d9378`.

### DP188: Exact DP187 ordinary Intel GRUB and CP627 PM/lock controls pass

**PASS SCOPED DP187 EXACT INTEL ORDINARY PM LOCK CONTROLS.** Exact DP187 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `1480ee9e4e98ca80e93ae252912f652b9e9e72210c7af008c12bacfb61a25535`.

### DP189: Native Milan processor/thread bootstrap and BSP current-thread publication

**PASS SCOPED MILAN NATIVE PROCESSOR THREAD RETURN.** Original processor/thread bootstrap and BSP current-thread publication observed.

Primary evidence SHA256: `122958bef33cc4bc2c03cf1720a33f12b2798c5d7dcad03321ef68dc17ff487a`.

### DP190: Exact DP189 ordinary Intel GRUB and CP627 processor/thread controls pass

**PASS SCOPED DP189 EXACT INTEL ORDINARY PROCESSOR THREAD CONTROLS.** Exact DP189 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `8db4d59abb06b2e482932a12b84ea1b0ea18faa3f5f5c1dbfcfb3eb636bcfc23`.

### DP191: Exact retained startup object reproduced; bounded kernel bootstrap entry candidate linked

**BUILT SCOPED NATIVE KERNEL BOOTSTRAP ENTRY RUNTIME PENDING.** Retained startup object reproduced byte-identically; machine startup candidate linked, runtime pending.

Primary evidence SHA256: `6c6a7ffd29f0efdd1ed9150d0632617936c62c62fe81db8d6ea91001dd0231e3`.

### DP192: Exact DP191 native Milan machine startup and original kernel bootstrap entry

**PASS SCOPED MILAN NATIVE MACHINE STARTUP KERNEL BOOTSTRAP ENTRY.** Exact DP191 native machine_startup and kernel_bootstrap entry observed.

Primary evidence SHA256: `a619ff7b0a54cf05f59f073fb9665a94644d53a36fa774f36f501f8c9b764007`.

### DP193: Exact DP191 ordinary Intel GRUB and CP627 machine startup controls pass

**PASS SCOPED DP191 EXACT INTEL ORDINARY MACHINE STARTUP CONTROLS.** Exact DP191 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `b39b9807d2817a5242e5ebf3912c20b28c166b386570686b1d12b9309072c157`.

### DP194: Bounded native kernel bootstrap pre-VM call candidate linked with warning correction

**BUILT SCOPED NATIVE KERNEL BOOTSTRAP PRE VM CALL RUNTIME PENDING.** Bounded pre-VM call candidate linked with warning correction; runtime pending.

Primary evidence SHA256: `febff373a27f8f65574eea7228594a9c9734e8e3d6b3e5d91472c4e944e4caec`.

### DP195: Exact DP194 native Mach printf, scale and nanotime trace before VM call

**PASS SCOPED MILAN NATIVE KERNEL BOOTSTRAP PRE VM CALL.** Exact DP194 Mach output, scale and nanotime trace observed before vm_mem_bootstrap.

Primary evidence SHA256: `ac34669f9cbdf0860b2a188c03c341e3068e1a425a336c7203890bbafd10fa85`.

### DP196: Exact DP194 ordinary Intel GRUB and CP627 pre-VM controls pass

**PASS SCOPED DP194 EXACT INTEL ORDINARY PRE VM CONTROLS.** Exact DP194 ordinary Intel GRUB and CP627 pre-VM controls passed.

Primary evidence SHA256: `51abb87cf625e420136e485336e9e9fc17ae7feda6c499b6946135730c44dc16`.

## Remaining qualification

Observe original initial VM bookkeeping and later startup phases. All five P0 HOLDs remain open; no source, license, technical review or release closure.

[Previous report](../updates-1156-1175/README.md) | [Research index](../../README.md)
