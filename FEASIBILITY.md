# Feasibility

Checked 2026-12-02 on Apple silicon, macOS (Darwin 25.6.0), 14 cores, CPU only.

## Tools

| Tool | Version | Source |
|---|---|---|
| uv | 0.11.31 | Homebrew |
| Python | 3.13.14 | uv-managed CPython |
| numpy | 2.3.5 | PyPI wheel, pinned in environment/pyproject.toml |
| scipy | 1.16.3 | PyPI wheel, pinned |
| pytest | 8.4.2 | PyPI wheel, pinned |

Install commands actually used: `cd environment && uv lock && uv sync`. Lockfile environment/uv.lock, sha256 94d6244405aabc2c7f8c50d66b41444fd3a327233082fe6648eb80676120c61c.

## Inputs

- Paper PDF, arXiv 2109.04526v1, sha256 06605f5f961098fef166c7561ac5ed4f4e1f7af377d0627c219360798b6a9d61 (shared cache, see SOURCES.md).
- No datasets: every graph is a two-community SBM drawn from a seeded numpy Generator (PCG64).

## Preflight

- Unit tests: `environment/.venv/bin/python -m pytest -q tests`, 5 passed in 0.90 s.
- Development baseline: 40 graphs, exit 0. Mean time per graph (both methods) 0.24 s at n = 1000 in either regime.
- Cost estimate for the sealed extension, not measured: dense n by n products scale as n cubed, so n = 3200 is about 33 times n = 1000, about 8 s per graph. 13 graphs at 6 log sizes plus 13 graphs at 5 linear sizes come to about 3 minutes of CPU. Peak memory at n = 3200 is a few dense float64 matrices of 82 MB each, well under 2 GB.
