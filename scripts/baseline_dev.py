"""Development-slice baseline for Fig. 8: seeds 9000 to 9004, n in {100, 200, 500, 1000}, both regimes."""
import json
import os
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, "../../toolkit")

from prt.integrity import append_progress, open_new  # noqa: E402
from rwembed import one_graph  # noqa: E402

SEEDS = range(9000, 9005)
SIZES = (100, 200, 500, 1000)
REGIMES = ("linear", "log")


def main(out_dir):
    out_path = os.path.join(out_dir, "dev-baseline.jsonl")
    with open_new(out_path):
        pass
    for regime in REGIMES:
        for n in SIZES:
            for seed in SEEDS:
                t0 = time.time()
                rec = {"regime": regime, "n": n, "seed": seed, **one_graph(n, regime, seed)}
                rec["seconds"] = round(time.time() - t0, 3)
                append_progress(out_path, rec)
                print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main(sys.argv[1])
