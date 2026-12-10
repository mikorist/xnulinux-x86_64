# DP361: The first complete shared Monterey build

December 10, 2026. A thematic account of the transition from a verified standalone Monterey kernel to the first complete build of the proposed shared Hosted and Fusion implementation. It is not an additional numbered chapter or a claim that the hosted system has booted.

## The question changed

The important question at this point was no longer whether XNU could run on a PC in an isolated guest. The DP361 reference had answered a useful part of that question. We had a reconstructed Monterey kernel, an ordered list of 1,114 link objects, and a small owned Darwin program that could run as PID 1 after mounting an HFS root. Intel and AMD standalone observations belonged to their own scopes. The work was hardly finished, but the reference was something substantial enough to use as a control.

The question was whether we could take that working kernel into an ordinary Linux-hosted system without inventing another operating environment on the way.

This distinction matters. A successful diagnostic kernel can contain a carefully bounded entry, do something useful, and return. A system running ordinary Darwin must instead continue into the scheduler, memory management, Mach IPC, BSD and its real userspace. It needs the services and resource lifetime of a system that keeps running. The fact that the first kind of experiment works says surprisingly little about the second.

Build15 made this mistake easy to see in retrospect. Its checked bootstrap return was a real result. Independent observations established the terminal state of the bounded experiment. Separate native-memory work established certain data-aperture and ownership properties. None of those results was wasted, but extending the same bounded experiment into a desktop would have made every next subsystem dependent on an inappropriate lifecycle.

The project chose a different use for the evidence. Keep the useful work, keep the known-good standalone control, and stop requiring a diagnostic successor for every ordinary system dependency. The task was not to make the bootstrap experiment more impressive. The task was to remove the obstacles between the existing Monterey kernel and Darwin PID 1 in the intended environment.

## One system, two ways in

The two development paths are not two competing ports. Hosted starts from an existing Linux installation; Fusion has a dedicated Linux and boot configuration and, later, installation and Recovery work of its own. Both need the same kernel-side semantics and ordinary host interfaces wherever those contracts actually match.

That is why the AFK-surf reference matters. Its general product model puts the PC hardware and Linux resources under Linux ownership and runs a separate XNU kernel as the operating environment. But the ARM64 implementation is not a ready-made x86 machine provider. x86 entry, memory and interrupt assumptions must be checked against real x86 implementations and the actual Linux target.

The reviewed Beringia project offered an x86 reference for that missing part. It was already an implementation to study, not a reason to assume that its reported environment, newer XNU version or protection assumptions would apply unchanged to Monterey. The maintainer selected the direct co-kernel direction. Claude prepared a separate candidate based on the pinned references and the existing shared loader, retaining the normal protection requirements. The candidate included 66 hosted machine-layer patches adapted to Monterey and the existing DP361 variants.

Reusing actual source was preferable to writing an unrelated backend merely because we had already spent time on other experiments. The reuse decision did not close the execution or memory HOLDs. It gave us a coherent candidate that could be tested against the working system we already had.

## A cloud build is not a target build

Claude's handoff was unusually useful because it described the limits of the work as well as the work itself.

The hosted series applied to DP361. Both Linux modules compiled in the cloud. Strict symbol-table checks found no missing imports against the available target metadata. None of those observations established that the patched XNU would compile, and none meant that an actual target module had been produced.

The cloud build used vanilla Linux 7.3.5 with the target configuration. Liquorix, however, was not simply another release name on an identical header tree. Configuration conversion removed options that the target knew about, and GCC 13.3 was not the GCC 14.2 compiler used for the installed kernel. The binary vermagic was different. A module can have a perfectly good list of exported symbols and still have been compiled with the wrong declarations and data layouts.

The handoff was a good candidate for independent work, not the final result. The integrator needed to reconstruct the inputs locally and test the things that the original implementation environment could not test.

There was also an ordinary practical problem with moving between environments. A manifest can tell us that the files named in it survived transfer. It cannot tell us that a file which was never put in the manifest was transferred. We checked the manifest, both complete recorded diffs, and the hosted series list independently. The checks agreed. This established that the recorded candidate had arrived intact, but not that the original cloud environment contained nothing else.

That distinction became important almost immediately.

## The header that had not gone missing

The first real compile failed on a missing `sys/reboot.h`. A new C translation unit was being built with a retained recipe from a neighboring existing unit. The natural suspicion was a missing file in the candidate transfer.

The header was present in the original Monterey checkout. It was also present in the reconstructed source and in the full generated export tree, with the same content hash. Only the reduced build tree lacked it.

The older DP361 reconstruction work had a reason to retain those reduced trees. Each one preserved the precise inputs needed to reproduce a particular historical object. That was excellent for reproducing that object. A newly added translation unit, however, might need an include that the old unit had never seen. Reproducibility for an existing unit and completeness for a different unit are not the same thing.

We used the original version-matched headers as a fallback and left the old include order alone. No header was invented and the compiler was not told to pretend that the missing file did not matter. The first failure disappeared.

Then the compiler found a better problem. The shutdown function existed in Monterey and in the linked DP361 reference, but its declaration belonged to the BSD-private build context. The new consumer was a Mach unit. A per-unit compile experiment confirmed the scope mismatch. The actual integration correction used the original function signature at the narrow internal boundary rather than importing the full BSD-private declaration context across the kernel.

A second new unit had a diagnostic thread that never returned. Monterey already had a way to describe that property. The build treated the missing annotation as an error, so the appropriate correction was the annotation, not disabling the error. A third new unit required another original external header absent from its inherited reduced recipe.

There were more ordinary differences. A formatting declaration that existed under the XNUPOST conditional needed to be visible to its new caller. A clock-interrupt declaration inherited from a different XNU version had the wrong return type. The NVRAM aggregate revealed a numeric format mismatch and a C++ named-return optimization diagnostic. Each was investigated in the version-matched code, corrected in a separate integration stage and compiled again with the original diagnostic policy.

Six source files changed for these reasons. We did not replace the proposed execution architecture to make them compile. The negative compiler logs remain part of the evidence. A failed build is worth keeping when it explains which assumption failed.

## The old objects count, too

The tempting shortcut after compiling all directly edited files is to put them into the previous link list and call the result a new kernel. That works only when the unchanged objects are actually independent of the changes.

This candidate also changed shared headers. The retained dependency inventory showed many consumers of those headers, including units whose source text had not been edited. Some were generated Mach RPC units. Others were ordinary IPC, scheduler, VM and kernel components. Their source versions still belonged to DP361, but their compile inputs no longer did.

The integrator followed the recorded dependency set rather than guessing from filenames. The replay helper checked the original object and input hashes before staging a unit, carried forward the retained compiler arguments and source variant, supplied the intended header versions, and kept each result in its own directory. A build-helper defect involving a relative generated-source path was corrected without changing the generated source. An assembler check found a dynamic-library path difference; the actual library content matched the retained toolchain hash, so the recorded assembler procedure could continue without a compiler substitution.

By the time this work finished, 183 current-source objects had compiled successfully. Of the original 1,114 DP361 inputs, 179 were replaced and 935 remained byte-verified retained objects. Four additions included the earlier P1 unit and the three new units. The final link list therefore contained 1,118 objects. The actual changed-header references that were inspected all matched the intended versions.

The result was not an independent clean-environment reconstruction of every source generator. It was a complete incremental build from the retained, verified DP361 object and recipe inventory. That distinction is important for anyone trying to repeat the work outside this laboratory.

## The linker is a useful witness

A source export declaration does not itself create a usable KPI symbolset. Reusing the previous binary symbolset unchanged would have ignored the new disk-service exports.

The original Monterey metadata scripts were run against the patched source. Their output differed from the retained reference by precisely the three intended symbolset additions. The alias list did not change. Inspection of the actual linked Mach-O subsequently confirmed the new entries in the unsupported KPI set. The original kextsymboltool executable was unavailable, so we retained that limitation rather than claiming that every kext-linking step had been qualified.

The strict linker then consumed the 1,118 hash-verified inputs. It reported the same two warnings as the preceding R90 link and returned zero. No undefined symbols remained. There was finally a single actual kernel binary containing the candidate implementation.

A kernel that links is still not a kernel that boots. We had a control for that.

## Keep the control boring

The R90 standalone regression was deliberately ordinary. The same one-vCPU Broadwell-v2 TCG machine, memory allocation, GRUB configuration and owned HFS root were used again. The changed variable was the linked kernel. No hosted Linux module was loaded.

At the scheduled 85-second screen capture the kernel had reached the BSD network initialization. At the 100-second observation the HFS root was mounted, the owned PID 1 had been loaded, and its familiar success marker was visible. The marker remained at 120 seconds. The screen also reported Supervisor Mode Execute and Access Protection enabled.

Those observations answer a narrow but crucial question. The candidate kernel still performs the previously demonstrated standalone function. They do not prove that every hosted branch will behave correctly. The initial values of both hosted hooks were confirmed to be zero in the image; the fixture did not use the hosted loader, but no direct runtime readback of those values was made. The capture time is an observation bound in software emulation, not a physical boot benchmark. The host ended QEMU after the observation, not by exercising the new hosted shutdown path.

We kept the actual test because it makes the next failure easier to understand. If a later hosted attempt fails, there is now a version-matched standalone binary and result with which to compare it.

## Build against the machine we actually have

The remaining module work was not another cloud symbol audit. It was a real target compilation.

Even here, the first attempt uncovered a practical staging mistake: the x86 FKI wrapper included a parent FKI header which the reduced module stage had not copied. The integrator completed the source input set from the existing central tree and the recorded candidate overlay. The first failure remained in its own receipt. No module source was changed to accommodate the staging mistake.

The second attempt compiled fki.ko in the installed Liquorix 7.3.5-2 header tree using the actual GCC 14.2 toolchain. Strict MODPOST passed. The resulting FKI symbol table was then supplied to the xnu.ko build, which passed too.

The new module vermagic matched the target. Independent inspection of the actual module files found 156 FKI imports and 51 XNU module imports, all present in the appropriate export tables. The same four objtool notes from the earlier FKI candidate remained. Both modules were unsigned. No signature enforcement was altered, and no module was loaded.

That is the first complete shared Monterey build. Not a first hosted boot.

## Why this is a useful milestone

The candidate we have now is more valuable than a report that merely says all the patches applied. It contains a linked XNU kernel, actual target Linux module binaries, compiler and linker evidence, version-matched input receipts, the original failed attempts and a direct standalone control. The component build identities can be checked without relying on an agent's recollection of what happened.

The engineering result also explains where the next work belongs. The unresolved problem is the actual hosted lifecycle: the execution and memory contracts, resource ownership, the service path to the existing Darwin PID 1, and correct shutdown and teardown. Module signing, source provenance and the applicable GPL/APSL boundary still require their existing reviews. Hosted and Fusion are separate validation environments despite their common source. Intel and AMD have independent runtime requirements. An unsigned module is not an invitation to disable protections.

A complete build is a good place to write down what we know. It is not a good place to declare victory.

The project's collaboration helped here because implementation and verification were deliberately separate. Claude could deliver a substantial candidate despite lacking the local compiler environment. GPT could reconstruct the exact local inputs, challenge the recorded result and resolve real compile failures rather than treating the handoff as either automatically correct or automatically defective. The maintainer controlled the selected architecture and the limits of candidate execution.

The evidence, not either assistant's confidence, is what survived the handoff.

[Technical report and artifact identities](../2026-12/dp361-interim/reports/2026-12-10-first-complete-shared-monterey-build.md) | [Previous thematic account](dp361-shared-monterey-module-integration.md).
