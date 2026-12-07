# validate

- validate_extension.py: independent validator written from PROTOCOL.md. It imports only the standard library and numpy, never the producer code. It recomputes counts, cohort membership, per-cell means and SDs and the four elasticities from the stored outputs, then checks that 6 corrupted copies are rejected. `validate_extension.py RESULTS_DIR OUT_JSON`.
- compare_rerun.py: compares results/extension with results/extension-rerun graph by graph and writes results/rerun.json (it refuses to overwrite an existing record).

    environment/.venv/bin/python -B validate/validate_extension.py results/extension "$(mktemp -d)/validation.json"

The validator does not regenerate graphs; regeneration is covered by the rerun only.
