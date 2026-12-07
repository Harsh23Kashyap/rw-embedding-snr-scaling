# Claims

Every sentence and number intended for the site or the email, with its evidence. Labels follow the package standard.

## C1

Over 78 log-regime graphs (13 per size, n = 100 to 3200), the elasticity of GramErgoPMI 1D-SNR on observed mean degree is 0.625, 95% interval [0.518, 0.733].

- Label: clean rerun
- Evidence: results/extension/summary.json#/primary/beta, results/extension/summary.json#/primary/ci95, results/rerun.json#/matched, results/extension-validation.json#/passed
- Display values: 78, 13, 100, 3200, 1, 0.625, 95, 0.518, 0.733

## C2

The interval misses the planned precision floor (half-width 0.108 against 0.10), so the result is inconclusive, leaning toward growth.

- Label: clean rerun
- Evidence: results/extension/summary.json#/primary/ci95, PROTOCOL.md
- Display values: 0.108, 0.10

## C3

GramErgoPMI 1D-SNR rises from 78.6 at n = 100 to 109.8 at n = 3200 while observed mean degree rises from 25.0 to 44.4.

- Label: clean rerun
- Evidence: results/extension/summary.json#/cells/log-100, results/extension/summary.json#/cells/log-3200
- Display values: 78.6, 100, 109.8, 3200, 25.0, 44.4, 1

## C4

Spectral clustering on the same 78 graphs has elasticity 0.388, 95% interval [0.259, 0.508].

- Label: clean rerun
- Evidence: results/extension/summary.json#/elasticity/log-sc
- Display values: 78, 0.388, 95, 0.259, 0.508

## C5

GramErgoPMI has the higher mean 1D-SNR in 5 of 6 log-regime cells; the exception is n = 100 (78.6 against 83.3).

- Label: clean rerun
- Evidence: results/extension/summary.json#/cells
- Display values: 5, 6, 100, 78.6, 83.3, 1

## C6

In the linear regime (65 graphs, n = 100 to 1600) the GramErgoPMI elasticity is 0.977, 95% interval [0.948, 1.002], inside the pre-set band [0.85, 1.15]; spectral clustering gives 0.961 [0.928, 0.993].

- Label: clean rerun
- Evidence: results/extension/summary.json#/elasticity/linear-ergopmi, results/extension/summary.json#/elasticity/linear-sc, PROTOCOL.md
- Display values: 65, 100, 1600, 0.977, 95, 0.948, 1.002, 0.85, 1.15, 0.961, 0.928, 0.993, 1

## C7

The NumPy reimplementation matched Fig. 8 in 16 of 16 cells within 30% on a 40-graph development slice, largest gap 8%.

- Label: actual local execution
- Evidence: results/dev/power-check.txt, BASELINE_FIDELITY.md
- Display values: 8, 16, 30, 40

## C8

On the development slice over the paper's own range (n up to 1000, expected degree), the log-regime GramErgoPMI elasticity was 0.285.

- Label: actual local execution
- Evidence: results/dev/power-check.txt
- Display values: 1000, 0.285, 1

## C9

An independent validator passed 18 of 18 checks and rejected 6 of 6 corrupted copies; a clean rerun reproduced 143 of 143 graphs bit-identically.

- Label: separately implemented local validation
- Evidence: results/extension-validation.json#/passed, results/extension-validation.json#/corruption_tests, results/rerun.json#/graphs_compared, results/rerun.json#/matched
- Display values: 18, 6, 143

## C10

VEC, ErgoVEC and NucGramErgoVEC were not reproduced, and a larger cohort to clear the precision floor is unrun.

- Label: unrun
- Evidence: PROTOCOL.md, SELECTION.md
- Display values: none

## C11

Log-regime cell means over 13 graphs each (observed mean degree, mean 1D-SNR): n = 100: degree 25.0, GramErgoPMI 78.6, SC 83.3; n = 200: degree 28.9, GramErgoPMI 79.4, SC 76.1; n = 400: degree 32.8, GramErgoPMI 87.6, SC 81.3; n = 800: degree 36.5, GramErgoPMI 97.4, SC 89.4; n = 1600: degree 40.5, GramErgoPMI 100.9, SC 91.6; n = 3200: degree 44.4, GramErgoPMI 109.8, SC 99.6.

- Label: clean rerun
- Evidence: results/extension/summary.json#/cells, results/rerun.json#/matched, results/extension-validation.json#/passed
- Display values: 13, 100, 25.0, 78.6, 83.3, 200, 28.9, 79.4, 76.1, 400, 32.8, 87.6, 81.3, 800, 36.5, 97.4, 89.4, 1600, 40.5, 100.9, 91.6, 3200, 44.4, 109.8, 99.6, 1

## C12

Linear-regime cell means over 13 graphs each (observed mean degree, mean 1D-SNR): n = 100: degree 32.5, GramErgoPMI 253.0, SC 343.1; n = 200: degree 65.5, GramErgoPMI 469.0, SC 609.0; n = 400: degree 131.6, GramErgoPMI 934.0, SC 1191.5; n = 800: degree 263.2, GramErgoPMI 1895.2, SC 2406.9; n = 1600: degree 527.4, GramErgoPMI 3733.1, SC 4815.2. Spectral clustering has the higher mean in 5 of 5 linear cells.

- Label: clean rerun
- Evidence: results/extension/summary.json#/cells, results/rerun.json#/matched, results/extension-validation.json#/passed
- Display values: 13, 100, 32.5, 253.0, 343.1, 200, 65.5, 469.0, 609.0, 400, 131.6, 934.0, 1191.5, 800, 263.2, 1895.2, 2406.9, 1600, 527.4, 3733.1, 4815.2, 5, 1
