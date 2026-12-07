"""Check an exported cell comparison against the site's data.json and claims.json. Exit 0 only if every field ties back."""
import hashlib
import json
import os
import sys

SITE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
PKG = os.path.dirname(SITE)


def main(path):
    exp = json.load(open(path))
    data_path = os.path.join(SITE, "dist", "data.json")
    if not os.path.exists(data_path):
        data_path = os.path.join(SITE, "public", "data.json")
    data = json.load(open(data_path))
    body = {k: v for k, v in data.items() if k != "data_sha256"}
    problems = []
    if hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest() != data["data_sha256"]:
        problems.append("data.json does not match its own sha256")
    if exp.get("data_sha256") != data["data_sha256"]:
        problems.append("export data_sha256 differs from the site data")
    if exp.get("package_version") != data["package_version"]:
        problems.append("package_version differs")
    claim_ids = {c["id"] for c in json.load(open(os.path.join(PKG, "claims.json")))["claims"]}
    if not exp.get("claim_ids") or not set(exp["claim_ids"]) <= claim_ids:
        problems.append("claim_ids missing or not in claims.json")
    cells = exp.get("cells", [])
    if len(cells) != 2:
        problems.append("expected 2 cells (selected and comparison)")
    for c in cells:
        src = data["cells"].get(c.get("key"))
        if src is None:
            problems.append(f"unknown cell {c.get('key')}")
            continue
        for field in ("graphs", "mean_degree", "ergopmi", "sc"):
            if c.get(field) != src[field]:
                problems.append(f"cell {c['key']} {field} {c.get(field)} != {src[field]}")
        higher = "GramErgoPMI" if src["ergopmi"] > src["sc"] else "spectral clustering"
        if c.get("higher") != higher:
            problems.append(f"cell {c['key']} higher method should be {higher}")
    for p in problems:
        print("FAIL", p)
    print("export check", "FAIL" if problems else "PASS", f"({len(cells)} cells)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
