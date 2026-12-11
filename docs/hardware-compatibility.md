# Hardware compatibility

## Five physical Linux boots

The same USB booted stock `7.3.5-2-liquorix-amd64` on these five machines. The boot mode, online logical CPU count, Linux DRM drivers and protection observations come from those runs. The i5-7500T is the first physical Fusion target.

| Physical CPU | Boot mode and online CPUs | Linux DRM | Observed on this boot |
| --- | --- | --- | --- |
| Intel Core i5-7500T | Legacy BIOS, 4 | `i915` | PTI active. WP, SMEP, SMAP and PCID set in the captured register state. |
| Intel Core i7-4770 | UEFI, 8 | `i915`, `amdgpu` | PTI active. Linux initialized the Polaris10 DRM framebuffer. |
| Intel Core i5-4460 | UEFI, 4 | `i915`, `nouveau` | PTI active. Linux reported standard-format xstate. |
| AMD Ryzen 7 5700X | UEFI, 16 | `nouveau` | UMIP active. Linux reported Meltdown unaffected. Active CET state was unrecorded. |
| Intel Core i7-12700H | UEFI, 20 | `i915`, `nouveau` | Kernel IBT and UMIP active. PCID disabled on this boot. |

All five boots reported NX active and 0 KiB of CMA reserved. The first required loan is 40 MiB at a 2 MiB-aligned low physical address. Obtaining that extent from Linux and returning it remain unmeasured. Seeing a driver bind records a Linux driver result. XNU execution, Darwin processes, accelerated guest graphics, audio playback and normal shutdown of both kernels have not been established on any of these PCs.

[Shared component measurements](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md) · [Qualification matrix](qualification-matrix.md).

## Earlier component and emulation results

The runs below used separate kernels, hosts or emulated CPU models. For the earlier model-specific results, see the [DP361 standalone evidence](../research/2026-12/dp361-interim/README.md#one-kernel-two-machines) and the [platform scope](platform-scope.md).

| CPU or model | Environment | Recorded status |
| --- | --- | --- |
| Intel Core i5-7500T (Kaby Lake) | Physical Debian development host, Liquorix 7.3.5-2 | Selected original linked XNU code in Linux userspace; bounded CPL0 adapter, recompiled original XNU PE/VM subsets and FKI mapping races confirmed; not complete hosted XNU |
| QEMU Haswell-v2 | Standalone TCG | Early checkpoints; later kernel rejected emulated pre-C0 stepping |
| QEMU Broadwell-v2 | Standalone TCG UP | CP602-604: six strict observed passes; CP627: ordinary owned PID 1 console completion on both hosts |
| QEMU Broadwell-v2 | Isolated Linux guest | FKI module lifecycle, cooperative SMP and bounded service regression confirmed |
| AMD Ryzen 7 5700X (Zen 3) | WSL2 development host | Operational compute environment; no native AMD hosted qualification |
| QEMU EPYC-Rome-v1 / EPYC-Genoa-v1 | AMD model / decoder fixtures | Cache and topology investigation; not complete XNU runtime or physical CPU qualification |
| QEMU EPYC-Milan-v1 | Isolated TCG UP guest | CP593/602: machine_init and RTC observation; DP310/311: one complete natural LAPIC timer cycle on one development host; DP312/315: original public CPU admission rejection after interrupt enable. A later DP361 standalone image reached its owned PID 1 under Milan emulation |
| AMD Ryzen 7 5700X | Nested KVM under WSL2 | Both selected Linux guests: 94/94 functional marker groups; strict SRSO HOLD, not bare-metal qualification |
| AMD Ryzen 7 5700X | Native Linux KVM | CP426 strict 94/94 on both selected guests, SRSO Safe RET; guest TSA and CPU feature dependency HOLD; not full XNU boot |
| AMD Ryzen 7 5700X | Native Linux inventory | CP525: 16 logical CPUs, 448 sysfs bank attributes (114 readable, 334 ENODEV); not hardware bank count or XNU SMCA handling |
| AMD x86_64 | Physical hosts | Active parallel development; bare-metal qualification pending |

The earlier development host records identify Debian 13 and Clang 19.1.7; these are observations rather than minimum supported versions.

## Firmware and features

Legacy SeaBIOS and UEFI firmware probes were investigated separately. Standalone Legacy QEMU is the verified mount/read lane; the UEFI probe does not establish a booted XNU. Physical Libreboot compatibility is not established by the reviewed results.

Record CPU model and stepping, host kernel, firmware where relevant, RAM, graphics and devices, execution mode, exact project commit and observed test boundary. Redact serial numbers and other identifying machine data.

Graphics, SMP, NMI, runtime isolation and physical hosted lifecycle require independent qualification. A successful build on a CPU does not establish runtime compatibility.

For exact representative kernel versions and scoped build/runtime tests, see the [Linux host compatibility matrix](../research/2026-11/hosted/linux-kernel-compatibility.md). No general 6.x deployment guarantee is implied. Checkpoint 240 narrowed ongoing development regression to the running Liquorix kernel 7.3.5-2 and selected 6.19.14-2. No new physical insertion is established by the later guest-only results.

AMD-model QEMU TCG guests run on Intel or Ryzen development hosts. EPYC-Milan-v1 approximates Zen 3, not an exact Ryzen model. The Ryzen WSL2 host is operational; TCG, nested KVM, and bare-metal AMD Linux are separate evidence classes. Independently qualify physical AMD execution before claiming support. See [testing](testing.md#planned-cross-vendor-x86_64-test-strategy).

These results concern the Monterey target. CP628 Tahoe source similarity does not qualify any CPU or Linux-host combination for Tahoe. Maintain separate evidence per version and vendor.
