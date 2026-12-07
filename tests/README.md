# tests

test_rwembed.py: 6 tests: ergodic limits against stationary marginals, 1D-SNR invariance, per-seed determinism, elasticity recovery on a known slope, the runner's seal and overwrite refusals, and a tiny end-to-end run. Sealed with the code.

    environment/.venv/bin/python -B -m pytest -q -p no:cacheprovider tests
