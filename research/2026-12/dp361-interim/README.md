# DP361: The road to a desktop

December 5, 2026. Interim report following DP356 (CP1355), covering CP1356-1359 and open DP361. No new release or technical review closure.

DP361 is our baseline for the road to a standalone desktop. The integrated 1,114-object build produces the same kernel on two independent development hosts. Standard GNU GRUB reaches the project-owned PID 1 on Intel Broadwell-v2 and AMD EPYC-Milan-v1 under single-vCPU QEMU TCG. The original console captures show XNUL_PID1_624_PASS, HFS root mount and SMEP/SMAP enabled. We now test original Darwin userspace components incrementally on this kernel, changing it only when a demonstrated functional need warrants a reproducible test. This is not bare-metal or desktop qualification.

## One kernel, two machines

| Host | QEMU guest | PID 1 visible by |
| --- | --- | --- |
| Intel development host | Broadwell-v2, pc, TCG UP | 109 s |
| Ryzen development host | EPYC-Milan-v1, pc-i440fx-7.1, TCG UP | 145 s |

Both runs have one vCPU and 512 MiB RAM. Both register captures show CPL=3. The serial log lacks the marker; the original VGA screenshots show it. Capture times are observation bounds, not performance measurements. The static project-owned fixture is installed as /sbin/launchd; it is not Apple's launchd.

![Intel Broadwell PID 1](intel-pid1.png)

![AMD Milan PID 1](amd-pid1.png)

Kernel SHA-256 on both hosts: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`. Separate ISO identities: Intel `0cea76786800338dbf2509aa44d2b650645ae86e2a7dd8862ea71e038b9d490d`; AMD `69171eb7d3d90457575508a59f4ce0e42dc8d4562100418500bd91b3ad3d5905`. Retained root/modules and installed tools; clean public source reconstruction remains HOLD.

## Since DP356

- DP357 / CP1356: bounded width-only PM/TSC retry on diya with unchanged validator; Ryzen read timeouts inconclusive.
- DP358 / CP1357: canonical CPU/VMM publication and 75 ms RTC calibration; scoped Milan/Broadwell PID 1 on Intel host and Milan TCG on Ryzen Hyper-V. Ordinary AMD rejection control retained.
- DP359 / CP1358: canonical FPU metadata and original CPUID refresh; both model PID 1 controls on Intel host.
- DP360 / CP1359: original early FPU getters and refresh, XSAVE 576 to 832; both model GRUB PID 1 controls on Intel host, legacy and ordinary rejection controls retained.
- DP361 (open): integrated dual-host build and console observations above. Original OSAtomic/PFZ, stdio/exit, unfair locks, cancellation, mutex, condition variables, semaphore wrappers, generated syscalls, Mach init and MIG reply code compile and link in a partial runtime. 47 unresolved imports remain. Task MIG source compiles, not yet linked. Allocator and pthread lifecycle/JIT contracts remain open. No execution claim for the new runtime objects.

## From here to the desktop

First run small original Mach trap, commpage and absolute-time components in separate test executables on the unchanged kernel. Then actual synchronization and IPC, a version-matched LibSystem and dyld, original launchd, applications, display and input. Report each meaningful result with the exact kernel identity, executable/test scope, host and result, evidence and remaining blockers. Dates distinguish progress reports within DP361; a new kernel number is not required. All existing HOLDs remain, including ordinary AMD admission, SMP, physical/hosted qualification and source/license clearance. No installable release.

[Previous reviewed chronology](../updates-1336-1355/README.md).
