# Paper selection

Checked 2026-12-02. Speed-first shortlist of 2 candidates (Harsh, 1 Dec): take the first that passes the feasibility gate. Candidate list from OpenAlex author A5036913803 (Boston University), works 2019 to 2026.

Chosen paper: Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings (candidate 1).

## Candidate 1: Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings

- Venue and year: IEEE Transactions on Network Science and Engineering, 2022 (DOI 10.1109/tnse.2022.3208520, published 2022-09-21 per OpenAlex). Preprint arXiv 2109.04526 v1, 9 Sep 2021.
- Authors: Christy Lin (Division of Systems Engineering, Boston University), Daniel Sussman (Department of Mathematics and Statistics, Boston University), Prakash Ishwar (Division of Systems Engineering and Department of ECE, Boston University). Ishwar is last author. Affiliations are from the author block in the arXiv source (main.tex).
- Open access: https://arxiv.org/abs/2109.04526 (arXiv non-exclusive distribution license 1.0).
- Code: no code link in the arXiv abstract page or anywhere in the arXiv source (searched for "github" and "available at"). No license to read. The reproduced path is reimplemented from the paper's equations with NumPy and SciPy (pip), so no third-party code is copied.
- Data: synthetic two-community stochastic block model graphs generated from parameters the paper states (n = 100, 200, 500, 1000; linear regime p = 0.6, q = 0.06; logarithmic regime p = 9 ln(n)/n, q = 2 ln(n)/n; smoothing epsilon = 1/(10n)). No dataset license applies.

### Feasibility gate

| Check | Result |
|---|---|
| Authorship | pass: Ishwar is an author with a Boston University affiliation |
| Access | pass: full text and LaTeX source on arXiv |
| Artifact | pass with a caveat: no released code; the reproduced algorithms have closed forms (Theorem 1 ergodic limits, Proposition 1 PMI solution, spectral clustering), so a NumPy reimplementation is direct |
| Data | pass: synthetic SBM, parameters stated in Section 4.1 |
| Compute fit | pass: CPU only. GramErgoPMI needs 8 dense n by n matrix products and one symmetric eigendecomposition; at n = 1000 that is about 8e9 floating point operations per graph, seconds on a laptop. Estimate for 4 sizes, 2 regimes, 2 methods and 20 graphs each: under 10 minutes per run, so a run plus its clean rerun fits in 30 minutes |
| Scale | pass: the paper's own sizes (n up to 1000) fit; no scaling down needed |

Excluded from the reproduced path: VEC and ErgoVEC (Keras SGD training, convergence depends on tuning per the paper's own conclusion) and NucGramErgoVEC (Hazan's algorithm, 1000 iterations, slow per the paper). These are skipped, not reproduced.

Reproduced result: Fig. 8, 1D-SNR versus n for GramErgoPMI (labelled ErgoPMI in the figure) and spectral clustering in the linear and logarithmic regimes, with the claim that 1D-SNR grows with n in the linear regime and stays comparatively flat in the logarithmic regime.

### Substance scores

| Criterion | Score |
|---|---|
| Scientific value (30) | 20: a closed-form, randomness-free version of random walk embeddings with a testable concentration claim |
| Centrality (25) | 18: Ishwar is senior author; statistical learning on networks is in his listed interest "Statistical Signal Processing and Machine Learning" |
| Headroom (20) | 14: the logarithmic-regime claim ("relatively steady") is stated from 4 sizes with no stated number of graph realizations for Fig. 8, so more sizes and seeds can test it |
| Scale invariance (15) | 14: the paper's sizes run on a laptop |
| Application and fit (10) | 7: NumPy and SciPy only, synthetic data |
| Total (100) | 73 |

## Candidate 2: On Neural Collapse in Contrastive Learning with Imbalanced Datasets

- Venue and year: IEEE International Workshop on Machine Learning for Signal Processing (MLSP), 2024 (publication date 2024-09-22 per OpenAlex).
- Authors per OpenAlex: Thuan Doan Nguyen, Ruijie Jiang, Shuchin Aeron, Prakash Ishwar, Donald R. Brown.
- Not assessed further: candidate 1 passed the gate first, so open access, code, license, compute fit and scores were not checked. No gate result is claimed for it.

## Why the winner won

Candidate 1 was the first to pass the gate. Its primary result is a deterministic, closed-form computation on synthetic graphs, which suits a NumPy experiment testing a sample-size (graph-size) claim on a CPU, and it needs no training, no downloads and no timing measurements.
