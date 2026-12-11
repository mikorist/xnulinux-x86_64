# Source tree guide

The following paths were inspected in the pinned Apple XNU 8020.140.41 checkout. They describe the upstream source layout, not a new public fork directory structure.

| Path | Area |
| --- | --- |
| osfmk/i386/ and osfmk/x86_64/ | x86 machine-dependent code (vendor-specific paths require review) |
| osfmk/kern/ | Mach kernel services and startup |
| osfmk/vm/ | Virtual memory |
| osfmk/ipc/ and osfmk/mach/ | IPC and Mach interfaces |
| osfmk/prng/ | Random subsystem |
| bsd/kern/ and bsd/vfs/ | BSD initialization and VFS |
| bsd/pthread/ | Kernel pthread interface |
| bsd/net/, bsd/netinet/, bsd/skywalk/ | Networking |
| iokit/ | IOKit and DriverKit interfaces |
| libkern/ and libsa/ | Kernel runtime and bootstrap |
| pexpert/ | Platform expert |
| config/ and makedefs/ | Configuration and build rules |
| EXTERNAL_HEADERS/ | External interface headers |

This repository also contains the [AFK FKI reference](../fki-ko/README.md), [loader reference](../xnu-ko/), [XNU patches](../xnu-patches/) and [tools](../tools/). The pinned ARM64 sources in this tree and the matched x86_64 development binaries have distinct provenance. The [December 11 report](../research/2026-12/dp361-interim/reports/2026-12-11-shared-monterey-component-verification.md) identifies the shared x86_64 build.

The pinned source is not a place for undocumented experiments. Keep source provenance and architecture-specific patches separate.

The fork now contains [targets/monterey](../targets/monterey/) with a declarative identity descriptor, not a second XNU source tree. The approved layout reserves targets/tahoe and targets/future for subsequent work. CP628 compares a separate Tahoe source reference; the upstream path table above describes Monterey, not a verified Tahoe build map. See [version targets](version-targets.md).
