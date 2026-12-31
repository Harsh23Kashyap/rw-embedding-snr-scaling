# 1D-SNR of random walk embeddings in the logarithmic SBM regime

An independent reproduction and extension of one figure from Lin, Sussman and Ishwar, "Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings" (arXiv 2109.04526v1; IEEE Transactions on Network Science and Engineering, 2022), with a small website for exploring the results.

- [Live study and interactive explorer](https://harsh23kashyap.github.io/rw-embedding-snr-scaling/)
- [GitHub repository](https://github.com/Harsh23Kashyap/rw-embedding-snr-scaling)

## Question

The paper's Fig. 8 plots 1D-SNR against graph size n for GramErgoPMI and spectral clustering on two-community stochastic block models. In the logarithmic regime (p = 9 ln(n)/n, q = 2 ln(n)/n) the paper reads 1D-SNR as "relatively steady across different n" over n = 100 to 1000. Does it stay steady when n spans 100 to 3200, or does it rise with mean degree?

## Finding

Inconclusive, leaning toward growth. Over 78 log-regime graphs (13 per size, n = 100 to 3200), the elasticity of GramErgoPMI 1D-SNR on observed mean degree is 0.625, 95% bootstrap interval [0.518, 0.733]. The interval lies above the sealed 0.25 threshold, but its half-width (0.108) misses the planned 0.10 precision floor, so the headline is inconclusive.

- Control: spectral clustering on the same 78 graphs gives 0.388, interval [0.259, 0.508]. GramErgoPMI has the higher mean 1D-SNR in 5 of 6 log-regime sizes; the exception is n = 100 (78.6 against 83.3).
- Mechanism check: in the linear regime (p = 0.6, q = 0.06, 65 graphs, n = 100 to 1600) the GramErgoPMI elasticity is 0.977, interval [0.948, 1.002], inside the pre-set band [0.85, 1.15].
- The setup differs from the paper's: 6 sizes up to n = 3200 against 4 up to 1000, and a fit on observed rather than expected degree. Over the paper's own range, the development slice gave 0.285 (5 graphs per cell).

The full write-up is in FINDINGS.md. Every number shown on the site is listed with its evidence in CLAIMS.md and claims.json.

## What was done

- Reproduced: Fig. 8 for GramErgoPMI and spectral clustering, reimplemented in NumPy from Theorem 1 and Proposition 1 (no code was released with the paper). On a development slice of 40 graphs, 16 of 16 cells came within 30% of values read off the figure; the largest gap was 8%. See BASELINE_FIDELITY.md.
- Extended and measured: the log regime to n = 3200 with fresh seeds, under a protocol sealed before the run (PROTOCOL.md, results/freeze.json).
- Checked: an independent validator (standard library and numpy only) passed 18 of 18 checks and rejected 6 of 6 corrupted copies; a clean rerun gave 143 of 143 graphs bit-identical.
- Application: website/ lets you pick a regime, a size and a comparison cell, steps through sizes, shows one log-log chart per regime and exports the selected cells as JSON with provenance.

## Run it

Python 3.13 with uv, CPU only, no network after install.

    cd environment && uv sync --frozen && cd ..
    environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests
    environment/.venv/bin/python -B validate/validate_extension.py results/extension "$(mktemp -d)/validation.json"

The extension and its rerun need the study toolkit (the `prt` package) on PYTHONPATH for seal checks and receipts (scripts/README.md). Each run takes about 2 minutes of compute.

    PYTHONPATH=../../toolkit environment/.venv/bin/python -B scripts/run_extension.py run "$(mktemp -d)/extension"

Site (Node.js and npm):

    cd website && npm ci && npm run build && npm run check
    npm run preview

## Evidence labels

- clean rerun: the extension results (results/extension, results/extension-rerun, results/rerun.json).
- separately implemented local validation: results/extension-validation.json.
- actual local execution: the development-slice baseline (results/dev).
- locally QA checked: the website (qa/qa-report.json, 40 of 40 checks).
- unrun: a larger cohort to clear the precision floor; a split of the development against fresh-seed gap; a literature search; a screen reader session; a usability test.
- awaiting deployment: the hosted site.

## Limits

- Fig. 8 values were read off the plot, so the baseline match is to plot precision. The paper does not state how many graphs sit behind each point.
- Only GramErgoPMI and spectral clustering were run; VEC, ErgoVEC and NucGramErgoVEC were not reproduced.
- Two balanced communities, d = 2, w = 8, k = 5 only.
- 13 graphs per size is small; the precision floor was missed.
- Why the fresh-seed elasticity (0.625) is about twice the development estimate (0.285) was not investigated.

## Licenses and credits

Our code and text: MIT (LICENSE). The paper is cited, not copied; it is distributed under the arXiv non-exclusive distribution license 1.0. Third-party credits: THIRD_PARTY_NOTICES.md. Data and licenses: DATA_AND_LICENSES.md.

Built by Harsh Kashyap.

An independent study of "Ergodic Limits, Relaxations, and Geometric Properties of Random Walk Node Embeddings" by Lin, Sussman and Ishwar; not affiliated with or endorsed by its authors.

## Running the scripts from this repository

The scripts import one helper module, prt.integrity (file hashes and run receipts), which is included in vendor/prt/. Run them from the repository root with PYTHONPATH=vendor, for example `PYTHONPATH=vendor python3 -B scripts/<script>.py`. Where a command above sets PYTHONPATH=../../toolkit, use PYTHONPATH=vendor instead.
