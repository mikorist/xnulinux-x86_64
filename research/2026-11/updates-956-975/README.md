# Research update: CP956-CP975

November 28, 2026. Reviewed chronological evidence; documentation only.

## Current qualification boundary

Historical CP602 reproduction increased from 1,091 to 1,097 of 1,114 inputs (98.47%), including 1,093 independent source-stage inputs. Seventeen historical objects remain retained. Exact CP602 relinks remain separate from the new functional candidate.

A separately authored experimental pthread registration replacement now compiles, links and reaches the owned diagnostic PID 1 console on both development hosts under Broadwell-v2 TCG UP. The original disputed registration object is absent from those separate link candidates. This is not a clean-source, complete pthread/psynch, native AMD, SMP, hosted, production launchd or distribution qualification. The new source has not received independent provenance and license acceptance; no formal clean-room certification is asserted.

## Chronology

| Checkpoint | Result and scope |
| --- | --- |
| CP956 | Two IIG dispatch-family objects independently regenerated, 173 and 323 ordered dependencies. Both complete links match CP602. 1,093 regenerated, 21 retained. No new runtime tests. |
| CP957 | IOUserServer IIG object independently reproduced, 337 ordered dependencies; exact CP602 relinks. 1,094 regenerated, 20 retained. No live service or module qualification. |
| CP958 | IOService IIG object independently reproduced, 338 ordered dependencies; exact CP602 relinks. 1,095 regenerated, 19 retained. No live provider qualification. |
| CP959 | Eight previously unmapped power-management header origins matched on both hosts. Initial plan/parser and verification syntax errors corrected without weakening checks. No compile or relink. |
| CP960 | Two modified power-management sources reconstructed from pinned inputs and historical patches without fuzz or offset. Source identity only. |
| CP961 | Two power-management objects independently reproduced with 423 and 470 ordered dependencies; both complete relinks match CP602. 1,097 regenerated, 17 retained. |
| CP962 | Reconciled historical HFS license texts, subsequent-version provision and Berkeley notice wording. Applicability and attribution review remain open; notices retained. |
| CP963 | Verified UniXNU pinned repository license and contribution policy relevant to a header. Header authorship/import provenance remains open. |
| CP964 | Static dependency audit of 1,114 inputs found five definitions in the disputed registration object, three referenced definitions and three consumer objects; no alternative definitions. Simple omission is not justified. Initial empty-symbol diagnostic parsing corrected. |
| CP965 | Exact disputed source blob appears in five historical Apple releases with root APSL 2.0 text and eighteen releases in the newer mirror without root or kern-directory license notice. In five matched release-tree pairs the sole difference is the legacy LICENSE file. Individual grant applicability remains open. |
| CP966 | Established initial independent functional requirements and six planned test groups from pinned interfaces and consumer evidence. No implementation or new tests. |
| CP967 | Verified 26 provider and 63 callback callable members against archived layouts; identified matching historical startup artifact and associated recipe. Static preparation only. |
| CP968 | Authored a separate experimental registration candidate. First compile failed on a missing type declaration; corrected header inclusion yielded compile PASS on the Intel host. Ryzen source and binding inventory matched, compile not yet run there. |
| CP969 | Independently reconstructed 255 compile inputs and compiled on both hosts; separate 1,114-input links replaced only the disputed registration object. Both links passed with two inherited warnings. Full object and kernel hashes differ. |
| CP970 | Unchanged candidate passed 72 synthetic control-flow cases per host (144 total), including missing callback checks. Mock interface shapes are not actual ABI or provider runtime proof. |
| CP971 | Nondebug section contents matched; historical linker warnings and BSS size/alignment unchanged. Relocation counts matched, full records not yet compared. |
| CP972 | All 31 nondebug relocation records matched. Kernel segment geometry retained, but changed image lengths invalidate reuse of the original diagnostic fixture. No boot. |
| CP973 | Separate candidate-specific diagnostic boot fixtures built on both hosts with existing loader and runner source unchanged and verified owned root image. Boot deferred to preserve the interactive handoff reserve. |
| CP974 | Real standalone Broadwell-v2 TCG UP boots reached one owned PID 1 PASS marker per host, no reported panic or FAIL marker, in 92.09 and 91.61 seconds elapsed. Both runners completed normally. No actual provider regression or production launchd qualification. |
| CP975 | Verified 255 candidate compile-input source hashes and notice classifications on both hosts: 242 XNU, 11 libpthread, one UniXNU and one new source. APSL 2.0 wording in 240 inputs; remaining classifications or grant review open. No legal clearance. |

## Remaining gates

- Complete historical source regeneration (17 retained inputs) and clean-source qualification.
- Actual pthread provider behavior, negative registration, thread-context lifetime and psynch regressions.
- Independent source and license review, original replacement licensing and other transitive dependency obligations.
- AMD clock return, timer delivery and ordinary AMD-model admission; native hosted Monterey and separate target/version gates.
- The oldest technical review window CP498-CP517 remains open; last closed regular review CP497. There are 23 complete review windows and 18 subsequent records; 478 primary evidence hashes have been verified. Chronological publication does not close technical review.

No new physical test, release, proprietary artifact, source integration or distribution approval. Earlier historical records and the ARM64 reference remain unchanged.

## Primary evidence identities

These SHA256 values identify the reviewed private primary evidence records; they are not downloadable replay bundles.

| Checkpoint | SHA256 |
| --- | --- |
| CP956 | `8d6ced2f43b0b8fd852ed32505a24fd8a2fb44ccb8afd29d3773f29dfc288c7f` |
| CP957 | `dc876bed2e97c36d3c196fffb01c237e73cc737500c659e2eeb8ea2c92558821` |
| CP958 | `4a310986293d42623bdb3c94ce7e890d3385bdc0d72505fe5aca78f7bc9bc84d` |
| CP959 | `24f3f8bd967cd3d9cc0297117f3fd76c036f8b8fd08c9c50f0957680e62971bf` |
| CP960 | `1c491819ec1327654d8d754ae1515ae5ca305da54a4806ecfa619dba18bf1304` |
| CP961 | `32ec399d91a10929b4c73468a202b64f82c22181b23012e66715a0fe987c27a9` |
| CP962 | `a140a6a63289320cd6bea53615e64076b61f9d9f1ed39138e57841e2669d380c` |
| CP963 | `18de4d72d3e0a097720b20c51bbe660c769648fcd0fbe52cfd3868241b7ab43f` |
| CP964 | `a6757e9fcfd2b0821975e99fce533d31068abce2490d5bd620faf0d8d9bda074` |
| CP965 | `553f0d7eeff91bf4a7ff0e79fc1afcd8df040ef3cd3a1b6d71b0080584d9361a` |
| CP966 | `f5b54f6620e28e6be82dac4f88f1ea7f31b22dc05dcd020a924033f32a3f613c` |
| CP967 | `00b9e417b18d3caa368993cd37c424718af13b3356e9852ee2eb3c8e681c42bb` |
| CP968 | `a248e873189581b6d103fc4232c5bbd286a24df343e5930c400f08a606724abc` |
| CP969 | `73c8ca25f8603c16631a1e6546b53444034f4fcbdda84b80fbeae5e0397cd6bf` |
| CP970 | `988f9e6d88c3b876d7097744f937ae5bc86026d65e3fd6b6f0267797b0b086d5` |
| CP971 | `2b7a3e06c60c38da0d56320ac33089d731f293f86b321332ba80368c1b44f7d1` |
| CP972 | `0662d53e6aa37791e1a4c9c407b30fdbbcc3679185a8fafab0d982839a66383b` |
| CP973 | `6e04a67940edb27095663a6d5db12fc8eababdd1f67e00d1230f5b59180e8dfa` |
| CP974 | `b147c1fcdf77965b393068c47dfc13922cf4bb296d08695151f8504f223b9553` |
| CP975 | `da8b81c0fe5fb407ff9812dc1c71c2d83b3937da865aab07ac6d0b320d9e18c7` |
