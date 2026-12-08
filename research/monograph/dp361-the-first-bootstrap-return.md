# The first bootstrap return

December 8, 2026. A thematic DP361 monograph entry, not a renumbering of the historical chapters.

There is a peculiar kind of success in kernel work that looks exactly like an ordinary shutdown. Linux prints a line, its init process runs, and the virtual machine powers off. The interesting thing is what had to happen before that line could appear.

At the previous reporting boundary we could link the XNU kernel, reconstruct its image and describe its early startup table. We could not yet say that Linux had run the new kernel. The distinction had cost us several builds.

Linux owns the PC. That is the design decision from which the rest follows. XNU must initialize its own structures without borrowing Linux's CPU state or treating the host's memory as an unowned machine. We had to make the first call finite, establish who held the resources on either side, and make a return mean something. It was not enough to get past an instruction.

The clock came first. Then we retired obsolete diagnostics from the candidate and checked that the loader still prepared the right image. One attempt refused entry. Build14 corrected the actual root claim and made it through the checked prefix. We observed its terminal owner state separately. That gave us a reference which could be kept rather than rebuilt every time a new dependency appeared.

Build15 was meant to get beyond that prefix. There was an apparent problem in the startup path: early SMR initialization seemed to lead to a memory allocator that belonged to a later stage. Following every possible call in the image produced thousands of functions. Had we treated the entire graph as the execution path, we would have made a much bigger change than the evidence justified.

This was also the first substantial implementation in the project with two different AI engineering collaborators. Claude took the bounded binary and source analysis and the integration package; GPT reviewed the handoff against the real workspace, retained the old build guards, checked the linked result and prepared the test. The owner ran the build and the guests. They were not three independent implementations and nobody got to vote a failing test into a successful one.

The earlier Build14 recipe gave Claude a useful reference. The conditional closure fell from 4,288 atoms to 94. In that configuration the original pre-VM SMR allocation path was sufficient. We did not need to invent a substitute allocator. The original startup dispatcher was still there, doing its job.

There is a point at which reading one more static report cannot tell you what the live machine will do. Conversely, executing the code does not make every assumption about fault recovery true. We used the established isolated test environment, retained the two refusal cases, and let the original success path run. The tests went through on the first Build15 attempt.

Linux reported a successful return. That return depends on the original dispatcher reaching the early lock phase and the logical pmap helper succeeding. Linux then ran its own PID 1 and shut down. The guest did not run the Darwin scheduler or launchd. Independent Build15 terminal-state and broader fault-path qualification still belong to the next work, not to a footnote that can be omitted.

This was not the day we booted a macOS desktop. It was the day a little more of the real XNU startup stopped being a hypothesis. That is plenty for one day's work.

[Technical report and retained evidence identities](../2026-12/dp361-interim/reports/2026-12-08-xnu-fusion-the-first-bootstrap-return.md).
