"""Compare every field in dist/data.json back to claims.json and results/. Exit 1 on any difference."""
import json
import os
import sys

PKG = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DIST = os.path.join(os.path.dirname(__file__), "..", "dist", "data.json")


def main():
    data = json.load(open(DIST))
    claims = {c["id"]: c for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    problems = []
    for c in data["claims"]:
        src = claims.get(c["id"])
        if not src:
            problems.append(f"claim {c['id']} not in claims.json")
        elif src["text"] != c["text"] or src["display_values"] != c["display_values"]:
            problems.append(f"claim {c['id']} differs from claims.json")
    summary = json.load(open(os.path.join(PKG, "results", "extension", "summary.json")))
    if set(data["cells"]) != set(summary["cells"]):
        problems.append("cell keys differ from summary.json")
    for k, src in summary["cells"].items():
        got = data["cells"].get(k, {})
        want = {"graphs": src["graphs"], "mean_degree": src["mean_degree"], "ergopmi": src["ergopmi"]["mean"], "sc": src["sc"]["mean"]}
        for field, value in want.items():
            if field not in got or abs(got[field] - value) > 0.05 + 1e-9:
                problems.append(f"cell {k} field {field} differs from summary.json")
    for k, src in summary["elasticity"].items():
        got = data["elasticity"].get(k, {})
        if abs(got.get("beta", 1e9) - src["beta"]) > 0.0005 or got.get("graphs") != src["graphs"]:
            problems.append(f"elasticity {k} differs from summary.json")
        if any(abs(a - b) > 0.0005 for a, b in zip(got.get("ci95", []), src["ci95"])):
            problems.append(f"elasticity {k} interval differs from summary.json")
    shown = {v for c in claims.values() for v in c["display_values"]}
    for k, cell in data["cells"].items():
        for field in ("mean_degree", "ergopmi", "sc"):
            if f"{cell[field]:.1f}" not in shown:
                problems.append(f"cell {k} {field} {cell[field]:.1f} is not a claims.json display value")
    for p in problems:
        print("FAIL", p)
    print("projection check", "FAIL" if problems else "PASS")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
