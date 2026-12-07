"""Sealed extension runner: 1D-SNR elasticity with respect to mean degree (PROTOCOL.md).

Usage:
  python scripts/run_extension.py run [OUT_DIR]            all cells, one receipt per cell, then the analysis
  python scripts/run_extension.py cell REGIME N OUT_DIR    one cell (called by run)
OUT_DIR defaults to results/extension; a clean rerun passes a new directory such as results/extension-rerun.
"""
import json
import os
import subprocess
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLKIT = "../../toolkit"
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, TOOLKIT)

from prt.integrity import append_progress, check_seal, open_new, run_with_receipt  # noqa: E402

OUT = os.path.join(ROOT, "results", "extension")
SEEDS = range(0, 13)
CELLS = [("log", n) for n in (100, 200, 400, 800, 1600, 3200)] + [("linear", n) for n in (100, 200, 400, 800, 1600)]
METHODS = ("ergopmi", "sc")
BOOT_REPS = 2000
BOOT_SEED = 20261202


def require_seal(root=ROOT):
    seal = os.path.join(root, "results", "freeze.json")
    if not os.path.exists(seal):
        sys.exit("no seal at results/freeze.json; refusing to run")
    changed = check_seal(root)
    if changed:
        sys.exit("sealed files changed: " + "; ".join(changed))


def open_outputs(out_dir):
    with open_new(os.path.join(out_dir, "graphs.jsonl")):
        pass


def elasticity(deg, snr, groups, rng, reps=BOOT_REPS):
    """OLS slope of ln(snr) on ln(deg); 95% percentile interval from resampling graphs within each size group."""
    x, y = np.log(np.asarray(deg)), np.log(np.asarray(snr))
    groups = np.asarray(groups)
    members = [np.flatnonzero(groups == g) for g in np.unique(groups)]
    beta = float(np.polyfit(x, y, 1)[0])
    boots = []
    for _ in range(reps):
        idx = np.concatenate([rng.choice(m, size=m.size, replace=True) for m in members])
        boots.append(np.polyfit(x[idx], y[idx], 1)[0])
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return beta, float(lo), float(hi)


def elasticity_for(rows, method):
    beta, lo, hi = elasticity([r["mean_degree"] for r in rows], [r[method] for r in rows], [r["n"] for r in rows],
                              np.random.default_rng(BOOT_SEED))
    return {"beta": beta, "ci95": [lo, hi], "graphs": len(rows), "sizes": sorted({r["n"] for r in rows})}


def classify(ci):
    lo, hi = ci
    if lo > 0.25:
        return "supported"
    if lo > -0.25 and hi < 0.25:
        return "steady"
    return "inconclusive"


def run_cell(regime, n, out):
    from rwembed import one_graph
    path = os.path.join(out, "graphs.jsonl")
    for seed in SEEDS:
        t0 = time.time()
        rec = {"regime": regime, "n": n, "seed": seed, **one_graph(n, regime, seed)}
        rec["seconds"] = round(time.time() - t0, 3)
        append_progress(path, rec)


def analyse(out):
    rows = [json.loads(line) for line in open(os.path.join(out, "graphs.jsonl")) if line.strip()]
    finite = [r for r in rows if all(np.isfinite(r[m]) for m in METHODS)]
    summary = {"graphs_total": len(rows), "graphs_excluded_nonfinite": len(rows) - len(finite),
               "excluded": [[r["regime"], r["n"], r["seed"]] for r in rows if r not in finite],
               "cells": {}, "elasticity": {}}
    rows = finite
    for regime, n in CELLS:
        cell = [r for r in rows if r["regime"] == regime and r["n"] == n]
        summary["cells"][f"{regime}-{n}"] = {
            "graphs": len(cell),
            "mean_degree": float(np.mean([r["mean_degree"] for r in cell])),
            **{m: {"mean": float(np.mean([r[m] for r in cell])), "sd": float(np.std([r[m] for r in cell], ddof=1))}
               for m in METHODS},
        }
    for regime in ("log", "linear"):
        sub = [r for r in rows if r["regime"] == regime]
        for m in METHODS:
            res = elasticity_for(sub, m)
            res["outcome"] = classify(res["ci95"]) if regime == "log" else None
            summary["elasticity"][f"{regime}-{m}"] = res
    summary["primary"] = summary["elasticity"]["log-ergopmi"]
    with open_new(os.path.join(out, "summary.json")) as f:
        json.dump(summary, f, indent=1)
    return summary


def main(argv):
    require_seal()
    if argv[:1] == ["cell"]:
        run_cell(argv[1], int(argv[2]), argv[3])
        return
    if argv[:1] != ["run"]:
        sys.exit(__doc__)
    out = os.path.abspath(argv[1]) if len(argv) > 1 else OUT
    open_outputs(out)
    receipts = os.path.join(out, "receipts")
    for regime, n in CELLS:
        rec = run_with_receipt([sys.executable, os.path.abspath(__file__), "cell", regime, str(n), out],
                               os.path.join(receipts, f"{regime}-{n}.json.gz"), cwd=ROOT, timeout=3600)
        append_progress(os.path.join(out, "progress.jsonl"),
                        {"cell": f"{regime}-{n}", "returncode": rec["returncode"], "seconds": rec["seconds"]})
        if rec["returncode"] != 0:
            sys.exit(f"cell {regime}-{n} failed; see its receipt")
    print(json.dumps(analyse(out)["primary"]))


if __name__ == "__main__":
    main(sys.argv[1:])
