# Research update: CP976-CP995

November 29, 2026. Reviewed chronological documentation only.

## Current qualification boundary

Historical CP602 reproduction increased from 1,097 to 1,099 of 1,114 inputs (98.65%), including 1,095 independent source-stage inputs; 15 remain retained. The CP985 historical link is distinct from the experimental standard integer header replacement, which reached owned diagnostic PID 1 under ordinary Intel-model TCG UP on both development hosts at CP982.

## Chronology

| Checkpoint | Result and scope |
| --- | --- |
| CP976 | PASS (notice classification); HOLD (grant). Both hosts matched 13 remaining header identities. Eleven have explicit license or public-domain wording; stdint.h is copyright-only and refcnt_internal.h has no explicit notice. No legal acceptance. |
| CP977 | PASS (sampled provenance); HOLD (grant). Nine official snapshots across seven XNU versions, 36 file queries; matching root APSL 2.0 text does not establish individual grants. Missing paths recorded, not inferred. |
| CP978 | PASS (compile). Separate Clang standard integer header alternative: 255 ordered inputs, unchanged nondebug content and 31 relocations on both hosts. Debug identity and broader ABI/runtime remain unqualified. |
| CP979 | PASS (ABI probe). 386 compile-only comparisons per host, zero differences; registration tables 1016 and 1296 bytes. No global ABI or runtime acceptance. |
| CP980 | FAIL (initial command generation); PASS (corrected link). Both separate 1,114-input links succeeded; all 35 section contents match respective controls, full kernel hashes differ. No boot or license acceptance. |
| CP981 | PASS (fixture build); incomplete (boot deferred). Separate diagnostic packages verified on both hosts; owned root unchanged. No runtime result at this checkpoint. |
| CP982 | PASS (scoped runtime). Ordinary Broadwell-v2 TCG UP on both hosts reached owned HFS root and one owned PID 1 PASS, 92.35 and 91.61 seconds, no panic or FAIL marker. Not native AMD, hosted, SMP, actual provider behavior or production launchd. |
| CP983 | PASS (input reconstruction); incomplete (provider sources and generated headers). 330 distinct inputs, 70 additional filtered XNU headers matched on both hosts; four generated MIG headers and two adapted C sources pending. |
| CP984 | PASS (lineage). Both adapted provider sources and four generated MIG headers reconciled; all 330 dependency identities mapped. No provider compile, semantic or legal acceptance. |
| CP985 | PASS (historical reproduction). Both provider objects reproduced byte-for-byte, including debug bytes, and both complete CP602 links matched. 1,099 regenerated, 1,095 independent source-stage, 15 retained. No new runtime or legal clearance. |
| CP986 | PASS (nondebug comparison); FAIL/HOLD (ordered dependencies). Four strict compiles succeeded; section, relocation and symbol comparisons matched. Support unit order differs at 21 positions with same 327-entry multiset; synch order matches. Alternative objects are not historical objects. |
| CP987 | FAIL (two full trace assertions); PASS (scoped causal review); HOLD (order). Explained 21 changed include positions; one MIG dependency absent from entered-header trace in both views. No verifier weakening. |
| CP988 | PASS (dependency explanation); HOLD (acceptance). Controlled compiler probes explain availability-only MIG dependency; ordered lists independently reproduced. Prior failed assertions and CP986 HOLD retained. |
| CP989 | PASS (record layout comparison); HOLD (runtime/order). 1,074 support and 920 synch layouts per view per host, zero differences. Not provider/core ABI or actual psynch behavior proof. |
| CP990 | PASS (startup input lineage); incomplete (source). 390 of 391 input identities mapped on both hosts; modified startup source not qualified. No compile or runtime. |
| CP991 | PASS (scoped source lineage); HOLD (semantic and ancestry review). Five exact parent links, two unmatched; archived lineage reviewed on Intel host only. No source change or compile. |
| CP992 | FAIL (initial archive object identity); PASS (two-unit preparation). Excluded mismatched HFS recipe; 36 additional filtered headers matched on both hosts, six unresolved. Modified source review remains open. Non-active epoch prototype tested separately. |
| CP993 | PASS (five header identities); HOLD (modified header). Four generated DriverKit headers and one pinned HFS header matched; one unresolved header. No patch applied or runtime. Non-active epoch journal rotation and retry tests passed. |
| CP994 | PASS (exact recipe identity); incomplete (modified inputs). Exact historical HFS object and 349-entry dependency manifest identified; three additional filtered headers matched; modified header and source remain pending. Initial archive scan issue corrected. Non-active manifest display tests separate. |
| CP995 | PASS (LLVM provenance); HOLD (distribution and acceptance). Both hosts matched pinned LLVM source, installed standard integer header and license texts; Apache-2.0 WITH LLVM-exception wording confirmed. No new compile, runtime or historical promotion. |

## Remaining gates

- Complete historical source regeneration and clean-source qualification.
- Independent alternative-header acceptance, CP986 ordered dependency HOLD, unresolved refcnt header grant, provider lifecycle and actual psynch behavior.
- Source provenance, notice applicability, attribution and distribution review; no disputed source or binary artifacts included.
- AMD clock return, timer delivery and admission; native hosted Monterey, SMP and physical qualification remain separate.
- Technical review remains open from CP498; last closed regular review CP497. At CP995, 24 complete recorded windows and 18 subsequent records (498 primary evidence identities) are accounted for, not technically closed.
- Epoch tooling remains non-active; no release or new physical test.

## Primary evidence identities

These SHA256 values identify reviewed private primary evidence records, not public replay bundles.

| Checkpoint | SHA256 |
| --- | --- |
| CP976 | `2301adb9c8b122ce29514d46c9c583115fa23bf4b3a4a79ef6a48f894a30febf` |
| CP977 | `c00c9c2a1b36dcfb9f5fe7acd35629bde0b8382164b7563f60241e672cdd5925` |
| CP978 | `8fd60c13d08c601cd56d7dc48a223e48acd8f650272f233b944fa495b700d76d` |
| CP979 | `0669f95d1ec16d37044fcd631d18d36a219f8cc85e58f9e4a959d99ff58b2371` |
| CP980 | `da155bc65a53011ac4b8e20305b7b5200cace01e5654580d689486a8bf1ed5a3` |
| CP981 | `b403bd198b2c7a07d4522127d1eb3a05395c22ef96ae09bfdb4523866c9cc206` |
| CP982 | `2e5740cc946e591a955a586fcee86a2f622e97d6fce3d51f70bc3052bca8159b` |
| CP983 | `3cb04412b1da42e8e7a9bf73fd45d751b95d30b603e07e261d83850bf98ef83e` |
| CP984 | `204a50914694eb0166ec9cb046b77ad5e220d7629c8d417399956b302d2815ea` |
| CP985 | `f48ba03eb59e43bd191bbf014300a32677ed1aae3dedc082d76d8e81f25e85fb` |
| CP986 | `b865d4dcfbf1128ee73dda86ddc54f4314136f0fb6a07b1c6d6e321d31bf84e7` |
| CP987 | `061c54e4a4425c9cb551f39a891e72c0571885d7fdf0cacd1d575af3828fbb95` |
| CP988 | `2448a86fdb5f1c20ae955bbdbc56da65b7cf1e4c062c3a85214e3b50c922e48e` |
| CP989 | `029e2110af94ab1fe01be43553b8ea6bab1a53ea440bd75137e48a037b6b8e7b` |
| CP990 | `3298813a7b5bbb0026b96c74d62c50dacc534185abe29ec5b00e649c7841d28d` |
| CP991 | `00c8a7f4f96606a7bd0e627bd67a6443f35820952a0615dc9e8914b44b3c5806` |
| CP992 | `29dafb86fee38c47e451b0a4a25066fa5b269c40b2e59512a7827ceccd49a4f1` |
| CP993 | `77d3aef1633de8b168dc500d5c2a632a57f67cc48133d0ac8f6907008e363608` |
| CP994 | `358d5f18434f6f72741591307aaf741ad83960f2ecc4ab51e6d05226b28ba7b3` |
| CP995 | `c77e21744a9c703bdfab75e82b6d8d7e2061050c5f2119221344ed7e6e3488ec` |
