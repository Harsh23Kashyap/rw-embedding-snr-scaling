# Baseline fidelity

Sections Reported, Ours and Tolerance were written on 2026-12-02 before the baseline ran. Verdict was added after.

## Reported

Fig. 8 of arXiv 2109.04526v1 (Section 5, "Concentration of embeddings"): 1D-SNR against n for ErgoPMI (GramErgoPMI) and spectral clustering (SC). Values below were read off the figure images, so each is approximate to the gridlines. The number of graph realizations per point is not stated for Fig. 8.

| Regime | n | ErgoPMI | SC |
|---|---|---|---|
| linear | 100 | about 240 | about 300 |
| linear | 200 | about 440 | about 580 |
| linear | 500 | about 1215 | about 1520 |
| linear | 1000 | about 2300 | about 3020 |
| log | 100 | about 79 | about 82 |
| log | 200 | about 81 | about 78 |
| log | 500 | about 86 | about 79 |
| log | 1000 | about 96 | about 89 |

Text claims: in the linear regime 1D-SNR grows with n and SC is above ErgoPMI; in the logarithmic regime 1D-SNR is "relatively steady across different n".

## Ours

- No code or outputs were released, so this is a NumPy reimplementation (src/rwembed.py) run on a development slice only: graph seeds 9000 to 9004 (5 graphs per cell), the 4 sizes above, both regimes, 40 graphs in total. These seeds are never reused in the evaluation cohort.
- Same settings as the paper: two equal communities, epsilon smoothing 1/(10n), d = 2, w = 8, k = 5, SC from the top 2 eigenvectors of D^-1/2 A D^-1/2 scaled by sqrt(n).
- Setting choices the paper does not state: the rank-2 PSD projection keeps the 2 largest eigenvalues of X* and clips negatives to 0; SC runs on the smoothed graph; no Procrustes alignment (1D-SNR is rotation invariant).
- The printed 1D-SNR formula projects onto the unnormalised centroid gap, which makes it scale dependent. We compute both the printed form and the unit-direction form the text describes ("empirical variance ... when projected onto the line"). Decision rule fixed now: the form whose linear-regime values are closer to the reported table (sum of absolute log ratios over the 8 linear cells) is used from here on.

## Tolerance

The baseline counts as reproduced if all of these hold for the chosen 1D-SNR form, using the mean over the 5 development graphs per cell:

1. Linear regime: SC above ErgoPMI at all 4 sizes.
2. Linear regime: mean 1D-SNR at n = 1000 is at least 5 times the value at n = 100 for both methods (reported ratio about 9.6 and 10.1).
3. Log regime: ratio of n = 1000 to n = 100 between 0.8 and 1.6 for both methods.
4. At least 12 of the 16 cells lie within 30% of the read-off value (30% covers the plot-reading error and the unknown realization count).

If 1 to 3 hold and 4 fails, the scale differs but the ordering reproduces; that is recorded as a partial match and the extension uses ratios, not absolute values.

## Verdict

Run 2026-12-02 through the heavy lock: `scripts/baseline_dev.py results/dev`, exit 0, 40 graphs, records in results/dev/dev-baseline.jsonl, log in results/dev/dev-baseline.log, table in results/dev/dev-baseline-summary.txt (its first "cells within 30%" count of 8 is a counting bug in that one-off summary that OR-ed two booleans; the corrected count, 16 of 16, is the first line of results/dev/power-check.txt). Evidence label: actual local execution, development slice only.

1D-SNR form: the unit-direction form scored a sum of absolute log ratios of 0.24 over the 8 linear cells, against 8.06 for the printed form, so the unit-direction form is used from here on.

Mean over 5 development graphs per cell (unit-direction form):

| Regime | n | ErgoPMI ours (reported) | SC ours (reported) |
|---|---|---|---|
| linear | 100 | 233.8 (about 240) | 307.9 (about 300) |
| linear | 200 | 476.8 (about 440) | 610.2 (about 580) |
| linear | 500 | 1194.6 (about 1215) | 1535.4 (about 1520) |
| linear | 1000 | 2356.1 (about 2300) | 3038.0 (about 3020) |
| log | 100 | 80.0 (about 79) | 83.9 (about 82) |
| log | 200 | 84.7 (about 81) | 81.4 (about 78) |
| log | 500 | 84.0 (about 86) | 79.1 (about 79) |
| log | 1000 | 92.0 (about 96) | 84.4 (about 89) |

1. SC above ErgoPMI in the linear regime at 4 of 4 sizes: holds.
2. Linear ratio n = 1000 to n = 100: ErgoPMI 10.1, SC 9.9 (both at least 5): holds.
3. Log ratio n = 1000 to n = 100: ErgoPMI 1.15, SC 1.01 (both in 0.8 to 1.6): holds.
4. Cells within 30% of the read-off value: 16 of 16 (largest gap 8%, linear ErgoPMI at n = 200): holds.

Within tolerance: the reimplementation reproduces Fig. 8 for ErgoPMI and SC on the development slice. The match also supports the two unstated choices (keep the 2 largest eigenvalues clipped at 0; unit-direction 1D-SNR), though 5 graphs per cell cannot rule out other choices that give similar values.
