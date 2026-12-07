# Environment

Python 3.13.14 (uv picked it from the pin `>=3.12,<3.15`), numpy 2.3.5, scipy 1.16.3, pytest 8.4.2. Lockfile: environment/uv.lock (uv 0.11.31).

Fresh machine (macOS or Linux, CPU only):

    cd environment
    uv sync --frozen
    cd ..
    environment/.venv/bin/python -m pytest -q tests

The runner imports `prt.integrity` from the study toolkit (the `prt` package) for seal checks and receipts; if the toolkit lives elsewhere, put it on PYTHONPATH (scripts/run_extension.py is sealed, so its TOOLKIT constant is not edited). No downloads, credentials, network or GPU are needed: all graphs are generated from seeds.
