# Research update: DP077 to DP096

> **Scope update (December 5, 2026):** The objectives below describe the plan at the time of this report. The product follows AFK-surf: Linux retains PC hardware and drivers, FKI connects the separate XNU kernel, and Darwin provides the user environment. This reuses mature drivers, avoids unnecessary kernel changes and keeps the GPL/APSL component boundary explicit; actual distribution rights still require review. Once hosted Intel and AMD work, standard GNU GRUB will boot the dedicated Linux/FKI/XNU package. Earlier XNU-only QEMU boots remain diagnostic evidence for kernel and userspace regressions, not an installation route or a physical product target. Full hosted execution and distribution remain unqualified.

November 30, 2026. CP1076-1095, chronological evidence snapshot.

**Research, not a release.** This documentation cycle covers independent Monterey SDK provider builds and direct GRUB standalone diagnostic research. No physical boot, complete AMD boot, production hosted XNU, full Darwin runtime or distribution qualification is claimed. CP627 remains the distinct historical owned PID 1 control.

**Adapt XNU to the PC, not the PC to the Mac.** Standard GNU GRUB is the boot target; no mandatory XNULINUX-specific GRUB extension. One shared kernel core and four independently qualified execution modes are the objective, not a qualified feature. Hosted Linux retains hardware ownership. See [license compliance](../../../LICENSE-COMPLIANCE.md).

## Chronology

### DP077: Resolve original x86_64 strerror and generic strncpy using retained providers

**PASS_SCOPED / HOLD**. Original strerror and generic strncpy objects matched across both hosts; 50 ordered inputs, 147 external definitions and 34 unresolved imports. Runtime and distribution remain open.

Primary evidence SHA256: `a5b2fa74a930da0ace20e50daafb5c48d1a682392a782324a52b9c393c959fac`.

### DP078: Integrate original reallocf and rune compatibility providers; inventory allocator dependencies

**PASS_SCOPED / HOLD**. Four original Libc objects compiled independently; three integrated into a 53-input link with 150 definitions and 34 imports. Original allocator dependencies remain unresolved.

Primary evidence SHA256: `70c65208e8530e58015ef5163faf8f4f5d29695e1a3a7f1175427689b83b9401`.

### DP079: Integrate original stdio provider group while retaining coherent allocator feature dependency HOLD

**PASS_SCOPED / HOLD**. Nine original stdio objects matched, with bounded compatibility warnings retained. The 62-input link has 177 definitions and 46 imports. A compatible feature-provider dependency for libmalloc remains open; no feature controls disabled.

Primary evidence SHA256: `6221adc41658a9769856672838eda6183a98a746fb5dcb4787748d735f1f4e2f`.

### DP080: Load exact CP627 kernel and HFS root with original GNU GRUB BIOS loader in isolated TCG

**PASS_SCOPED**. Original Debian GNU GRUB BIOS loader accepted the historical CP627 kernel and HFS root in isolated Intel-model TCG. Load-only; no kernel execution or distribution qualification.

Primary evidence SHA256: `11f1f52bf58c682997f7043c3fc48a7041217708ff299dc24d7c2e8eb24b3180`.

### DP081: Locate original GRUB BIOS handoff failure and Monterey RAMDisk ABI difference

**FAIL / HOLD**. The original GRUB boot attempt returned an unresolved memset error before kernel entry. A separate RAMDisk descriptor ABI difference was identified statically; not reached.

Primary evidence SHA256: `5f99d0e19647e1ade683ceed2fcd84180b4fc4b9a50b34eeb6a587afa9f944bc`.

### DP082: Reproduce and eliminate GCC implicit memset in original GRUB EFI runtime objects

**PASS_SCOPED / FAIL**. Exact original EFI runtime objects reproduced. Freestanding compilation removed the implicit memset dependency; the next boot stopped at a GOT dependency.

Primary evidence SHA256: `b0a8c311fea55ac998de1cc41fde476ff3139c7391b5898c3e0b30a0b7ad6461`.

### DP083: Correct GRUB EFI runtime default PIE/GOT mismatch and observe new boot boundary

**PASS_SCOPED / HOLD**. Non-PIE compilation removed the GOT dependency in the two EFI objects. The isolated boot no longer returned the prior errors, but black screens alone did not establish kernel entry.

Primary evidence SHA256: `109d0342bcd38833fc75a9d830a40443b28dc0c8733c691b955714a52f0a78db`.

### DP084: Locate unchanged GRUB candidate in XNU double-mapped IDT fault region

**PASS_SCOPED / HOLD**. Read-only observations placed execution inside XNU early bootstrap. A subsequent fault boundary was observed; the complete cause was not yet established. Draft upstream-oriented GRUB build correction not submitted.

Primary evidence SHA256: `e3c95c9ff6b173866c681f00cbde18a92339bae71a21cfbeec0a2500762bd218`.

### DP085: Identify first XNU TSC divide error after intact HIB and correct doublemap

**PASS_SCOPED / FAIL**. Actual early XNU execution, double mapping and page-table transition were observed. The first recorded exception was a divide error in tsc_init; secondary panic effects remained partly unresolved.

Primary evidence SHA256: `f02ccf247133d5e74a17805ded60c77e4bb72b1495c1f564c7b865509e11e6aa`.

### DP086: Confirm Broadwell TCG zero MSR ratio and legacy versus EFI clock contract

**PASS_SCOPED / HOLD**. The virtual Broadwell clock metadata did not provide a usable ratio. The existing legacy clock contract differed from the GRUB EFI64 path. Historical measurements were not reused as current rates.

Primary evidence SHA256: `0eb07fdc306f96cc3dedb815551a5d68d04816971cd6473e3751e366f951467f`.

### DP087: Measure TSC and APIC through GRUB Multiboot calibration control and identify EFI clock contract gap

**PASS_SCOPED / HOLD**. A separate calibration-only control measured TSC and APIC against the ACPI PM counter. This did not demonstrate an EFI64 kernel clock provider. Original loader guard rejection was retained.

Primary evidence SHA256: `2543d3766ec604050682e94d8d74d7ec6d5f8cc51d69a344409e5223a7ba4dc4`.

### DP088: Verify exact 32-byte GRUB EFI64 device-tree transport at XNU clock entry

**PASS_SCOPED**. A 32-byte diagnostic device-tree property arrived intact at XNU clock entry under EFI64. No clock values were injected and no clock integration was qualified.

Primary evidence SHA256: `f3845516776e03c352ba01a4d25064b110290e7409b4b397a44d6cdb8f972de0`.

### DP089: Execute early XNU ACPI PM counter diagnostic through standard GRUB

**PASS_SCOPED / HOLD**. Kernel-side discovery of the standard ACPI PM counter executed through GRUB. A single sample was diagnostic only. The owner stopped the experimental custom GRUB clock-module direction; no such module is required or integrated.

Primary evidence SHA256: `b4294c9e80058d726818347eb64f2c0768e13eaba0339a281c2540bca955cbfe`.

### DP090: Measure early kernel TSC with bracketed multi-interval PM reference

**PASS_SCOPED / HOLD**. Twenty-one actual early-kernel samples across 10, 30 and 100 ms produced retained spreads of 34, 12 and 5 ppm. A 24-bit counter wrap was observed. These are repeatability results in the stated virtual environment, not physical accuracy.

Primary evidence SHA256: `37006efddcd57bf64ae531cc58d3d1ab788ef1f9e3574aac4ba13236daf171ca`.

### DP091: Return from early TSC and rtclock initialization using internally measured TSC

**PASS_SCOPED / HOLD**. Early TSC and rtclock initialization returned using an internally measured TSC. One replacement object; global bus factors remained unready. Epoch, negative tests and CP627 regression remained open.

Primary evidence SHA256: `72dbaeda2bc7402bc5642091206bfc8d275f3bd501aad5d0acc0c76eb4873546`.

### DP092: Reach VM initialization and localize firmware CPU count failure on unchanged GRUB candidate

**PASS_SCOPED / HOLD**. Virtual-memory initialization returned and kernel map/pmap initialized. Firmware CPU discovery returned zero despite valid ACPI data; the per-CPU guard remained intact.

Primary evidence SHA256: `757a9796cf911cef48d192e635d19bb5168994c3c0da93e5a19cd3b96ea46913`.

### DP093: Identify real EFI system table behind future runtime mapping

**PASS_SCOPED / HOLD**. The early EFI lookup was localized to a future runtime mapping rather than the actual descriptor-backed physical table. Table signature and CRC were verified. A late observation timed out; no fix in this step.

Primary evidence SHA256: `984824a5c0a83126684fd96b540a31d238a5bbf0c2a8685a7c7f2ae90a1e69f1`.

### DP094: Resolve early EFI RSDP lookup from actual runtime descriptor

**PASS_SCOPED / HOLD**. A diagnostic correction to the existing EFI lookup returned the actual RSDP. MADT CPU count still returned zero; runtime mapping and regression remained open.

Primary evidence SHA256: `7f16a06849ab1fd90f9048df002d7e6583bb08964443caf144a73ed73fbdaccb`.

### DP095: Correct ACPI revision-specific RSDP checksum and reach per-CPU startup return

**PASS_SCOPED / HOLD**. Revision-appropriate ACPI 1.0 RSDP checksum validation corrected the existing parser. One enabled CPU was found and per-CPU startup returned. ACPI 2+, negative cases and regression remained open.

Primary evidence SHA256: `1ee1377db89345e9d45e0da0bc66dd6efd44b6d316bc1c2e1f7f8eaeb304fe24`.

### DP096: Reach standard LAPIC backend and locate legacy timer bus conversion boundary

**PASS_SCOPED / HOLD**. Existing LAPIC initialization and configuration returned, selecting the existing x2APIC backend. Execution reached rtc_timer_init before the legacy bus conversion; no LAPIC calibration or timer delivery at this boundary.

Primary evidence SHA256: `85cc75287370b86d61bb2453c69250868b9437f65be298657ea5243224ac8a78`.

## Remaining work

At DP096 the standalone diagnostic reached the native LAPIC initialization boundary, not timer calibration or PID 1 via GRUB. Deferred LAPIC calibration, timer delivery and return, CP627 regression, clock epoch and monotonicity, EFI runtime mapping, negative validation, RAMDisk ABI and later Mach/BSD initialization remain open. The three cumulative replacement objects at this boundary are clock, EFI lookup and ACPI parsing. Historical reproduction remains 1,099/1,114 (1,095 independent source-stage; 15 retained), not a product-completion percentage. Independent hosted FKI, AMD and SDK work remain active. No source/license or technical HOLD closes by publication.
