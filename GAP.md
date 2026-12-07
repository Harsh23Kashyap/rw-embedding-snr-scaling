# Gap

Paper: Lin, Sussman, Ishwar, "Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings", arXiv 2109.04526v1 (IEEE TNSE 2022).

## Demonstrated

- Theorem 1 gives closed forms for the limiting positive and negative co-occurrence counts of DeepWalk-style random walk embeddings on a connected graph, and Proposition 1 gives the unconstrained minimiser X* = ln(n_plus / n_minus) (GramErgoPMI).
- Fig. 8 shows 1D-SNR against n (100, 200, 500, 1000) on two-community planted-partition SBM graphs with epsilon smoothing 1/(10n). In the linear regime (p = 0.6, q = 0.06) 1D-SNR grows about tenfold over that range for ErgoPMI and SC. In the logarithmic regime (p = 9 ln(n)/n, q = 2 ln(n)/n) the text calls it "relatively steady across different n" and reads this as convergence to a fixed distribution.
- Assumptions: two balanced communities, d = 2, w = 8, k = 5. The number of graph realizations behind Fig. 8 is not stated. The concentration claim is empirical; Section 6 says there is no theoretical guarantee.

## Reproducible here

GramErgoPMI and SC are closed-form, so both reimplement in NumPy and SciPy and run on a laptop CPU at the paper's sizes. VEC, ErgoVEC (Keras training) and NucGramErgoVEC (Hazan's algorithm) are not reproduced. No code or outputs were released, so the baseline is a reimplementation checked against values read off Fig. 8.

## Weakness

The "steady in the logarithmic regime" reading rests on 4 sizes spanning one decade of n, where the expected degree 5.5 ln(n) rises only from about 25 to about 38 (a factor of 1.5). Over such a short range, steady and slow growth look the same. Our read-off values show ErgoPMI rising from about 79 to about 96 (about 21%) between n = 100 and n = 1000. If 1D-SNR tracks expected degree in both regimes, the two regimes differ only in how fast degree grows, not in kind, and the log-regime curve keeps rising at larger n.

## Prior work

Not searched at quick depth. Within the paper, Section 6 lists the missing theory for concentration as open. The closest result already met in the reading is the paper's own choice of the logarithmic regime "just above the exact recovery threshold" (Section 4.1), which ties the regime to degree growth of order ln(n).

## Outcomes

- Useful: 1D-SNR in the logarithmic regime has an elasticity with respect to mean degree whose 95% interval lies above 0.25 over a wider n range (100 to 3200), which says "steady" is a short-range effect.
- Tie: the elasticity is inside the equivalence margin around 0, which supports the paper's reading at the wider range.
- Failure: the reimplementation does not reproduce the linear-regime ordering and growth on the development slice, in which case the extension is not run.
