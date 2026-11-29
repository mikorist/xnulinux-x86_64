# FKI latency and deadline delivery

Isolated QEMU TCG diagnostic guest measurements. No physical Intel/AMD, real-time guarantee, production scheduler, or whole-system CPU claim. DP007 and DP008 are different workloads; compare only within a run.

![DP007 generic versus typed FKI latency](dp007-fki-dispatch.svg)

DP007: 100,000 calls per variant, sequential batches. Task CPU 147.184 ms versus 106.274 ms. No complete raw samples retained.

![DP008 ABBA deadline percentiles](dp008-deadline-percentiles.svg)

DP008: four 50,000-event ABBA blocks, 100,000 per variant. Calls 200,002 versus 100,002; guest task CPU 1.438 versus 1.319 s. P99 62.164 versus 60.112 us, P99.99 304.634 versus 230.738 us, maximum 1602.892 versus 309.665 us. Single boot; no independent repeat or physical speedup claim.

![All four saved histograms](dp008-histograms.svg)

Exact saved bucket counts, inclusive upper bounds of 1, 10, 50, 100, 1000 and 10000 us, plus overflow. Unequal bucket widths; not a probability density. Zero shown at baseline; log10(count+1) transform.

![Correlated extreme observations](dp008-correlated-tails.svg)

Each event has four measured values. Phases have different clock domains/boundaries; do not add them or infer complete attribution. In particular the A event 0:44646 is not explained by the three displayed phase measurements. Ten highest RAW lateness events per variant retained, not the full sample sequence. P99.99 is nearest rank 99,990 of 100,000, not the maximum.

[Machine-readable retained measurements](measurements.json) includes DP007 and DP008 aggregate data, exact histogram counts, all 20 extreme events, and source evidence SHA256 hashes. No private logs or executable artifacts.
