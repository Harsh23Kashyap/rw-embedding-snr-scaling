"""Independent validator for results/extension (written from PROTOCOL.md and the raw outputs only).

Recomputes every count, per-cell mean and SD, the four elasticities (OLS slope of ln 1D-SNR on
ln observed mean degree) and their within-size bootstrap intervals, then plants corruptions and
confirms each one is rejected.

Usage: python3 validate/validate_extension.py [results_dir] [out_json]
"""
import copy
import gzip
import hashlib
import json
import math
import os
import sys

import numpy as np

PKG = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# From PROTOCOL.md "Evaluation cohort", "Analysis plan" and "Primary endpoint".
SEEDS = list(range(13))
DEV_SEEDS = set(range(9000, 9005))
LOG_N = [100, 200, 400, 800, 1600, 3200]
LIN_N = [100, 200, 400, 800, 1600]
CELLS = [("log", n) for n in LOG_N] + [("linear", n) for n in LIN_N]
METHODS = ["ergopmi", "sc"]
BOOT_REPS, BOOT_SEED = 2000, 20261202
THRESH = 0.25
EXACT = 1e-9          # point estimates and cell statistics recomputed from the same numbers
CI_TOL = 0.02         # bootstrap bound: protocol fixes reps and seed but not the draw order


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def load_rows(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def slope(x, y):
    xm, ym = x.mean(), y.mean()
    return float(((x - xm) * (y - ym)).sum() / ((x - xm) ** 2).sum())


def elasticity(rows, method):
    x = np.log([r["mean_degree"] for r in rows])
    y = np.log([r[method] for r in rows])
    sizes = np.array([r["n"] for r in rows])
    groups = [np.flatnonzero(sizes == n) for n in sorted(set(sizes.tolist()))]
    rng = np.random.default_rng(BOOT_SEED)
    boots = []
    for _ in range(BOOT_REPS):
        idx = np.concatenate([rng.choice(g, size=g.size, replace=True) for g in groups])
        boots.append(slope(x[idx], y[idx]))
    lo, hi = np.percentile(boots, [2.5, 97.5])
    return slope(x, y), [float(lo), float(hi)]


def outcome(ci):
    if ci[0] > THRESH:
        return "supported"
    if ci[0] > -THRESH and ci[1] < THRESH:
        return "steady"
    return "inconclusive"


def log_pq(n):
    return 9 * math.log(n) / n, 2 * math.log(n) / n


def check(rows, summary, progress, receipts, bootstrap=True):
    """Return a list of (name, ok, detail)."""
    out = []

    def add(name, ok, detail=""):
        out.append({"name": name, "ok": bool(ok), "detail": detail})

    # counts and membership
    add("graph count is 143", len(rows) == 143, f"{len(rows)} rows")
    keys = [(r["regime"], r["n"], r["seed"]) for r in rows]
    want = [(reg, n, s) for reg, n in CELLS for s in SEEDS]
    add("membership equals sealed cohort", sorted(keys) == sorted(want) and len(set(keys)) == len(keys),
        f"missing {len(set(want) - set(keys))}, extra {len(set(keys) - set(want))}, duplicates {len(keys) - len(set(keys))}")
    add("row order follows the protocol cell and seed order", keys == want)
    add("no development seed in cohort", not any(r["seed"] in DEV_SEEDS for r in rows))
    add("summary graphs_total", summary.get("graphs_total") == len(rows), str(summary.get("graphs_total")))

    finite = [r for r in rows if all(np.isfinite(r[m]) and r[m] > 0 for m in METHODS)]
    add("non-finite exclusions match", summary.get("graphs_excluded_nonfinite") == len(rows) - len(finite)
        and len(summary.get("excluded", [])) == len(rows) - len(finite), f"{len(rows) - len(finite)} non-finite")

    # identity: observed degree is (sum of A)/n with A symmetric 0/1 and zero diagonal, so n * d_bar is an even integer
    bad = [k for r, k in zip(rows, keys) if abs(r["mean_degree"] * r["n"] / 2 - round(r["mean_degree"] * r["n"] / 2)) > 1e-6]
    add("n * mean_degree is an even integer for every graph", not bad, f"{len(bad)} of {len(rows)} fail")

    # sanity: log-regime observed degree near n(p+q)/2 = 5.5 ln n (Binomial sum, 6 SD band)
    far = []
    for r in rows:
        if r["regime"] == "log":
            n = r["n"]
            p, q = log_pq(n)
            mu = ((n / 2 - 1) * p + (n / 2) * q)
            sd = math.sqrt(((n / 2 - 1) * p * (1 - p) + (n / 2) * q * (1 - q)) * 2 / n)
            if abs(r["mean_degree"] - mu) > 6 * sd:
                far.append((n, r["seed"]))
    add("log-regime observed degree within 6 SD of (n/2-1)p + (n/2)q", not far, f"{len(far)} outside")

    # per-cell statistics
    cell_bad = []
    for reg, n in CELLS:
        c = [r for r in finite if r["regime"] == reg and r["n"] == n]
        s = summary["cells"].get(f"{reg}-{n}", {})
        exp = {"graphs": len(c), "mean_degree": float(np.mean([r["mean_degree"] for r in c]))}
        for m in METHODS:
            exp[m] = {"mean": float(np.mean([r[m] for r in c])), "sd": float(np.std([r[m] for r in c], ddof=1))}
        if s.get("graphs") != exp["graphs"] or abs(s.get("mean_degree", 0) - exp["mean_degree"]) > EXACT * max(1, exp["mean_degree"]):
            cell_bad.append(f"{reg}-{n} count/degree")
        for m in METHODS:
            for st in ("mean", "sd"):
                if abs(s.get(m, {}).get(st, 0) - exp[m][st]) > EXACT * max(1, abs(exp[m][st])):
                    cell_bad.append(f"{reg}-{n} {m} {st}")
    add("per-cell graphs, mean degree, mean and SD recomputed", not cell_bad, "; ".join(cell_bad[:5]))

    # sign of ErgoPMI minus SC per log cell (secondary)
    pos = sum(summary["cells"][f"log-{n}"]["ergopmi"]["mean"] > summary["cells"][f"log-{n}"]["sc"]["mean"] for n in LOG_N)
    add("ErgoPMI above SC in log cells (reported 5 of 6)", pos == 5, f"{pos} of 6")

    # elasticities
    recomputed = {}
    for reg in ("log", "linear"):
        sub = [r for r in finite if r["regime"] == reg]
        for m in METHODS:
            key = f"{reg}-{m}"
            rep = summary["elasticity"].get(key, {})
            if bootstrap:
                beta, ci = elasticity(sub, m)
            else:
                beta = slope(np.log([r["mean_degree"] for r in sub]), np.log([r[m] for r in sub]))
                ci = rep.get("ci95", [float("nan")] * 2)
            recomputed[key] = {"beta": beta, "ci95": ci, "graphs": len(sub)}
            ok = (abs(rep.get("beta", 1e9) - beta) < 1e-9 and rep.get("graphs") == len(sub)
                  and rep.get("sizes") == sorted({r["n"] for r in sub}))
            if bootstrap:
                ok = ok and all(abs(a - b) < CI_TOL for a, b in zip(rep.get("ci95", [9, 9]), ci))
            if reg == "log":
                ok = ok and rep.get("outcome") == outcome(rep.get("ci95", [0, 0])) == outcome(ci)
            add(f"elasticity {key}", ok, f"reported {rep.get('beta')} {rep.get('ci95')}, recomputed {beta} {ci}")
    add("primary equals log-ergopmi", summary.get("primary") == summary["elasticity"].get("log-ergopmi"))
    lin = recomputed["linear-ergopmi"]["beta"]
    add("mechanism check: linear GramErgoPMI beta in [0.85, 1.15]", 0.85 <= lin <= 1.15, f"{lin}")

    # run records
    cells_seen = [p["cell"] for p in progress]
    add("progress lists 11 cells, all exit 0", cells_seen == [f"{a}-{b}" for a, b in CELLS]
        and all(p["returncode"] == 0 for p in progress))
    rbad = []
    for (reg, n), rec in zip(CELLS, receipts):
        cmd = rec.get("cmd", [])
        if rec.get("returncode") != 0 or rec.get("timed_out") or cmd[-4:-1] != ["cell", reg, str(n)]:
            rbad.append(f"{reg}-{n}")
    add("receipts: one per cell, command matches, exit 0", len(receipts) == 11 and not rbad, ", ".join(rbad))
    return out, recomputed


def corruptions(rows):
    a = copy.deepcopy(rows)
    a[0], a[20] = a[20], a[0]
    b = copy.deepcopy(rows)
    b[70]["ergopmi"] *= 1.05
    c = copy.deepcopy(rows)
    c[5]["seed"] = 9001
    d = copy.deepcopy(rows)
    d = d[:-1]
    e = copy.deepcopy(rows)
    e[3]["regime"] = "linear"
    f = copy.deepcopy(rows)
    f[40]["ergopmi"], f[40]["sc"] = f[40]["sc"], f[40]["ergopmi"]
    return [("reorder two graphs", a), ("change one 1D-SNR score by 5%", b),
            ("membership change: seed swapped to a dev seed", c), ("membership change: drop one graph", d),
            ("label flip: regime log to linear", e), ("label flip: swap ErgoPMI and SC scores", f)]


def main(argv):
    rdir = os.path.abspath(argv[1]) if len(argv) > 1 else os.path.join(PKG, "results", "extension")
    out_json = argv[2] if len(argv) > 2 else os.path.join(PKG, "results", "extension-validation.json")
    gpath, spath, ppath = (os.path.join(rdir, f) for f in ("graphs.jsonl", "summary.json", "progress.jsonl"))
    rpaths = [os.path.join(rdir, "receipts", f"{a}-{b}.json.gz") for a, b in CELLS]
    rows, summary, progress = load_rows(gpath), json.load(open(spath)), load_rows(ppath)
    receipts = [json.load(gzip.open(p)) for p in rpaths]
    checks, recomputed = check(rows, summary, progress, receipts)
    passed = all(c["ok"] for c in checks)
    ctests = []
    for name, bad in corruptions(rows):
        res, _ = check(bad, summary, progress, receipts, bootstrap=False)
        failed = [c["name"] for c in res if not c["ok"]]
        ctests.append({"name": name, "rejected": bool(failed), "failed_checks": failed})
    rel = lambda p: os.path.relpath(p, PKG)
    record = {
        "validator": rel(os.path.abspath(__file__)),
        "inputs": {rel(p): sha256(p) for p in [gpath, spath, ppath, *rpaths, os.path.join(PKG, "PROTOCOL.md")]},
        "passed": passed,
        "checks": checks,
        "corruption_tests": ctests,
        "recomputed": {"primary_endpoint": recomputed["log-ergopmi"]["beta"],
                       "primary_ci95": recomputed["log-ergopmi"]["ci95"],
                       "primary_outcome": outcome(recomputed["log-ergopmi"]["ci95"]),
                       "elasticity": recomputed},
        "tolerances": {"point_estimates_and_cell_stats": EXACT, "bootstrap_bounds_abs": CI_TOL},
        "not_checked": "1D-SNR values were not recomputed from regenerated graphs here; the clean rerun (results/rerun.json) covers that",
    }
    with open(out_json, "x") as f:
        json.dump(record, f, indent=1)
    print(json.dumps({"passed": passed, "rejected": [t["rejected"] for t in ctests],
                      "primary": record["recomputed"]["primary_endpoint"], "ci": record["recomputed"]["primary_ci95"]}))
    return 0 if passed and all(t["rejected"] for t in ctests) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
