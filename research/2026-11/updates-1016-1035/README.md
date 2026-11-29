# DP017 to DP036 research update

November 29, 2026. Scoped research evidence only; no installable release or source distribution clearance.

## DP017

Fresh diagnostic Monterey image reached the later KDP admission rejection on Milan TCG UP; Broadwell owned PID1 passed in 92.10 s. Clock return was inferred, not directly observed; AMD timer and ordinary admission HOLD.

Primary evidence SHA256: `de1fa0f12a25ee625f2258b24c8d0245f8446aaea032e7705bc512dcf7922b7c`

## DP018

Read-only debugger observation directly confirmed Milan clock_init return and LAPIC selection on one host. CPU publication remained withheld; no timer interrupt before the preserved admission panic. Dual-host clock requirement still open.

Primary evidence SHA256: `485a1e1b58cd3f0229273834561c7a8680429f0183c905b88d404c24f9e63d03`

## DP019

Direct Intel LAPIC timer handler entry/return observed in Broadwell TCG UP; Ryzen resource inventory timed out, so no peer launch. AMD timer delivery remained HOLD.

Primary evidence SHA256: `c19f03f6971843d2cfda434f497eed1993bc6180a3058cead9df3d0cc737df2a`

## DP020

Independent Milan-model clock return on the Ryzen development host matched the first host. Original dual-host diagnostic clock-return scope PASS_SCOPED; actual AMD timer delivery and ordinary admission remain HOLD.

Primary evidence SHA256: `7837e00b045a6d7d98001ac35b7389a15a5a34e9c9c794675a7243e29f91e66a`

## DP021

Real CPUID in both TCG CPU models found no ApplePV interface or debug/coredump capability. The KDP ordering and interrupt-disabled admission rejection remain documented; no unsupported hypercall or admission change.

Primary evidence SHA256: `16b48e9a8fc9151e50051fbd09a9d3b608973a0861296778e7eb14f976e7b49b`

## DP022

Exact HFS protected-media fallback fixture: 1,024 cases per compiler, 768 rejects and 256 permitted metadata callbacks each. Cleanup simulated; no disk or hosted runtime proof.

Primary evidence SHA256: `fa6c5310ea94705fe6aa17cc1fcb7dae3391ce6fca1b0f9f6f203596f54a18ed`

## DP023

Historical HFS registration retry fixture reproduced duplicate converter initialization/allocation callbacks after failure. Successful repeat rejected. Source extraction initially failed encoding validation, then exact byte-range extraction passed. No real kernel leak quantified.

Primary evidence SHA256: `4c6a8503e0d957443020fe27e7e598682ce4d99f7197861f1213b5c932a9cf1c`

## DP024

Separate atomic one-shot resident HFS registration candidate: 60 fixture scenarios, 960 overlapping rejects and 960 terminal replays, no duplicate initialization; native translation unit compiled without new undefined imports. No teardown or concurrent kernel qualification.

Primary evidence SHA256: `53dcbfda07c4ff908e677d336110e41329f2dc1f4e4746f816a2d62c5a642969`

## DP025

Strict link of 1,114 inputs with one HFS object replaced; initial boot plan rejected 44 KiB LINKEDIT growth, then exact aligned rebase passed. Intel-model owned PID1 with HFS root reached in 92.08 s. Historical object and license gates unchanged.

Primary evidence SHA256: `fb5d4a7bce02f26647f397d6bb6b44b2186298147507bde4dfc13506f6876b58`

## DP026

Original converter reference bodies tested with host allocation and pthread mutex adapters: 2,048 resident and 2,048 external balanced pairs. Converter cleanup leaves resident record and mutex; actual hosted teardown HOLD.

Primary evidence SHA256: `a1a6fe5ed3fe53bcf2ef980827a5c14e226ac8ffd1a5778b47a7f12cc2856a1c`

## DP027

Actual guest FKI quiescence: 64 sessions closed, 64 timers canceled, 64 allocation/free and mapping pairs, 16 loan revocations, zero active. Initial remembered symbol manifest hash rejected; actual ordinary exports verified.

Primary evidence SHA256: `60f45eb98600c9927df23a07e94e9da41da04805dd5eea357b7d3ba3b4317fb2`

## DP028

Private source-backed IPC metadata: 64 joined Linux workers, 16,384 balanced claim/release pairs, 16 retirements. Initial adapter type mismatch corrected; no native Mach rights or ports.

Primary evidence SHA256: `e5f7f94685382d0c22020db77000a8589436fff109dd4f0f99b883783d792833`

## DP029

Actual Linux worker sleep/resume preserved selected private thread ownership in 56 checks, with 44 committed results, eight discarded, four intentional service errors and 104 elapsed samples. No native context switch.

Primary evidence SHA256: `143b7178e3a902d4c84076a64af33faacfa843a470c4c640fe256d4550bc3771`

## DP030

168 current Linux stack/RSP checks across 56 sleep/resume observations; two distinct 16 KiB stacks per cycle. No native stack handoff or pmap implementation.

Primary evidence SHA256: `70a92ee425383abb0a20194562dddc53c5e88a3d0813a745517f62aa36798d26`

## DP031

Two workers used actual FKI data pages: 56 reads, 52 writes, four pages freed and eight vmap/vunmap pairs. Read-only service policy rejects, not hardware fault proof; native vm_map/pmap still open.

Primary evidence SHA256: `487cabffd94b05d80ee8b4744a2b6f9f40349f41e82add8fc021da1312175e96`

## DP032

Fixed open Monterey Mach-O with six original Libplatform routines ran via host C ABI in two Linux guest children: 512 valid and 32 invalid vectors. RX text, no Darwin process startup or syscall dispatch.

Primary evidence SHA256: `283c8ba890786a48c53f909fd1dce826db7c809f6e3c22cc69460e3f83daee76`

## DP033

Fixed Mach-O consumer combined six Libplatform routines and actual historical PID1-only hostcall transport: 64 sessions, 128 service calls, 128 valid probe invocations, 580 harness checks. Not current FKI dispatch.

Primary evidence SHA256: `f7a2301b9cb516632a25a85f678ddd87db9fb4ce7c26d4c5613c47dcd00df1eb`

## DP034

Historical FKI loan provider/controller reused unchanged: 32 children read actual loan-backed data via Mach-O code, 96 full-page checks, 64 mismatch rejects, 160 expected fault controls. Current provider integration still open at this checkpoint.

Primary evidence SHA256: `c842eabfbcaa91fcd81595452a85cade30bd3d301a46ea09f3df89f15842b0d0`

## DP035

Current FKI provider supplied fixed read-only capability and clock snapshots to 16 Linux children executing RX Mach-O. Sixteen invalid-domain, read-only upgrade, busy and stale controls each; no general userspace dispatch.

Primary evidence SHA256: `ba64acb4695a9cde7a219c8059dfd3268426128e00667bc173d2f88056aebe9c`

## DP036

Ten prepublication setup cancellations on current FKI provider, including after loan creation, then 16 normal Mach-O child regressions. 21 allocations/frees, 26 closes, 17 loan create/revoke pairs, zero active. Actual cleanup failure recovery remains open.

Primary evidence SHA256: `c731c2fbfc8fad22ea02d6372c199ffac018481cf9d8a340e1bd16847cd1edfb`

## Remaining boundaries

Historical reproduction: 1,099 of 1,114 regenerated, 15 retained, 1,095 independently reconstructed source-stage inputs. AMD timer delivery and ordinary admission, physical hosted execution, native Darwin process startup and service dispatch, native pmap, HFS teardown, source licensing and public clean build remain open. Monterey active, Tahoe preparation gated, Golden Gate research only, ARM64 unchanged.

The intended installed product is one coherent XNULINUX directory containing only necessary qualified kernel/runtime components. Reproduction recipes retain pinned sources, patches, toolchain, commands, hashes and evidence; reuse and regeneration are preferred to redundant artifacts. No arbitrary installation size target or measured production performance claim.
