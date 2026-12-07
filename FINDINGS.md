# Findings

Paper: Lin, Sussman, Ishwar, "Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings", arXiv 2109.04526v1 (IEEE TNSE 2022). Question: in the logarithmic SBM regime (p = 9 ln(n)/n, q = 2 ln(n)/n), does 1D-SNR stay "relatively steady across different n", as the paper reads Fig. 8 over n = 100 to 1000, or does it rise with mean degree once n spans 100 to 3200?

## Primary result

Inconclusive, leaning toward growth. Over 78 log-regime graphs (13 per size, n = 100 to 3200), the elasticity of GramErgoPMI 1D-SNR on observed mean degree is beta = 0.625, 95% bootstrap interval [0.518, 0.733]. The interval lies above 0.25, which the sealed rule calls "supported". The protocol also set a precision floor of 0.10 on the interval half-width, and the run reached 0.108, so by the package standard the headline is inconclusive rather than supported.

Per-cell means show the same direction: GramErgoPMI 1D-SNR goes from 78.6 at n = 100 to 109.8 at n = 3200 (13 graphs each), while observed mean degree goes from 25.0 to 44.4.

This differs from the paper's reading, and the setup differs too: the paper's figure covers 4 sizes up to n = 1000, where expected degree rises by a factor of about 1.5; this run covers 6 sizes up to n = 3200 and fits on observed degree. Our development slice over the paper's own range gave a smaller log-regime beta of 0.285 (5 graphs per cell, expected degree), which is closer to the paper's "steady".

## Control

Spectral clustering on the same 78 graphs: beta = 0.388, 95% interval [0.259, 0.508], also above 0.25 under the sealed rule (half-width about 0.125, also above the 0.10 floor). GramErgoPMI has the higher mean 1D-SNR in 5 of 6 log-regime cells; the exception is n = 100 (78.6 against 83.3).

## Mechanism check

Linear regime (p = 0.6, q = 0.06, 65 graphs, n = 100 to 1600): GramErgoPMI beta = 0.977, interval [0.948, 1.002], inside the pre-set band [0.85, 1.15]; spectral clustering beta = 0.961, interval [0.928, 0.993]. So 1D-SNR tracks mean degree almost one for one where the paper reports growth, which is what lets the log-regime beta be read as a degree effect.

## Baseline

The NumPy reimplementation reproduced Fig. 8 on a development slice (seeds 9000 to 9004, 40 graphs): 16 of 16 cells within 30% of values read off the figure, largest gap 8%. Two setting choices the paper does not state were fixed on that slice: keep the 2 largest eigenvalues clipped at 0, and project onto the unit vector between centroids (log error 0.24 against 8.06 for the printed formula over the 8 linear cells).

## Checks on the result

- Independent validator (standard library and numpy, no producer code): 18 of 18 checks passed; it recomputed the primary beta to within 1e-9 of the run. 6 of 6 corrupted copies of the outputs were rejected.
- Clean rerun in the same locked environment: 143 of 143 graphs bit-identical, beta difference 0 on all four elasticities.
- 0 of 143 graphs had a non-finite 1D-SNR.

## What failed

- The precision floor: half-width 0.108 against the planned 0.10. The power analysis before the seal projected 0.098 from a development residual SD of 0.087, so the fresh-seed spread was somewhat wider than planned.
- The fresh-seed log beta (0.625) is about twice the development estimate (0.285). The two fits differ in degree measure (observed against expected) and n range (up to 3200 against up to 1000). Which of these drives the gap was not investigated.

## Limits

- Values for the paper's Fig. 8 were read off the plot, so the baseline match is to plot precision. The paper does not state how many graphs sit behind each point.
- Only GramErgoPMI and spectral clustering were run. VEC, ErgoVEC and NucGramErgoVEC were not reproduced.
- Only two balanced communities, d = 2, w = 8, k = 5. Nothing here speaks to other block structures.
- The validator recomputes from the stored graph outputs; it does not regenerate graphs. Regeneration is covered only by the rerun of the producer code.
- 13 graphs per size is small; a larger cohort would be needed to clear the floor.

## Unrun

- A larger fresh cohort to clear the precision floor; not designed or sealed.
- A split of the dev-versus-fresh gap by degree measure and n range.
- Literature search for prior scaling results on 1D-SNR in sparse SBMs (quick depth).
