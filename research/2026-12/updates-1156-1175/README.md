# Research update: DP157 to DP176

December 2, 2026. Chronological evidence through CP1175.

**Research, not a release.** Isolated standalone x86_64 TCG UP guests. Owned Darwin PID 1 is not Apple launchd. No complete AMD boot, physical qualification or hosted XNU is established.

## Private discovery, native clock and NX

DP157-DP176: private CPU discovery, native early nanotime and original pre-SMP CPU/platform startup advanced on Milan to NX capability return. Exact changed-image Intel GRUB and CP627 controls passed where recorded.

## Genuine GRUB boot evidence

![DP165: Intel-model XNU console showing HFS root and owned PID 1 PASS](../../../docs/evidence/screenshots/dp165-grub-pid1.png)

**DP165, DP164 kernel:** ordinary GNU GRUB, Broadwell-v2 TCG UP, 512 MiB. VGA capture at 102.257 s, with HFS root mounted and `XNUL_PID1_624_PASS`. Marker interval 65.309 to 102.257 s. Final capture byte-identical. Owned fixture, not Apple launchd, AMD or physical boot; no independent syscall return established.

Original PNG SHA256: `dcdf9c22c8e4a37b1c357b13517e5bd3bbb5159b69b407a9a2d2ddb359aef6b3`. Original PPM SHA256: `c0c76fcb56d7a760d8e037dcbd3fae406aa8ca437d91b109dd16e227f53e276e`.

## Chronology

### DP157: Verify exact DP152 CP627 raw loader epoch and native clock lifecycle

**PASS SCOPED EXACT DP152 CP627 RAW EPOCH PUBLIC CLOCK COMMPAGE.** The exact DP152 CP627 run captured the raw loader epoch and original public nanotime and commpage lifecycle.

Primary evidence SHA256: `cd95cb677dfb2c97859cd97715738e04c8c14cd2cb31e5ebd7d52eab0b00b746`.

### DP158: Map AMD clock ownership dependency and separate measured clock domains

**REVIEWED SCOPED AMD CLOCK DEPENDENCY AND PRIVATE FIELD CROSSWALK.** Static review separated measured CPU/TSC domains from AMD admission and mapped clock ownership dependencies.

Primary evidence SHA256: `c106d2390782bbe9a816a26007407a0d0824bb9eba59bae79f9ea59ebb0f5caf`.

### DP159: Reconcile exact native reader identity and bounded Milan counter stability evidence

**REVIEWED SCOPED DP152 NATIVE READER IDENTITY AND STABILITY LIMITS.** Linked native reader identity and retained counter observations were reviewed; independent stability qualification remains open.

Primary evidence SHA256: `3a7b100ae86eed666a5e5e9dc7b795b1a1f51c555b64547f7f9fa05abbfb7aa7`.

### DP160: Record Intel retry technical note and verify isolated width/rate correction

**PASS OFFLINE CLASSIFIER CORRECTION PROPOSAL INTEGRATION PENDING.** Offline classifier correction proposal: width-only rejection must also respect the rate-range checks. Integration pending.

Primary evidence SHA256: `821b3fbe2070e0c0c217ec1b23001ab60982606ebe4c19969c3d7b76ffe0b20d`.

### DP161: Integrate exact DP160 correction and verify natural Intel clock retry

**PASS SCOPED R01 CORRECTED RELINK AND NATURAL INTEL CLOCK RETRY.** The corrected classifier was integrated with one changed object; natural Intel retry and original rate primitive were observed.

Primary evidence SHA256: `f3f85e3bc245dcb7af38f352b6b055f88cc8ceffdee9b8ff2119a2be31e6e88f`.

### DP162: Exact DP161 ordinary Intel GRUB and CP627 PID1 plus Milan private regression

**PASS SCOPED R01 EXACT DP161 CHANGED IMAGE REGRESSIONS.** Exact DP161 ordinary Intel GRUB and CP627 controls and Milan private regression passed in their scoped contexts.

Primary evidence SHA256: `a703dfd0caf5e89d181984b79beaa2954743aa7aaaaeae6f950a0e97d5b0091b`.

### DP163: Implement isolated R02 CPU discovery split; exact build succeeds, first Milan runtime unresolved

**BUILT SCOPED R02 PRIVATE DISCOVERY SPLIT RUNTIME UNKNOWN.** CPU discovery was extracted into a private route; the initial runtime observation remained unresolved.

Primary evidence SHA256: `ceb3537d6dceb7c6f61f18b0506fe12fd8371e88b8d3338b82af0e3838a39fea`.

### DP164: Verify isolated R02 private CPU discovery return and restore original header provenance

**PASS SCOPED R02 PRIVATE DISCOVERY RETURN HEADER PROVENANCE RESTORED.** Corrected observation captured private CPU discovery return; original header provenance was restored.

Primary evidence SHA256: `48866aebe03c02efc2225de33e9db3207f9959a22423d5ca4fe9bd60a1ef75dd`.

### DP165: DP164 exact corrected-image Intel GRUB and CP627 ordinary control regressions

**PASS SCOPED DP164 HEADER CORRECTED INTEL ORDINARY CONTROLS.** Exact corrected DP164 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `1517669ab4bd8fdd14276a46da90782628386a43139aa1b9b2354b58c554fded`.

### DP166: Native clock preparation consumes private CPU/TSC discovery; explicit admission hold retained

**PASS SCOPED NATIVE PRIVATE CLOCK INPUT RETURN ADMISSION HOLD.** Private CPU/TSC discovery supplies native clock input preparation; AMD admission remains held.

Primary evidence SHA256: `8c37a31af710c4809cd5591920d547bafb68974870d01e4638edc9ab573ec659`.

### DP167: Milan native TSC-only activation and original early nanotime actual return

**PASS SCOPED MILAN ORIGINAL EARLY NANOTIME RETURN DIAGNOSTIC HOLD.** Milan original early nanotime returned on the bounded native TSC-only diagnostic route.

Primary evidence SHA256: `cb531215af5ff815f857dd910824c6159409d3ffe25fbfaa9ec29fac34fb2dfb`.

### DP168: DP167 exact-image ordinary Intel GRUB and CP627 controls pass

**PASS SCOPED DP167 EXACT INTEL ORDINARY CONTROLS.** Exact DP167 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `90722fa61f3c461358b63f790df3dd61d7161a3d7344b0932d710bd2d2b5cfe0`.

### DP169: Milan original public clock readers, MCA and timer-call bootstrap return before CPU admission

**PASS SCOPED MILAN ORIGINAL EARLY TRACE MCA TIMER CALL RETURN.** Original early clock readers, MCA and timer-call initialization returned before CPU admission.

Primary evidence SHA256: `7420abf0ef97f3a84c80381d940760061be2b929d9f59714e28d522db1b73f0e`.

### DP170: DP169 exact-image ordinary Intel GRUB and CP627 controls pass

**PASS SCOPED DP169 EXACT INTEL ORDINARY CONTROLS.** Exact DP169 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `0338d3a0340c01866c809b4bff8ccfab0ad78e529caafa5654244d236991550a`.

### DP171: Milan native private CPU identity and original pre-SMP cpu_init return

**PASS SCOPED MILAN NATIVE PRE SMP CPU INIT RETURN.** Private native CPU identity enabled original pre-SMP CPU initialization to return; no public admission.

Primary evidence SHA256: `59cb8a75c21a898ea0902b596c639536363ac15422c0e898e786930cbc88a6a8`.

### DP172: DP171 exact-image ordinary Intel GRUB and CP627 controls pass

**PASS SCOPED DP171 EXACT INTEL ORDINARY CONTROLS.** Exact DP171 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `cfeb4df7ea4c497a1de60df738f1bc484c1df3776ebf00aecd0758032781d060`.

### DP173: Milan original post-CPU startup, platform printf and ACPI count return before NX

**PASS SCOPED MILAN NATIVE POST CPU PLATFORM PRE NX RETURN.** Original post-CPU startup, platform output and ACPI count returned before NX.

Primary evidence SHA256: `cbd58c60ed2dea340133fbb0707cace18925027ffb670503814e12225b640d3f`.

### DP174: DP173 exact-image ordinary Intel GRUB and CP627 controls pass

**PASS SCOPED DP173 EXACT INTEL ORDINARY CONTROLS.** Exact DP173 ordinary Intel GRUB and CP627 controls passed.

Primary evidence SHA256: `9f9f9dd7d0d33725dcd3cc81e61aca08081301b634b38acd172ec1649577b58d`.

### DP175: Native memory capability snapshot commit observed; NX consumer runtime pending

**BUILT SCOPED MILAN NATIVE MEMORY SNAPSHOT COMMIT NX RUNTIME PENDING.** Native memory capability snapshot commit was observed; NX runtime remained pending.

Primary evidence SHA256: `5a2266542d9e042ae95499eb3c82cfa8bcb387edf5fef24ee152ce2a5fa864fe`.

### DP176: Exact DP175 native NX capability return and preserved pre-VM protection state

**PASS SCOPED DP175 EXACT MILAN NATIVE NX RETURN PRE VM.** Exact DP175 candidate reached original NX capability return without changing the image.

Primary evidence SHA256: `c8f99709087cd5e54c09393e805104d9f2fd647bf9801f77d93535ada8b576a5`.

## Remaining qualification

Review native pmap and memory capability prerequisites; preserve AMD admission, original protections and negative-test requirements.

All five P0 HOLDs remain open. Chronological reporting does not close technical review, individual monograph coverage or source/license and distribution gates.

[Previous report](../updates-1136-1155/README.md) | [Research index](../../README.md)
