# Ideas

## Candidates

1. Degree elasticity of 1D-SNR. Extend the logarithmic regime to n = 3200 and fit the slope of ln(1D-SNR) on ln(mean degree) in both regimes. If the slope is near 1 in both, "concentration" versus "convergence in distribution" is one mechanism (degree) running at two speeds. CPU minutes, uses only the reproduced methods.
2. Realization count. Repeat Fig. 8 with 20 graphs per cell and report between-graph spread, to see whether the log-regime differences between ErgoPMI and SC (about 7 units at n = 1000 as read) exceed realization noise. Cheap, but descriptive only.
3. Rank rule sensitivity. Compare rank-1 against rank-2 PSD projection of X*, since the paper's rank wording is inconsistent (abstract rank 1, conclusion 1 or 2). Answers an ambiguity rather than a scientific question.
4. Unbalanced communities. Section 6 names two balanced communities as a limitation; rerun Fig. 8 with a 30/70 split. Changes the 1D-SNR weighting, so needs a new endpoint definition.

## Novelty check

Not searched (quick depth). The closest paper met in the reading is the reproduced paper itself (arXiv 2109.04526v1), whose Fig. 8 covers n up to 1000 and does not fit any scaling law to 1D-SNR.

## Chosen hypothesis

Candidate 1. Mechanism: for both SC and GramErgoPMI on a planted-partition SBM, the within-community spread of a node's embedding along the centroid line shrinks with that node's degree, while the centroid gap stays fixed once p/q is fixed. So 1D-SNR should scale with mean degree d_bar in both regimes. In the linear regime d_bar grows like n; in the logarithmic regime like ln(n).

Prediction: the elasticity beta = d ln(1D-SNR) / d ln(d_bar) is positive in the logarithmic regime over n = 100 to 3200, and the linear-regime beta (mechanism check) is near 1.

Outcomes that can be told apart:
- Supported: log-regime beta 95% interval lies above 0.25.
- Paper's reading supported: log-regime beta 95% interval inside (-0.25, 0.25).
- Inconclusive: anything else, including an interval that straddles 0.25.
