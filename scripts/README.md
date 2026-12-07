# scripts

- run_extension.py: the sealed extension runner (PROTOCOL.md). `run [OUT_DIR]` runs all 11 cells (6 log-regime sizes, 5 linear-regime sizes, 13 seeds each), writes one gzip receipt per cell and then the elasticity analysis to OUT_DIR/summary.json. It refuses to run if any sealed file changed.
- baseline_dev.py: the development-slice baseline against Fig. 8 (seeds 9000 to 9004). `baseline_dev.py OUT_DIR`.

run_extension.py imports prt.integrity from the study toolkit (the `prt` package). Its TOOLKIT constant is a path on the original laptop; elsewhere, put the toolkit on PYTHONPATH (`PYTHONPATH=../../toolkit`). The file is sealed, so do not edit the constant.

    PYTHONPATH=../../toolkit environment/.venv/bin/python -B scripts/run_extension.py run "$(mktemp -d)/extension"
