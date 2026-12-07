# Exposure ledger

What has been looked at before the seal, so later readers can judge what the design was tuned on.

| Date | Data seen | Seeds | Used for |
|---|---|---|---|
| 2026-12-02 | Fig. 8 values read off the paper's images | none (paper) | Reported column of BASELINE_FIDELITY.md |
| 2026-12-02 | Development slice: 1D-SNR of ErgoPMI and SC, n in {100, 200, 500, 1000}, both regimes, 5 graphs per cell | 9000 to 9004 | Baseline verdict, choice of 1D-SNR form, discriminating-power check, cohort size |
| 2026-12-02 | Unit tests on graphs of 40 to 100 nodes | 0 to 3 (n of 40 and 60 only) | Code checks; no 1D-SNR value from these was used in design |

Evaluation cohort seeds 0 to 12 at n in {100, 200, 400, 800, 1600, 3200} (log) and {100, 200, 400, 800, 1600} (linear) have not been run. Seed 3 at n = 60 appears in a unit test; n = 60 is not an evaluation size.
