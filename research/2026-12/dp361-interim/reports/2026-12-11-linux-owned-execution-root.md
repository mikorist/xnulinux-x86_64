# A Linux-owned first execution root

December 11, 2026. An unnumbered DP361 development update. No new release, physical qualification, or change to the publication count.

## What ran

Claude developed the first execution-root implementation on the existing Linux/FKI integration, and OpenAI Work independently reviewed the source and retained evidence. The accepted development baseline is `shared-execution-root-20261211`, Linux tree `8858e5aa54cdfafcbf229679d2dddcaa0345b5c9`.

In cloud QEMU TCG (two vCPUs), Linux published a root built from a validated first-loan image in Linux-owned pages. The original loan PML4 was cleared before the synthetic payload ran. Each PTI-on and PTI-off run completed 32 synthetic hostcalls from loaned code, with the executing CPU acknowledging the flush before the loan was released. A separate entry regression passed with PTI enabled. PCID was off; INVPCID and x2APIC were not qualified. These are guest kernel-execution results, not a Monterey boot or bare-metal qualification.

The foreign page-fault control ended the interval with `-EFAULT`. The CR3 negative control changed bit 3 at the same physical root address; the mismatch was detected at exit. Seven Linux arch/MM and ten FKI objects compiled with W=1. The complete downstream loader link remains open. FKI ABI 5 and Linux64 wire ABI 9 are unchanged.

## What has not run

The production worker still refuses direct Monterey entry after preparing the first root. The test used hexadecimal `0x830` (2096) and synthetic replies. The actual Monterey mailbox uses decimal 830 (`0x33e`). No Monterey request has completed and resumed through this provider.

The current review identifies eight open production issues: MMU notifier acknowledgment, historical offline CPU retirement, failed-publication rollback, Linux task-MM revalidation, direct Monterey entry and later pmap transitions, the real mailbox round trip, resumable page faults, and acknowledged recall while guest IRQs are masked. See the [qualification matrix](../../../../docs/qualification-matrix.md#current-status) for the exact scope. A development-only cleanup defect is also recorded in the private engineering evidence.

## Artifact identities and limits

| Item | Recorded identity |
| --- | --- |
| Development receipt | `13ce071feb15c45161936f00c942b70f5a0478706c816196b30ff65fb2ccc477` |
| Linux tree | `8858e5aa54cdfafcbf229679d2dddcaa0345b5c9` |
| Inherited Monterey kernel | `67db656f2597e4272f837a7c6f08367114d18ac0c037f766d45983be0a73cb98` |

The original xroot bzImage (build #3) survives; its original vmlinux and System.map do not. The retained symbol files belong to build #4, the separate entry regression. The candidate's manifest was checked against the stored artifacts; the independent review did not rerun the guest. The [earlier component report](2026-12-11-shared-monterey-component-verification.md) describes a different stock-target module pair and firmware package.

The first physical target remains the Core i5-7500T. No physical Fusion or actual hosted Monterey execution has been qualified. The project continues to preserve applicable Linux and CPU protections on Intel and AMD. Development tests are not part of the production runtime.

Sources: [AFK-surf/xnulinux](https://github.com/AFK-surf/xnulinux/tree/583b9a1e08b3af0f697031c3c7078c930d71162a), [Beringia](https://github.com/cxgreat2014/Beringia/tree/39980d4b397360cd65b0adeff35b8fd8b68dacc5), [Apple XNU](https://github.com/apple-oss-distributions/xnu/tree/27b03b360a988dfd3dfdf34262bb0042026747cc). The independent [Tahoe port](https://github.com/surprizeattackxx-dotcom/xnulinux/commit/4ba77c84f90dbe7273de22fe2e470df07664a34c) reports KVM boots with PTI inactive, under a different execution contract; see the [author's clarification](https://github.com/AFK-surf/xnulinux/issues/10#issuecomment-7622138479).
