"""Compare results/extension-rerun against results/extension by the PROTOCOL.md rerun tolerance.

Per-graph 1D-SNR (both methods): relative difference at most 1e-6. Primary beta: absolute 1e-4.
Mean degree, cohort keys and counts: exact. Timings are excluded.
Usage: python3 validate/compare_rerun.py <start> <finished> <exit_code>
"""
import json
import os
import sys

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A, B = (os.path.join(PKG, "results", d) for d in ("extension", "extension-rerun"))
REL, BETA_ABS = 1e-6, 1e-4
COMMAND = ("cd ../../toolkit && PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1 "
           "XDG_CACHE_HOME=/tmp/study152-nocache python3 -m prt heavy -- "
           "./environment/.venv/bin/python -B "
           "./scripts/run_extension.py run "
           "./results/extension-rerun")


def rows(d):
    with open(os.path.join(d, "graphs.jsonl")) as f:
        return [json.loads(x) for x in f if x.strip()]


def main(argv):
    ra, rb = rows(A), rows(B)
    sa, sb = (json.load(open(os.path.join(d, "summary.json"))) for d in (A, B))
    diffs = []
    ka = [(r["regime"], r["n"], r["seed"]) for r in ra]
    kb = [(r["regime"], r["n"], r["seed"]) for r in rb]
    if ka != kb:
        diffs.append({"field": "graphs[].(regime,n,seed)", "detail": f"{len(ka)} against {len(kb)} rows or order differs"})
    worst = {}
    for x, y in zip(ra, rb):
        if x["mean_degree"] != y["mean_degree"]:
            diffs.append({"field": "graphs[].mean_degree", "key": [x["regime"], x["n"], x["seed"]],
                          "a": x["mean_degree"], "b": y["mean_degree"]})
        for m in ("ergopmi", "sc", "ergopmi_printed", "sc_printed"):
            rel = abs(x[m] - y[m]) / max(abs(x[m]), 1e-300)
            worst[m] = max(worst.get(m, 0.0), rel)
            if rel > REL:
                diffs.append({"field": f"graphs[].{m}", "key": [x["regime"], x["n"], x["seed"]], "rel": rel})
    beta_gap = {}
    for k, v in sa["elasticity"].items():
        w = sb["elasticity"][k]
        beta_gap[k] = abs(v["beta"] - w["beta"])
        if beta_gap[k] > BETA_ABS:
            diffs.append({"field": f"elasticity.{k}.beta", "a": v["beta"], "b": w["beta"]})
        if v["outcome"] != w["outcome"]:
            diffs.append({"field": f"elasticity.{k}.outcome", "a": v["outcome"], "b": w["outcome"]})
    for f in ("graphs_total", "graphs_excluded_nonfinite"):
        if sa[f] != sb[f]:
            diffs.append({"field": f, "a": sa[f], "b": sb[f]})
    rec = {
        "label": "clean rerun",
        "environment": "same locked venv (environment/.venv from uv.lock, no rebuild); python -B, "
                       "PYTHONDONTWRITEBYTECODE=1, PYTHONNOUSERSITE=1, XDG_CACHE_HOME set to an empty directory; "
                       "new output directory results/extension-rerun",
        "commands": [COMMAND],
        "started": argv[1], "finished": argv[2], "exit_code": int(argv[3]),
        "compared": ["graphs[].(regime,n,seed)", "graphs[].mean_degree", "graphs[].ergopmi", "graphs[].sc",
                     "graphs[].ergopmi_printed", "graphs[].sc_printed", "elasticity.*.beta", "elasticity.*.outcome",
                     "graphs_total", "graphs_excluded_nonfinite"],
        "excluded_fields": ["graphs[].seconds", "progress.jsonl seconds", "receipts (timings, absolute paths)",
                            "elasticity.*.ci95 (same seed, follows the betas; not a protocol tolerance item)"],
        "tolerances": {"per_graph_1d_snr_relative": REL, "primary_beta_absolute": BETA_ABS, "mean_degree": "exact"},
        "graphs_compared": min(len(ra), len(rb)),
        "max_relative_difference": worst,
        "beta_absolute_difference": beta_gap,
        "primary_rerun": sb["primary"],
        "matched": not diffs and int(argv[3]) == 0,
        "differences": diffs[:50],
    }
    with open(os.path.join(PKG, "results", "rerun.json"), "x") as f:
        json.dump(rec, f, indent=1)
    print(json.dumps({"matched": rec["matched"], "differences": len(diffs), "worst": worst, "beta_gap": beta_gap}))


if __name__ == "__main__":
    main(sys.argv)
