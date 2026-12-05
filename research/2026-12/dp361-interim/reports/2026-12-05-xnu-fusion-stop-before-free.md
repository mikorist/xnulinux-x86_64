# XNU Fusion: Stop before you free

December 5, 2026. DP361 development report, results 41 through 50. Last closed checkpoint CP1359. The XNU baseline remains unchanged: `574ec2e4bd50dff273b408a2646c7efc2b47b813e441eda64a6ac323dc8071de`.

The first dedicated Linux image booted without FKI. We have since built a second image with FKI included. Linux has tested the permissions on a private executable-memory allocation. It has not executed XNU from that allocation.

We also spent a good part of this cycle on a less glamorous problem. What happens when a service goes away while another kernel is still using it?

## Results 41 through 50

| Result | What was established |
| --- | --- |
| 41 | Replace the uninvoked fixed entry stub with an opt-in, permission-only built-in execmem probe. Kbuild and partial link pass; foreign entry remains on hold. |
| 42 | Owner-run incremental Linux image build, sole semantic configuration change CONFIG_FKI=y. Both TCG guests observe RW/NX, RO/NX and ROX with safe direct-map alias permissions, then reach Linux PID 1 and power down. No allocated code executed. |
| 43 | Three XNU descriptor helpers compiled as Mach-O and ELF with frame pointers, CFI and mitigation flags. Identical 761 unrelocated text bytes; ELF objtool emits 25 ORC rows. No runtime registration. |
| 44 | Actual independent offline links give identical 761 relocated bytes, six branch destinations and four return sites checked, 25 ORC rows with an exclusive end, six corruptions rejected. A deliberate UD2 sentinel is not a runtime return thunk. |
| 45 | Staged channel candidate passes byte exchange, EOF/EPIPE, reopen, admission closure and final file-reference drain on both reference TCG models. |
| 46 | Staged hostcall candidate passes request/reply, short and faulting reads, stale sequence rejection, explicit PIN/UNPIN, close/reopen cancellation and shutdown. |
| 47 | Isolated ordinary-RAM experiment retains published pinned physical identities after service close. Two-page snapshot and trusted retirement tested on both models. Not compatible with the full AFK GPU protocol. |
| 48 | Pending asynchronous CSD survives gate closure and completes; 32 further reopen/drain rounds and AFK worker task-reference contract tested per guest. |
| 49 | Combined diagnostic uses the actual x86 execution adapter with channel and hostcall candidates. Cancel a pending call before draining execution, join worker, close events, drain and release services. Both guests pass. |
| 50 | Actual common-source candidate includes pending network frames in idle condition, synchronizes TX admission and queue insertion, and closes TX admission before execution drain. Corrected tagged-packet test passes both models. Full common integration remains staged. |

## A page with the right permissions

The first owner-run build stopped when a storage monitor raced a temporary Kbuild file. The build itself was not the cause. We kept the interrupted run, corrected the external sampler to tolerate a disappearing entry without swallowing other errors, and resumed the existing build. The original Linux image and configuration were archived before the change.

The new bzImage SHA-256 is `432b5f724903046e153e3abfc4ea21a24e2f1e8a41ca0dd40387889335ad4188`. It retains the PDS scheduler, driver configuration, strict kernel/module RWX and IBT configuration. With the opt-in diagnostic enabled, the two guests observed the intended permission transitions on one private page, including effective permissions and the direct mapping of the same physical page. They then reached Linux PID 1. This is not a Fusion boot. We did not call the page, observe its mapping after free, test arbitrary aliases or prove active hardware IBT.

There is another problem before entry. Linux's ORC unwinder recognizes kernel text and several specific kinds of dynamically owned text. An arbitrary Mach-O allocation is not one of those owners. Turning off interrupts does not turn off NMI.

We compiled three actual hosted descriptor helpers twice. The ELF control and Mach-O text matched, first as objects and then after independent offline linking. Objtool accepted the ELF control with the relevant unwind and mitigation checks. The 25 rows, including the exclusive end of the range, and four return sites were checked against the linked layout. This provides a useful method for those three functions, not a general Mach-O loader. Linux selects return-site alternatives for the actual processor and, in some cases, the instruction address. A test link to UD2 is deliberately not executable as a working call. Runtime ownership, lifetime, NMI unwind and mitigation handling remain open.

## The last reference

The later tests run against the original Liquorix 7.3.5-2 control kernel, not the new dedicated image. Its SHA-256 is `5e5946ac155d35a2427b05be7f0a58e1e008b2c576e4e1b03d3ebe9076d20040`. They use Broadwell-v2 and EPYC-Milan-v1 TCG guests, two vCPUs. The AFK reference pin is `c7ae8f629b716f77177ab46d6576bf422a993640`. The relevant common, worker and GPU files were compared with the observed upstream head `8713ea86d992fa4c798acbe9569537c524de72e5`; this is not a full upstream merge or audit.

A misc device can disappear from the namespace while its file references survive. The channel test duplicates a descriptor, closes admission and checks that the remaining descriptor still receives the shutdown error. Release follows the last close. The original diagnostic failed because ioctl number 2 collided with FIGETBSZ. A private test command fixed the harness, not the stream protocol. That failure stays in the record.

A hostcall has a similar problem. A service can close and reopen before a waiting caller sees the close. Cancellation belongs to the request, not just the open count. Sequence checking prevents an old reply from becoming the new reply. The tests exercise actual user-copy failure and retry, but do not force the precise close/reopen scheduling race or a stalled user copy. Some drain and reader observations are eventual completion, not proof that a particular waiter had already slept.

Physical page identities need a longer lifetime than the file descriptor that published them. AFK already has an orderly XNU UNMAP and GPU resource-release protocol. The normal-RAM experiment deliberately excludes unpinned GEM/PFNMAP and refuses ordinary published UNPIN. It retains published pins until a trusted test owner retires them. No real XNU consumer or DMA engine is present. We cannot ship this as a replacement GPU ABI. Actual resource ownership and acknowledgment, mapping and DMA quiescence must be reviewed before integration.

Linux's synchronous CSD callbacks can run before asynchronous ones. An empty synchronous callback is not proof that a previously queued asynchronous callback has completed. The kick diagnostic closes admission and waits for actual claim release before its final barrier. It observed a pending claim at closure, then completion; it did not force the drain to sleep or exercise its timeout. AFK's existing task reference before worker wake and stop/put sequence is retained.

The combined test cancels the real hostcall before draining the actual x86 adapter. Its entry is Linux-compiled, not XNU. Only one worker is involved, and there is no full common provider teardown or actual foreign pin consumer.

## The packet that was not ours

AFK wakes the idle task when it queues a packet. If the packet arrives before the task is published, the idle condition must also see the pending queue. The common candidate now does that. The queue length uses the Linux lockless accessor; admission, cap and insertion share the queue lock.

The first test passed on Milan and returned EIO on Broadwell. The revised fixture waits for a tagged packet's actual TX callback and checks its own queue and drop deltas. Both pass. We also observed an unrelated IPv6 frame on Broadwell. That establishes a real confounder, not the exact cause of the old EIO. The prequeued idle callback returned in 386,329 and 383,044 ns respectively, rather than waiting five seconds. These are individual emulator observations, not latency benchmarks.

The actual strict clock admission still refuses both models. We did not force TSC flags. The independent idle test invokes the body through the real execution adapter, not the native clock conversion. Live idle races, queue saturation, worker ownership, multiple producers, hotplug and failed-init cases remain open.

## Keep the laboratory out of the product

Every temporary checker now has a recorded path, introduction, integration hooks, purpose and removal method. Prefer an external test harness. The result 41 permission probe is still linked in the development image, though disabled by default. It needs a reviewed removal before a clean product build. Do not remove native tools like objtool or security checks under the name of cleanup.

The distribution plan is equally ordinary. Keep the maintained source, patches, configurations and build recipes in a compact Git repository. Keep complete corresponding source in versioned archives and qualified binaries in separate release assets. Debug symbols and diagnostic kits are separate. A clean build must not depend on our private laboratory. A release needs component identities, authenticated checksums, actual licenses and tested recovery. The Linux and XNU licensing boundary is not erased by packaging both kernels together. No installer format, download size or release date is claimed.

See the [distribution plan](../../../../docs/maintainers/distribution-plan.md) and [release checklist](../../../../docs/maintainers/release-checklist.md).

## Evidence and next work

These SHA-256 values identify the retained result receipts, not public binary downloads.

- Result 41: `b3f716d1f1922ffeb37bca9673a15db8e2d54f56a36ce93f2276232ef6dc1e5e`
- Result 42: `bf5a3ab58b57fa1f2f7a43f35df283395659903daea0e83294ca101398238cb0`
- Result 43: `44ea2a1476b494d3090057786f4655c20248aa2801f12c63234ec4c963541e6b`
- Result 44: `0423c3b64996d2287dc3db5fb2b2d46e3ada9f0e6e2258dd74d1e2023def83ff`
- Result 45: `afe4d9d7943333d7c636c4610b85ef77b186a2b81406ab3651f25d88a70ace04`
- Result 46: `b77a6e4c8f0b181d7b030a9c8e11228452d8fc866bc85f8657f83ae53f9e329f`
- Result 47: `d3659e087c0605ccf59501e1f4fafea1211fcb3f06a16c09f79947d7eee3c530`
- Result 48: `1dfc79489cf98ad35c8ac88c0f919ec08944f8776876fc45d4e0a478ce0f9c28`
- Result 49: `e3b93403ff4af6c7ce514dd4de1711b8d1bbfdc44e375fb5acd9f8c1cf2596d5`
- Result 50: `c9f490ac1b201e044dc80a791aca3dce30101b705a91d421f61aacdcb68b0bdb`

Two of eight scoped desktop milestones remain complete (25%). All five P0 HOLDs remain open. DP362 is not promoted. The dedicated image contains the permission probe; the later service candidates have not been integrated into it. No real hosted XNU entry, full Fusion boot, physical qualification or distribution clearance. Next: integrate the reviewed common service lifetime and producer ownership contracts without weakening clock or entry admission.

[DP361 baseline and report index](../README.md).
