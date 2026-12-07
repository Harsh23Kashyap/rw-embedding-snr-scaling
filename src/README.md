# src

rwembed.py: NumPy implementation of the two methods reproduced from the paper, GramErgoPMI (Theorem 1 ergodic limits and the Proposition 1 PMI solution, rank-2 projection keeping the 2 largest eigenvalues clipped at 0) and spectral clustering, plus SBM graph generation and the 1D-SNR score (projection onto the unit vector between community centroids). Sealed in results/freeze.json; do not edit.

Tests: `environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests` from the package folder.
